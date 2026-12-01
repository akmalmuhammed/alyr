import logging
import time
from contextlib import asynccontextmanager

import asyncpg
from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse

from alyr.channels.meta import MetaChannel
from alyr.channels.simulator import SimulatorChannel
from alyr.config import get_settings, poll_cache_seconds
from alyr.core import account as account_notes
from alyr.core import admission, origin, ratelimit
from alyr.core.admission import BUSY
from alyr.core.card_billing import CardBilling
from alyr.core.channel_credentials import Credentials
from alyr.core.images import PhotoRefused
from alyr.core.inbound import INBOUND, InboundHandler
from alyr.core.jobs import JobRunner
from alyr.core.links import check_secret as check_link_secret
from alyr.core.media import MediaService
from alyr.core.outbound import SEND, Outbound
from alyr.core.payments import Payments
from alyr.core.pollcache import PollCache
from alyr.core.shopcache import SessionCache, ShopCache
from alyr.core.storage import check_store, make_store
from alyr.core.welcome import JOB as ACCOUNT_EMAIL
from alyr.core.welcome import AccountMail
from alyr.core.whatsapp_events import AccountEvents
from alyr.db import Database, PoolBusy
from alyr.gateways import registry as payment_gateways
from alyr.modules import report
from alyr.modules.bookings import deposits as booking_deposits
from alyr.modules.bookings import staff_alert as booking_alert
from alyr.modules.bookings.service import REMINDER, Reminders
from alyr.modules.connect import webhooks as connect_webhooks
from alyr.modules.discovery import apply as discovery_apply
from alyr.modules.discovery import asks as discovery_asks
from alyr.modules.discovery import engine as discovery_engine
from alyr.modules.discovery import sweep as discovery_sweep
from alyr.modules.discovery.errors import DiscoveryError
from alyr.modules.documents.delivery import JOB as DELIVERY_JOB
from alyr.modules.documents.delivery import DocumentSender
from alyr.modules.documents.errors import DocumentError
from alyr.modules.items import alerts, events, qty, wa_photo, watches
from alyr.modules.items.import_alert import JOB as IMPORT_ALERT
from alyr.modules.items.import_alert import ImportAlert
from alyr.modules.items.import_photos import JOB as IMPORT_PHOTOS
from alyr.modules.items.import_photos import ImportPhotos
from alyr.modules.items.service import count_active
from alyr.modules.mcp.server import McpServer
from alyr.modules.orders import holds as order_holds
from alyr.modules.orders import staff_alert
from alyr.modules.orders.service import EXPIRE_JOB
from alyr.routes import account as account_routes
from alyr.routes import admin as admin_routes
from alyr.routes import admin_discovery as admin_discovery_routes
from alyr.routes import admin_factor as admin_factor_routes
from alyr.routes import admin_history as admin_history_routes
from alyr.routes import admin_media as admin_media_routes
from alyr.routes import admin_seasons as admin_season_routes
from alyr.routes import admin_templates as admin_template_routes
from alyr.routes import admin_whatsapp as admin_whatsapp_routes
from alyr.routes import agent as agent_routes
from alyr.routes import auth as auth_routes
from alyr.routes import billing as billing_routes
from alyr.routes import bookings as bookings_routes
from alyr.routes import client_address as client_address_routes
from alyr.routes import connect as connect_routes
from alyr.routes import connect_setup as connect_setup_routes
from alyr.routes import costs as cost_routes
from alyr.routes import custom_fields as custom_field_routes
from alyr.routes import delivery as delivery_routes
from alyr.routes import discounts as discount_routes
from alyr.routes import discovery as discovery_routes
from alyr.routes import discovery_gulf as discovery_gulf_routes
from alyr.routes import (
    document_page,
    inbox,
    items,
    ledger,
    orders,
    pay,
    simulator,
    store,
    whatsapp_webhook,
)
from alyr.routes import documents as documents_routes
from alyr.routes import features as feature_routes
from alyr.routes import items_import as items_import_routes
from alyr.routes import jobs as jobs_routes
from alyr.routes import mcp as mcp_routes
from alyr.routes import mcp_manage as mcp_manage_routes
from alyr.routes import mcp_oauth as mcp_oauth_routes
from alyr.routes import media as media_routes
from alyr.routes import onboarding as onboarding_routes
from alyr.routes import owner as owner_routes
from alyr.routes import payments as payment_routes
from alyr.routes import price_groups as price_group_routes
from alyr.routes import reports as reports_routes
from alyr.routes import staff_numbers as staff_numbers_routes
from alyr.routes import team as team_routes
from alyr.routes import templates as template_routes
from alyr.routes import track as track_routes
from alyr.routes import whatsapp_signup as whatsapp_signup_routes
from alyr.routes import workspace as workspace_routes
from alyr.routes.deps import require_any_module, require_module, require_module_for_slug

log = logging.getLogger("alyr.main")

BUSY_RETRY_SECONDS = 2


async def close_channels(app: FastAPI) -> None:
    """Close the connections a channel keeps open between sends (Meta's, ALY-276)."""
    for channel in app.state.outbound.channels.values():
        close = getattr(channel, "close", None)
        if close is not None:
            await close()


def create_app() -> FastAPI:
    settings = get_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        # A server that cannot sign its order links does not start (ALY-112).
        check_link_secret(settings)
        # Nor one that would keep photos on a disk the cloud wipes (ALY-63).
        check_store(settings, app.state.media.store)
        await app.state.db.connect()
        if app.state.db.admin is not None:
            await app.state.db.admin.connect()
        yield
        await close_channels(app)
        if app.state.db.admin is not None:
            await app.state.db.admin.close()
        await app.state.db.close()

    # Interactive API docs only on a developer machine; elsewhere they map our surface
    # for anyone who asks (ALY-114).
    local = settings.env == "local"
    app = FastAPI(
        title="ALYR API", lifespan=lifespan,
        docs_url="/docs" if local else None, redoc_url=None,
        openapi_url="/openapi.json" if local else None,
    )
    for note in ratelimit.startup_notes(settings):
        log.warning(note)
    app.add_middleware(origin.OwnPagesOnly, settings=settings)
    app.add_middleware(admission.ShedWhenBusy, limit=settings.max_in_flight)
    app.state.db = Database(settings.database_url)
    # A business that connected its own WhatsApp account is sent with its own token; every other
    # number with ALYR's (spec 063).
    app.state.credentials = Credentials(app.state.db)
    # The connection budget and the limits on a wait or a statement (D-132).
    app.state.db.configure(
        pool_max=settings.db_pool_max, acquire_timeout=settings.db_acquire_timeout_seconds,
        max_waiting=settings.db_max_waiting, statement_timeout_ms=settings.db_statement_timeout_ms,
        idle_in_transaction_ms=settings.db_idle_in_transaction_ms,
    )
    # What the workspace asks for again and again, kept a few seconds and shared (D-131).
    app.state.poll = PollCache(poll_cache_seconds(settings))
    app.state.shops = ShopCache(poll_cache_seconds(settings))
    app.state.sessions = SessionCache(poll_cache_seconds(settings))
    # A second login for the work that declares itself the back office (ALY-125 part 3, D-137):
    # `core/roles.privileged(db)` finds it. Without an address there is one login, as before.
    # It holds ONE connection under the same limits (D-132): six API instances in a rollout
    # already hold 24 of Cloud SQL's 47 and the worker 16, so a second pool of the default ten
    # would break the budget the day the roles are enforced. Count again before raising it.
    app.state.db.admin = None
    if settings.admin_database_url:
        app.state.db.admin = Database(settings.admin_database_url)
        app.state.db.admin.configure(
            pool_max=1, acquire_timeout=settings.db_acquire_timeout_seconds,
            max_waiting=settings.db_max_waiting,
            statement_timeout_ms=settings.db_statement_timeout_ms,
            idle_in_transaction_ms=settings.db_idle_in_transaction_ms,
        )
    app.state.outbound = Outbound(
        {
            "simulator": SimulatorChannel(),
            "meta": MetaChannel(
                settings.meta_access_token, settings.meta_graph_version,
                credentials=app.state.credentials.token_for),
        },
        app.state.db,
    )
    # Product photos (ALY-103): R2 when configured, otherwise local disk. The photo store
    # is written by a job, so a store that is down never blocks a request.
    app.state.media = MediaService(app.state.db, make_store(settings), settings)
    app.state.inbound = InboundHandler(
        app.state.db, app.state.outbound, settings.public_web_url, app.state.media
    )
    # What Meta says about a WhatsApp account, not a message: templates, limits, restrictions.
    app.state.account_events = AccountEvents(app.state.db)

    # The owner's own app calls the same actions through this (spec 067); off unless switched on.
    app.state.mcp = McpServer(app.state.db, settings)

    app.state.jobs = JobRunner(
        app.state.db, settings.jobs_backoff_seconds, settings.jobs_concurrency
    )
    app.state.jobs.register(SEND, app.state.outbound.deliver, app.state.outbound.gave_up)
    # The shop's own payment account (ALY-17): keys checked, payment pages made and providers
    # asked what happened, each by a job.
    app.state.payments = Payments(
        app.state.db, app.state.outbound, payment_gateways(settings), settings.public_web_url
    )
    app.state.payments.register(app.state.jobs)
    app.state.jobs.register(INBOUND, app.state.inbound.process)
    # ALYR's own billing: a client paying ALYR by card through Paddle (ALY-180).
    app.state.card_billing = CardBilling(app.state.db, settings)
    app.state.card_billing.register(app.state.jobs)
    app.state.jobs.register(REMINDER, Reminders(app.state.db, app.state.outbound).send)
    # Work no customer is waiting for is `background`: it runs after theirs (ALY-276).
    app.state.jobs.register(
        report.JOB, report.WeeklyReports(app.state.db, app.state.outbound).send, background=True
    )
    app.state.jobs.register(
        EXPIRE_JOB, order_holds.HoldExpiry(app.state.db, app.state.outbound).run
    )
    # A booking whose deposit was not paid in time gives its time back (D-084).
    app.state.jobs.register(
        booking_deposits.EXPIRE_JOB,
        booking_deposits.DepositExpiry(app.state.db, app.state.outbound).run,
    )
    # A Discovery check-up (spec 065): background work, so a customer's job goes first (D-078).
    # When one has finished, the owners it prepared changes for are asked (spec 066): through the
    # outbound layer, to linked staff numbers only, and never to a customer.
    app.state.discovery_asks = discovery_asks.Sender(app.state.outbound)
    app.state.jobs.register(
        discovery_engine.JOB,
        discovery_engine.DiscoveryRuns(
            app.state.db,
            after_done=discovery_sweep.after_run(app.state.db, app.state.discovery_asks),
        ).run,
        background=True,
    )
    # An approved change is applied by a job of its own, not background work: the owner is waiting.
    # It tells the person who approved on WhatsApp how it went, in their window only.
    applier = discovery_apply.DiscoveryApply(
        app.state.db, discovery_asks.Notifier(app.state.outbound)
    )
    app.state.jobs.register(discovery_apply.JOB, applier.run, applier.gave_up)
    # The staff numbers marked for new orders are told about each one (D-079).
    app.state.jobs.register(
        staff_alert.JOB,
        staff_alert.StaffAlerts(app.state.db, app.state.outbound, settings.public_web_url).run,
    )
    # The staff numbers marked for bookings are told about each new booking and cancellation, and
    # each owner who wants it is emailed (D-192).
    app.state.jobs.register(
        booking_alert.JOB,
        booking_alert.StaffAlerts(app.state.db, app.state.outbound, settings.public_web_url).run,
    )
    app.state.jobs.register(booking_alert.EMAIL_JOB, booking_alert.OwnerEmails(app.state.db).run)
    # Documents sent to the customer (ALY-139): WhatsApp through the outbound layer, email with
    # the PDF attached. A delivery that fails every try shows the owner "not delivered".
    document_sender = DocumentSender(app.state.db, app.state.outbound)
    app.state.jobs.register(DELIVERY_JOB, document_sender.run, document_sender.gave_up)
    # The welcome after sign-up and the invite to a team (specs/037).
    app.state.jobs.register(ACCOUNT_EMAIL, AccountMail(app.state.db).run)
    # Events out to the shop's other system (ALY-142): signed, retried, guarded.
    app.state.webhooks = connect_webhooks.WebhookSender(app.state.db)
    app.state.jobs.register(connect_webhooks.JOB, app.state.webhooks.run, background=True)
    # The Catalog on WhatsApp (ALY-106): back-in-stock messages, owner alerts, and photos sent
    # by staff turned into drafts. Each is a job, so none holds a request open.
    app.state.jobs.register(
        events.BACK_IN_STOCK,
        watches.BackInStock(app.state.db, app.state.outbound, settings.public_web_url).run,
    )
    app.state.jobs.register(
        events.STOCK_ALERT, alerts.StockAlerts(app.state.db, app.state.outbound).run
    )
    photo_drafts = wa_photo.PhotoDrafts(
        app.state.db, app.state.outbound, app.state.media, settings
    )
    app.state.jobs.register(events.PHOTO_DRAFT, photo_drafts.run, photo_drafts.gave_up)
    # The meters and the item cap count the shop's real items (not archived ones).
    app.state.media.item_counter = count_active
    app.state.media.register(app.state.jobs)
    # Photos that come with an imported spreadsheet are added after it is applied (ALY-108).
    photos_job = ImportPhotos(app.state.db, app.state.media)
    app.state.jobs.register(IMPORT_PHOTOS, photos_job.run, photos_job.gave_up, background=True)
    # One message to the owner after an import that counted stock (ALY-108).
    app.state.jobs.register(
        IMPORT_ALERT, ImportAlert(app.state.db, app.state.outbound).run
    )
    # The note to an old sign-in address, and to owners when the data is downloaded (specs/040).
    app.state.jobs.register(
        account_notes.NOTICE, account_notes.AccountNotices(app.state.db).run
    )
    last_logged = {"at": 0.0, "count": 0}

    async def busy(request: Request, error: Exception) -> JSONResponse:
        """No connection came free in time, or PostgreSQL stopped a statement that ran too long:
        answer 503 with Retry-After so the caller tries again in a moment (D-132). One log line
        in ten seconds, with how many were turned away, so a spike does not flood the log."""
        last_logged["count"] += 1
        now = time.monotonic()
        if now - last_logged["at"] >= 10:
            log.warning("busy: %s (%s requests in the last %.0fs): %s %s", type(error).__name__,
                        last_logged["count"], now - last_logged["at"] if last_logged["at"] else 0,
                        request.method, request.url.path)
            last_logged["at"], last_logged["count"] = now, 0
        return JSONResponse(BUSY, status_code=503, headers={"Retry-After": str(BUSY_RETRY_SECONDS)})

    app.add_exception_handler(PoolBusy, busy)
    app.add_exception_handler(asyncpg.exceptions.QueryCanceledError, busy)
    app.add_exception_handler(asyncpg.exceptions.IdleInTransactionSessionTimeoutError, busy)
    app.add_exception_handler(PhotoRefused, media_routes.refused)
    app.add_exception_handler(DocumentError, documents_routes.refused)
    app.add_exception_handler(DiscoveryError, discovery_routes.refused)
    app.add_exception_handler(connect_routes.Invalid, connect_routes.invalid)
    # A quantity is a JSON number everywhere (spec 013); FastAPI would write a Decimal as text.
    qty.install_json(app)
    if settings.jobs_inline:
        app.state.db.after_commit = app.state.jobs.drain
        if app.state.db.admin is not None:
            app.state.db.admin.after_commit = app.state.jobs.drain

    @app.get("/health")
    async def health() -> dict:
        """Liveness: the process answers. Deliberately does not touch the database, so a
        database outage does not make the host restart every API container in a loop."""
        # Alive, nothing more: which environment this is stays with us (ALY-118).
        return {"status": "ok"}

    @app.get("/health/ready")
    async def ready() -> JSONResponse:
        """Readiness: the API can reach its database. Hosts send traffic only when it can."""
        try:
            async with app.state.db.unscoped() as conn:
                await conn.fetchval("select 1")
        except Exception:  # noqa: BLE001 - any failure means not ready
            return JSONResponse({"status": "unavailable", "database": "unreachable"}, 503)
        return JSONResponse({"status": "ok", "database": "ok"})

    @app.get("/health/worker")
    async def worker_health() -> JSONResponse:
        """Whether the background worker is alive. Uptime monitoring calls this: when it
        is red, reminders and confirmations are not going out."""
        if settings.jobs_inline:
            return JSONResponse({"status": "ok", "mode": "inline"})
        try:
            async with app.state.db.unscoped() as conn:
                age = await conn.fetchval(
                    "select extract(epoch from now() - max(beat_at))::int "
                    "from worker_heartbeats"
                )
        except Exception:  # noqa: BLE001
            return JSONResponse({"status": "unknown", "database": "unreachable"}, 503)
        if age is None:
            return JSONResponse({"status": "down", "reason": "no worker has checked in"}, 503)
        if age > settings.worker_stale_seconds:
            return JSONResponse(
                {"status": "down", "seconds_since_last_check_in": age}, 503
            )
        return JSONResponse({"status": "ok", "seconds_since_last_check_in": age})

    app.include_router(whatsapp_webhook.router)
    app.include_router(whatsapp_signup_routes.router)
    # Each module's routes answer only for shops that have switched that module on.
    app.include_router(ledger.router, dependencies=[Depends(require_module("ledger"))])
    app.include_router(pay.router)
    app.include_router(payment_routes.router)
    app.include_router(track_routes.router)
    app.include_router(orders.router, dependencies=[Depends(require_module("orders"))])
    # The Catalog's own API (D-039). It adds nothing to the Products screen. It answers
    # where orders are switched on (the order page reads the same items) and where the
    # Catalog module is on (its workspace screens, hidden until go-live, ALY-104).
    # The import and export routes come first: `/api/items/export` must not be taken for
    # an item's ID.
    app.include_router(
        items_import_routes.router,
        dependencies=[Depends(require_any_module("orders", "catalog"))],
    )
    # Cost and margin (ALY-150): owners and admins only. Before the items' own routes, so that
    # `/api/items/margins` is not taken for an item's ID.
    app.include_router(cost_routes.router)
    app.include_router(
        items.router, dependencies=[Depends(require_any_module("orders", "catalog"))]
    )
    # The features each shop has switched on (ALY-148).
    app.include_router(feature_routes.router)
    app.include_router(custom_field_routes.router)
    # Discounts and coupon codes (ALY-150): off for every shop until the feature is switched on.
    app.include_router(discount_routes.router)
    # Delivery and pickup (ALY-150): the same.
    app.include_router(delivery_routes.router)
    app.include_router(template_routes.router)
    # The numbers the owner registers as staff, who may change the Catalog by WhatsApp.
    app.include_router(staff_numbers_routes.router)
    # Customer price groups (wholesale) belong to the same Catalog (ALY-127).
    app.include_router(
        price_group_routes.router, dependencies=[Depends(require_any_module("orders", "catalog"))]
    )
    # Documents (ALY-138): the engine, off for every shop until the screens and hooks exist.
    app.include_router(
        documents_routes.router, dependencies=[Depends(require_module("documents"))]
    )
    # Discovery (spec 065): how customers find the business, checked by rules. Off for every shop
    # until switched on; off answers 404 `module_off`.
    app.include_router(
        discovery_routes.router, dependencies=[Depends(discovery_routes.module_on)]
    )
    app.include_router(
        discovery_gulf_routes.router, dependencies=[Depends(discovery_routes.module_on)]
    )
    # Connected mode (ALY-142): the machine's door (it answers to an API key, never a session,
    # and checks the shop has Documents on itself) and the person's setup of it.
    app.include_router(connect_routes.router)
    app.include_router(
        connect_setup_routes.router, dependencies=[Depends(require_module("documents"))]
    )
    # The page a customer opens from the link we send with a document (ALY-139). A shop
    # without the module has no such page.
    app.include_router(
        document_page.router, dependencies=[Depends(require_module_for_slug("documents"))]
    )
    app.include_router(store.router, dependencies=[Depends(require_module_for_slug("orders"))])
    app.include_router(jobs_routes.router)
    app.include_router(jobs_routes.messages)
    app.include_router(inbox.router, dependencies=[Depends(require_module("inbox"))])
    app.include_router(team_routes.router)
    app.include_router(owner_routes.router)
    app.include_router(auth_routes.router)
    app.include_router(client_address_routes.router)
    app.include_router(account_routes.router)
    app.include_router(
        bookings_routes.public, dependencies=[Depends(require_module_for_slug("bookings"))]
    )
    app.include_router(
        bookings_routes.router, dependencies=[Depends(require_module("bookings"))]
    )
    app.include_router(workspace_routes.router)
    app.include_router(agent_routes.router)
    app.include_router(reports_routes.router)
    app.include_router(admin_routes.router)
    app.include_router(admin_history_routes.router)
    app.include_router(admin_factor_routes.router)
    app.include_router(billing_routes.router)
    app.include_router(admin_media_routes.router)
    app.include_router(admin_template_routes.router)
    app.include_router(admin_discovery_routes.router)
    app.include_router(admin_season_routes.router)
    app.include_router(admin_whatsapp_routes.router)
    app.include_router(media_routes.router)
    app.include_router(media_routes.public)
    app.include_router(onboarding_routes.router)
    # The connector (spec 067, D-170): the endpoint and its metadata, the sign-in, and the
    # workspace's side. Every path answers 404 until ALYR_MCP_ENABLED says otherwise.
    app.include_router(mcp_routes.router)
    app.include_router(mcp_oauth_routes.router)
    app.include_router(mcp_manage_routes.router)
    if local:
        app.include_router(simulator.router)
    return app


app = create_app()
