# Decision log

Every decision that shapes Alyr, newest last. One entry per decision: what we chose, why, what we rejected, and what would make us revisit it. Add an entry in the same pull request as the change it explains. Never rewrite an old entry; add a new one that supersedes it.

Status: **Accepted** (in force), **Proposed** (waiting for the founder), **Superseded by D-xxx**.

| # | Decision | Status |
|---|---|---|
| D-169 | Discovery on a real business before Google is connected: the made-up sample is only for a shop ALYR staff marked as a demo or test business (the flag the back office already sets); a real shop is offered nothing to turn on and is told ALYR sets it up; ALYR staff record what a remote audit finds in a `manual` source (dated, no review text, no reviewer names), scored by the same twelve rules, with no proposals, no asks and no outside call | Proposed, 21 Nov 2026 |
| D-194 | A message that cannot go fails where the shop can see it: a template Meta has not approved is refused when queued, a message Meta refuses is failed at once in Meta's words, and a refused reminder or review request is not counted as sent | Accepted, 21 Nov 2026 |
| D-195 | A customer's voice note, photo or other message that is not text is labelled in the inbox, left to a person and acknowledged once; a reaction is shown and never answered | Accepted, 21 Nov 2026 |
| D-001 | One deployable service (modular monolith) | Accepted |
| D-002 | PostgreSQL with forced row-level security for tenant separation | Accepted |
| D-003 | Plain SQL migrations, never edited after they are applied | Accepted |
| D-004 | Modules never call a channel; one outbound layer | Accepted |
| D-005 | Chat simulator as a first-class channel | Accepted |
| D-006 | Product 1 is Inbox and Collect; launch before payroll | Accepted |
| D-007 | Meta Tech Provider route; no message markup | Accepted |
| D-008 | E-invoicing parked | Accepted |
| D-009 | Contacts are keyed on WhatsApp's BSUID; phone is optional | Accepted |
| D-010 | Jobs and outbox live in PostgreSQL | Accepted |
| D-011 | Free tiers first; everything runs from Docker Compose so it can move | Accepted |
| D-012 | No AI model is required for Product 1 | Accepted |
| D-013 | Where things run until the first 10 customers | Accepted |
| D-014 | Branch per issue, pull request, green CI before merge | Accepted |
| D-015 | WhatsApp is the mobile app; no native app, no offline engine | Accepted |
| D-016 | Product 1 includes a slim order-and-pay link | Accepted |
| D-017 | Launch pricing: flat per number with seats included | Proposed |
| D-018 | Company registration starts now, not when the product is ready | Proposed |
| D-019 | The API does not run on Cloudflare Python Workers (for now) | Accepted |
| D-020 | Consent and the 24-hour window are enforced in the outbound layer | Accepted |
| D-021 | A person answering from the inbox pauses the assistant for that customer | Accepted |
| D-022 | Sign-in is our own: one-time code by email, sessions in our database | Proposed |
| D-023 | ALYR is the company; the WhatsApp product is its first product | Accepted |
| D-024 | Bookings join Product 1; the first customers book, order, pay and track | Accepted |
| D-025 | The public site uses the playbook's words on the design system's look | Proposed |
| D-026 | The homepage is about ALYR the company; ALYR Chat has its own page | Accepted |
| D-027 | One workspace for every product, driven by a catalogue; ALYR has a back office | Accepted |
| D-028 | Every item has one person responsible, and the team's work is on the record | Accepted |
| D-029 | Email at @alyr.qa: Cloudflare Email Routing in, Resend out | Mail in replaced by D-061 (28 Oct 2026); Resend out stands |
| D-030 | A weekly result report to the owner, one section per product | Accepted |
| D-031 | Self-serve onboarding: sign up, create the business, start from a preset, try it on a private test line | Accepted |
| D-032 | Prices are set per client from the back office: a price list, a quote per client, published live to the owner | Accepted |
| D-033 | The internal tool: one console for every client, built in three levels; staff never see customer conversations | Accepted |
| D-034 | Product first and paid from the first customer; the homepage leads with what ALYR sells today | Accepted |
| D-035 | ALYR is a suite of products led by ALYR Agent: Chat, Bookings, Agent, Accounts, Payroll coming; the workspace home becomes the Agent dashboard | Accepted |
| D-036 | ALYR runs on Azure Qatar Central; backups and the emergency host are on Google Cloud in Doha | Accepted in direction |
| D-037 | The public site presents the suite: the homepage leads with ALYR Agent at work, and every live product has its own page | Accepted |
| D-038 | The Sunday report is a report card: a branded image from ALYR Agent's engine with about eight lines under it | Accepted |
| D-039 | The Catalog (items, stock, photos) is built complete before go-live; photos on Cloudflare R2; free now, charged by usage later | Accepted |
| D-042 | Documents (receipts, invoices and the rest) are one engine: gapless numbers, issued paper nobody can change, Arabic first, a PDF drawn by fpdf2 and kept in the database; free now, metered later | Accepted |
| D-043 | How ALYR introduces itself: every owner-run business, the brand speaks alone, Qatar first then the GCC | Accepted |
| D-045 | When two records turn out to be one customer, a withdrawal of consent always wins, append-only records are copied forward and nothing is deleted that cannot be found again | Accepted |
| D-046 | The public site adds ALYR Shelf (the Catalog) and ALYR Docs (Documents), each with its own page; Payroll leaves the site until it is built; every product's state is "Set up for you" | Accepted |
| D-056 | Search and AI visibility: be found, described correctly and contacted in Qatar, in search and AI assistants; profiles and verification switch on from settings | Accepted |
| D-057 | Sector pages live under `/for/`, owner guides under `/guides/`, in both languages with the same Latin slugs | Accepted |
| D-058 | The homepage hero's ALYR Agent figure (and /agent's) moves continuously, the one exception to "plays once", with a pause button and calm pacing | Accepted; the homepage hero is D-062's film since 28 Oct 2026, /agent keeps the live figure |
| D-059 | Motion is always on: the site's figures (How we work, the products frame, the signature figures, with the flows, demos and the live Agent) keep playing, each with a Pause control; text arrives once | Accepted |
| D-060 | ALYR runs on Google Cloud in Doha (Cloud Run, Cloud SQL, Secret Manager); replaces Azure (D-036) and the interim Cloudflare and Neon host (D-052); backups stay in Doha | Accepted |
| D-061 | Company mail moves to Zoho Mail (free plan): hello@ with akmal@ and security@ as aliases, and a mailbox for Beevi Jinan, the registered owner; Resend still sends the product's email | Accepted |
| D-069 | A shop's bookings are held to one customer at a time per resource (chair, person, room), not per shop; a shop with no resources is unchanged | Accepted |
| D-081 | A person's own account screen: they switch between the businesses they work for (signing in opens the one they used last), change their sign-in email by a code sent to the new address (the old one is told), and an owner downloads everything the business keeps as one ZIP (every owner is emailed each time) | Accepted |

| D-063 | Order businesses get a self-serve onboarding path (a third way, `orders`) made of thin screens over the Catalog's own APIs; one flow for both doors, automatic first, money later | Accepted |
| D-077 | The worker runs several jobs at once (5 per process), one customer's jobs one after another in the order they were queued; one HTTP connection to Meta is kept open; on SIGTERM the worker finishes what started and puts the rest back | Accepted |
| D-078 | Customers' jobs are claimed before background work (weekly reports, photos for the store, events to a shop's own system); PDFs and report cards are drawn in a process of their own; a sent document's PDF is stored once; the order page reads in one transaction | Accepted |
| D-064 | The owner's test order is marked in the database (a trigger sets `orders.is_test`), counted nowhere (a guard test reads every query), and cancelled with its stock returned when the test ends | Accepted |
| D-079 | Staff numbers the owner marks for "New orders" are told on WhatsApp about every order placed (text inside their window, a utility template outside it); nobody until a number is marked, never for the owner's test order; web push waits for a data-residency decision | Accepted |
| D-067 | Terms and the privacy notice are versions ALYR publishes; an owner accepts them at sign-up and again when a new one is published, in an append-only record | Accepted |
| D-080 | The order tracking page and the pay page open by signed links that run out (`/t/<shop>?t=<token>` and `/pay/<shop>?t=<token>`, purposes `track` and `pay`, `ALYR_LINK_DAYS`); an order's or a payment's ID alone opens nothing | Accepted |
| D-068 | An owner who stops partway through setup gets two emails to come back, then none, and can stop them from the link; the funnel counts them | Accepted |
| D-076 | Every table that holds a shop's rows has an index that starts with `tenant_id` (a test fails otherwise); a shop's default price group is made with the shop, so the order page only reads, in a read-only transaction; the worker looks for abandoned jobs once a minute | Accepted |
| D-062 | The homepage hero is the explainer film (one afternoon at Qirfa Bakery in the product's own screens, three lanes at once, ending on the ALYR Agent home): "the product is the illustration" in motion; the hero's live ALYR Agent figure leaves the hero | Accepted |
| D-070 | Product analytics with PostHog (EU), at two levels the visitor chooses: cookieless counting by default, cookies and masked recordings with consent; never customer pages, the inbox or names | Accepted |
| D-075 | A customer's data: an owner or admin gives a customer a copy or forgets them from the conversation; the sales records stay without the person, issued documents unchanged; working copies (finished jobs, handled message IDs) are purged after 30 days, failed jobs after 90 | Accepted |
| D-071 | The homepage plays like a video: the film starts at load and moves at once; its Pause controls are not on show (only on hover, keyboard focus or while paused); a click on the film pauses it | Accepted |
| D-084 | Bookings: each chair or person has its own hours and the customer may pick one; staff run the day from the screen; a service may ask a deposit by pay link, held like the Catalog's and kept or refunded by the shop's own rule shown before paying; a review request goes to every customer the same way, never only to happy ones | Accepted |
| D-083 | The per-address rate limits count the address the edge Worker signs (HMAC with a key only the Worker and the API hold); an address without a good signature is counted in one shared bucket, so a caller who skips the edge can neither pick nor borrow an address | Proposed (the founder approves the production steps in ALY-265's pull request) |
| D-074 | Clients can pay ALYR by card through Paddle, in US dollars, recorded only from Paddle's signed webhook after reading the payment back | Accepted |
| D-082 | A client who stops paying keeps everything for 14 days with reminders; then ALYR's automatic WhatsApp sending pauses until they pay, never their workspace or data; cancelling takes seven days | Proposed (built on the recommended option while the founder decides) |
| D-065 | Owners and staff manage the shop from WhatsApp as well as the portal, through one shared action layer; phases 0 and 1 (link a number, read-only commands) are built first | Accepted (written as D-040 on 18 Oct; renumbered 28 Oct, D-040 is the look) |
| D-091 | Recovery targets (data lost under 10 minutes, back in about 15) and the rule that an alert counts only when it reaches a phone; a restore is always a point-in-time clone to a new instance | Proposed |
| D-072 | Shops get paid online through three doors, each ending in an account in the shop's own name: connect your own account (built first), ALYR-assisted sign-up with a partner (Noqoody, then SADAD), and opening by API only once a provider proves it; apply to Noqoody, SADAD and Tap. Updates D-044 | Accepted |
| D-092 | No setup fee for now: at go-live a client pays the first period of their plan and nothing else; the price list's setup line is out of use, not deleted | Accepted |
| D-116 | A stopped client's data is deleted 60 days after its cancellation takes effect (never earlier than 31); until then nothing is deleted and the workspace stays open; coming back inside the 60 days keeps everything; the deletion only reports until the founder switches it on | Proposed (built and tested; switched off; the founder switches it on once the lawyer has read D-118) |
| D-117 | The deletion is a daily Cloud Run job under the database owner: one business per transaction, through one door in the guards of issued documents, the business's row really deleted, photos emptied by the worker from a list the job leaves, a receipt of counts only | Proposed |
| D-118 | What ALYR keeps when it erases a client is data in one file (`core/erase_rules.py`), with ALYR's reading of the law: its own billing records and audit log stay, the shop's receipts to its customers go; every line the lawyer may change is marked | Proposed (pending the lawyer, ALY-51) |
| D-123 | The workspace's line-up is the public site's six products: ALYR Shelf (the Catalog, "with every product", never priced as an added product) and ALYR Docs (Documents, switched on per shop, no price named) join Chat, Bookings, Agent and Accounts; no quote, no shop and no Sunday report changes | Proposed |
| D-124 | The terms of service, the refund policy and the pricing page are public in English and Arabic, linked from the footer of every page (Pricing also from the main navigation), and the pricing page shows its prices whatever the homepage's offer switch says: riyals by bank transfer, US dollars by card, no setup fee | Accepted |
| D-119 | The public site can lead with "Try it free" (the self-serve sign-up) with "Book a check-up" beside it, behind a build-time switch that is off until the founder turns it on at publish time | Proposed |
| D-121 | The owner is emailed once when ALYR publishes their price, ahead of the rest of the payment path: English or Arabic as they signed up, claimed on the quote so it never goes twice, nothing sent for a price they already saw or an address that cannot be real. The part of D-093 that shipped on its own | Proposed (the founder signs off the wording) |
| D-122 | ALYR's own business keeps no test line: the "Try it" step says so and offers to skip, and the one-off first-admin job does not create one | Proposed |
| D-145 | A shop's WhatsApp line is checked against Meta, tested with a message to the shop's own staff and kept on a trail; staff see every line on one screen (`/ops/whatsapp`, English and Arabic) | Proposed |
| D-151 | Made-up demo data can be loaded into one existing business, only after ALYR staff mark it as a test business, only after a dry run, sending nothing, and it can be taken out again exactly | Proposed |
| D-150 | The homepage drops what made it look machine-made: buttons are their words with no icon or arrow (on every page), and on the homepage links are plain, labels are sentence case, and there is no facts list, no grid, no crosses, no ticks, no numbered badges; the idea of checking again is said in the last step | Proposed |
| D-135 | ALYR staff sign-in: ten wrong codes in a day lock the account (the right code too, same words as any refusal), and every staff sign-in is written to the audit log with an email when the device or the address is new | Proposed |
| D-136 | ALYR staff get a second factor in the app: an authenticator app (RFC 6238) with ten one-time recovery codes, enrolment before enforcement, enforcement behind `ALYR_STAFF_2FA` (off), a code that works once, a new session cookie after passing it, and a founder-run break-glass | Proposed |
| D-137 | The back office and the worker are database logins, not a setting: `alyr_admin` and `alyr_worker` (members of `alyr_app`), a guard that also asks which login connected, off until the founder turns it on after both services have moved; `enforce` refuses unless both are connected; nothing applied to production | Proposed |
| D-125 | Requests from public authorities follow three written rules: check it is lawful, give the minimum, keep a record; how to challenge one waits for a lawyer | Accepted |
| D-146 | The status of each of ALYR's templates on each shop's account is kept per shop from Meta (read on request, and by Meta's notices); submitting to Meta is off until the founder allows it; a template waiting for his go is held and never sent | Proposed |
| D-147 | A number's health comes from Meta's notices and a periodic read; a trouble with an account is one Today item and with a number one per shop; a flagged or restricted number reaches the founder's phone | Proposed |
| D-148 | A business connects its own WhatsApp account through Meta's Embedded Signup from its sign-up screen, behind a flag that is off; the browser's code and session message are never believed; everything is done or nothing | Proposed |
| D-149 | A business's own WhatsApp token is sealed in the database with the key in Secret Manager, and every call about its number is made with it | Proposed |
| D-113 | The Cloudflare zone is hardened with what the Free plan offers and the state is written down: HTTPS only, minimum TLS 1.2, strict SSL, CAA, a trimmed SPF and response-header rules for the API and media host are live; the edge rate-limit rule waits because Free has only Block; no Access until Zero Trust is onboarded; DMARC stays `none` until the reports are read, never `reject` | Proposed |
| D-143 | The people and chairs screen says what each does and has ahead, refuses a retirement that would leave a service with nobody, and puts both lists in an order the owner chooses (the people's order is who "anyone" takes first) | Proposed |
| D-142 | The desk (walk-ins, moving and cancelling a booking) finds a customer the shop has instead of retyping them, shows the free times for a move, and says whether the customer was told, with the number to call when ALYR may not message them; staff cannot record a customer's consent for them | Proposed |
| D-141 | Opening hours are a week a day at a time with a break as two periods, and the shop or one person can have days off (`booking_closures`, migration 0101) that customers cannot book and that never cancel a booking | Proposed |
| D-140 | An owner or admin manages the services from the Bookings screen (add, change names, length, price, deposit and who does it, hide and show; one part of Set up bookings), checked in the page's words and again in the API, and a booking keeps the price it was made at (migration 0100) | Proposed |
| D-133 | The database tier, Cloud Run's size and high availability: what to buy, when, and what each step costs (the numbers of `docs/runbooks/capacity.md`) | Proposed |
| D-132 | A process holds few database connections (4 for an API instance, 8 for the worker), gives up after 3 seconds and answers 503 with Retry-After; only so many documents are drawn at once; the worker keeps places for customers; the Sunday report can be spread but stays at nine | Accepted |
| D-131 | What the workspace and the order page ask for again and again is kept three seconds and shared between tabs, thrown away by the shop's own writes; who is signed in and a shop's modules the same | Accepted |
| D-130 | The inbox and the Orders screen read the newest rows off an index (a customer carries the times of their latest messages, kept by the database; the inbox lists 300 conversations, Orders the last 30 days and everything open), so a refresh costs the same in a shop's first week and its second year | Accepted |
| D-157 | The homepage, version 3: a centred hero, a window for the film, the four stages as a switch, how we work as stacked panels, one workspace as a mosaic; the numbers band, business tabs, price and questions leave the page; rounded panel and pill tokens | Proposed, 8 Nov 2026 |
| D-171 | The connector's first tools: nineteen on the action layer (nine reads, four stock changes with undo, six for Discovery), a `discovery` scope, an app can never approve anything, nothing sent by the tools themselves | Accepted as built, 9 Nov 2026 |
| D-162 | The Doha Corniche in line under every page's footer, edge to edge (an exception to "no skylines, no dhows") | Proposed, 9 Nov 2026 |
| D-164 | The footer no longer carries the WhatsApp and Meta disclaimer (founder's instruction) | Accepted, 9 Nov 2026 |
| D-161 | The Convert scene: WhatsApp, the real channel marks in colour (exception, this scene only), "every channel, every enquiry, one inbox"; "Runs today" removed | Proposed, 8 Nov 2026 |
| D-159 | The home film plays in the window (web copy, 18.6 MB, on its own background); the homepage stops saying a person replies | Proposed, 8 Nov 2026 |
| D-158 | The homepage window at Notion's size (960 x 600), and two animated scenes in the stage switch: a check-up score that moves after one fix (Discover) and five places drawn into one ALYR Chat inbox (Convert) | Proposed, 8 Nov 2026 |
| D-156 | The homepage is rebuilt around the four stages (discover, convert, manage, scale), with one drawn funnel figure, the five numbers of a check-up and one panel per stage; where software is not built, our team does the step and the page says so | Proposed |
| D-160 | Discovery is one module with one agent and two doors: ALYR Agent in the workspace and WhatsApp, the owner's own AI through the MCP connector, both calling the same actions; Phase 1 is read-only and rule-based, no model | Accepted |
| D-166 | Discovery Phase 2: every public change is a proposal made by rule from a confirmed fact, applied only after a person's tap on that exact change (workspace or WhatsApp), through a connector write interface; asks go to linked staff numbers through the outbound layer; Google Business Profile writes are an interface only | Proposed, 9 Nov 2026 |
| D-155 | The light page is pure white, with cool Carbon-family greys for wells and lines, instead of the yellow-green off-white Paper | Accepted |
| D-153 | The homepage's headline and sub line use the founder's AI wording, with one word taking turns on a pale Volt block, and a statement before the products keeps the plain line | Accepted |
| D-154 | The homepage is trimmed: no film beside the headline (ends D-062), the sub line's word takes turns between discover, manage and scale with its own Pause, and How we work's lead, "What we need from you" and the order flow's tally go | Accepted |
| D-192 | The owner is told about bookings: a new booking and a customer's cancellation reach the staff numbers marked for them on WhatsApp (inside the 24-hour window; the two templates are written and held, so nothing goes outside it) and each owner by email, with no customer details | Accepted, 21 Nov 2026 |
| D-193 | The weekly report reaches the owner (linking an owner's or admin's phone and registering a number on purpose switch it on, with switches on the Team screen) and stops when a person leaves the team or becomes an agent; the day stays Sunday until the founder decides | Accepted, 21 Nov 2026 |
| D-202 | The pricing page shows no figures and leads to "Talk to sales"; the header loses "By business" and "Workspace" (Products, How we work, Guides, Pricing); the homepage drops the score "out of 100", "the five numbers" and the consent caveat | Accepted, 21 Dec 2026 |

---

## D-001 · One deployable service
**Date** 6 Oct 2026 · **Status** Accepted

FastAPI modular monolith: modules are folders with clear boundaries, deployed as one service plus one worker process.

**Why.** Two people cannot operate many services. Module boundaries give most of the benefit; a network between them gives mostly failure modes.
**Rejected.** Microservices; serverless functions per feature.
**Revisit when.** One module's load or release cadence is clearly hurting the others.

## D-002 · Row-level security in the database
**Date** 6 Oct 2026 · **Status** Accepted

Every tenant-owned table has `tenant_id` and a forced RLS policy. The app connects as `alyr_app`, which owns nothing and cannot bypass RLS. Tested in `tests/test_tenant_isolation.py`, including a check that fails when a new table has no policy.

**Why.** A forgotten `WHERE tenant_id = ...` is the classic multi-tenant leak, and code written quickly with an AI agent is exactly where it would happen. The database refuses instead.
**Rejected.** Filtering in application code; a database per tenant (too costly on free tiers and to migrate).
**Revisit when.** A customer contractually requires a physically separate database.

## D-003 · Plain SQL migrations
**Date** 6 Oct 2026 · **Status** Accepted

Numbered `.sql` files applied in order by `python -m alyr.migrate`. A migration that has been applied anywhere other than a developer's own machine is never edited; changes go in a new file.

**Why.** RLS policies, grants and roles are clearer in SQL than through an ORM migration tool, and there is no ORM here.
**Rejected.** Alembic (was in the original issue).
**Revisit when.** We need down-migrations or branching migration histories.
**Note.** `0001_core.sql` was edited twice on 6 Oct before any shared environment existed. That window is now closed.

## D-004 · One outbound layer
**Date** 6 Oct 2026 · **Status** Accepted

Modules return `OutboundMessage` objects. `core/outbound.py` is the only code that sends, and it records every message. Consent, the 24-hour window and messaging limits are enforced there.

**Why.** Meta's rules are per message. Enforcing them in one place is the only way a new module cannot break them and get a merchant's number restricted.

## D-005 · The simulator is a real channel
**Date** 6 Oct 2026 · **Status** Accepted

A second channel with the same interface as Meta's. Everything is built and demoed against it first.

**Why.** Development and sales demos do not wait on Meta, payment providers or the internet. It also keeps test runs free.
**Risk.** The simulator can drift from Meta's real behaviour. Each phase's exit test therefore runs on a real number.

## D-006 · Product 1 is Inbox and Collect
**Date** 7 Oct 2026 · **Status** Accepted (founder said "start building end to end" on 7 Oct)

Shared team inbox, contacts, credit ledger, payment links, reminders, broadcasts. Sold before payroll, jobs or ordering are built. Full reasoning: `master-plan.md` sections 4 and 6.

**Revisit when.** Alpha merchants will not pay for it, or ask for payroll first.

## D-007 · Tech Provider, no markup
**Date** 7 Oct 2026 · **Status** Accepted

Alyr applies to Meta as a Tech Provider. Merchants pay Meta for messages with their own card. Alyr earns from subscriptions only.

**Why.** Only Solution Partners hold a credit line and may invoice clients for messages; that programme is slow to join.
**Cost.** The plan's 10% message margin is gone. At Qatar rates it was small: a merchant sending 2,000 utility templates a month pays Meta about USD 18.
**Revisit when.** We have enough merchants that carrying their message bill becomes a selling point.

## D-008 · E-invoicing parked
**Date** 7 Oct 2026 · **Status** Accepted

Nothing is built until Qatar's General Tax Authority publishes the technical specification. Invoices keep sequential numbers and a clean record so a serializer can be added.

**Why.** The law is a Cabinet-approved draft (6 May 2026) and is expected to follow VAT, which has not started. The brief's signing details were Saudi Arabia's.
**Revisit when.** The GTA publishes a specification or announces a date.

## D-009 · Contacts keyed on BSUID
**Date** 7 Oct 2026 · **Status** Accepted

`contacts.wa_user_id` (Meta's business-scoped user ID) is the identity. `phone` is optional. Inbound matching tries BSUID, then phone, and fills in whichever was missing. Meta's `user_id_update` webhook moves a contact to its new ID.

**Why.** WhatsApp usernames roll out in 2026. A customer with a username may reach us with no phone number in the webhook.
**Source.** https://developers.facebook.com/documentation/business-messaging/whatsapp/business-scoped-user-ids/

## D-010 · Jobs and outbox in PostgreSQL
**Date** 7 Oct 2026 · **Status** Accepted

A `jobs` table claimed with `FOR UPDATE SKIP LOCKED`, written in the same transaction as the data it belongs to. One worker process from the same codebase.

**Why.** A message row and its send job commit together or not at all, with no broker to run. It also costs nothing extra, which matters under D-011.
**Rejected.** Redis-based queues (a job can be lost between the database commit and the enqueue); Celery or a hosted queue (more to operate, not free).
**Limit.** Comfortable to a few hundred jobs a second, far beyond the first hundred merchants.
**Built 7 Oct (ALY-50).** Sends and inbound webhooks are jobs. Retries double from 5 seconds, six attempts, then the job is parked and the message is marked failed. A job left running by a dead process is requeued after five minutes. Delivery is at least once: if the process dies after Meta accepts a message and before we record it, the retry can send it twice. Meta offers no way to make a send idempotent, so that window is accepted.
**How it runs.** Locally and in tests the API runs jobs itself right after each request (`ALYR_JOBS_INLINE=true`). In production that is switched off and `python -m alyr.worker` runs them.
**Revisit when.** Queue latency grows under load, or we need fan-out to many workers.

## D-011 · Free tiers first, built to move
**Date** 7 Oct 2026 · **Status** Accepted

Until the first 10 paying customers we do not pay for infrastructure where a free option is adequate. To keep that from becoming a trap, the whole system runs from `docker-compose.yml` using only standard PostgreSQL, Redis and S3-compatible storage. No feature may depend on a hosting vendor's proprietary service.

**Why.** No money goes out before money comes in, and nothing has to be rewritten when we move.
**Tracked in.** `stack.md` lists every tool, its free limit, what we lose by staying on it, what we swap to, and the trigger.
**Unavoidable costs.** A domain name, Meta's fees for our own sign-in codes, the lawyer.

## D-012 · No AI model required for Product 1
**Date** 7 Oct 2026 · **Status** Accepted

The ledger's chat commands, balance questions and payment intents work from rules (`core/normalise.py`). A model is an optional improvement behind one gateway, off by default.

**Why.** Free model tiers use prompts for training and human review, which rules them out for real customer messages. Rules cost nothing, are testable, and never send a customer's text anywhere.
**Revisit when.** The rule-based test set's accuracy on real merchant messages is not good enough, and the legal opinion (ALY-51) says where a model may run.

## D-013 · Where production runs until the first 10 customers
**Date** 7 Oct 2026 · **Status** Accepted (founder chose on 7 Oct; see "Chosen" below)

Options considered, all at no cost:

| Option | Where | For | Against |
|---|---|---|---|
| **A. Microsoft for Startups credits** (recommended) | Azure Qatar Central | In Qatar. USD 1,000 on signup, USD 5,000 after verification, enough for a year or more at our size. Managed PostgreSQL and backups | An application with a review of about 17 business days. Reports of capacity limits in the region |
| B. Oracle Cloud Always Free | Dubai or Jeddah | Free indefinitely, commercial use allowed, never sleeps. 2 cores and 12 GB runs everything | Not in Qatar. We run PostgreSQL and backups ourselves. Free capacity is sometimes unavailable at signup. Idle machines can be reclaimed |
| C. Free developer platforms (Neon, Render, Upstash) | Europe | Fastest to set up | Not in the region. Free services sleep, and a sleeping server misses Meta's webhook deadline. Limits are tight |

**Chosen, in three stages.**

1. **Now, for development and the Meta test number:** everything on the founder's laptop in Docker, reached by Meta through a Cloudflare Tunnel. Costs nothing and needs no account beyond Cloudflare. Works only while the laptop is on.
2. **For demos and the alpha, until credits arrive:** web app on Vercel (free plan while there is no revenue; its terms forbid commercial use, so upgrade to the paid plan with the first paying customer), database on Neon's free PostgreSQL, DNS and certificates on Cloudflare. The API and worker still need an always-on home; that is the gap in this stage, filled by stage 3 or, if credits are late, by the laptop tunnel or Oracle's free server.
**Confirmed 7 Oct after the Cloudflare trial (D-019):** stage 1, the laptop tunnel, is what we use now. The always-on home for the API is decided when the first alpha merchant needs one: Cloudflare Containers (about USD 5 to 12 a month) or Oracle's free server.

3. **Target:** Azure Qatar Central on Microsoft for Startups credits. Moving the database is a dump and restore, because we use only standard PostgreSQL.

**Neon and Qatar's privacy law.** We found no rule that stops a private company hosting SMB customer data outside Qatar: the law's general principle is against restricting cross-border flows, and localisation duties fall on government bodies and some regulated sectors. That is our reading, not a lawyer's (ALY-51 is still open). Two limits follow until it is confirmed: only the fictional demo shop and consenting alpha merchants go on Neon, and no salary or QID data goes there at all, which means Product 2 waits for Qatar hosting or the written opinion.
**Neon's free limits.** 0.5 GB and the database sleeps after five idle minutes, waking in about a second. No Middle East region, so expect roughly 100 ms extra per query from Qatar. Swap trigger: storage near 0.4 GB, or the first paying customer, whichever comes first.

## D-014 · Branch, pull request, green CI
**Date** 7 Oct 2026 · **Status** Accepted

One branch per Linear issue, named after it. A pull request with green CI before anything reaches `main`. See `working-with-claude.md`.

**Why.** Until 7 Oct work went straight to `main`. That was acceptable for a scaffold and is not acceptable once there is anything to break. A pull request is also the only place a founder who does not read every line can see what changed.
**Limit.** GitHub's free plan cannot enforce branch protection on a private repository, so this is a rule we keep, not one GitHub enforces.

## D-015 · WhatsApp is the mobile app
**Date** 7 Oct 2026 · **Status** Accepted

Staff use WhatsApp itself plus an installable web workspace. No native app, no offline sync engine.

**Why.** WhatsApp already works on a bad connection and queues messages. Building on it is the product's premise.
**Revisit when.** A paying segment needs something a web app cannot do (for example background location).

## D-016 · Product 1 includes a slim order-and-pay link
**Date** 7 Oct 2026 · **Status** Accepted (founder's request)

Product 1 gains "Order link": a merchant's products on one shareable page, a cart, and checkout that lands the order in the chat and the workspace. The customer pays by link or, if they have a credit account, puts it on account, which writes to the ledger.

**Why.** The founder needs a live demo in which a customer buys and pays in under a minute; it closes sales better than a ledger alone. It reuses what exists: contacts, payment requests, the ledger and the outbound layer.
**Kept out, deliberately.** Product options and variants, stock counts, delivery zones and fees, customer-specific price lists, and sync with WhatsApp's own catalog. Those stay in Phase 5 with the full ordering product.
**Risk.** Product 1 is now three things (inbox, ledger, orders). If the alpha slips, orders is the part to cut back, not the inbox.

## D-017 · Launch pricing
**Date** 7 Oct 2026 · **Status** Proposed (founder said "ok" to the range; exact figures to confirm)

Flat monthly price per connected WhatsApp number, with seats included rather than charged per person:

| Plan | Monthly | Includes |
|---|---|---|
| Starter | QAR 490 | 1 number, 3 seats, inbox and ledger |
| Team | QAR 890 | 1 number, 8 seats, adds order link and broadcasts |
| Extra seat | QAR 40 | Beyond the plan's seats |
| Setup | QAR 2,500 once | Number connection, data load, staff training |

**Why seats are included.** Small shops share logins when seats cost money, which breaks assignment and the audit trail. Three covers an owner and two counter staff; eight covers a service business with a dispatcher and technicians. Competitors that sell to this market price the same way.
**Revisit when.** Five merchants have paid, or two prospects in a row object to the same number.

## D-018 · Company registration starts now
**Date** 7 Oct 2026 · **Status** Proposed (the founder plans to register once the product is ready)

Recommendation: start the Qatar commercial registration now, in parallel with building.

**Why.** Three things on the path to the first customer need a registered company and cannot be started without one: Meta's business verification and Tech Provider review (which is what lets a merchant connect their own number), a payment provider merchant account for Alyr's own billing, and the startup credit programmes. Each has its own queue. If registration starts when the product is ready, the product then waits weeks for paperwork.
**What works without it.** Everything on the simulator, and the Meta test number with up to five phones. That is enough for demos, not for a merchant's real number.

## D-019 · The API does not run on Cloudflare Python Workers, for now
**Date** 7 Oct 2026 · **Status** Accepted, on the evidence of a deployed trial (pull request 4)

We deployed the unchanged API to a Cloudflare Python Worker on the free plan, with the database on Neon reached through Hyperdrive, and measured it.

| Check | Result |
|---|---|
| Runs unchanged (FastAPI, asyncpg, pydantic) | Yes |
| Code size against the 3 MiB free limit | 2.69 MiB compressed. Passes with about 10% to spare |
| Tenant separation through Hyperdrive's pooler | Held in 43 of 43 successful rounds: a scoped query saw 26 contacts and the next unscoped query saw 0 |
| CPU per request against the 10 ms free limit | **553 to 787 ms** for the ledger summary. Fifty times over |
| Reliability | **About 10% of requests failed**, including the trivial health check, with the runtime's own error: "Cannot enter a promising task from inside another running promising task. This is a bug in Pyodide." |

**Why not.** A webhook endpoint that drops one request in ten is not usable, and the cause is inside Cloudflare's Python runtime, not our code. The CPU figure means the free plan would throttle us under any real traffic; the paid plan would absorb it but the requests are slow.
**Also learned.** Hyperdrive caches read queries by default. Our tenant is set per transaction, not in the query text, so a cached result could be served to another tenant. Caching must stay disabled on any Hyperdrive configuration we ever use. Cloudflare's Python tooling does not run natively on Windows; it was run in a Linux container.
**Kept from the trial.** `Database` can open one connection per use; the test suite can target any PostgreSQL; `uvicorn` is in its own dependency group; Neon is proven for our schema.
**Still good uses of Cloudflare.** DNS, certificates, the tunnel, and possibly the web app. Cloudflare Containers would run our Docker image unchanged on the USD 5 plan, and is the Cloudflare option to try next if we want one.
**Revisit when.** Cloudflare fixes the runtime error and Python CPU cost falls, or we rewrite the webhook intake as a small JavaScript Worker in front of the API.

## D-020 · Consent and the 24-hour window are enforced in the outbound layer
**Date** 7 Oct 2026 · **Status** Accepted · Linear ALY-40

Every message passes one check in `core/outbound.py` before it is queued. A refused message is still recorded, marked blocked with the reason.

| Message | Allowed when | Otherwise |
|---|---|---|
| Free-form text, buttons, lists | The customer wrote to the shop in the last 24 hours | Blocked: `window_closed` |
| Utility or authentication template | The customer has agreed to service messages and has not said stop | Blocked: `no_consent` or `opted_out` |
| Marketing template | The customer has separately agreed to marketing | Blocked: `no_marketing_consent` |

**How consent is gained and lost.**
- Writing to the shop first counts as agreeing to service messages, recorded as `customer_initiated`. It is never agreement to marketing.
- A merchant's existing credit customers are recorded as `merchant_record` when their data is loaded. The merchant is attesting that those customers agreed; the onboarding checklist must make them confirm it.
- A message that is exactly a stop word, in English or Arabic, withdraws both kinds of consent at once. A start word restores service consent only.
- Every change is appended to `consents` with its source and the customer's wording. The application can add and read rows but cannot change or delete them; the database refuses.

**Why in one place.** A module that forgets the rules cannot break them, and a merchant's number cannot be restricted because of a bug in one feature.
**Consequence.** Anything Alyr sends that is not a direct reply must be a template. Payment confirmations were changed from free text to a template for this reason: a customer may pay days after their last message.
**Added 12 Oct 2026, after the first live test.** A utility or authentication notice sent while the customer's 24-hour window is open goes as an ordinary message instead of a template. It is free there and needs no template approved by Meta; the first live order showed its confirmations failing because the templates do not exist on Meta yet. Outside the window the template is still required, and marketing always stays a template.
**Not built yet.** Marketing opt-in capture (it arrives with broadcasts, ALY-44), a consent export, and Meta's own messaging limits (ALY-41).
**Legal note.** What counts as valid consent under Qatar's privacy law is a question for the lawyer (ALY-51). This implements Meta's rule and keeps the evidence.

## D-021 · A person answering from the inbox pauses the assistant for that customer
**Date** 7 Oct 2026 · **Status** Accepted · Linear ALY-28

When a staff member replies from the inbox, the assistant stops answering that customer's typed messages. It starts again when the conversation is closed or staff press "Hand back to assistant".

- **Still automatic while paused:** stop and start words, and tapped buttons such as "Pay now". A customer who taps a button must never get silence.
- **A closed conversation reopens** on the customer's next message, with the assistant on.
- **Only customers who have written appear in the inbox.** A reminder run to 200 customers does not create 200 open conversations.
- **Staff replies obey the same rules as the assistant.** They go through the outbound layer, so a typed reply after 24 hours is refused and shown as not sent. A refused reply does not pause the assistant.

**Why.** Two voices answering one customer is the most common complaint about chatbot inboxes, and the pause must not depend on staff remembering a switch.
**Not built yet.** Staff names on replies and assignment to a person (both need sign-in, ALY-18), internal notes, labels (ALY-53), sending a template from the inbox when the window is closed (ALY-20), search, and automatic hand-back after a period of silence.

## D-022 · Sign-in is our own: one-time code by email, sessions in our database
**Date** 8 Oct 2026 · **Status** Proposed (built as the default; the founder was offered "own" or "hosted" and has not answered) · Linear ALY-18

Staff sign in with a 6-digit code sent to their email. A session cookie then identifies them for 30 days. There are no passwords.

| Choice | Why |
|---|---|
| Our own, not a hosted service such as Clerk | Free at any size, staff identities stay in our database (the Qatar data rule), and nothing to migrate away from later. |
| Codes, not passwords | Nothing to leak, reuse or reset. A small shop's staff will not manage passwords well. |
| Email first, WhatsApp later | An owner must be able to sign in before their WhatsApp number is connected, and when it is restricted. |

**How it is protected.** Codes and session tokens are stored only as hashes. A code lasts 10 minutes, 5 wrong guesses burn it, and an email may request 5 codes an hour. The form answers the same way for unknown emails. The cookie is HttpOnly and SameSite=Lax, and Secure outside local. Membership is checked on every request, so removing someone signs them out at once.

**Data model.** `users`, `login_codes` and `sessions` belong to a person, not a tenant, so they are on the short list of global tables. `memberships` (who works for which shop, as owner, admin or agent) is tenant-owned with row-level security; its policy also lets sign-in read the memberships of the person who has just proved who they are. The tenant for every request comes from the session, never from the browser.

**Roles today.** Owners and admins manage the team; only an owner can create, change or remove an owner; a shop always keeps one owner. Agents can use everything else. Finer permissions (who may send reminders, see totals) are not built.

**Open demo.** On a local machine with `ALYR_DEMO_OPEN=true` (the default) the workspace still works without signing in, as the demo shop. Everywhere else every workspace request needs a session.

**Not built yet.**
- **No email is sent.** No provider is chosen. Locally the code is shown on the sign-in page; outside local, sign-in answers 503. This must be solved before any hosted environment. Options to research: Resend, Amazon SES, Cloudflare Email.
- A person who works for several shops lands in the first; there is no shop switcher.
- No list of signed-in devices and no "sign out everywhere".
- Creating a shop and its first owner is still a database-owner action; there is no sign-up.
- No separate protection against cross-site form posts beyond SameSite=Lax.

## D-023 · ALYR is the company; the WhatsApp product is its first product
**Date** 11 Oct 2026 · **Status** Accepted (founder, 11 Oct) · Linear ALY-56

ALYR is a technology company for businesses in Qatar and the GCC, with several products to come. The WhatsApp product is Product 1, not the company. The founder had said the same on 7 Oct ("alyr is the main name ill have multiple product").

- **The public site** (`/`, `/ar`) presents the company first and Product 1 as the thing available now. The demo and workspace moved from `/` to `/whatsapp`.
- **Transformation services** (audits, custom programs) are the long-term direction, not something sold today. The site therefore does not offer an audit; its one request is early access to the product.
- **Brand.** The approved design system v1.0 applies to everything public. See `docs/brand.md`.

**Consequence.** `docs/master-plan.md` still opens by describing Alyr as the WhatsApp layer only. Read it as the plan for Product 1 until it is revised.
**Not decided.** Legal company name, what the second product is, and services pricing.

## D-024 · Bookings join Product 1; the first customers book, order, pay and track
**Date** 11 Oct 2026 · **Status** Accepted (founder, 11 Oct) · Linear ALY-27

The founder named the first customers as businesses that need booking, scheduling, ordering, paying and tracking. That widens the first buyer from the credit trader in the master plan to service businesses: clinics and salons, home and field services, shops, and travel or document offices.

| Need | State |
|---|---|
| Ordering | Built: order link |
| Paying | Built against a stand-in gateway; a real gateway is ALY-17 |
| Tracking | Built for orders: each status change messages the customer |
| Booking and scheduling | API built (pull request 13); screens not built |
| Team inbox | Built |

**Consequence.** Bookings moved from "next products" into Product 1. The credit ledger stays, as one tool among several rather than the centre.
**The first gap a booking customer will hit:** one customer at a time per shop. A salon with three chairs needs bookable staff or resources.

## D-025 · The public site uses the playbook's words on the design system's look
**Date** 11 Oct 2026 · **Status** Look decided by D-040 (17 Oct: Carbon and Volt; the playbook's cobalt retired). The rest stands as written · Linear ALY-56

Two brand sources disagree. The design system v1.0 (branch `codex/alyr-native-foundation`) defines the look now live: uppercase ALYR, Carbon and Volt, the Command Fold logo, "Transform the business." The founder's Brand & Growth Playbook (a Claude Docs document, 11 Oct) defines a different brand: lowercase "alyr", cobalt blue, an "a" mark, "Go digital without the IT team", products alyr Chat, Pay, Books and Sites.

**What was done.** The site keeps the design system's look and takes the playbook's positioning and voice: the local tech partner that sets it up for you.

| Taken from the playbook | Held back, and why |
|---|---|
| Master line "Go digital without the IT team" and brand idea "We do the tech. You run the business." | "Live in 48 hours": nothing is live on Meta yet, so the promise cannot be kept today |
| Four pillars: sell more, keep more, easy, trusted | Prices: the playbook says QAR 199 a month, D-017 proposes QAR 490 and 890 |
| Product name "ALYR Chat" and its line "Sell, book and get paid in the chat" | "Free 14-day pilot": an offer only the founder can make |
| Restaurants and cafes as the first audience | "Licensed Qatari payment partner": no provider is signed |
| Call to action is WhatsApp first (`NEXT_PUBLIC_ALYR_WHATSAPP`) | The WhatsApp button itself: ALYR has no number yet |
| "Not affiliated with WhatsApp or Meta" line; no hype words; no sample statistics | Lowercase "alyr" in text, cobalt, the "a" mark: these belong to the other look |

**Open, for the founder.** Which look is ALYR's; the Arabic spelling of the name; the launch price; whether the 48-hour and pilot promises are made publicly.

## D-026 · The homepage is about ALYR the company; ALYR Chat has its own page
**Date** 12 Oct 2026 · **Status** Accepted (founder, 12 Oct) · Linear ALY-56

The founder said the homepage had become a page about WhatsApp. ALYR is a company that digitalizes small and mid-sized businesses and supports them in anything to do with technology, within its licensed activities. The WhatsApp product is its first product and matters, but it is one thing ALYR does.

| Page | Is about | Address |
|---|---|---|
| Homepage | ALYR: what it is, the services, how it works, who it works with, and a short section on the product | `/`, `/ar` |
| ALYR Chat | The product: the demo, why owners choose it, who it suits, what comes next | `/chat`, `/ar/chat` |

**Services named on the homepage:** websites and online stores; customer systems; automation and integrations; dashboards and reporting; AI assistants; setup, training and support.

**This reverses part of an earlier position.** On 11 Oct the founder said services were the long-term direction and the product the only thing for sale, so the site offered only the product. Services are now offered publicly.

**Open, for the founder.**
- The company is not registered, so there are no licensed activities yet. Each service on the page must be covered by the licence chosen in ALY-59; remove any that is not.
- Who delivers a service when an owner asks for one, while the founder is also building the product.
- No prices are shown for services or the product (ALY-62).

## D-027 · One workspace for every product, driven by a catalogue; ALYR has a back office
**Date** 16 Oct 2026 · **Status** Accepted (founder, 16 Oct: one workspace rather than a separate portal; switch modules underneath, sell products on top; build phase A, keep phase B easy) · Linear ALY-18

A shop manages everything from one ALYR workspace at `/app`. There is no separate client portal.

| Audience | Where | What they do |
|---|---|---|
| Staff at the counter | The workspace's working screens | Inbox, bookings, orders, credit accounts |
| The owner | The same workspace, owner sections | Products, connections, team, the home numbers |
| ALYR staff | The back office at `/ops` | Create a shop and its owner, see every shop, do the setup steps shops ask for |
| The shop's customers | WhatsApp and the links we send | Never see any of this |

**How products plug in.** `apps/api/src/alyr/catalog.py` declares each module once: its screens and who may see them, what must be connected first, its setup steps, and the numbers it adds to the home dashboard. Products are named bundles of modules (ALYR Chat = inbox, bookings, orders, payment links; Credit accounts = ledger; Payroll is listed as coming). The shell, the setup checklist, the home dashboard and the back office read the catalogue. Adding a product means declaring it there and building its modules; nothing in the shell changes.

**Switching is real, not cosmetic.** A module's routes answer only for shops that have it on (`require_module`), the public booking and order pages close when their module is off, and the chat only offers switched-on modules. Switching off keeps every record.

**Setup is part of switching on.** Each module's steps show as a checklist on the home screen, with "do it now" when the shop can and "ask ALYR" when it is our job. An ask lands in the back office queue.

**The back office crosses shops without weakening row-level security.** It works only through five database functions that refuse to run unless the API has set a transaction-local flag after checking the caller is on the `platform_admins` list. ALYR itself is a shop on the platform, which is how its staff sign in.

**Built for phase B.** Self-serve sign-up, connecting a shop's own WhatsApp number (Embedded Signup, after Meta approval), billing on switch-on (ALY-35) and a payment provider connection all attach to points that now exist: `admin_create_business` becomes the sign-up path, connections gain real "connect" actions, and enabling a product gains a price step.

**Not built.** Sign-up, billing, price preview, real connect buttons, per-role permissions inside a module, live updates, and a customers screen. The workspace screens inside the shell are the existing ones, embedded.

## D-028 · Every item has one person responsible, and the team's work is on the record
**Date** 16 Oct 2026 · **Status** Accepted (founder, 16 Oct: "implement this thoughtfully"; follows the discussion of worker-level accountability and revenue models) · Linear ALY-72

**Why.** The owner's real worry is not automation; it is "I can't see what my staff tell customers, who dropped the order, or whose WhatsApp the customers are really on." Moving staff off personal phones onto one shop number, with every conversation, order, booking and credit account tied to a named person, is visible value on day one. It is also why seats stay included in the price (D-017): accountability only works if every worker has their own sign-in.

**What is built.**

| Part | How it works |
|---|---|
| One person responsible | Conversations (already), orders, bookings and credit accounts each have `assigned_to`. An order or booking starts with whoever looks after that customer's chat. Whoever acts on an item nobody has (replies, moves an order, marks a visit) becomes responsible. Anyone on the team can hand an item to someone else on the team, and to nobody outside it. |
| A record nobody can edit | `activity` holds who did what: took, assigned (to and from), closed with its outcome, reopened, order placed, moved, paid, booking made, cancelled, came or no-show, reminder sent. The app can add rows and read them, never change or remove them, like the consent log and staff notes. The inbox thread shows it between the messages. |
| How a conversation ended | Closing asks: sold, booked, answered, or lost. Lost asks why: price, not available, stopped replying, went elsewhere, other. Closing without an answer still works, so the assistant and older screens are not broken. |
| Team report | `/api/team/performance` for today, 7 or 30 days, in the shop's own calendar. Per person: open conversations, customers waiting (last message from them, unanswered for 10 minutes), replies, median time to first answer, closed by outcome, orders and sales they look after, visits that happened or were missed. Customers waiting with nobody on them are counted separately and shown as an alert. Owners and admins see everyone; an agent sees only their own numbers. |
| Signed replies | A shop setting adds the sender's first name under each staff reply ("— Yusuf"), so the customer knows who is looking after them. Off by default; only an owner or admin can turn it on. Stored in `shop_settings`, which row-level security protects, because `tenants` is shared and read-only to the app. |

**How the numbers are defined.**
- *Waiting*: an open conversation whose newest message (not counting blocked ones) is from the customer and older than 10 minutes.
- *Time to first answer*: for each staff reply, the time since the first customer message after the last answer of any kind. An answer from the assistant counts as an answer, so this measures how long customers are left with nothing, not how long until a person speaks.
- *Sales*: orders placed in the period, not cancelled, by the person responsible for the order.
- Messages now record the replying person's ID (`messages.sent_by_user`), so reply times belong to someone even if they rename themselves.

**Not built yet (next).** Routing new conversations by turn and by language, moving a conversation on when nobody answers in time, shifts, field workers' "on the way" and "done" updates, and commission from attributed sales flowing into Payroll.

**Watch.** A league table can turn colleagues against each other. The report lists people by name, not by rank, and shows workload (open, waiting) next to results.

### Note on Meta pricing, checked 16 Oct 2026
Several third-party sources (Techpoint, ChatArmin, Techweez, Nordflux) report that from 1 October 2026 Meta bills service replies inside the 24-hour window beyond about 1,000 a month per number. Meta's own pricing page, as fetched today, still says all non-template messages are free within an open customer service window and lists only market rate changes for 1 October. Treat the change as unconfirmed. The master plan's pricing line stands until Meta's rate card or a Meta notice says otherwise. If it is confirmed, D-017's prices need a message allowance or a pass-through at cost.

## D-029 · Email at @alyr.qa: Cloudflare Email Routing in, Resend out
**Date** 16 Oct 2026 · **Status** Accepted (founder, 16 Oct: "choose free option as of now") · Linear ALY-74

**What we need.** Addresses at alyr.qa for the founder and for customers to write to (the Google and Microsoft startup programmes require a matching domain, ALY-55; the website needs a contact address, ALY-60). And a way for the app to send sign-in codes (D-022), which until now only worked on the founder's laptop.

**Chosen, at no cost.**

| Job | Tool | Free allowance (checked 16 Oct 2026) |
|---|---|---|
| Receiving: akmal@, hello@ and any other address, forwarded to the founder's existing inbox | Cloudflare Email Routing | Unlimited forwarding; up to 200 rules and 200 destination addresses; messages up to 25 MiB |
| Sending from the app: sign-in codes from no-reply@alyr.qa | Resend, REST API | 3,000 emails a month, 100 a day, one domain |
| Replying as akmal@alyr.qa from the founder's inbox | Resend SMTP in Gmail's "Send mail as" | Counts against the same allowance |

**Considered and not chosen.**
- *Zoho Mail Forever Free*: a real mailbox for up to five people, but web-only (no IMAP), offered only in some data centres, and it would take over the domain's mail records from Cloudflare.
- *Cloudflare Email Sending*: in public beta since April 2026, but sending to anyone other than our own verified addresses needs the paid Workers plan.
- *Brevo*: 300 emails a day free, but we could not confirm that the free plan signs mail with our own domain.
- *Google Workspace*: not free; the Google for Startups Start tier includes 12 months free after acceptance, which can replace forwarding later.

**How the pieces fit.** Cloudflare's records sit on `alyr.qa` itself (MX and SPF). Resend's sit on `send.alyr.qa` (MX and SPF, used for bounces) and `resend._domainkey.alyr.qa` (DKIM), so the two never conflict. A DMARC record starts at `p=none` and tightens once both are verified.

**How sign-in codes are sent.** Directly while the request waits, with an 8-second timeout, not through the job queue. Codes are stored only as hashes; a job would keep the code in plain text in its payload, and a code is useless after ten minutes anyway. If Resend refuses, the person is told to try again. With no key set, nothing is sent and a local machine shows the code on the page as before. Tracking of opens and clicks stays off.

**Data.** Resend receives a staff member's email address and their code, nothing about customers. Use its EU region (Ireland). Listed in `docs/data-residency.md`; the legal basis is our reading until ALY-51 is answered.

**Swap when.** The daily cap of 100 is reached (Resend Pro, USD 20 a month), or a shared team mailbox is needed (Google Workspace through the startup programme).

### Setting it up (founder, about 20 minutes, all free)
1. **Receiving.** Cloudflare dashboard → alyr.qa → **Email → Email Routing** → enable; accept the records Cloudflare adds. Add `akmal@alyr.qa` and `hello@alyr.qa`, both forwarding to your personal inbox, and confirm the email Cloudflare sends.
2. **Sending account.** Sign up at resend.com with akmal@alyr.qa (Claude cannot create accounts). Domains → Add domain → `alyr.qa`, region **Ireland (eu-west-1)** → **Sign in to Cloudflare** so Resend adds its records → wait for "Verified". In the domain's settings, turn **open tracking and click tracking off**.
3. **The app's key.** Resend → API keys → create one with **sending access** for alyr.qa only. Put it in `apps/api/.env` as `ALYR_EMAIL_API_KEY=...` yourself (never in chat or in git), then `scripts/demo.sh up`.
4. **Replying as akmal@alyr.qa (optional).** In Gmail → Settings → Accounts → **Send mail as** → add akmal@alyr.qa with SMTP server `smtp.resend.com`, port 465, username `resend`, password a second Resend API key.
5. **DMARC.** Cloudflare DNS → add TXT `_dmarc` = `v=DMARC1; p=none; rua=mailto:akmal@alyr.qa`.
6. **Check.** Sign in at `/login` with your email: the code arrives by email as well as on the page.

## D-030 · A weekly result report to the owner, one section per product
**Date** 16 Oct 2026 · **Status** Accepted (founder, 16 Oct: "implement these items wherever required, depends on the category") · Linear ALY-75

**Why.** An owner who reads "QAR 4,300 collected this week" renews without being asked. The report is how ALYR proves its value every week, so it is part of the product, not a dashboard someone has to open.

**What it is.** Every Sunday at 9:00 in the shop's time zone, the owner gets the numbers for the seven days before (Sunday to Saturday, the Qatar working week). Each product the shop has switched on adds its own section, in this order:

| Section | What it says |
|---|---|
| Credit accounts | Money collected (and how much through ALYR links), new credit, reminders ALYR sent, who promised to pay, what is still owed today, what is more than 60 days late, and a next step when money is late and no reminders went out |
| Orders | Orders and their value, paid online, put on account, customers who ordered again, the most ordered item, cancellations |
| Bookings | Who came, no-shows, cancellations, visits not yet marked, new bookings, reminders ALYR sent, what is booked for next week, the busiest day |
| Team inbox | Customers who wrote, new customers, replies by the team, messages ALYR sent |

The first line of each section is compared with the week before. A product that was quiet gets one line instead of a list of zeros.

**Who gets it.** The shop's own WhatsApp numbers (staff contacts) that the owner marks to receive it, and the owners by email when email is set up (D-029). Marking a number counts as that number's agreement to receive it. Owners and admins see and change it in the workspace API (`/api/reports`); agents cannot. A shop can switch it off.

**How it reaches WhatsApp.** Inside the 24-hour window the whole report goes as one ordinary message. Outside it, the approved `weekly_report` template carries a one-line summary and asks the owner to send REPORT; REPORT (or «تقرير») brings the whole report, because the owner's message opens the window.

**How it runs.** One `weekly_report` job per shop. Each run queues the next week first, so a skipped week never breaks the chain. The worker checks every hour that every shop has one queued, so new shops are picked up. What was sent is stored in `weekly_reports`, so a week is never sent twice, even if the job is retried. Email is sent after the WhatsApp messages are committed and is never retried, so a failed email cannot cause a second WhatsApp message.

**Not yet.** A screen in the workspace (the API is ready), wording by business type (a salon says "appointments", a garage "jobs"), a chosen day and hour per shop, and money saved against delivery-app commission for restaurants (it needs the shop's own commission rate).

## D-031 · Self-serve onboarding: sign up, create the business, start from a preset, try it on a private test line
**Date** 16 Oct 2026 · **Status** Accepted (the flow follows the founder's prototype, ALY-76) · Linear ALY-76

A new owner can create their own business at `/start` without ALYR's back office.

**How a business is created.** The owner proves their email with the same one-time code as sign-in. A new address then gets a single-use sign-up token (an hour, hash stored, table `signup_tokens`). The business, its owner and their membership are created by the database function `signup_create_business`, which spends that token. The app role still cannot write `tenants`; a business changes its own name, area, onboarding step and reminder setting only through `update_own_business`, which acts on the tenant in scope and nothing else.

**Presets.** The type of business (`presets.py`) decides the modules switched on, the way of working, and the filled-in services and opening hours the owner starts from. Prices are samples and the screens say so. Appointment businesses (salon and barber, spa, clinic, home services) have the full flow. Restaurants, shops, wholesale and document offices are created with their modules on and a setup request for ALYR, because their onboarding screens are not built yet.

**The test line.** Every new business gets a private simulator number (`sim-<slug>`). The owner tries their business as a customer through it: the message goes through the real inbound path, so the answer is exactly what a customer gets, and a booking made from it goes through the real booking page. Messages on it never leave ALYR. A WhatsApp test number shared by every business comes later, if the founder wants one.

**Smaller changes that came with it.** A business that takes bookings but has no credit accounts answers a greeting with its own menu (book, my booking, prices). A product counts as on when any of its modules is on. Services can be renamed and repriced. Booking reminders can be switched off.

**The screens** (`/start`, one page). On a phone: one column, a progress bar, the action pinned at the bottom. On a laptop: the step rail, the work, and from 1280 px a live WhatsApp preview of what the owner is setting up (their greeting, their price list, a reminder, then the test chat itself). English and Arabic with right-to-left layout, light and dark. A refresh never loses the owner's place: before the business exists, the sign-up so far is kept in the tab (the token is single-use); after, the step is saved on the business.

**Ending the test.** When the owner opens their workspace, their test booking is cancelled, so its time is free and no reminder goes out, and the test chat is closed, so the inbox does not start with an unanswered chat. Both stay in the history. The go-live list says so.

**A customer who writes in Arabic is remembered as Arabic** by the bookings chat, as the ledger chat already did, so the confirmation and the reminder that follow are in Arabic too.

**Sign-up is closed outside a local machine** (`ALYR_SIGNUP_OPEN`) until the founder decides to open it. Existing staff can always sign in through it.

**Not built yet.** Sign-in by WhatsApp code, more than one customer at a time, the advisor's tablet mode, the restaurant, wholesale and document-office paths, connecting the shop's own number (needs ALYR's Tech Provider approval, ALY-39), and taking payment for the plan.

## D-032 · Prices are set per client from the back office
**Date** 17 Oct 2026 · **Status** Accepted (the founder's direction, refined) · Linear ALY-78 · Updates D-017 and D-031

**The founder's direction.** Pricing is not fixed yet and will differ by client. One client can own several businesses. ALYR sets each client's price in its internal tool, and the owner sees it live as the last step of onboarding.

**What was added to it, and why.**
- **A price list, and a quote drafted from it,** rather than one number typed per client. Every new client starts from a consistent draft, ALYR edits it per client, and we keep a record of exactly what each client accepted. The price list can change at any time; quotes already made keep their own prices.
- **A switch for when the owner sees a price,** per business type and overridable per client. "Prepared": the owner sees "ALYR is preparing your price" until ALYR publishes it. "Automatic": the draft is published at sign-up. Everything starts on "prepared" while the founder works out pricing; "automatic" is there for when self-serve sign-up opens.
- **A client above businesses.** One quote per client, with lines per business, so a multi-business discount is just a line.
- **The same tool controls sign-up.** Per business type ALYR chooses between:
  - self-serve, every step;
  - set up with ALYR (the business is created and a request reaches the back office);
  - not offered.

  A type whose screens are not built can only be set up with ALYR. A business keeps the path it started on.

**How it works.**
- **Price list items.** Each item has a monthly or one-time price and a rule for when a drafted quote includes it:
  - every business;
  - once per client;
  - per product in use;
  - per module switched on;
  - only when added by hand.
- **Starting values:** ALYR Chat QAR 449 a month per business, setup QAR 2,500 per business, an extra team member QAR 40 a month (added by hand), and credit accounts at QAR 0. All are editable.
- **A quote** has lines (any line can be edited, and a negative line is a discount), a percentage off the monthly items, a billing period of 1, 3, 6 or 12 months, a note the owner sees, and whether the promise shows. It moves draft → published → accepted. A newer accepted quote supersedes the old one, and ALYR can withdraw a draft or a published quote.
- **Locks.**
  - An accepted quote cannot change. Database triggers refuse edits to its terms and lines.
  - Owners read only their own client and its published or accepted quotes, enforced by row-level security on new global tables.
  - Only the back office writes, using the same staff check as D-027.
  - The owner accepts through a database function that checks the quote is theirs and still published.
- **Live.** The plan step asks for the quote every 4 seconds, says when ALYR changed it, and accepting a price that changed a moment ago is refused. An owner who finished onboarding before the price was ready sees "Your ALYR price is ready" on the workspace home, and `/start` opens on the plan step for them.
- **The promise** is edited in the back office. The `ALYR_PLAN_*` settings are gone. It starts as the founder's choice of 16 Oct: if no customer books through WhatsApp in the first 30 days, the first month is free.

**Not built yet:**
- owners choosing paid extras themselves;
- an owner adding a second business on their own (ALYR adds it in the back office for now);
- invoices and taking payment;
- a separate price list for partners;
- telling the owner by email or WhatsApp that their price is ready.

## D-033 · The internal tool: one console for every client
**Date** 17 Oct 2026 · **Status** Accepted · Linear ALY-79 (phases ALY-80 to ALY-96) · Plan: `docs/internal-tool.md`

**Decision.** ALYR runs every client from one console: Today, leads, clients, businesses, onboarding, requests, billing, settings, staff and audit. It is built in three levels, in order:
1. Run the first 10 clients.
2. Operate with a small team: roles, messaging health, usage, revenue.
3. Scale: data compliance, partners, other countries, integrations.

**The founder's choices (17 Oct).**
- Build all three levels.
- Our own simple invoices.
- Leads live in the tool.
- **Staff see a shop's setup but never customer conversations.**

**Why one console, built here.**
- The tool reads the product's database, so there is one truth about every client.
- The founder sells in person, so the parts he uses in the field work on a phone.
- An outside CRM or admin tool would hold a second copy of client data, and would still need our guarded database functions to act on businesses.

**A cofounder's note on the order.** On 16 Oct the founder ruled to build only what a paying pilot needs until 10 customers. Building all three levels goes beyond that rule, so they are built strictly in order. Level 1 is usable on its own. The country-specific parts of level 3 (VAT, e-invoicing) are researched when ALYR enters that country.

**Rules for every phase.**
- Back-office sign-ins last 12 hours.
- Every staff change is written to an audit log in the same transaction. The log cannot be edited, by the app or by a database trigger.
- Cross-business reads go through guarded `admin_*` functions.
- No route returns message bodies to staff: failures are shown as counts.

## D-034 · Product first and paid from the first customer; the homepage leads with what ALYR sells today
**Date** 16 Oct 2026 · **Status** Accepted (founder, 16 Oct, in conversation; recorded in `docs/site-redesign/00-founder-decisions.md`) · Linear ALY-56 · Updates D-017, D-025 and D-026

**The decision.** ALYR is the company that sets up and runs the tech for owner-run businesses. It sells a product first: ALYR Chat. Services appear only as part of the subscription, not as a business of their own (this narrows D-026, which put six services on the homepage). There is no free plan and no free trial; the first month is paid, with the money back if an agreed result is missed. The founder sells in person.

**What the public site says, as the founder decided it:**

| Topic | Decision | On the page |
|---|---|---|
| Positioning | Product first: ALYR Chat is the first product; services only within the subscription | The homepage is about ALYR and leads with what is sold today |
| Monthly price | From QAR 449 a month (the field-sold plan). No free plan, no free trial | "From QAR 449 a month" |
| Setup fee | Varies by customer; a starting figure is shown | "Setup from QAR 1,500, quoted at your visit" |
| First month | Paid, money back if an agreed result is missed. The refund is the first month's subscription, not the setup fee. One result, counted in the workspace where the owner sees it too, over the first 30 days after going live. The owner's part: share the chat link and QR codes in the first week | "Your first month, with your money back" |
| Term | Month to month; stop at the end of any month with 7 days' notice (17 Oct; in the first month, up to its last day) | "Month to month. Stop at the end of any month, with 7 days' notice." |
| Founder on the page | Left out: no name, no photo | The trust section speaks as ALYR |
| Contact | hello@alyr.qa (Cloudflare Email Routing, D-029); the WhatsApp number comes later | The email state until `NEXT_PUBLIC_ALYR_WHATSAPP` is set |

**Why.** The founder has the runway for a product-first path and wants revenue and real commitment from the start, not free sign-ups. A price on the page matches what he says at the counter; no competitor in Qatar shows one (`docs/site-redesign/02-messaging.md` §1). A money-back first month replaces the logo wall ALYR cannot have.

**Prices stay off the published site until the commercial registration (17 Oct).** Research for the customer agreement (PR #47, ALY-98) found that ALYR may not sign customers, take money or sell through its website before it holds a CR (D-018, ALY-59), and that offering a priced service on the site before then may count as trading. So the homepage goes live without the price section, the price in the hero, the money-back lines, the price question and the Price link; a plain "What does it cost?" answer says prices go on the page soon. `NEXT_PUBLIC_ALYR_OFFER=on` turns all of it on, for the day the CR is issued and the agreement (with its Arabic version) is ready. The founder chose this over waiting for the CR and over publishing prices now. He also decided that a native Arabic review (ALY-66) is wanted but does not block publishing.

**Relation to other decisions.** D-017's 490 / 890 plans are superseded for field sales by "from QAR 449". D-025's held-back items stay held back (no "live in 48 hours", no free pilot). D-032 starts the back office's draft quote at a setup of QAR 2,500 per business; the page says "from QAR 1,500, quoted at your visit", so a quote can be lower than the draft. The founder should align the default or accept the gap.

## D-035 · ALYR is a suite of products, led by ALYR Agent
**Date** 17 Oct 2026 · **Status** Accepted (founder, 17 Oct, in conversation; recorded in `docs/agent-dashboard/00-founder-decisions.md`) · Linear ALY-99 · Updates D-027, D-030, D-032

**The decision.** ALYR is the business agent for owner-run businesses in Qatar, with a suite of products in one workspace:

| Product | Arabic descriptor | What it is | Modules |
|---|---|---|---|
| ALYR Chat | طلبات واتساب وصندوق الفريق | WhatsApp orders, team inbox, order tracking | inbox, orders, payment links |
| ALYR Bookings | المواعيد والتذكيرات | Appointments, services, reminders, no-shows. Split out of Chat | inbox, bookings, payment links |
| ALYR Agent | نشاطك بالأرقام | The home dashboard and the Sunday report. Suggested actions come next. Included for every business | none of its own |
| ALYR Accounts | الحسابات الآجلة | Credit accounts: who owes you. Was "Credit accounts" | ledger |
| ALYR Payroll | الرواتب ووثائق الموظفين | Still coming | none yet |

There is no separate Pay product: payment links stay a module of Chat and Bookings. Names stay in Latin in both languages, each with a plain descriptor (D-025). The workspace home (`/app`) becomes the ALYR Agent dashboard, and the public homepage will show the same component with sample data. Until a model is in the product (D-012), nothing says or implies AI.

**How the split was made (phase 1, ALY-99).**
- **Shared modules.** The team inbox is shared by Chat and Bookings, like payment links. On ALYR's number a business has nowhere else to answer its customers, so a salon that buys only Bookings still needs the inbox.
- **Which products a business is using.** Products are still derived from modules, with no table of their own (`catalog.products_for`).
  - A product is in use when one of its own modules is on: orders for Chat, bookings for Bookings, the ledger for Accounts.
  - Shared modules alone, as at a travel office, count for Chat.
  - ALYR Agent is always in use.
  - So a salon uses Bookings and not Chat as well, and a bakery that takes orders and books tastings uses both. This replaces D-031's "a product counts as on when any of its modules is on", which would have counted Chat as on for every salon.
- **Switching.** Turning a product off keeps a shared module on while another product still uses it. ALYR Agent cannot be switched on or off.
- **Setup steps.** A shared module's steps (WhatsApp number, payment provider) show once, under the first product using it. An "ask ALYR" counts whichever product it was filed under.
- **Price list (D-032), migration 0017.**
  - Items that applied to Credit accounts now apply to ALYR Accounts. The item keeps its key `credit`, because quotes refer to it.
  - ALYR Bookings gets its own item at QAR 449 a month, so a salon's draft quote stays at QAR 449.
  - ALYR Agent gets a QAR 0 line ("ALYR Agent, included"), so every quote shows what the subscription brings.
  - Prices ALYR already set are never overwritten. Quotes already made keep their own lines.
- **Combination pricing (the founder, 17 Oct; migration 0018).**
  - A business's first product is from QAR 449 a month, and each product it adds is QAR 150 more.
    - ALYR Chat and ALYR Bookings together: QAR 599.
    - Adding ALYR Accounts: QAR 749.
    - ALYR Agent is always included, as a QAR 0 "included" line.
  - In the price list, each product keeps its own price for when it is a business's first: Chat, Bookings and Accounts are QAR 449 each. Accounts was QAR 0.
  - A new item, "Each extra product" (QAR 150, rule `extra_product`), prices every further product.
  - A draft charges the dearest product in use at its own price and every other at the extra price. Its line is named "…, added product".
  - All of it is editable in the back office. Quotes already made keep their own lines.
  - The public site still shows no prices until the commercial registration (D-034).
- **Weekly report (D-030).** It is part of ALYR Agent. Its sections stay per module, so no stored report changed.

**Open for the founder.**
- Agents can read every balance and sale through the existing API (`docs/agent-dashboard/02-data.md` §9). The Agent dashboard will show agents no shop-wide money. Closing the older routes changes what agents can do today, so it is a separate issue.

**The ALYR Agent dashboard (phase 2, 17 Oct).** Built to `docs/agent-dashboard/03-build-brief.md` and `01-research.md`.
- **One engine.** `GET /api/agent?lang=en|ar` returns one `AgentView`, every word rendered from fixed templates in that language, never Arabic assembled from fragments.
  - The rules live in one registry (`apps/api/src/alyr/modules/agent/insights.py`). Each has its rule in plain words, a minimum, both languages, and either an action on a screen that exists or an honest status line. Each is tested at its threshold.
  - Cards are shown in order: tasks under "Needs you now", then money, then knowledge with an action, then knowledge for information. At most three.
  - The screen says "By rule" and shows the rule line. Nothing says or implies AI.
- **One component, two homes.** `AgentDashboard` in `apps/web/app/_agent/` draws an `AgentView` and fetches nothing. The workspace home renders it from the API; the public site will render it from sample files captured from the same engine (`apps/web/app/_agent/samples/`). It is themed by `--ag-*` custom properties and follows the host's light and dark.
- **Roles.** Staff with the agent role get the view without money: no sales, owed, collected, amounts or report line. They cannot set cards aside. Owners and admins see everything. Closing the older routes that already show agents money is a separate task.
- **"Not now"** sets a knowledge card aside until its numbers change or until Sunday (migration 0019, `agent_snoozes`, row-level security).
- **Filtered screens.** Every action opens its screen filtered to the rows the rule counted (`?show=`).
- **Samples.** Qirfa Bakery, Dafira Salon (a women's salon) and Zilal Cooling (an AC repair and maintenance company) are fictional, seeded at a fixed moment, Thursday 15 Oct 2026 at 16:20 Doha. Files: `samples/{bakery,salon,homeservices}.{en,ar}.json`.
  - **AC company, not a clinic (the founder, 17 Oct).** A clinic sample could carry health data under the PDPPL, which the lawyer has not checked. The clinic preset stays in the product.
  - **No "paid through ALYR links" in the samples.** There is no payment provider yet (ALY-17), so it would read as live card payments. The product keeps the row.
- **Showcase mode (the design critique, `05-critique.md`).** `mode="showcase"` is the homepage figure: no links into the workspace unless the host passes its own, no "Not now", team, report or setup, heading levels the host sets, the moment ("Thursday · 16:20") instead of a date. `/agent-sample` (not indexed) shows the three samples for the site builder.
- **Why.** The owner sees in one sentence how the week is going, what needs them, and what ALYR did. That is the weekly proof of the subscription on a month-to-month term, and the same screen is what the homepage shows.

**Not built yet.** The suggestions beyond the 20 rules (for example answered after hours), tapping a number to open its week on a phone, the product pages `/bookings`, `/agent` and `/accounts`, and the homepage figure itself (the site builder takes the component in showcase mode and the samples).

## D-036 · ALYR runs on Azure Qatar Central; backups and the emergency host are on Google Cloud in Doha
**Date** 17 Oct 2026 · **Status** Accepted in direction (founder, 17 Oct: skip Oracle and focus on Azure, with backups on other clouds; "start building phase 1"). Still the founder's to answer: when to open the Azure account, the Google Cloud account, the encrypted copy in Cloudflare R2, and the move of the product to alyr.qa addresses · Linear ALY-63, ALY-10 · Updates D-013 and D-019

**Why now.** Everything ran on the founder's laptop. A real booking reminder was missed on 13 Oct because the laptop was asleep, and demos stop when it does.

**The decision.**

| Role | Where | Why |
|---|---|---|
| Main home | Azure Qatar Central: Container Apps (web, API, worker, each always on, each able to add copies), PostgreSQL Flexible Server 16, Key Vault, Container Registry | In Qatar (hard rule 2). About USD 62 a month at Qatar list prices: Container Apps about 36, the database 21.31, the registry 5.07. Own domain and HTTPS included. Startup credits do not need venture funding |
| Database protection | Azure's own backups (7 to 35 days, point-in-time, across the region's three zones), plus a nightly encrypted dump to Google Cloud Storage in Doha and a second copy in Cloudflare R2 | Qatar Central has no paired region, so Azure offers no copy elsewhere. Doha keeps a copy in Qatar with a second company; R2 survives a Qatar-wide event. Under USD 1 a month |
| Emergency host | Google Cloud Run and Cloud SQL in Doha, started from the latest backup | USD 0 while unused; about 110 to 150 a month if ever run. Restore and switch in about one to two hours |
| Web app standby | Vercel Pro, only if needed | It has no Gulf region and cannot run the worker, so it can hold the web app only |

**Considered and rejected.**
- **Oracle's free server:** the founder chose to skip it.
- **Neon's free database:** an always-on worker uses about 182 compute-hours a month against 100 free, so it would stop mid-month.
- **Cloudflare alone:** cannot run the Python API (D-019); Containers would still need an always-awake database.
- **Vercel for the API or worker:** no long-running worker, no Gulf region, data processed anywhere.
- **Google Cloud as the main home:** about USD 85 to 107 a month; its Doha region needs an extra USD 18 load balancer for a custom domain, and that terminates outside Qatar.
- **AWS:** its Bahrain and UAE regions are reported damaged since March 2026; Frankfurt is a last resort only.
- **Alibaba Cloud:** no managed containers in Dubai.
- **Qatar's local providers (Meeza, Ooredoo, Vodafone):** sales-led only; revisit for government-linked customers.

**How it stays movable (D-011).** Three images (API and worker, web, backup) and standard PostgreSQL. `docker-compose.prod.yml` runs the same images on any single server and is the rehearsal on the laptop. Moving clouds is a restore and a DNS change. Details and commands are in `docs/hosting.md`.

**Rules that come with it.**
- Production images start in production mode: no simulator, no open demo, jobs only in the worker.
- Migrations take a lock, so two deploys cannot apply the same file twice.
- The backup role is the only role that reads past row-level security; it is read-only and used only by the backup job. The application role still cannot bypass it (hard rule 1).
- Dumps are encrypted to a key only the founder holds.
- The worker checks in every 30 seconds, and `/health/worker` turns red after two minutes of silence. Uptime monitoring watches it.
- The backup tools match the database's major version (the rehearsal found why).

**Before the commercial registration.** Opening the Azure account (Microsoft for Startups, about USD 200 of credit) is the founder's personal account and card, not ALYR trading; he decides when. The USD 5,000 tier needs the company. Do not open a plain Azure free account first: Microsoft for Startups requires an account with no prior Azure use.

## D-037 · The public site presents the suite: the homepage leads with ALYR Agent at work, and every live product has its own page
**Date** 17 Oct 2026 · **Status** Accepted (founder, 17 Oct, in conversation; recorded in `docs/agent-dashboard/07-site-brief.md` §1) · Linear ALY-99 · Updates D-026 and D-034. Numbered D-037 because the open PRs #51 and #52 both take D-036; renumber at merge if needed.

**The decision.**
- **Five pages in each language:** the homepage, `/chat`, `/bookings`, `/agent`, `/accounts` (`/ar/...` in Arabic). ALYR Payroll is listed as coming, with no page until it is built. D-026 had two (the homepage and `/chat`).
- **A Products menu in the header** lists the suite in its fixed order (Chat, Bookings, Agent, Accounts, Payroll), each with one line and its state; Payroll is a dashed row with no link.
- **The homepage's hero is "Your business just got an agent."** (Arabic draft «صار لنشاطك من يعمل عنه.»), beside the real ALYR Agent dashboard in showcase mode and a live feed of what ALYR did that afternoon for a fictional bakery. The body names only what the product does: it replies to the routine and sends the reminders in WhatsApp, helps the owner follow up what is owed (payment reminders go when the owner presses Send reminders), and tells them what needs them on one screen. The check is in `docs/agent-dashboard/08-site-log.md`.
- **Real screens only.** The homepage and `/agent` draw the dashboard component itself, from sample files captured from the engine; the product pages draw the workspace's own screens (Bookings, Credit accounts) and the customer's booking page in the product's words. Every sample is captioned as a fictional business.
- **The three samples are a bakery, a women's salon and an AC company.** Clinics stay off the site until the lawyer has looked at health data (ALY-51): 06's clinic lines claimed how patient data is kept.
- **Nothing says or implies AI**, not even as "coming". **No "paid through ALYR links"** on a sample. **Prices stay off** until the commercial registration (D-034); with the switch on, the homepage shows from QAR 449 for the first product, QAR 150 for each added one, ALYR Agent included.
- **One template for every product page** (01-research D): a bar under the header, the opening on Carbon with a demo, how it works from both sides, the screen used every day with numbered callouts, everything it does today and "Not yet" under a dashed rule, who it is for, "Works with the rest of ALYR", questions, the closing call.

**Why.** D-035 made ALYR a suite led by ALYR Agent. The site now says so: the first thing a visitor sees is the screen an owner would open every morning, and each product can be read on its own before the visit.

**Open for the founder.** Publishing (the go-ahead each time), the Arabic review (ALY-66), the clinics question (ALY-51), a manual name check for Dafira Salon and Zilal Cooling as for Qirfa (renamed from Sadaf Salon and Nasma Cooling, too close to real businesses), and whether the hero may keep calling the replies and reminders the agent's work while `/agent` explains that ALYR Chat and ALYR Bookings send them and ALYR Agent counts them.

## D-038 · The Sunday report is a report card
**Date** 17 Oct 2026 · **Status** Accepted (founder, 17 Oct, in conversation: the redesign was approved) · Linear ALY-99 · Updates D-030

**The decision.** The weekly report on WhatsApp is a branded card image with about eight lines of text under it, both drawn from ALYR Agent's engine, so the report, the card and the dashboard never disagree. Build notes in `docs/agent-dashboard/12-report-card-log.md`.
- **The card** (1080 × 566, WhatsApp's 1.91:1 header): the shop and the week; one hero number with its change against the week before, the same days, a percentage only when both weeks count 20 or more; seven day bars with the week before as a ghost and the busiest day as the one Volt signal; two or three key facts chosen by the products switched on and the type of business. No text smaller than 31 px, about 9.5 px at WhatsApp's bubble width (the founder's fix, 17 Oct). Carbon by default, Paper as well; Instrument Sans, IBM Plex Sans Arabic, IBM Plex Mono and the logo's 45° fold; mirrored in Arabic. Drawn on the server with resvg (`resvg-py`, free), with every Arabic line in a right-to-left embedding, since resvg lays lines out left to right. The fonts are embedded under the SIL Open Font Licence.
- **The text:** a summary by the dashboard's rules, one line per product with the business's main product first (a bakery's report no longer opens with credit accounts), what ALYR did for the business, and one next step with its rule from the dashboard's own cards. WhatsApp's bold and italics. Arabic from whole templates with agreement, every line opening with a right-to-left mark.
- **Sending.** Inside the 24-hour window, the card as an ordinary image with the text as its caption: no template needed. Outside it, the text-only `weekly_report` template stays until Meta approves the new `weekly_report_card` (utility, an image header and five blanks) and `ALYR_REPORT_CARD_TEMPLATE` is set to `true`; REPORT always brings the card. The image is kept beside its message (`message_media`, row-level security) and uploaded through Meta's Media API when the message is sent, so no image is hosted in public. Media IDs expire after 30 days on Meta's side.
- **Unchanged from D-030:** the day and hour, who receives it, the stored sections per product, the workspace API and the owners' email (still the sectioned text).

**Why.** An owner reads one number and seven bars faster than 25 lines, and a card is the weekly proof of the subscription that can be shown at the counter. Drawing it from the engine keeps one set of rules for every number ALYR shows.

**For the founder: submitting the template to Meta.**
1. Put the Meta app's ID in `apps/api/.env` as `ALYR_META_APP_ID=1071845795713841` (the app `alyr`, in `docs/status.md`).
2. On the laptop: `scripts/api-in-docker.sh uv run python -m alyr.templates_sync` to see where things stand, then `... templates_sync --create`. It uploads the sample cards (`apps/web/app/_agent/samples/report/bakery.en.png` and `.ar.png`) and submits `weekly_report_card` in English and Arabic as utility templates.
3. Wait for Meta's review; run `templates_sync` again to see "APPROVED" for both languages. If Meta moves it to marketing or refuses it, nothing changes for owners: the text-only report keeps going.
4. Once both are approved, set `ALYR_REPORT_CARD_TEMPLATE=true` in `apps/api/.env` (Key Vault in production) and restart the API and the worker.

**Not yet.** The card in the owners' email and in a workspace screen, and a native speaker's review of the Arabic (ALY-66).

## D-039 · The Catalog (items, stock, photos) is built complete before go-live; photos on Cloudflare R2; free now, charged by usage later
**Date** 17 Oct 2026 · **Status** Accepted (founder, 17 Oct, in chat) · Linear ALY-101 · Plan with diagrams: https://app.eraser.io/workspace/Ww2H0YNEriob3hFIEywg

**Where we were.** An owner cannot manage what they sell. The `products` table holds a name, an Arabic name, a category, a price and an on/off switch. There is no screen to add or edit an item, no photo, no quantity, no sizes or colours, and nothing records stock. ALYR loads a shop's menu for it.

**The decision.**
- **Build the Catalog complete before go-live.** An owner or a customer must never meet a screen, button or message that says a feature is "coming" or "under development". What is not ready stays hidden.
- **"Complete" is a fixed list, not "any scenario".** Every business type ALYR sells to has a working catalog template, and the 30 scenarios in the plan are covered by automated tests (the last item sold twice, a price changing at checkout, R2 down, a bad photo, and so on).
- **It is not a separate product.** It is part of ALYR, free now, with usage meters from day one so a later charge is based on real data. Charging goes through the price list and per-client quote of D-032: an included allowance, usage beyond it billed. No billing screen is built before the founder decides.
- **Photos live on Cloudflare R2, free tier first** (see below).

**What it changes in earlier decisions.**
- The 16 Oct rule "build only what a named pilot business needs; no new modules until 10 paying customers" (`operating-model.md`, `lanes/product.md`, D-034) no longer applies to the Catalog. It still applies to every other new module.
- `master-plan.md` 6.2 listed "product options and stock" as deliberately not in Product 1. They are in scope now.
- D-035 and D-037 show Payroll as "coming" in the Products menu and on the site. Nothing "coming" is shown to an owner or a customer at go-live. Payroll appears when it is built. ALY-113 sweeps every such label, including "Early access" on the site (the founder chooses the final wording).

**Agreed details (founder, 17 Oct).**
1. Release 1 includes customer price groups for wholesale and three new business types: bakery and home kitchen, grocery and baqala, fashion and gifts for social sellers.
2. Syncing with Meta's WhatsApp catalog is tested first on our test number and ships only if it works for Qatar numbers. Meta's documentation says the catalog is uploaded to Meta and connected to the shop's WhatsApp Business Account; it does not say whether this works for Qatar numbers.
3. An unpaid pay-link order holds its stock for 30 minutes; the shop can change that.
4. Only WhatsApp numbers the owner has registered as staff can change stock or add items by message. Each change can be undone and is recorded with who made it.

**Naming.** An owner's sellable things are "items" in code, and "Menu", "Products" or "Price list" on screen depending on the business type. The workspace's Products screen, which lists ALYR's own suite (Chat, Bookings, Agent, Accounts), keeps the word "products". Package 1 (ALY-102) decides whether the existing `products` table is renamed or extended in place.

**Item and stock model (summary; the plan has the detail).**
- An item has English and Arabic names (the Arabic is required before it goes live, because Qatar's consumer law requires prices in Arabic, including for online and social-media sellers), photos, a category, a price with its history, a unit, optional variants (size, colour) and options (required choices, priced extras), and a status of draft, live, hidden or archived. An item with order history is archived, never deleted.
- **Availability rules,** one per item plus an optional schedule: always, switch, count, daily limit, schedule with lead time and cut-off.
- **Stock is a log of movements** (opening, received, sold, cancelled and restocked, wasted, counted, adjusted), each with who, when and why. The figure on screen is their total. Stock is reserved in one conditional database step at checkout, so the last item can only sell once.

**Photos and storage.**
- Cloudflare R2, Standard storage, used only through its S3-compatible interface and a small storage layer of our own (D-011: nothing may depend on a vendor's proprietary service). Local disk for development and tests.
- Public photos are served on `media.alyr.qa` through Cloudflare's network. One folder per shop.
- ALYR processes every upload itself: checks the type by content, the size and the pixel count; removes location and camera data; re-saves three WebP sizes (about 320, 800 and 1,600 pixels wide) under content-based names. SVG and other active formats are refused. Cloudflare's separate Images service is not used.
- **Free allowance** (Cloudflare's pricing page, checked 17 Oct 2026): 10 GB-month of storage, 1 million writes and 10 million reads a month, and no charge for downloads. Beyond that, USD 0.015 per GB-month. At about 350 KB per photo across the three sizes (our estimate) the free tier holds roughly 28,000 photos across all shops.
- **Caps:** about 1,000 items and 3,000 photos per shop to start (our estimate), and an alert when the total reaches 80% of 10 GB. A cap stops new uploads with a clear message and never deletes anything.
- **Meters, kept monthly per shop:** photos stored, gigabytes stored, active items, uploads. They exist from day one.
- **Data residency.** Product photos are public by design and are not personal data. R2 sits outside Qatar. The row is in `data-residency.md`.

**What we could not confirm.**
- **Whether R2's free tier needs a payment method on the account.** Cloudflare's pricing page does not say. The founder enabled it on 17 Oct; whether a card was asked for is the founder's to say.
- **R2 cannot be enabled from the command line or the API.** Checked 17 Oct: `wrangler r2 bucket list` on the founder's laptop fails with Cloudflare error 10042, "Please enable R2 through the Cloudflare Dashboard", and wrangler's sign-in has no R2 permission. Enabling is a one-time step in the dashboard (Storage and databases, R2 object storage). Accepting terms and any card details are the founder's to enter.
- Whether the WhatsApp catalog features work for Qatar numbers (see agreed detail 2).

**State on 17 Oct 2026 (the founder enabled R2 in the dashboard).** The bucket `alyr-media` (Standard storage, location chosen automatically by Cloudflare, not Qatar) and the custom domain `media.alyr.qa` (zone alyr.qa, minimum TLS 1.2) were created with wrangler. Checked serving a test file on 17 Oct. `r2.dev` public access stays off, so photos are reachable only through our own address. Two things were needed that the command line could not give: the zone ID, read with wrangler's own sign-in, and a dashboard-made token for the app. **The app token is in place (17 Oct).** The founder made one R2 API token limited to the bucket `alyr-media` (Object Read and Write) and wrote its Access Key ID and Secret Access Key into `apps/api/.env`; the settings are `ALYR_R2_ACCOUNT_ID`, `ALYR_R2_ACCESS_KEY_ID`, `ALYR_R2_SECRET_ACCESS_KEY`, `ALYR_R2_BUCKET` and `ALYR_MEDIA_BASE_URL` (`https://media.alyr.qa`). Checked with a signed S3 request: writing, reading through `media.alyr.qa` and deleting an object all worked, and listing buckets outside `alyr-media` was refused. The dashboard also showed a 'token value' for the same token; the app does not use it, so it should not be kept in the app's settings. Production values go in the secret store (CLAUDE.md rule 6). The test file was deleted afterwards; the bucket is empty.

**Not in release 1** (shown only when finished, based on what owners use): Meta catalog sync, ingredients and recipes, suppliers and purchase orders, barcode scanning, several branches with separate stock, voice notes (needs the AI-model decision, D-012), Instagram.

**Why.** The founder does not want a bad first impression: an owner who cannot change their own menu, or finds a "coming soon" label, will not trust the rest. Research (in the plan) also shows spreadsheets are the real competition, so setup must take minutes from a phone, and staff must be able to update stock without opening a screen.

**Risks.** The scope is large, so packages 1 and 2 come first and anything not ready stays hidden. Meta may classify a back-in-stock message as marketing: test the template category first. The listing policy (no counterfeit or prohibited goods) needs the terms (ALY-68) and a legal look (ALY-51). Demo shops use simple drawn tiles, not copyrighted photos.

**As built (ALY-103, 17 Oct 2026; PR #65).** Where the code fixed a detail this entry left open. None of it changes the decision.
- Sizes are measured on the **long side** (320, 800, 1,600), not the width, so a portrait photo is not larger than a landscape one. A photo is never enlarged: a 600-pixel photo is stored as 320 and 600.
- File names are `shops/<shop id>/<SHA-256 of the file as uploaded>-<size>.webp`. A shop that uploads the same file twice, or two staff who both do, store it once; two shops never share a file. The name is of the upload, not of the cleaned result, so the same picture re-saved by a phone with different metadata is a new photo.
- The type is decided by the first bytes (JPEG, PNG, WebP only; no GIF, HEIC, AVIF or TIFF). Animated images are refused. A file that contains `<script`, `<html`, `<svg` and similar words is refused as hidden code, though re-encoding would have dropped them anyway.
- Photos are written to the store by a **background job** with its own queue table, not inside the upload request, following the rule that a slow outside service is never called from a request. R2 being down therefore delays a photo and fails nothing; the job tries up to 48 times, about an hour apart at the end, then the photo is marked failed and a person can retry it from the failed-jobs list or by uploading it again.
- A shop deleting its own photo removes it for good. Taking one down under the listing policy keeps a marked row, so the same file cannot be uploaded again.
- Caps count photos and items per shop, one setting each (`ALYR_CATALOG_MAX_PHOTOS`, `ALYR_CATALOG_MAX_ITEMS`); there is no per-shop override yet. The alert at 80% compares all shops' stored bytes with 10 decimal gigabytes.
- The meters keep, per shop and month in shop time: photos and bytes stored at the last change, the month's peak (R2 bills on the daily peak), uploads, duplicates, refused uploads and active items.
- Photos and owners are linked by kind and id (`media_links`), with no foreign key to the items table, so the catalog can link items, variants and anything later. New dependency: Pillow, for decoding and re-encoding images.

**As built (ALY-104, 18 Oct 2026; photos linked to items, and what the screens needed).** Where the code fixed a detail this entry left open, or the founder's brief for the screens went beyond it. None of it changes the decision, and one wording differs from it (the first bullet).
- **The section is called "Catalog" («الكتالوج»), not "Menu", "Products" or "Price list".** The founder asked for that name on the screens, and it never collides with the Products screen that lists ALYR's own suite. Calling it by the business type (Menu for a restaurant) is left to the templates package (ALY-107), which owns the starting setups.
- **A module that is in no product.** `catalog` is declared in `catalog.py` with one screen and belongs to no product and no starting setup, so it is off for every shop. Nothing an owner sees mentions it until the back office writes a `tenant_modules` row for the shop; the go-live sweep (ALY-113) decides which shops. The items API answers where `orders` or `catalog` is on.
- **A draft may be incomplete.** A draft made from a photo has no name and a price of zero. Anything else needs a name and a price above zero, and the database enforces it (`items_price_set`), so a draft cannot be sold by mistake.
- **Photos on items.** Up to eight, the first is the cover; a size or colour (a variant) has one. Every item the API returns carries `photos` and `cover` with a state (`ready`, `pending` while the photo store is down, `failed`; the cover is `missing` with no photo), so a screen always has something to draw. Adding, removing, reordering and choosing a cover are on the item's activity record.
- **Bulk actions are previewed, then applied with the preview's hash, and the newest can be undone once.** The hash makes sure an owner applies only what they saw. Marking things sold out is the counter's work, so agents may do it in bulk; prices, categories and archiving need the right to edit.
- **Agents.** They flip switches, record stock and count the shelf. Adding and editing items and photos is for owners and admins, unless the owner turns on "agents may edit items" in the shop's settings (off to start).
- **Low stock** is a number per shop (`low_stock_at`, 5 to start): a size counted at or below it, and not gone, is low. ALY-109 (alerts) may refine it per item.
- **Arabic search** folds the spellings people mix up (the alef and its hamza, ya and alef maqsura, ta marbuta and ha, the marks above letters, Eastern digits) on both sides of the comparison, and a word may be a part of the name's word.
- **The screens (ALY-104, `specs/002-catalog-screens/spec.md`).** Photo-first adding makes a draft for each stored photo at once (so nothing is half-saved and a retry repeats nothing), then walks the owner through the drafts. An owner who writes only Arabic may leave the English name empty: the Arabic one is stored in both. A bulk change is undone from a message and from a button, once. The list offers a filter chip only when something is in it. The two forms of every word are in one file (`catalogCopy.ts`) and the type check refuses a missing Arabic line. Anything fixed to the window (toasts, the selection bar, sheets) is drawn in the shell's root, because a screen that arrives with the shell's rise animation keeps a transform and would otherwise hold the fixed layer against the whole screen.
- **Left open for the founder** (from the build): the section is called "Catalog" everywhere, not Menu or Price list per business type (ALY-107 decides); the workspace has no language switch on a phone outside the search palette; the shell's grey text on the laptop sidebar and top bar is below 4.5:1 and is not changed here (both in ALY-129).

**As built (ALY-106, 18 Oct 2026; the Catalog on WhatsApp).** Where the code fixed a detail this entry left open. None of it changes the decision; `specs/004-catalog-whatsapp/spec.md` is the whole of it.
- **Staff are the numbers the owner registered** (`contacts.role = 'staff'`, the same list the weekly report chooses its recipients from), added in the Catalog settings ("Staff on WhatsApp", `/api/staff-numbers`). A message from any other number never reaches the commands and is answered like any customer's, in its own language; a test compares the replies byte for byte. A staff number marked **manager** also gets the stock and refund messages and may put a draft made from a photo on sale; a shop that marked nobody falls back to the numbers that receive the weekly report.
- **"stock abaya black M 5" sets the count** (a count with a difference, the same as the workspace's), it does not add five. The verb comes first in both languages; for sold out and back it may come last («الشاورما خلصت»). A name that fits one item is that item; a name that fits several is asked about with numbers and nothing changes meanwhile. A longer name that merely contains the typed one never beats a name typed in full. A spelling mistake is forgiven only in a word of four letters or more.
- **Undo is once per change and only for the person who made it**, and is refused when the thing changed again since. The stock log, the price history and the activity record say `whatsapp` and carry the staff member's name (migration 0027: `via`).
- **A photo sent by staff** becomes a **draft** through the same photo pipeline as an upload; the caption gives the English name, the Arabic name and the price. Putting it on sale needs a manager, a name, a price and an Arabic name. The download from Meta is a job, never part of the webhook request.
- **Back in stock is a marketing message outside the 24-hour window.** Meta's template guidelines (checked 18 Oct 2026) say a utility template must be non-promotional and requested by the user, and list "a saved search found a match" among the retargeting messages that are "marketing even if requested by users"; availability alerts are not named. So `back_in_stock` is filed as marketing, sent as an ordinary text inside the window, and outside it only to a customer who holds the **narrow consent `back_in_stock`** (founder's decision, 18 Oct: asking to be told about one item must not become general marketing consent). The customer is asked once, in plain words, when they tap "Tell me when back"; Yes is recorded in `consents` with the purpose `back_in_stock`, the words shown and the source, and sets `contacts.consent_back_in_stock`; it never sets `consent_marketing`, so broadcasts (ALY-44) still need an explicit marketing opt-in. STOP takes it back and cancels every request; START does not give it back. One message, then the request is closed.
- **Owner alerts:** a sale or count takes a counted item to its low-stock number (the item's own, else the shop's) or to nothing, and the managers hear once a day for each of the two, never between 22:00 and 07:00 on the shop's clock (a night alert waits for 07:00 and is looked at again). The per-item `low_stock_at` is on the item API and the edit sheet.
- **Refunds due:** cancelling an order the customer paid tells the managers which order and how much, and that the refund is theirs to make; so does a payment from a real gateway that reaches an order after its link expired (the stand-in moves no money and says nothing).
- **Six templates** (`stock_low`, `stock_sold_out`, `refund_due`, `refund_due_late`, `draft_added` utility; `back_in_stock` marketing) are in the catalogue and are **not submitted**.
- An image can now ride on a message with buttons (`OutboundMessage.image`, header of the interactive message, JPEG) and list rows can have a description and an Arabic button; `InboundMessage` carries a photo's file ID and `Channel.download_media` fetches it.

**As built (ALY-127, 18 Oct 2026; customer price groups and SKU, `specs/003-price-groups-and-sku/spec.md`).** Where the code fixed a detail agreed detail 1 left open. None of it changes the decision.
- **The default group is the normal price.** A shop always has one default group (made by the migration for existing shops, on first use for a new one). It has no price rows, can be renamed and cannot be removed. A customer with no group of their own, a page opened with no customer and a group with no price for an item all pay the item's normal price, so a shop prices only what differs.
- **A group's price replaces a sale price.** The price agreed with a kind of customer is not lowered by a retail promotion; a group with no price of its own for the item pays the sale price like everyone else. The bulk price change moves normal prices only.
- **A price per item and per size.** A group's price for a size wins; else its price for the item plus the size's difference; else the normal price. Each change is added to a history, like the normal price's.
- **Removing a group archives it.** Its customers go back to the default group (on each one's record), its prices and history are kept, and its name can be used again. The app's routes never delete a group.
- **The order keeps the group's name and every line's price.** Changing a group, a price or a customer's group never rewrites an order; the order list shows the group (when it is not the default) and the SKU.
- **Who sets a customer's group:** owners and admins, because it decides what a customer is charged. There is no customer-details screen yet (ALY-53), so the picker is in the header of the inbox conversation, the one place a customer's own record is edited.
- **SKU is unique across items and their sizes**, ignoring case, checked by the app under a lock per shop with a unique index under each table. An archived item keeps its code until it is cleared. A SKU is a code of the owner's own: ALYR makes none up and does not read barcodes (barcode scanning is not in release 1).
- **Knowing a customer's order link shows that customer's prices**, as it already lets them order on credit (D-016). A wholesale customer who passes their link on shows the wholesale prices to whoever has it. ALY-112 decides whether the link needs more than the contact's unguessable ID. (Updated by "As built (ALY-112)" below: it does, a signed token; a bare contact ID no longer shows anyone's prices.)

**As built (ALY-108, 18 Oct 2026; import and export, spec 006).** Where the code fixed a detail this entry left open. None of it changes the decision.
- **Excel without a library.** An `.xlsx` is read and written with Python's standard library (`modules/items/xlsx.py`, about 600 lines) instead of openpyxl. The Catalog needs one table of text, numbers, yes/no and dates in and one formatted table out, and an owner's upload is untrusted input, so what matters is the limits: the file, each part, the unpacked total and ratio, rows and columns are bounded before anything is parsed, an XML declaration of a document type or entity is refused, nothing is written to disk, a formula is never calculated (its saved value is used and the row says so). No new dependency, so nothing for `pip-audit` to watch. The reader and writer were checked against openpyxl in both directions (run once with `uv run --with openpyxl`, not a dependency); they have not been opened in real Excel or LibreOffice. `.xls` and `.xlsm` are refused with a message that says what to save instead.
- **The file is the export's format.** One row for each size or colour of an item, the item's columns repeated, `Item ID` first, so an exported file edited and uploaded again updates exactly those items; a hand-made file is matched by name only when the owner chooses "update the item with that name". An empty cell keeps what the shop has. A sale price of `0` ends a sale.
- **"Good rows go in, bad rows are listed" and "all or nothing per file" are both kept.** A row the preview left out (a wrong price, no name, a size twice, an ID that is not this shop's) stays out and is listed with its row number and reason; the apply of everything else is one transaction, so a failure the preview could not foresee changes nothing. The import carries the preview's hash like a bulk action, so it applies exactly what was seen.
- **An incomplete item becomes a draft, not an error:** no price or no Arabic name. A number-a-day item with no number for a size is an error for its row, not a draft, because the engine refuses a size without one even in a draft (found when a preview that said "draft" failed to apply). The Arabic name is still required before an item goes on sale (D-039). Duplicate names are warned about and never merged, inside the file and against the catalog, and the owner can choose to update the item with that name or leave the row out.
- **Stock numbers never touch the number directly.** A new size gets an `opening` movement and an existing size a `counted` one (the difference is recorded), both with the reason "Import" and the person's name; the same number again writes nothing.
- **The activity record.** The import is written under subject `item` with the import's id as the subject id (action `import_applied` or `import_undone`, with the file name and the counts) and each item it touches has its own `created` or `updated` rows, with who. The record table's list of subjects was not widened, so as not to collide with other migrations.
- **Undo, once, newest only.** Items the import added are deleted if nothing has happened to them since, archived if they have been ordered or their stock has moved, and left (and named) if they were edited; items it changed get their old values, sizes and stock back unless they were changed since; the photos it added come off. The photo library keeps the pictures.
- **Photos from a zip are added by a background job** (one item at a time, remembering where it is, a photo that cannot be used is named and the rest carry on), matched by the file names in the Photos column or, for a row that names none, by a file called like the item. A web link is never downloaded; an ALYR photo link from an export is recognised.
- **Limits** (settings, with the item and photo limits of ALY-103 still applying): a sheet 5 MB (`ALYR_CATALOG_IMPORT_MAX_BYTES`), a zip 40 MB (`ALYR_CATALOG_IMPORT_MAX_ZIP_BYTES`), 3,000 rows, 600 files in the zip. A preview that is not applied is kept for a day, ten at most.
- **SKU is in the file** (an item's and each size's, ALY-127): a code used twice in the shop or in the file is an error for the row that causes it and names what has the code. **The item's own low-stock number is in the file** (ALY-106): a column for items counted in stock, empty keeps it, 0 to 100,000, not used (with a warning) for an item that is not counted. **Not in the file:** customer price groups (group prices, a customer's group, a deliberate choice: they are about who buys, and one file holding both is easy to get wrong), staff numbers, managers and "tell me when it is back" requests (people, not items; nothing in `core/consent.py` is touched), option groups and schedules (screen only), category order and Arabic category names. **An import holds the owner's alerts back (founder, 18 Oct):** a stock number in a file is a count, but a stocktake file must never send an owner hundreds of messages, so the import's stock moves (and the undo's) carry a flag that skips the per-item low-stock and sold-out alerts (every other path keeps its once-a-day-per-item alert; customers waiting for an item are still told). After an apply that counted stock the managers get one message, "After your import, N items are low or sold out", through the alerts' own rules (managers, their language, not at night, the counted items recorded as alerted that day); it is plain text with no new template, so it goes only inside a manager's 24-hour window and is skipped otherwise.

**As built (ALY-112, 18 Oct 2026; the customer order page, share links and QR codes, `specs/005-order-page-v2/spec.md`).** Where the code fixed a detail this entry left open. None of it changes the decision.
- **Hidden, and a shop without the Catalog is untouched.** The new page appears for a shop that has the `catalog` module on (no shop, until ALY-113). A shop without it keeps the page it had (`LegacyOrder`), with two changes it needed anyway: the signed token below, and amounts written in the page's language.
- **Links: a public link is not a person.** An item's, a category's or a table's link (and its QR code) opens the page for anyone, at the normal prices, and cannot order; it sends a customer to the shop's WhatsApp (`wa.me/<number>?text=Order`, or `Order table 7`) to get a link of their own. A link for one customer (the one the chat sends) carries `?t=<token>`: HMAC-SHA256 over the shop and the customer (and the table), signed with `ALYR_LINK_SECRET`, valid for 60 days (`ALYR_LINK_DAYS`; the founder tunes it). **This answers the question ALY-127 left open:** whoever holds a customer's link is that customer until it runs out, as before, but the link can no longer be made from a contact ID, edited, or used at another shop, and a public link never carries one. A bare `?c=<contact id>` grants nothing now (no shim: there were no real customers); the contact's ID is inside the token, readable by whoever holds the link, so until the booking page is signed too a forwarded order link shows an ID that still works there (updated by "As built (ALY-133)" below: the booking page takes a signed token made for booking and no bare ID, so a forwarded order link opens nothing there). The secret: a developer machine has a public built-in value; anywhere else the API will not start without 32 or more characters. A developer machine that shows the page through a tunnel should set the secret too: the API logs a warning when the built-in key is in use and the public address is not this machine. A single customer's link cannot be ended on its own (only all of them, by changing the secret); a per-customer counter would do it, and the booking page's `?c=` should follow the order page (new issues).
- **A table's QR code** is the shop's public page with the table in the link (`?table=7`). To order, the customer taps "Order on WhatsApp", whose message is `Order table 7`; the chat answers with their own signed link that carries the table, and the order records it. Staff see it on the orders list and the customer on the tracking page. The shop's WhatsApp number is a new Catalog setting (a shop cannot connect its own number yet, ALY-39, so it is typed by the owner or at setup); without it the page tells a visitor to open the link from their chat, and the Share sheet says the number is missing.
- **Stock is told only when it is true and small.** "Only 3 left" shows when what is left is above none and no more than the shop's low-stock number; above that the page says nothing, because the exact count would tell a competitor the shop's stock. The checkout still says exactly what is left at the moment it matters. The cart check, which the page asks before payment, still says exactly what is left when more is asked for, because the checkout must; anyone with a link could probe stock that way, and closing it needs rate limits (ALY-116).
- **Sold-out items:** greyed or left out, the shop's choice (ALY-107's `sold_out_display`, set with its type and changed in the Catalog settings; grey to start). An item outside its hours is always listed, with the words for when it is back ("Ready from 5 pm", "Order before 2 pm for tomorrow"), because the customer should know.
- **The shop's type chooses the look** (ALY-107's `catalog` hints on the store page): the section's name is the line above the title and in the search box; `menu` is photo rows by category, `grid` two photos to a row, `list` compact rows without photos, `table` the compact table (also for a price group or the shop's own setting). The day of the order, a quick add on every row, "same as last time" and the SKU in the table are on the page for every type, with no switch. ALY-107's review sentences about the order page are checked against this page in the browser run (`layouts`).
- **Pack sizes are sold in whole packs** for pieces, kilos, hours and portions with a pack size above one (the stepper steps by the pack; the cart check refuses the rest with `not_pack_multiple`). A box or a pack is already the pack. *Open for the founder:* the plan did not say whether a pack size forces multiples or only informs.
- **Money in Arabic.** Qatar's consumer law (Law 8 of 2008, Article 17) requires prices in Arabic, shown clearly and prominently (Ministry of Commerce and Industry reminder, 14 Sep 2021); it names no digit style or abbreviation, and "prices start from" is treated as misleading, so a range writes both ends. The customer pages write `24 ر.ق` (the amount, then «ر.ق», Western digits) and English writes `QAR 24`, from one helper (`_customer/price.ts`); the API's Arabic sentences use the same form. Chosen because Qatari companies write it so online (Vodafone Qatar's Arabic site), it is ALYR's own rule, and it reads the same in a chat. Not the statute's text: the wording should be checked against the official legal database before launch. The `ar-QA` locale would give Arabic-Indic digits; one line in the helper changes it if the reviewer (ALY-66) prefers.
- **A released order says so.** The pay page knows `pending`, `paid` and `expired`; a link whose order was released says "This order was released", "Nothing was charged" and offers "Order again", which carries the customer's own link if the tab still has it (the order page keeps it for the tab; the pay page mints nothing). A Pay that is refused because the hold ran out becomes that state.
- **QR codes** are drawn in the browser by `qrcode-generator` 2.0.4 (MIT, no dependencies, loaded only by the Share sheet), error correction M, a four-module quiet zone, dark on light; a decode test reads each code back with `jsqr` (a development dependency). Reason: a hand-written encoder would have needed the same decode test and more code; this one is small, permissively licensed and widely used. Audit run (`pnpm audit --prod`).
- **Search** folds Arabic the way the workspace does, on the server (`items/text.py`) and, when everything is loaded, in the page (`_customer/fold.ts`); both pass the same cases (`specs/005-order-page-v2/fold-cases.json`).
- **Not built, by choice:** the shop's own logo on the page (the shop's name and monogram lead, as before); a share button for customers; the booking page's signed link (built in ALY-133, below); an item link in the "back in stock" message (ALY-106 sends the order page's link, now signed; the page can open on an item with `?item=`).

**As built (ALY-109, 18 Oct 2026; the Catalog in the weekly report, on the home screen and in the back office, `specs/007-catalog-reports/spec.md`).** Where the code fixed a detail this entry left open. None of it changes the decision.
- **The report section is a section like the others** (key `catalog`, between the orders and the bookings), so it is in the stored week, the workspace's report and the owners' email. It is **not in the WhatsApp card's caption**: that is the Agent's one line per product (D-038) and the Catalog is in no product. Whether the caption gets a Catalog line is a decision about the card, left open.
- **Six lines, each left out when it has nothing to say:** what sold out and for how long, how many customers asked for something sold out, what is low now, the best sellers by units and by money, and what did not sell. A section with no lines is left out of the report altogether (the engine's `render` skips it). A **sale is a line of an order that was not cancelled**, the same orders the Orders section counts, so a cancelled order and one taken off a credit account by ALY-128 are not sales. The lines have **no comparison with the week before** (they are lists, not one figure).
- **"How long sold out" is worked out, not recorded.** An item sells out three ways (switched off, a counted stock at nothing, a daily limit used up), and a daily limit starts again at the shop's day start with no event at all, so a log of "sold out" events could not close its own spells. `items/spells.py` reads the two logs that are never edited, the stock log (`balance_after`) and the activity record's switch flips. Only live items that are not "always available", only the time since an item went live, and a total under an hour is left out as a count being corrected. The one gap this found was closed: saving the switch with the item (`PUT /api/items/{id}` with `available`) now leaves the same `switched_on` / `switched_off` row as flipping it. A size's limit is today's, not as it was.
- **"Customers who asked for something sold out" is a new record,** `sold_out_asks`, once per customer, item and day (migration 0030), because nothing recorded it: `stock_watches` needs the customer's agreement and is written after the ask. It is written when a customer's cart check, refused order or "same as last time" meets a sold-out or switched-off item, and when the chat shows or is asked about one; never for staff, a draft, a price that moved or a closed schedule. A refused order is rolled back, so its asks are written afterwards in a transaction of their own, best effort.
- **The home cards ("Sold out now", "Low stock") are the Catalog list's own filter counts** (`listing.counts`), so a card is exactly the number of rows in the list it opens. They are declared with the module in `catalog.py` (a card may now name its own `count` and an `href`), returned by `/api/workspace/home`, and drawn on the ALYR Agent dashboard as a "Catalog" section (the `catalog` block of `GET /api/agent`). A card with nothing to show is a number and not a link. Tapping one opens `/app/catalog?show=sold_out` or `?show=low_stock`. Arabic: «نفدت الآن», «مخزون قليل» (the words of the list's own chips).
- **The back office's Usage view** (`/ops/usage`, `GET /api/admin/media/usage/history`): per business, items, photos, gigabytes, uploads and the change since last month; the total against R2's free 10 GB with the 80% state; month by month. Read only, **no price and no billing**: charging by usage waits for the founder and goes through the price list (D-032).
- **The workspace now remembers its language on the device.** Found in the browser run: every screen is a new page component, so a link inside the workspace (the new cards, or any row of Needs you now) sent an Arabic reader back to English. It is a per-device convenience in `localStorage`.

**As built (ALY-107, 18 Oct 2026; business-type templates, `specs/008-catalog-business-types/spec.md`).** Where the code fixed a detail this entry left open. None of it changes the decision; the first bullet settles the naming ALY-104 left to this package.
- **One setting decides whether anyone gets it: `catalog_for_new_shops` (`ALYR_CATALOG_FOR_NEW_SHOPS`, default off).** Off, onboarding of every type is exactly what it was before the Catalog (a test compares the modules of the eight old types, and that no sample, category or setting is written), and the three types that exist only for the Catalog are not offered. On, each type gets its catalog. It never switches anything on for a shop that exists; that, and flipping the setting, is the go-live sweep (ALY-113).
- **The section is named by the type of business**, in both languages: **Menu** («القائمة») for a restaurant and a bakery, **Products** («المنتجات») for a grocery, a fashion seller, a shop and the appointment businesses, **Price list** («قائمة الأسعار») for wholesale, and "Catalog" for a shop with no type of its own. The workspace's own screen that lists ALYR's suite keeps the word "products" except where the shop's section is "Products" too: there it is "ALYR products" («منتجات ALYR»), so two entries never share a name.
- **What a type starts with** (full table in the spec): how a new item runs out (a restaurant on or off; a bakery a number each day, ordered one day ahead before 18:00; a grocery, a fashion seller, a shop and a wholesaler counted), the low-stock number (3, 3, 10, 2, 5, 20), whether a sold-out item is greyed on the order page or left out (a grocery leaves it out), which of the two WhatsApp alerts are on, the order page's layout (hints for ALY-112), the starting categories with Arabic names, and which folded parts of the item form start open. The owner changes the sold-out look, the new-item rule and the two alerts in the Catalog's settings; the rest is the type's. A photo draft runs out the way the shop's new items do.
- **Samples are drafts the database will not let anyone sell** (`items_sample_is_draft`), marked "Sample", with prices called examples, drawn tiles instead of photos (nothing stored or downloaded), removable in one call. Saving one in the edit sheet, putting a photo on it or "Keep it as mine" makes it the owner's; nothing else can change one, and the WhatsApp commands and the chat never see them. Their prices are examples (as D-031's service prices are), not zero, so the screens look like a real shop; they can reach a customer only after the owner has saved the item and put it on sale.
- **The Catalog is optional for the appointment businesses** and is a single row on their go-live list. **Photos for the services themselves are not built:** a service belongs to the bookings module and has no photo (ALY-27's screens). **Wholesale gets the `orders` module as well as `catalog` when the setting is on** (decided 18 Oct, answering this package's open question): its customers order from the price list, so it has an order page in the table layout, price groups decide each customer's price, and a customer with a credit limit puts an order on their account (a test places one through the store API at the group price, and the limit holds). With the setting off wholesale is as before, without orders. The price drafted for it does not change: its inbox and payment links already counted as ALYR Chat beside ALYR Accounts. Travel and documents have no catalog at all.
- **Left open:** the Arabic of every sentence (ALY-66); the sentences of the review that describe the order page (a photo grid, a size picker, a pickup date, a link for every item) must be true of the finished page (ALY-112) before the setting is switched on.

**As built (ALY-110, 18 Oct 2026; the 30 scenarios, the demo shops and the phone-width pass, `specs/009-catalog-scenarios/spec.md`).** This package built no feature. None of it changes the decision.
- **Scenario coverage is a table, not a belief** (spec 009): each of the 30 scenarios names its tests, "browser run only" or "cannot be automated". 28 are proved by automated tests; 24 by a test for the server and a browser run for the page; 30 (a person with a real phone) cannot be automated.
- **A race test must prove the requests met.** The older scenario-1 test passed with the stock guard removed, because its requests never overlapped. The new concurrency tests hold one transaction open and record, from `pg_stat_activity`, a session blocked on the table under test (`tests/concurrency.py`: `hold_open`, `LockWatch`, `warm`). A test that did not see a block fails.
- **A stress test is part of CI** (`test_catalog_stress.py`, marker `stress`, 50 rounds, about 20 s; `ALYR_STRESS_ROUNDS`, `-m "not stress"`). After every round, stock is not negative, the log adds up to the stored number, nothing is oversold, no order is paid twice.
- **A gap the mutations found:** cancelling one order twice at once (the second cancel giving the stock back again) was caught by no test. Fixed with tests, not code: the code was right.
- **Demo shops** (`alyr.seed_catalog_demos`, `scripts/demo.sh shops`, `docs/demo.md`): seven, one per type that has a Catalog. They are made by the real services as the app role and then moved back in time, so the history cannot disagree with the rules. Photos are tiles drawn at run time (Pillow, already a dependency). The seeder refuses a non-local database and a slug or id that a real shop uses, and deletes only its own seven shops. The Catalog is on for those shops only; `ALYR_CATALOG_FOR_NEW_SHOPS` is not touched.
- **`seed_qirfa` kept the sale of a cancelled credit order.** It now writes the reversal through `ledger.reverse_sale`, the function `cancel_order` uses; `reverse_sale` takes an optional `at` for history written in the past (every real call leaves it out). A shop cancelled before the fix is repaired at the start of every reset.
- **The phone-width pass found and fixed** controls under 44 px, a shop name cut off in the top bar, clamped item names, a warning pill below 4.5:1, misaligned paired fields, English month and actor names in the Arabic UI, and (customer pages, dark mode) primary buttons at 1.2:1. A real screen reader and a real phone were not used.
- **Left open:** the WhatsApp simulator is wired to the Al Noor shop only, so the demo shops' WhatsApp flows cannot be shown live; the Arabic is still a draft (ALY-66); engine log reasons are English in the Arabic UI; prices show "QAR" in Arabic in the workspace.

**As built (ALY-133, 18 Oct 2026; the booking page's signed link, `specs/005-order-page-v2/spec.md`).** Where the code fixed the gap ALY-112 left open. None of it changes the decision.
- **A token says what it is for.** The signed token gained a purpose (order, booking) inside the signature: one token layout and one secret serve both pages, and a token made for one opens nothing on the other. The reason is the same as the reason for tokens at all. The contact's ID is readable inside any token, and a link is a capability, so a link should open only what it was sent to open: an order link that is forwarded, or screenshotted, must not let its holder book as that customer, and a booking link must not open the order page, where the same customer can order on their credit account. `links.mint` and `links.read` take the purpose as a required argument, so no page can read "any token"; the purpose is checked after the signature, so a forged token learns nothing from the answer. The layout is version 2; version 1 (ALY-112's, with no purpose) is refused as malformed rather than read as an order link, so links sent before this stop working (no real customer had one). *Not chosen:* a second secret for booking (two things to rotate, and the purpose inside one signature does the same job), and a header of its own (the header keeps the order page's name, `X-Order-Link`, and carries either kind).
- **A bare contact ID identifies no one on any customer page.** The booking page's `?c=` and `contact_id` are gone: `GET /api/book/{slug}` reads the token (header, or `?t=` for a tool) and answers who the customer is and whether the link was good, expired or not valid; `POST /api/book/{slug}` takes `token` and books for the customer in it and nobody else (a `contact_id` in the body is ignored). The old `?c=` link, an edited or foreign token and an order link all give the same page. The audit of every public route that reads something the caller controls found the booking page and nothing else that identified a customer: the order page was signed in ALY-112, the WhatsApp webhook is signed by Meta, the simulator exists only on a developer machine, a booking's cancel button is checked to be the sender's own, and the staff routes sit behind a session.
- **A public booking link is a place, not a person.** `/b/<shop>` shows the services and the free times to anyone and cannot book; with the shop's WhatsApp number on record it offers "Message the shop on WhatsApp", with the word the chat answers, to get a link of their own. A booking link is sent in one place only, the chat's reply to "book"; confirmations and reminders are plain notices with no link, and the workspace has no "copy booking link". Anything that adds one must use `links.booking_url`.
- **The pay and tracking pages keep their IDs, and say why.** A payment's and an order's ID are random version-4 UUIDs (122 bits), not derived from anything, and open exactly one payment or one order; holding one gives that one page and the other's ID, and does not give the customer's ID, phone number, surname, balance, another order or another shop's page. They are capability links like the signed ones, without an expiry. Two small changes came out of the audit: both answers are `Cache-Control: private, no-store`, and the pay page shows the payer's first name instead of the full name (`docs/hygiene.md`: public links show first names). The reasoning is written in the routes' own comments and in `test_customer_page_ids.py`.
- **A link that does not work is a page, not an error.** An expired or invalid booking link gives a calm page in the customer's language that says so and says to ask the shop for a new one, with nothing to book with; a link that runs out while the page is open turns into the same page. The page opens in the customer's own language (their link says who they are), else `?lang=`, else the phone's, and sends no referrer (the token is in the address).
- **Found, not changed:** the booking page's prices and a confirmed booking's service name are English on the Arabic page (they come from the API unchanged; D-039's Arabic money rule was applied to the order page only); the confirm button on a public link is disabled with its reason at the top of the page.
- **Left open:** one customer's link, booking or order, cannot be ended on its own; the 60-day life (`ALYR_LINK_DAYS`) is shared, and a booking link is worth less than an order link, so a shorter life for it is the founder's to choose; the Arabic of the new words is a draft until ALY-66; rate limits on the public pages are ALY-116.

**As built (ALY-113 part 1, 18 Oct 2026; the Catalog is switched on).** The founder decided on 18 Oct to switch the Catalog on; real users do not exist yet (the company is not registered), so this is a capability demo and nothing here was published. Only code, defaults, a data migration and tests changed; the site wording, hosting, templates and the Arabic review of ALY-113 remain.
- **On for new shops.** `catalog_for_new_shops` (`ALYR_CATALOG_FOR_NEW_SHOPS`) now defaults to true, so onboarding gives each business type its catalog (travel and documents get none) and offers the three types that exist for it. The setting stays: false creates new shops exactly as before the Catalog (tests run both). A business the back office creates also gets the plain Catalog while the setting is on.
- **On for the shops that exist.** Migration 0032 adds the `catalog` module to every existing business except travel and documents, and the `orders` module to a wholesaler (its catalog needs it, ALY-107). It writes nothing else (no setting, category or sample), never touches a module row that already exists (a shop the back office switched off stays off), ignores a row with no modules at all, and can be run again. It was tested on a database built up to 0031 with data in it, as a superuser owner and as an owner that does not bypass row-level security, and on a scratch copy with the demo shops. **The back office can switch the Catalog off or on for one business:** `POST /api/admin/businesses/{id}/modules/catalog` (`{"enabled": false}`), through `admin_set_module`, audited as `module.off` / `module.on`; nothing is deleted and the screens and pages come back when it is switched on again. No screen in the back office for it yet.
- **The review is true.** Each onboarding sentence was proved in headless Edge on the finished order page and workspace for every type, in English and Arabic (`scripts/golive-truth-check.mjs`). Three were not true and are fixed: the fashion line promised a photo for each size or colour (the API has it, no screen or page does; the sentence now says stock only); the alert lines said ALYR messages "your managers" when a new shop has no staff numbers (they now say where to add them, in the settings under Staff on WhatsApp); the fashion link line did not say a customer who opens it is sent to the shop's WhatsApp only once the number is typed in the settings (it now does). Smaller: the grocery list's "plus and minus on each row" is a plus until something is added; a SKU is optional, so the lines say "can have"; a price group is something the owner adds and puts customers in.
- **Nothing says coming.** ALYR Payroll is out of the line-up (`catalog.py`; D-035 and D-037's "coming" entry is superseded as D-039 said): it comes back with its module on the day it works, and the "coming" product state is gone. Also removed from the workspace and onboarding: the locked "take a deposit" and "more than one customer at the same time ... coming soon" rows (onboarding now says one booking at a time, which is true), "for deposits" on the payment-account row, "for now" on the sign-up closed message, "a gateway replaces this before launch" on the test pay page, and "not available yet" on the payment-provider connection (it says "Set up with ALYR", which is how it works). A test (`test_no_unfinished_wording.py`) fails when such wording returns in the API's strings, the product pages' words or the migrations' strings, in both languages; the public site is left to the founder.
- **Settings changes are on the record.** Changing whether agents may edit items, the low-stock number, the order page's WhatsApp number, how long stock is held, the day start, the wholesale table, how sold-out items look, how a new item runs out, the two alerts, the categories, a staff number (added, changed, removed) or a price group (added, renamed, removed) writes a line to `activity` with who made it (`subject = 'catalog'`, `modules/items/changes.py`): what changed, from and to, never a phone number; a save that changes nothing writes nothing; owners and admins read it at `GET /api/items/settings/activity`. No screen shows it yet.
- **Left open:** the pay page is still a test page (no gateway until the company is registered); the six Catalog templates are written and not submitted to Meta, so alerts and "tell me when back" reach a person only inside the 24-hour window until they are approved; a size or colour has no photo of its own on any screen; the Arabic of the changed sentences is a draft until ALY-66.

**As built (ALY-148, 19 Oct 2026; the feature engine, `specs/012-feature-engine/spec.md`; first pull request).** The founder asked for one complete Catalog that is category-agnostic: a business's setup is a configuration (features, wording, layout), changeable at any time, so a new kind of client is served by configuring, not by writing code. None of it changes D-039's decision; it makes the Catalog's per-type behaviour data instead of code.
- **One registry, one table.** `alyr/capabilities.py` lists every feature once (key, English and Arabic name, what it is for, what it changes, group, where it acts, what it needs, its default, an optional value). `shop_features` (migration 0035, row-level security forced) holds what each shop has chosen, with who set it (`template` or `owner`). `modules/items/features.py` resolves "is this on for this shop?" for every consumer: the shop's row, else its template's value, else the registry's default, and never on when something it needs is off. **A shop with no row for a feature gets its template's value, so adding a feature needs no migration.** Owners read "features"; the word "capability" is code only.
- **Core is not a switch.** Names in two languages, photos, price, the stock log, categories, SKU and import and export are always on and listed as "Always included".
- **Extension points are hidden, not announced.** Decimal quantities, cost and margin, discounts, delivery fees, bundles, suppliers, barcodes, batches and expiry, and serial numbers are registered as `built=False`: no words, no API answer, no screen, no template can carry one, and nothing can switch one on. A test fails if one gains text. This keeps the "no coming soon" rule and leaves the places other builders add them.
- **Off hides and stops; it never deletes.** An owner switching a feature off hides its part of the screens and stops it applying to new items; what exists keeps working and stays visible where an item uses it. The API refuses new use with `feature_off` (the item form's parts, a way of running out, a lead time, a price group). Files drop the columns of a feature that is off unless an item still uses it; an uploaded column of one is noted and left out.
- **Templates are one mechanism, built-ins are in code.** The ten business types with a catalog, and a plain "Any other business", are built-in templates (`shop_templates.py`) made from `presets_catalog.py`. A shop of a type behaves exactly as before: `tests/test_feature_engine_identical.py` compares a shop of each of the eleven types, made through onboarding, with a golden file captured from the code before the work (navigation, cards, setup, settings, what the page is told, what the item form accepts, the files' columns, the review). Reason for code, not rows, for the built-ins: they ship with the program, their words are reviewed in `presets_catalog.py` (ALY-66), and a row could drift from the proof.
- **The four unread layout flags.** `pickup_date`, `quick_quantity`, `same_as_last` and `show_sku` were declared per type from ALY-107 and never read; the order page always offered all four. "No shop behaves differently by default" outranks "declared per type", so every type starts with all four on and the declared per-type values (grocery without "same as last time", restaurant without quick quantity and the rest) were removed rather than made real, which would have taken features away from shops that had them. They are now real features a shop turns off (the pickup day is not asked, a row opens the item, no "same as last time", no code). `report_lines` was removed for the same reason; the report's lines follow the features.
- **Found by the proof test.** The first version tied an item's own low-stock number to the low-stock *alert*; the golden comparison showed a restaurant (no low-stock alert) would have lost the field. The number follows the way of running out, not the alert.
- **The old settings columns are inert.** `shop_settings.alert_low_stock`, `alert_sold_out` and `sold_out_display` are no longer read or written (the migration copied them); they stay so an old build still starts. How a new item runs out and the low-stock number stay settings.
- **Merged with ALY-136 (item codes, Order on WhatsApp, 19 Oct).** Both sides kept. The item code is governed by the existing `show_sku` feature (its key and default unchanged; its words now say the item code, and it also covers the code line on the WhatsApp card), and **Order on WhatsApp** is a new feature `order_on_whatsapp` (on for every type, so nothing changes by default; off tells the page there is no number). `whatsapp_mode` stays the shop's own setting. The proof golden was captured again at `ec1a92b` and differs from the first capture in three places only: `settings.whatsapp_mode`, `store_settings.whatsapp_mode` and the export's read-only "Item code (ALYR)" column.
- **Chosen for the order page.** The section's name and the layout style the owner picks are stored on `shop_settings` (empty means the template's, each language on its own) and used by the navigation, the Catalog's title and the customer's page.

**As built (ALY-148, second pull request; custom fields, changing a type, templates in the back office; migrations 0036 and 0037).**
- **A shop's own fields are data on the row, defined in a table.** `custom_fields` (forced row-level security) holds the definition (a key that never changes, names in both languages, a kind, whether it is on the item or on each size, who sees it, searched, needed, an order, archived or not); the values are a `custom jsonb` column on `items` and `item_variants`, keyed by the field's key. Reason for a column and not a table of values: the value is read with the row it belongs to by the list, the order page and the files, is copied to an order line as it is, takes that row's row-level security and stays queryable. The kind is checked in the application against the definition. A field is **archived, never deleted**; its values stay. Kind and place are fixed once made. At most 20 active fields and 30 choices. A name that is already a column of the files is refused. Each order line keeps a snapshot of the fields the customer saw (`order_items.custom`), so an order never changes when a field is renamed.
- **Every consumer follows a field**: the item form ("More details", and a box in each size), the list's search, the customer's page and search for the fields an owner shows, the export, the template file and the import (a column per field, every value checked, undo restores, a required one left empty makes a draft with a note). With `custom_fields` off, nothing is shown or required and no value can be added to an item that has none.
- **Templates made in the back office are rows; ALYR's own stay in code.** `business_templates` is a global table every shop may read and only the back office writes (`is_back_office()`), with forced row-level security. A template made there holds what a built-in holds (features, wording, layout, how an item runs out, categories, starter fields), is validated like the Features screen (a feature that needs another cannot be on without it), is never given a built-in's key, and is archived rather than deleted (archived: not offered to anyone new, shops that use it keep working). Making one starts from a copy of the closest. Each change is on the audit record. Reason built-ins stay in code: unchanged from above.
- **Changing a type only adds, and is previewed.** An owner or admin sees what another template would switch on and add (categories, fields, the section's name and layout), what stays off because they turned it off, and applies exactly what was read (the preview's hash must come with the apply). Nothing is switched off or removed; what the owner set stays as set; items, prices, stock and orders are untouched. The owner's change moves the shop's template (`shop_settings.template_key`), **not `tenants.business_type`** (that decides onboarding steps and the price list); the back office may move both. Owners may choose ALYR's types that have a catalog and the made templates marked "owners may switch to it".
- **Starter fields per type**, none required, so adding an item is as it was. Seeding at a shop's start is not on the activity record; a later change of type is (`template_applied`).
- **Not done, on purpose:** the back office is English only (as the rest of it is); a self-serve sign-up (`/start`) starts from a type, not a made template; import columns are gated per feature coarsely (a column of a feature that is off is left out, with a note); the Settings sheet still shows the old alert and sold-out controls beside the Features screen (the same switches).

**As built (ALY-136, 19 Oct 2026; the Catalog as a support layer: item codes, "Order on WhatsApp", codes pasted into the chat, `specs/010-order-by-code/spec.md`).** The founder's model, 18 Oct: a shop shares its inventory page, the customer browses it and gives the chat an identifier (the link, a short code or the name), the chat answers with the product card and asks them to confirm, and the order flow starts. It works when the shop's number runs on ALYR and when the shop keeps its own number. None of it changes the decision above.
- **Every item has a code**: a number from 101 per shop, in the order items were made, set by the database (a trigger and a counter row, so two items made at once take turns), never changed, never given again, none for an example until the owner keeps it. Not the SKU. Migration 0033 numbered the existing items and, in its first version, numbered every shop's items together when run by a superuser owner (the migration test caught it; every statement now names the shop).
- **The chat reads** an item link, a category link, a code in any of the forms people write (`214`, `#214`, `code 214`, «رقم ٢١٤», several with quantities, a size in brackets), a SKU typed exactly, or a name. **A token with letters and digits (`OUD-12`) is a SKU and never a name**, so it can no longer find an unrelated item with "oud" in its name; a name must fit in every word, numbers included. A card with Confirm and Change comes back (one summary and one Confirm for several items), Confirm fills a draft with a live total, Place order uses `create_order` unchanged (stock, holds, credit account, pay link). Price and stock are read again at Confirm and at Place order and any change is said. Unreadable messages and "talk to a person" go to the team inbox with a polite reply; too many unknown codes hand the sender to a person; the draft and the shop's drafts are capped. State: `chat_carts` (RLS, expiring).
- **"Order on WhatsApp"** (page): a visitor with no link of their own can pick items when the shop has typed its number, and the bar, the list, the item sheet and the review of an ordering customer open `wa.me/<number>?text=` with the order typed. Two shapes, chosen in Catalog settings ("How customers order", `shop_settings.whatsapp_mode`): a readable order (lines, total, name) for a shop that answers itself, **the default** (`link`; the coordinator's call at review: it is the mode recommended, and no real shop has a connected number yet, so a customer's message is something a person reads, not bare codes); codes only, under 140 characters, for a number connected to ALYR (`chat`, always selectable). The chat reads the second back; the first is for a person. The demo shops and the Al Noor demo shop (the simulator's lines are ALYR's) are set to `chat` explicitly.
- **Deviations from the brief, deliberately:** a name that fits several items is one list to choose from (not several cards), and a single item is one card; an item with required extras sends the customer its page (the chat does not ask extras one by one); the "shop prefix" for a shared number is not built (a number is one shop's here); the copy of link-only orders in the team inbox is not built (the visitor has no contact).
- **Left open:** Instagram's in-app browser and a real phone were not tried; the Arabic is a draft until ALY-66; the mode is the shop's own choice; a shop that gets its number connected (Embedded Signup, ALY-39) should switch to `chat`.

**As built (ALY-149, 19 Oct 2026; decimal and weight quantities, the first feature pack, `specs/013-decimal-quantities/spec.md`; first pull request: storage, the stock engine, the checkout, the API and the files).** Quantities were whole numbers everywhere and the unit `kg` was a label, so a customer could not order 0.5 kg of dates or 250 ml of oud and a shop could not hold 12.5 kg. The founder's rule for packs: one core system, everything specific to a trade a switchable feature, a shop that does not use it unchanged. None of it changes D-039's decision.
- **A quantity is an exact decimal with three places.** `numeric(14,3)` in PostgreSQL (migration 0043, tested on a database built to the migration before it with orders, holds and a stock log, as a superuser owner and as one that does not bypass row-level security), an `int` when whole and a `Decimal` otherwise in Python, a JSON number on the wire (a string is accepted too), thousandths as whole integers in the web. **Never a float:** a float given to a `numeric` parameter raises, and the web never adds, compares or multiplies two quantities with `+`, `<` or `*`. *Reason for the Python shape:* the database connection reads every `numeric` as an `int` when it is whole (`db.py`, `qty.decode_numeric`), so stock `3` is the `3` it always was and code written for whole numbers keeps working; only a fraction needs to know it is one. *Reason for installing a JSON rule:* FastAPI writes a `Decimal` as text in a route that returns a `dict`, and Starlette cannot write one at all in an error answer, so `qty.install_json` makes every answer (and every refusal's `detail`) write a quantity as a number.
- **One rounding rule.** A line is the price of one times its quantity, rounded half up to a whole dirham, once per line; an order is the sum of its rounded lines (`qty.line_total`; the web's `lineTotal` is the same rule in thousandths, and both are tested against one table, `specs/013-decimal-quantities/rounding.json`). It is the Documents engine's rule (`modules/documents/money.py`), so an order and the invoice made from it agree to the dirham. Three halves of a dirham are three dirhams, not two.
- **The step and the smallest order are the item's `pack_size` and `min_order`.** No new column: both became decimals (`min_order` is now "above zero"), and the rule is one function, `qty.check_lots`. A kilo with no step is sold in whole kilos, as it always was; an owner opts an item into fractions by giving it a step such as 0.25. Only a measure (kg, g, litre, ml, metre, tola) may hold a fraction: the database refuses one on a counted unit in an item's step and smallest order and in an order line (check constraints) and in a size's stock, daily limit and day's allowance (a trigger that looks the item up only when a fraction is written).
- **The feature `decimal_quantity` ("Sold by weight or volume") is off for every shop that exists** (migration 0043 writes an OFF row for each) and on for a new grocery or bakery. *Reason:* the founder's rule that existing shops behave identically; a template's value would have switched it on for an existing grocery's form. A perfume or oud shop is "Shop & retail" and switches it on in Features. Off hides and stops, never deletes (the new units and a fractional step are refused for a new use with `feature_off`; what exists keeps working). The golden comparison of the eleven types (`tests/test_feature_engine_identical.py`) did not need regenerating.
- **The unit is written beside a quantity only when the item is sold in fractions** (`quantity.show_unit`): "0.5 kg x Medjool dates", and "1 kg" for the same item; a kilo item sold in whole numbers still reads "3 x Rice". An order line keeps its unit and whether it was shown (`order_items.unit`, `unit_shown`; older lines read as they did). *Reason:* an existing item whose unit is `kg` must read exactly as before.
- **Found by the tests, fixed here:** the Documents engine read `numeric(12,3)` as a `Decimal` and the new connection codec gave it an `int` (its hash and its PDF would have changed; it now reads `Decimal(...)`); a pack size up to 100,000 had no service check and the first version of the new one refused it; a thousands comma in a quantity ("1,2,3") was read as 123.
- **Merged with the pricing pack (ALY-150).** Its arithmetic (`orders/totals.py`) already read a quantity as an `int` or a `Decimal` and rounded half up once per line, the same rule as `qty.line_total`, so a discount, a delivery threshold and a margin on 0.333 kg agree with the page to the dirham (`tests/test_decimal_pricing.py`). Two SQL sums did not round per line and now do: the margin's revenue in `items/costs.py` and the weekly report's in `items/report.py` (`sum(round(price * quantity) - discount)`). An order line keeps its unit and its discount side by side (`order_items.unit`, `order_items.discount`).
- **Part 2 (screens and chat).** The web does no floating-point arithmetic on a quantity or an amount: `_customer/qty.ts` reads typed text, counts in thousandths and rounds a line with the same rule as `qty.line_total`, tested against `rounding.json` and against `messages.json`, the messages the order page writes for a fraction that the chat's reader must read the same way. The quick amounts and the typed amount appear only for an item whose unit is shown (`quantity.show_unit`, which is true for a measure sold in fractions and for g, litre, ml, metre and tola whatever the step); a quantity beside a unit reads number first in Arabic too (`dir="auto"`, not `ltr`). The chat reads a decimal after an item code in English and Arabic numerals and with `.`, `,` or `٫`; a stock command takes decimals and its undo puts back exactly what it took. Found in the browser: an Arabic hint wrote the English unit (`kg`), the new quick-amount strip reused the category chips' class and got their sticky bar, a price said "per" with no unit for a kilo sold whole, and a review stepper was 40 px wide (now 44).
- **Not done:** the weekly report's "best sellers by units" adds quantities of different units together; a gold price that moves each day is a pricing rule (the pricing builder's work) and nothing converts a tola to grams; barcodes and scales; the Arabic is a draft until ALY-66.

**As built (ALY-150, 19 Oct 2026; the pricing pack: discounts and coupon codes, delivery and pickup, cost price and margin, `specs/014-pricing-pack/spec.md`).** The audit of 18 Oct found the gaps: only a dated sale price and customer-group prices; no coupon codes or cart discounts; an order carried `fulfil_on` and `table_label` and no delivery; items had no cost, so no margin. The founder's rule holds: one core system, everything specific to a kind of business is a switchable feature he turns on for a client, owners never see the word "capability". The registry's old extension points `discounts`, `delivery_fees` and `cost_margin` are built as **"Discounts and coupon codes", "Delivery and pickup" and "Cost price and margin"**, **off by default for every shop and every template**, so no existing shop behaves differently (`tests/test_feature_engine_identical.py` and its golden file are unchanged). Three pull requests that stand on each other (migrations 0040, 0041, 0042; no new dependency; no new template).
- **Money.** Whole minor units (dirhams) in `bigint`, as everywhere in ALYR (the brief asked for "numeric in SQL" for money; the whole database holds money as integer minor units, which is exact and is what every report and payment already reads); a percentage is `numeric(6,3)` and `Decimal`; a float is refused (`totals.line_total`). **One rounding rule:** a percentage is worked out once per rule on the amount it applies to and rounded half up to a dirham; the whole discount is shared among the lines by largest remainder, so the lines add up exactly. A line's price is `round_half_up(quantity x price)`, so spec 013's decimal quantities change one function.
- **Order of things.** The Catalog decides an item's price (a customer group's price replaces a sale price, spec 003; the brief wrote "the better of the two", which would change what shops charge today, so the merged rule stays and this says so); discounts come off the goods one rule after another on what is left; delivery is added and never discounted; `total = subtotal - discounts + fee`, kept by a database check. **The goods never go below QAR 1.** What is shown is what is charged: one function (`orders/totals.py`) prices the review, the chat's draft and the order, the page sends `expected_total`, and an order that comes to something else is refused with the new figures.
- **Coupons.** Percentage, amount or "buy N get M free"; whole order or chosen items and categories; minimum order (on the goods before the discount); total and per-customer limits; dates; a price group; stackable or not. Two applied rules must both be stackable, else the one taking most off wins. Automatic discounts need no code. Uses are claimed by a conditional update inside the order's transaction (`uses < usage_limit`), so a limited code cannot be over-used (the table also checks `uses <= usage_limit`); cancelling an order, however it is cancelled, gives the use back once. What an order was given is a snapshot (`order_discounts`); editing a rule never rewrites an order. Orders of one shop are numbered one at a time behind an advisory lock, so two orders for the last use also queue there; the conditional update is proved on its own, without that lock.
- **Delivery.** Pickup on or off, delivery on or off, zones (fee, free-over, minimum, days, cut-off), a flat fee that is the whole delivery with no zones and "Other areas" with some. No maps, no geocoding, no dispatch: a zone chosen from a list and an address in words. Free-over and the minimum are judged on the goods after discounts. The fee is its own line, kept on the order with the zone's name as it was. Chat: "Pickup or delivery?" with buttons, then a list of areas, then the address. The approved order template carries only the total, so the plain confirmation (inside the 24-hour window) is the one that lists the fee.
- **Cost.** Costs live in tables of their own (`item_costs`, `item_cost_history`, `order_item_costs`), not in `items`, sizes or order lines, so no existing reader can show one by accident; the owner-only routes answer 403 to agents whatever the switch; the export, template and import carry the column only for owners and admins of a shop that keeps costs; the report goes to owners and admins. `tests/test_cost_leaks.py` walks 35 places an agent can read, the files, the chat and every message the shop sent. A price under the cost is a warning, never a block. Orders keep the unit cost at the time; extras are not counted in a margin (their cost is not kept).
- **A shop needs the Catalog's order page.** The three features act only where the `catalog` module is on; a shop with the older page (orders without the Catalog) is given none, so the page never shows a different total from the one charged.
- **Also changed:** documents made from an order (ALY-139) carry each line's discount and a delivery line; the demo reset clears the new tables; the Features screen's counts say how many discounts, areas and costs a shop has.
- **Left open for the founder:** whether a group price should instead give way to a lower sale price (today it replaces it); the Arabic is a draft until ALY-66; nothing was tried on a real phone; "buy N get M" works per line only; the cost of priced extras.

## D-040 · ALYR's look is Carbon and Volt, and its values live in one token file
**Date** 17 Oct 2026 · **Status** Accepted (founder, 17 Oct: Carbon and Volt is the brand, ALY-61) · Linear ALY-61, ALY-126 · Replaces the open question in D-025

**The decision.**
- **Carbon and Volt is ALYR's brand.** The design system v1.0 look stays: uppercase ALYR, the Command Fold logo with its redrawn R, Carbon, Volt, Paper, Instrument Sans, IBM Plex Sans Arabic and IBM Plex Mono, the 45° cut. **The playbook's visual identity is retired:** cobalt blue, a colour per product, lowercase "alyr", the rounded "a" mark, Bricolage Grotesque and Geist. The playbook's positioning, voice and content plan still apply (D-025's left column).
- **One source for every value.** `design/tokens.json` (DTCG-style, `design/README.md`) holds every colour in light and dark, the faces, the type scales, spacing, radii, rules, the cut, shadows, motion, breakpoints, z-index and focus. `scripts/tokens-build.mjs` generates the CSS custom properties, a TypeScript module and a Python module from it; nothing else defines a colour or a font. `scripts/design-check.mjs` fails CI on a hard-coded hex colour or font name in site, product or renderer code, with a short list of exceptions in `design/allow.json`.
- **The semantic names are the API**: canvas, surface, text, text-muted, line, volt, on-volt, band and the rest. Pages and screens use those, never a primitive.
- **The product screens use the same tokens and follow the public site's theme switch** (`data-theme`, stored as `alyr-theme`), as briefed for ALY-126. With it, three visible changes to the workspace, onboarding and customer pages: the canvas is Paper (was #eceee9 in light), the dark surfaces are the site's (#0e1012, #15171a, #1b1e22 instead of #0a0b0d, #131518, #1a1d21), and type sizes sit on one scale (11, 12, 13, 14, 15, 16, 18, 20, 24, 28, 36, 56 px; half pixels rounded up).
- **Not changed:** the public site, the report card and the social cards look exactly as before (pixel and byte comparisons in `docs/design-system/01-tokens-log.md`). The logo's master files stay on the design-system branch until ALY-124 moves them.

**Why.** The values had been copied by hand into eleven places, with one name meaning two colours (`--canvas`), two curves under one name (`--ease`), three focus styles and thirteen near-blacks where the brand names three (`docs/design-system/00-audit.md`). The design skills (ALY-126) need one file to read, and a check that keeps it true.

**Still open, for the founder.** Whether product buttons take the 45° notch (the workspace's four button systems are the next step); the Arabic spelling of the name.

---

## D-042 · Documents: one engine for receipts, invoices, quotes and the rest
**Date** 19 Oct 2026 · **Status** Accepted (founder, 19 Oct, in chat: build it; free now and metered later like the Catalog; bilingual by default with Arabic first for consumer sales; shops' documents first, ALYR's own client invoices later on the same engine) · Linear ALY-137, ALY-138 · Spec `specs/011-documents-engine/spec.md` · Does not change D-008 (e-invoicing stays parked). (The number: D-040 is the design system and another open pull request, ALY-130, also wrote D-040 before that merged; D-041 is left for whichever renumbers.)

**Where we were.** A shop could not hand a customer anything with a number on it. ALYR's orders, bookings and credit ledger know what was sold and paid, and nothing turns that into a receipt or an invoice. The plan has an invoice for ALYR's own clients (`docs/internal-tool.md`) and a customer who asks a Qatari shop for an invoice expects Arabic on it.

**The decision.**
- **One engine, three ways in and two ways out.** Documents (receipt, invoice, quote, delivery note, statement, credit note, deposit receipt, proforma) come from ALYR's own orders and bookings, typed by hand, or sent by another system; they leave as a link, a PDF to send or print, or an export. Package 1 (this one) is the engine; the ways in and out are later packages.
- **Gapless numbers per shop, kind and series**, taken under a row lock in the issuing transaction, so a failed issue gives its number back. With an optional prefix and a yearly restart.
- **Branches and cash rounding** (added to the issue on 19 Oct). A shop's places each have their own series (the kind's prefix plus the branch's code, `INV-0042` and `INVLUS-0007`) and may put their own address and phone on the paper. A shop may round the cash total to the nearest 5, 10, 25, 50 or 100 minor units; the difference is a line of its own on the paper, never hidden in a price. A currency is per document (QAR by default; display only, no conversion). The paper of a shop with no CR number says ALYR gives no tax advice.
- **Issued paper cannot change.** The database refuses (a trigger the application role cannot disable), not the application. The only thing that happens to an issued document is that a credit note covering all of it voids it; nothing is deleted. The content is hashed (SHA-256 of canonical JSON) so any change is detectable and a later e-invoicing serializer has a clean, sequential, verifiable record (D-008).
- **Seller and customer are copied onto the document at issue**, with every line. A later change to a price, a customer or the shop's registration number never rewrites a paper someone holds.
- **Arabic is on every consumer document**, Arabic first by default; it cannot be switched off for a consumer (refused when settings are saved, when a draft is made and when it is issued). A business document may be English only. Formal Modern Standard Arabic; Western digits; «ر.ق» after the amount. The wording is a draft until a native review (ALY-66).
- **A shop with no commercial registration number issues receipts, not invoices**, and each says it is not a tax invoice. "Tax invoice" is used only for an invoice that carries tax and a tax number; tax is in the model and off by default (Qatar has no VAT today).
- **The PDF is drawn by fpdf2 with HarfBuzz and kept in the database**, not in R2. Chosen after trying WeasyPrint, reportlab with a shaping layer and (on paper) headless Chromium: the only one that is right on Arabic and installs from wheels, so CI and the image stay as they are. The brand's own fonts, embedded, nothing fetched while drawing, the same bytes for the same input.
- **Free now, metered later, like the Catalog.** The module `documents` is in `catalog.py` and off for every shop; it is in no product and no starting setup, and has no screen, until packages 2 and 3 (the sales hooks and the workspace screens) are built. The back office can switch it on for one shop to try it. No "coming" wording anywhere. The table already has what a meter needs (shop, kind, date of issue); no charge and no meter is built, and none is charged without the founder's decision through the price list and per-client quote of D-032.
- **Roles follow the Catalog's.** Owners and admins do everything. Agents make drafts and see their own; they may issue only when the shop has allowed it (off to start) and only their own drafts; they never see the shop's takings or change settings, numbering or credit notes.

**What it changes in earlier decisions.** Nothing is overruled. `docs/data-residency.md` already said R2 is for public photos and never documents; this keeps to it, which is why the PDF is in the database. D-039's rule that nothing "coming" is shown to an owner or customer applies.

**Rejected.**
- *The PDF in R2.* It would put customers' names and phone numbers outside Qatar (hard rule 2), and the number, PDF and hash could not commit together.
- *WeasyPrint.* Slightly better diacritics and CSS tables, but it needs Pango on the machine: an `apt-get` step in CI and in the image, for a difference nobody sees on paper.
- *A Postgres SEQUENCE for the number.* It does not roll back, so a failed issue would leave a hole.
- *Renumbering or editing an issued document to correct it.* A correction is a credit note and a new document.
- *Calling every sale an invoice.* A shop with no registration number cannot issue one; it issues a receipt.

**Not confirmed (flagged in the spec).** The exact wording of the ministry's Arabic-invoice circular (Arabic as the *main* language, or in addition); the record retention period (ten years is a secondary source, ALY-51); whether an unregistered seller may issue an invoice at all. Until the lawyer answers: Arabic cannot be switched off, a consumer document that leads in English is allowed and warned about, and nothing issued is ever deleted.

**Revisit when.** The lawyer answers (ALY-51); the General Tax Authority publishes the e-invoicing specification (D-008); volume makes the documents too heavy for the database (then a Qatar object store behind `core/storage.py`); a connected POS issues in bursts (draw before the lock); a country pack needs tax-inclusive prices.

## D-043 · How ALYR introduces itself
**Date** 19 Oct 2026 · **Status** Accepted (founder, 19 Oct, in conversation) · Source: `docs/company/introduction.md`

**Decision.**
- ALYR introduces itself to every owner-run business in Qatar, with no single target sector. Every lead records its sector, so the sales tool shows which sectors buy fastest.
- The brand speaks alone: no founder name or photo on the site, deck or profiles, and people on visits are "the ALYR team".
- The stated ambition is Qatar first, then the GCC.
- The commercial registration is submitted and waiting; until it is issued, D-034's limits hold (no signing, no money, no public prices).

**What the founder was told before choosing.**
- A single first sector would teach faster; recording the sector on every lead gets most of that benefit while still going to everyone.
- A visible founder builds trust faster in Qatar. With the brand alone, trust comes from checkable signals instead: ALYR's own WhatsApp number, the registration number and address, the visit kit, the money-back first month, then case studies.

**What it changes.** `docs/company/introduction.md` is the one source for the company story, the lines in English and Arabic, the answers to an owner's questions, what we never say, and the plan to win clients. The site, the deck, the leave-behind and every profile take their words from it.
**As built (ALY-139, 19 to 20 Oct 2026; package 2: receipts and invoices from sales, payments by hand, delivery; `specs/013-documents-sales/spec.md`).** Where the code settled what the issue left open. None of it changes the decision.
- **Sales make documents through one door, behind a savepoint, with a key.** `modules/documents/sales.py`: a receipt when an order is paid (the payment link's report), an invoice when an order goes on a customer's credit account, a receipt for a payment on a credit account (`ledger.add_entry` is the one door, so staff in the chat and the payment link both come through it), and a credit note when an order that has a receipt or invoice is cancelled (`orders.service.cancel_order`, in its own transaction). Each is issued with a key made of what it is for, so an event that fires twice or at the same moment finds the document that is there; each runs behind a savepoint so a document that cannot be made (no CR number for an invoice, the PDF engine down) skips itself with a reason on the activity record and the sale goes on. A shop without the module pays one `select`, and nothing else. *Chosen over* a hook in the payment webhook (the payment link has no webhook yet; the ledger and the order service are the doors that exist) and over a background reconciliation job (it would issue documents later than the sale and could not share its transaction).
- **A document is the shop's, whoever pressed the button.** The documents of a sale are issued as the shop, with the person's name on the paper (`issued_by`): an agent the shop lets record payments may issue the receipt that goes with one without being allowed to issue documents. Automatic ones say "ALYR".
- **Payments written by hand are their own append-only record** (`manual_payments`), not a change to the order or the ledger alone: it holds who, when, how, the reference and the key, a trigger refuses any change to it (the receipt it produced is the one thing written later), and the receipt is a function of the row, so a payment recorded without a receipt can have one made afterwards. `receipt` and `send` can be said per request; the shop's three "auto" switches decide the rest. Bookings have no payment step, so a booking is paid only this way: a part-payment makes a deposit receipt, the payment that completes it a receipt that lists every payment.
- **Delivery state is read, not copied.** A WhatsApp delivery reads its `messages` row (queued, sent, delivered, failed, blocked), which Meta's reports already keep true; an email keeps its own. The owner sees one word per document (`none`, `queued`, `sent`, `delivered`, `not_delivered`). One automatic delivery per document and channel is a unique index; staff can send again as often as they like and each press is on the record. *Chosen over* storing a second copy of the status in `document_deliveries` and updating it from the webhook: two truths drift.
- **A document goes out as a PDF inside the window and as a template outside it, and a customer who said stop gets neither.** The outbound layer learned a `document` kind (`OutboundMessage.document`, `filename`; stored in `message_media` as `application/pdf`; uploaded with the Media API at send time, never hosted, because it is private) and the template payload learned a document header. `consent.refusal` refuses a document message to a customer who revoked service consent even inside the window (the other free-form kinds are not refused, a pre-existing rule). Three templates, `document_receipt`, `document_invoice` and `document_credit_note` (the third is one more than the brief's two: "your receipt" is the wrong word for a refund), are written and **not submitted**. The shape of a template's document header parameter is from Meta's document-message page and integrators' documentation; Meta's page for template headers did not load, so it is **unconfirmed** until the first approved template is sent.
- **The hosted link is a third purpose of the existing token.** `links.DOCUMENT`: the ID inside is the document's, the purpose and the shop are inside the signature, the life is `ALYR_DOCUMENT_LINK_DAYS` (90, not the order link's 60: a receipt is looked for later), and the page and its PDF read it from the header `X-Order-Link` like the order and booking pages. An order or booking link opens nothing there; a document link opens nothing on those pages. No bare ID is read anywhere. The page shows the document and a Download PDF button and says nothing about the customer (the PDF has their name; the page may be forwarded). It is `noindex` and `private, no-store`. *Not chosen:* a stored link row per send (a token needs none; ending one link on its own is still not possible, as for the others).
- **Email is plain on purpose.** The PDF attached, a subject in the customer's language, a text twin, "Qirfa Bakery via ALYR" as the sender with replies to the shop, no logo image (where the logo is hosted is a founder decision, `alyr-email`), no button, no tracking, light only. A customer's address is on file in `contacts.email` (nothing collects one yet; `PUT /api/documents/customers/{id}/email`; ALY-53 owns the screen) and the guard against example domains moved from the weekly report into `core/mail.py`, where both use it.
- **Left open:** the three templates are to be submitted by the founder; a real send to a real phone and a real email have not been made; the 90-day life of the link; a booking cancelled does not cancel its receipt; a cancelled invoice does not take its sale off the customer's ledger; the workspace screens for all of this (ALY-146).

**As built (ALY-146, 20 Oct 2026; package 3: the workspace screens; `specs/015-documents-screens/spec.md`).** Where the code settled what the issue left open. None of it changes the decision, and the module is still off for every shop.
- **A PDF is shown as pictures of its pages.** A phone cannot be trusted to show a PDF inside a page (Android's Chrome offers a download, iOS Safari shows one page in a scrolling frame) and a screen reader gets nothing from one. `GET /pdf?format=png` and `POST /preview?format=png` draw a page of the real bytes with PDFium (`render/raster.py`, a lock around it because PDFium is not thread-safe, never stored); the PDF is a tap away. *Chosen over* an `<iframe>`/`<object>` with a fallback (three branches to test on devices we do not have), pdf.js (a new front-end dependency) and an HTML redrawing of the paper (a second layout that would drift from the first). Cost: `pypdfium2`, which the tests already used, is a main dependency now.
- **The settings preview is the engine's, with the settings that are typed.** `POST /preview` takes `settings` (owners and admins), runs them through the checks saving runs, and draws; nothing is stored and no number is taken. The form sends only what changed and takes a colour only when it is whole.
- **"Paid" is read, never stored on an issued paper.** An invoice's paid amount now is its paper's payments plus the payments recorded by hand against it (`manual_payments`), and the list, its filters, the totals and the home cards all read it that way. A payment into a customer's credit account by link, chat or balance is **not** matched to an invoice, so such an invoice still reads unpaid: left to the founder (match oldest first, or let staff match by hand).
- **The two home numbers and the lists they open are one query.** `listing.PRESETS` names the filters; `counts` and the list build the same `where`; a test compares them, and the delivery filter in SQL with the delivery summary in Python. An agent sees neither card (the cards are the owner's money; an agent's list holds only their own papers).
- **A copy of an issued document on another paper** is drawn from the stored content (the seller copy in the row, the lines) and never stored; the issued PDF, number and hash do not change. A logo that is not the one the paper was issued with is left off a copy.
- **The address carries the screen** (`?d=`, `?edit=`, `?view=settings`, `?show=`), so Back works and a refusal can send the person to the registration field.
- **Left open:** matching credit-account payments to invoices; a screen for a booking's deposit; the Arabic by a native reader (ALY-66); a real phone, printer and roll; the product lead switching the module on.

**As built (ALY-142, 20 Oct 2026; package 5: connected mode; `specs/016-documents-connected/spec.md`, `docs/connect-api.md`).** Where the code settled what the issue left open. None of it changes the decision.
- **Who owns the numbers is a per-shop, per-kind setting, and ALYR never numbers what the other system owns.** `document_authority` (`alyr` by default, `external`). For `external`, a document carries the other system's number (series `EXT`, no counter, not gap-checked) and its PDF says it was issued by the seller's own system and delivered by ALYR; ALYR's own hooks for that kind **skip and say so** on the activity record (`external_authority`) instead of issuing a non-fiscal "order confirmation" (the simplest correct behaviour: nothing is on paper twice, and the other system issues the receipt when it rings the sale up). The rule is kept in the service, in the numbering path and **in the database** (`documents_guard` refuses an ALYR number for a kind the shop gave away, and an outside number for a kind that is ALYR's), so the engine's guarantees for ALYR-numbered paper (gapless, immutable, hashed) are as they were; the hash of an outside document commits to who numbered it and no earlier hash changes. *Chosen over* a second table of outside documents (it would have duplicated lists, hash, PDF, delivery and the hosted page) and over letting the other system's number live in `source_ref` with an ALYR number beside it (two numbers on one sale is the double paper this exists to prevent).
- **A sale from another system is one door, `ingest.accept`, used by the API and the CSV import.** Idempotent by key and by (kind, external sale ID); the paper's total is the total the till printed (a difference of up to a minor unit a line is shown as the document's Rounding line, more is refused with both numbers). The customer is found or made by phone; the Catalog link is recorded and no stock moves.
- **Consent for a customer who never wrote to the shop is the shop's assertion, recorded.** The owner confirms four sentences once (versioned); a sale that asks for delivery records, on a customer whose consent is unknown, a `service` consent with source `connected_sale`, the assertion, the terms' version and the key's public prefix. Marketing is never granted this way, and a customer who said stop is never messaged whatever the shop asserts. *Open for the lawyer (ALY-51):* whether a settings-screen confirmation is enough as the opt-in. *Chosen over* asking each customer by a first message (WhatsApp forbids starting the conversation without the opt-in, so that is circular) and over treating the sale as consent (it is not).
- **The three document templates are not approved by Meta, so outside the 24-hour window delivery says so at once.** `ALYR_DOCUMENT_TEMPLATES_APPROVED` (default off) makes the job record `blocked: template_not_approved`, tell the shop's webhooks (with the hosted link) and fall back to email. Nothing is submitted to Meta by this package; the founder switches the setting on after approval. The ALY-139 tests assume the approved world (conftest sets it).
- **API keys authenticate a machine and nothing else.** Hash of a 256-bit secret, constant-time compare, prefix to find the row (a policy on `api_keys` lets one row be read by its prefix before the shop is known, as `memberships` does for sign-in), scopes, revoke, a per-key rate limit in the key's own row (one atomic update, fixed one-minute window, 429 and `Retry-After`; no Redis), every management action audited. *Not chosen:* a Redis limiter (a new moving part for a till's traffic) or a per-IP limit (a POS shares one address).
- **Webhooks are written in the transaction of the event, signed, retried through the job queue, logged and guarded against SSRF.** HMAC-SHA256 over `<timestamp>.<body>`, eight attempts over about ten hours, a switch-off after ten failures and a day without success with an email to the owners, no customer data in the payload, and a guard that refuses anything but a public https name, re-resolves at send time, connects to the IP it checked, follows no redirect and reads 2 KB. *Rejected:* delivering webhooks synchronously inside the request (a slow receiver would hold a sale open).
- **Undoing a CSV import withdraws; it never deletes.** Issued paper is never deleted (D-042). A document another system numbered, never sent, with no credit note against it, can be marked withdrawn (the one change the immutability guard allows besides voiding): it stays on record with its number and PDF, leaves the lists and the hosted page, and gives its number and sale back so a corrected file can be imported. A document ALYR numbered is never taken back (a gapless counter), and an import that sent anything or voided something cannot be undone.
- **Left open:** the templates are to be submitted by the founder; a real WhatsApp send, a real email and a real POS have not been tried; the lawyer's answers (opt-in by settings screen; an invoice rendered for a shop with no CR number from another system's data); the Arabic is a draft (ALY-66); the hosted page does not yet say a document is the other system's.

---

## D-045 · Merging two records of one customer never loses a consent, and leaves a trail
**Date** 20 Oct 2026 · **Status** Accepted (the audit's ALY-115, built on the founder's instruction of 20 Oct) · Linear ALY-115 · Tests `apps/api/tests/test_contact_merge.py`

**Where we were.** A customer can exist twice: once by the phone number a shop imported, once by the WhatsApp user ID that arrives when they write. When a message carries both, `core/identity.py` folded one record into the other. It moved messages, ledger entries, payment requests and orders, then deleted the duplicate, and the database deleted everything else that hung on it. That included the consent history, so **a customer's STOP could vanish and the shop could message someone who had asked it to stop** (a breach of WhatsApp's policy and of the customer's rights). A booking on the duplicate made the delete fail, so the customer's message failed and was retried. The activity record, notes, sold-out asks and waiting lists were lost the same way. Moving them was not even possible: the app role may only add to the activity record, consents, notes and sold-out asks (that is what makes them records).

**The decision.**
- **A withdrawal always wins.** Per purpose (service, marketing, back in stock): revoked on either record means revoked; otherwise a grant on either record counts; otherwise unknown. If that differs from where the survivor stood, it is written as a new, visible consent record (source `merge`), so the history ends where the state is. A customer who stopped can start again by saying so; a customer who was silenced by mistake cannot be.
- **Append-only records are copied forward, column for column**, with their original times, read from the table's own columns so a column added later comes too. Moving is not allowed, and the duplicate's own rows go when it is deleted.
- **Everything the app may change is moved**: messages, ledger entries, payment requests, orders, bookings, staff changes. Chasing records are combined (later promise, reminders added up). A waiting list entry that repeats one the survivor has is closed, not deleted.
- **Locked records are not touched.** An issued document and a recorded payment cannot be rewritten (that is the point of them), and they keep the contact ID they were made with. A new append-only table, `contact_merges`, says where that ID went (counts of what moved, no names or text), and the same fact is one line on the customer's activity record.
- **Two messages at once are safe.** Both rows are locked in a fixed order; if the other message already merged them, the second does nothing.
- **A new table cannot be forgotten.** A test reads the database's own foreign keys to `contacts`, and every column named `contact_id` without one, and fails until `core/identity.py` says what a merge does with it.

**Rejected.**
- *Keep the stricter state by newest event.* A STOP on one record and a START on another in the order the founder cannot see would let the later one win; for a legal consent the safe error is to ask again.
- *Move the append-only tables by loosening their grants.* They are records because the app cannot edit them.
- *Rewrite issued documents to the surviving contact.* An invoice is never rewritten.

**Revisit when.** A screen lists a customer's documents or payments by contact (it must follow `contact_merges`), or the shop's staff can merge two customers by hand (then they choose which survives and the trail names the person).

---

## D-046 · The public site adds ALYR Shelf and ALYR Docs; Payroll leaves it; "Set up for you"
**Date** 21 Oct 2026 · **Status** Accepted (founder, 20 Oct, in chat; recorded in `docs/site-products-2/00-founder-decisions.md`) · Linear ALY-205 · Updates D-037. Numbered D-046 because open pull requests take D-043, D-044 and D-045 (and D-041 is left for a renumber).

**The decision.**
- **Two new product pages, in both languages:** `/shelf` for the Catalog under its public name **ALYR Shelf** ("Everything you sell, on one shelf."), and `/docs` for Documents under its public name **ALYR Docs** (receipts, invoices, credit notes and the rest). Code, decisions and the workspace keep "Catalog" (Menu, Products, Price list) and "Documents" / «المستندات».
- **Both go live together, once approved,** although the Documents module is still off for every shop. So the Docs page never says or implies it is available: no "today", "now", "live", "turn it on", and never "coming". It is set up with the shop, like every ALYR product.
- **The suite's order is Chat, Bookings, Agent, Accounts, Shelf, Docs** (the fixed order, then `catalog.py`'s module order), in the Products menu, the footer, the suite section and every "works with" row.
- **Payroll leaves the site** (menu, footer, suite, works-with rows) until it is built (D-039).
- **States:** "Early access" becomes **"Set up for you" / «نجهّزه لك»** on every product; ALYR Agent and ALYR Shelf say **"With every product" / «مع كل منتج»**. ALYR Shelf is included with ALYR, not priced on its own (D-039); with the offer switch on, the "QAR 150 for each product you add" lines name ALYR Chat, ALYR Bookings and ALYR Accounts only.
- **The "agentic" feel comes from what the products do on their own:** stock counted on every sale, the last item sold once, a sold-out item leaving the order page, a receipt issued when a payment is recorded, gapless numbers, paper that cannot change. No AI words.

**Why.** Shelf and Docs are built (D-039, D-042) and are what an owner asks about at the visit: what I sell and what I hand over. A product that is not built is not shown at all (D-039), so Payroll goes rather than staying as "coming".

**Open for the founder.** Publishing (the go-ahead each time), the Arabic review (ALY-66), the manual name check of Qirfa Bakery, and the [F] lines in `docs/site-products-2/02-messaging.md` (routes, the Docs "Not yet" line on tax and e-invoicing, whether ALYR Docs can be a shop's first product when prices are on).

## D-047 · The homepage leads with the owner's problem, and shows the agent honestly
**Date** 22 Oct 2026 · **Status** Accepted (founder, 22 Oct, in chat: "Agentic, shown honestly", then "implement this") · Linear ALY-154 · Updates D-037 and D-046. Source: the homepage improvement table (Claude Doc, 22 Oct).

**The decision.**
- **The homepage opens on the problem, not on ALYR.** H1 "Stop losing orders in the chat." / «لا تدع الطلبات تضيع في المحادثة.», with one plain line under it: "ALYR works as your agent in WhatsApp, by rules you can check. You run the business." The real ALYR Agent dashboard and the feed of what ALYR did stay beside it.
- **The order of the page:** hero (with a row of business chips) · everyday problems, each with its fix and its product · your business, as tabs (your day today, the same day with ALYR, what you would use, a contact button with a message for that business) · one order start to finish (the `/chat` flow figure, told for Sara at Qirfa Bakery, and who did what: 5 messages by ALYR, 3 presses by Yusuf, 0 orders copied by hand) · ALYR Agent explained · how we set it up and stay (what we need from you, when you start, every month) · the products · price (offer on) · trust · questions (six shown, the rest under "More questions").
- **"Agent" is shown, never claimed.** The word appears only beside its rules ("by rules you can check", a rule line, a count). No AI words on the page, no «وكيل» in Arabic (the Arabic says ALYR «تتولى عنك العمل المعتاد»), no "agentic", and no "Is it AI?" question. The flow shows only steps that are built, so it needs no "next" markers.
- **What the table proposed and the page leaves out, because it is not true yet:** a reply-time promise, a named person, "hosted in Qatar", the commercial registration, card payments as live, the Sunday report as running, a founding offer or a 14-day refund, a "Coming next" row. The existing honest notes (one booking at a time, no table bookings) stay.
- **Trust:** "Consent, on record." (ALYR checks consent before any message it starts) and "Built never to hold your money" replace "Stop means stop" and the languages fact; the platform line says "is built on" WhatsApp's official Business Platform.

**Why.** An owner recognises their own problem faster than a product name, and the founder's brief was that every business should find its problem and see its day with ALYR. Showing the agent through what it does, with its rules and counts beside it, is the only version that stays true (D-039, the honesty rules in `.claude/skills/alyr-design/honesty.md`).

**Open for the founder.** Publishing (the go-ahead each time), the Arabic review (ALY-66, the new sections roughly double the homepage's Arabic), and the table's open questions (the WhatsApp number and reply promise, a named person, the setup fee). The product-page template from the table is ALY-208.

## D-048 · ALYR is the small business's tech team; the homepage says so
**Date** 23 Oct 2026 · **Status** Accepted (founder, 23 Oct, in chat: ALYR "is not just WhatsApp" but "a company that helps small businesses in their 0 to 100 about tech", "like a complete business suite, with continuous audit and insights and optimization suggestions and products"; then, on the reimagined homepage and its audit, "implement it") · Linear ALY-210 · Updates D-047 (the hero and the order of the page). Source: the reimagined homepage and its word-by-word and visual audit (Claude Doc, 23 Oct).

**The decision.**
- **Positioning.** ALYR is the technology team an owner-run business never had: what consultants and an IT team do for a big company, done for a small one. WhatsApp is one product and the way in, not the whole company. The homepage's H1 is "The tech team your business never had." / «فريق التقنية الذي لم يكن لدى مشروعك.», and its one action is "Book a check-up" / «احجز فحصاً لمشروعك» (the header says "Check-up" / «احجز فحصاً» below a laptop's width).
- **The work is a loop:** check, set up, see, improve, then check again. The check-up is the visit we already make; nothing new is promised beyond it. "Every month we go over your numbers with you" is promised; it is easy to drop if the founder does not want it.
- **The order of the page:** hero · Why ALYR (a big company, you today, with ALYR, four rows) · how we work (the loop) · what a check-up finds (six shown, the rest folded) · your business · one order, as proof · insights (ALYR Agent) · the products · price (offer on) · trust · questions.
- **Plain words.** "Rule" becomes "reason" or "why" on the homepage: the feed's "Flagged by rule" is "Needs a look", and its rule line starts "Why ·". The product itself keeps its own words. No AI words, as in D-047.
- **Not stated:** the check-up's price (the setup fee is quoted at the visit, as before).
- **Visual audit applied:** the pinned panels on desktop go from seven to two (the products' room only); the agent's whole screen on phones stops after its five numbered parts; links to a section land under the header.

**Why.** The founder's brief: small businesses need what big ones buy from consultants and IT teams, and ALYR is that, with products to back it. Leading with WhatsApp made ALYR look like one tool. The loop is how the work already runs (set up for you, changes whenever asked, the weekly view), so it can be said without a new promise.

**Open for the founder.** Publishing (the founder's go-ahead each time); the headline pick; whether the check-up is free; whether to keep the monthly look at the numbers; the Arabic review (ALY-66).

**Update, 24 Oct 2026 (founder, in chat, on the site audit; `docs/site-audit/00-decisions.md`, ALY-223).** The homepage is folded, against the order above:
- **What a check-up finds** leaves as a section: its six problems become each business tab's "Today" list in By business (each tab's list in the problems' own words, row for row with its "With ALYR" list), so the visitor meets the problems in their own trade.
- **Why ALYR** leaves as a table: its strongest line goes into the hero lead, "Big businesses have consultants and an IT team for this. You have us: we check how your business runs, set up what it needs, and keep improving it with you." / «للشركات الكبيرة مستشارون وفريق تقنية لهذا العمل، ولمشروعك ALYR: نفحص كيف يسير عملك، ونجهّز ما يحتاجه، ونواصل تحسينه معك.»
- **The products** are six plain rows, no longer pinned (the audit's L1), so the homepage has no pinned panel on desktop.
- **"Book a check-up"** is the one action name on every page, product pages included.
- The new order: hero · how we work · your business · one order, as proof · ALYR Agent · the products · price (offer on) · trust · questions.

## D-049 · Onboarding is one engine with three doors; a readiness check decides ready and live
**Date** 23 Oct 2026 · **Status** Accepted (the founder, 23 Oct: "start building this", on the client onboarding plan) · Linear ALY-165, ALY-163 · Spec `specs/018-onboarding-engine/spec.md`

**The decision.** Every client goes through one onboarding flow. A client can come in on their own from the site, with ALYR setting them up, or from a link the founder sends after a visit; the steps are the same, and what differs is who owns each step (the client or ALYR). One readiness check, worked out from the business's own data, says what is left and is the same in `/start`, the workspace and the back office. A business is *ready* when everything but its WhatsApp number is done, and *live* when the number is connected too. Live is recorded once and kept.

**Why.**
- Two separate flows for self-serve and assisted clients would drift. One flow with owners per step lets the founder hand-hold the first clients and learn exactly which steps to automate.
- Meta's approval is the slowest dependency. "Ready, waiting for WhatsApp" lets a client finish everything else and lets ALYR see who is waiting, instead of a client stuck at an unexplained last step.
- The money-back promise (D-034) and the first month need a start date nobody can argue with. Live is that date.

**How.**
- Done is never stored by hand: each check reads the data (`core/readiness.py`). What data cannot say is stored: the step's owner, a blocker ALYR writes, the owner's choice of WhatsApp way and payment way.
- Every change goes into an append-only record for the funnel, with whether ALYR made it. No customer data.
- The four WhatsApp ways are recorded now (ALYR's number, a new number, moving the shop's number with Meta's coexistence so the WhatsApp Business app keeps working, the shop's own account). Owners are offered the last three; ALYR's shared number needs routing that does not exist and the founder's decision (ALY-217).

**Chosen over** a status field staff set by hand (it lies as soon as someone deletes a service), and over working out the board from every business on every page load (it would not scale; the board reads the last state the check saw).

**Revisit when** terms acceptance (ALY-167) and per-shop templates (ALY-172) exist: they become checks. When billing starts at Live (ALY-218).


## D-050 · Each WhatsApp way has its own list of what to have ready, and its state is honest about Meta
**Date** 23 Oct 2026 · **Status** Accepted (the founder, 23 Oct: "think every onboarding, whatsapp integration, our whatsapp, clients own whatsapp options") · Linear ALY-217 · Spec `specs/019-whatsapp-setup/spec.md`

**The decision.** A business chooses how its customers reach it on WhatsApp: a new number, moving the number it already uses in the WhatsApp Business app (Meta's coexistence), or a WhatsApp Business Platform account it already has with another provider. Each way lists what the owner must have ready, in plain words in English and Arabic; the owner gives the number and ticks the rest. The step waits only once everything is ready, and then says on whom: Meta (while ALYR cannot connect that way yet) or ALYR. ALYR marks it connecting, or failed with a reason the owner reads. Connected is never typed in: it is the business's Meta number row.

**Why.**
- The slow part of connecting a number is the business not having what Meta asks for on the day (a number already on WhatsApp, no business portfolio, no card in Meta, an app too old to move). Asking for it up front turns a failed call into a checklist.
- Each business pays Meta for its own messages: a Tech Provider has no credit line. The card in Meta is a step, said plainly before the owner meets it.
- Moving a number changes the owner's app (groups stay in the app, broadcast lists become read-only, disappearing and view once messages switch off, linked computers are signed out, the phone must open the app every 14 days). The owner accepts that before ALYR moves it, not after.
- Until Meta approves ALYR, "waiting for Meta" is the true state. A setting (`ALYR_WHATSAPP_WAYS_OPEN`) opens each way the day it can be connected, with no code change.

**Checked against Meta's own pages on 23 Oct 2026.** Coexistence: app 2.24.17 or newer, six months of one-to-one chats sync within 24 hours, 20 messages a second, the limits above. An account with another provider is shared with ALYR in Meta Business Suite: Meta's new account model does not move numbers between accounts.

**Not offered: ALYR's own shared number.** Customers of many businesses writing to one number needs a step that asks which business they mean, and every message on it is charged to ALYR. It stays in the list of ways, hidden from owners, until the founder decides.

**Chosen over** one generic "connect WhatsApp" button with a call booked by hand (it hides the four very different paths and what each needs), and over storing a "connected" flag (it lies when a number is detached).

**Revisit when** ALYR is a Tech Provider (ALY-52) and Embedded Signup (ALY-39) exists: Embedded Signup will fill in the number and the state itself, and the attach action (ALY-166) writes the Meta number row.


## D-051 · A client pays before their products open
**Date** 23 Oct 2026 · **Status** Superseded by D-053 on 25 Oct 2026 (the founder dropped pay-first) · was Accepted (the founder, 23 Oct, answering the onboarding plan's third question: "dashboard will unlock after payment, that means they browse, get to the portal, pay and get access to products") · Linear ALY-212 · Spec `specs/020-pay-before-access/spec.md` · Updates D-049 (the onboarding engine)

**The decision.** The account is still made before any payment (the founder's first answer). The owner signs in, sees the price for their business first, accepts it and pays the setup fee and the first period of that price. Until ALYR has that payment, every product screen and its API answer "your workspace opens once ALYR has your payment" (`402`); the guided setup, the price, the payment page and the go-live list stay open. Recording enough to cover what is due opens every business of that client, once. ALYR's staff can also open it without a payment, saying why (a pilot, a demo); both are on the audit log.

**How a client pays today.** There is no online payment for clients yet (ALY-5, ALY-188). The owner sees what is due, the bank details (the setting `ALYR_BANK_TRANSFER_DETAILS`) and a reference to write on the transfer (`ALYR-` and the first eight characters of the client's ID). ALYR's staff record what arrived in the back office: the amount, how (bank transfer, cash, cheque, a payment link), what the statement shows, and the day. The owner is told it opens the same working day (the founder's fourth answer).

**What stays as it was.**
- The money-back result (D-034) is still counted over the first 30 days after going live, from `tenants.live_at`. Paying first does not start that clock: an owner who takes two weeks to set up loses none of their 30 days. This is how ALYR read the founder's answer; he can say otherwise.
- The refund is still the first month's subscription, never the setup fee (D-034).
- ALYR never holds a shop's money (hard rule 3). This is the client paying ALYR for ALYR's own service, and only references are kept: never a card number.
- Clients that existed before this decision, and the demo shops, stay open (`access_note` says why).

**What it changes.** The appointments setup now starts with the price (`plan` first), and the test line moves after payment: the owner tries their own chat once it is theirs. "Try before you pay" was never a free trial (D-034 has none), so nothing promised is lost.

**Chosen over** unlocking at go-live and billing then (the founder said no: the products open after payment), and over a soft lock that only hides the menu (a locked workspace must be locked in the API too, or it is not locked).

**Revisit when** online payment for clients exists (ALY-5, ALY-188): the payment page pays and opens in one step, and staff stop recording transfers. When the subscription's later periods are billed (ALY-85, ALY-218), which also decides whether the paid period counts from the day products open or from go-live.


## D-052 · Until Azure, the portal and API run on Cloudflare and the database on Neon
**Date** 24 Oct 2026 · **Status** Accepted for the fictional demo shop (the founder, 24 Oct: "use neon and cloudflare", then "if not [Fly or Railway] let's go with that"). **Real clients' data on it: proposed, waiting for the founder's answer** · Linear ALY-224, ALY-10 · Spec `specs/021-cloudflare-neon-hosting/spec.md` · Builds on D-013

**The decision.** The client portal runs as a Cloudflare Worker (OpenNext), the API and the job runner as one container behind a Worker, and PostgreSQL on Neon. No Fly.io, Railway or Vercel. Azure Qatar Central (ALY-63) is still where production ends up; nothing built here is Cloudflare-only except the two small Worker files, so moving is a change of host, not of code.

**Why.**
- The founder already has Cloudflare (DNS, the site, R2, email) and an account is the only thing missing; one fewer vendor to hold.
- Vercel's free plan forbids commercial use; Fly and Railway add a vendor and a bill for what Cloudflare Containers now do.
- The API keeps a plain Dockerfile, so the same image runs on Azure Container Apps later.

**Costs and risks, said plainly.**
- Cloudflare Containers need the Workers Paid plan (USD 5 a month) and are billed by use; our estimate for one always-on small instance is about USD 12 a month in all. Nothing is paid until the founder agrees.
- Neon has no Middle East region (Frankfurt is nearest); Cloudflare places containers where it chooses. This conflicts with hard rule 2 for real merchant and customer data. D-013 already allows Neon in Frankfurt only for the demo shop and consenting alpha merchants, leaving at the first paying customer. The founder is asked whether the first clients may be on it with written consent; **until he answers, only the fictional demo shop is hosted there**, and the register says so.
- Five things are untested until the first deploy (spec 021, "Not proven"), including outbound access from the container to Neon.

**Chosen over** Fly or Railway for the API (another vendor, no gain), the laptop and tunnel (down when the laptop is off), and waiting for Azure credits (no portal for the first clients).

**Revisit when** Azure credits arrive (ALY-55, ALY-63), or the first paying client who has not agreed to data outside Qatar.

## D-055 · Until a shop has an online account, the order page does not ask for money
**Date** 25 Oct 2026 · **Status** Accepted (the founder, 25 Oct: "analyze what we can build now and do it accordingly"; D-044 already says the payment step never blocks go-live) · Linear ALY-170 · Spec `specs/024-pay-on-collection/spec.md`

**The decision.** A shop chooses whether its order page offers a payment link. With the link off, an order is placed unpaid, keeps its stock, tells the customer how the shop takes payment (cash, bank transfer, card machine), and staff mark it paid by writing down the payment, which reuses the Documents payment code. The default is the link on, so nothing changes until a shop or its go-live choice turns it off.

**Why.**
- A link that cannot be paid for real, and a hold that gives the stock back after 30 minutes, make the order page useless for a shop that takes cash on pickup.
- The payment is the shop's record of money it took (hard rule 3): ALYR never holds it.
- One code path for a hand-written payment keeps receipts, numbers and the audit trail the same with or without Documents.

**Chosen over** a third button next to "Pay" and "Put it on my account" (the shop would show a pay button that leads to a stand-in page), and over a separate "mark paid" table for shops without Documents (two records of one payment).

**Revisit when** a shop has its own online account and wants both; that needs both buttons.

## D-054 · Staff attach a business's Meta number from the back office, after asking Meta
**Date** 25 Oct 2026 · **Status** Accepted (the founder, 25 Oct: "analyze what we can build now and do it accordingly") · Linear ALY-166 · Spec `specs/023-attach-whatsapp-number/spec.md`

**The decision.** The Meta row in `channel_numbers` is written by a back-office function for platform staff, after ALYR has asked Meta about the phone number ID and Meta shows it connected. Detaching removes the Meta row only. Who attached what, and when, is the append-only audit log, not a new table.

**Why.**
- The inbound path, the outbound layer and the go-live check already read that row; attaching it is the only thing missing for a first business to go live on a new number.
- Asking Meta first turns a typo or a half-registered number into a refusal on the staff screen instead of a business that is "connected" and silent.
- The app role keeps its rule (hard rule: it cannot write `channel_numbers`); the function checks the caller is staff.

**Chosen over** a token per business now (no business has its own account yet; Embedded Signup, ALY-39, brings that and a place to keep it), and over a history table (the audit log already is one).

**Revisit when** a business has its own WhatsApp account and token (Embedded Signup), or a business needs more than one Meta number.

## D-053 · Nothing is paid first: the workspace opens at sign-up, the price depends on the products, payment is asked at go-live
**Date** 25 Oct 2026 · **Status** Accepted (the founder, 25 Oct, in conversation: "payment depends on the product they choose, audit is free, … no first pay, that's the rule now"; "anyone can auto start using ALYR without any support") · Linear ALY-242 · Spec `specs/022-no-payment-first/spec.md` · Supersedes D-051 · Changes the added-product price of D-035

**The decision.**
- A client's workspace opens the moment they sign up. The guided setup, the test chat and every product they chose work with nothing paid. The `402` gate of D-051 is gone.
- The price depends on the products the client chooses. ALYR Agent (the check-up, the home dashboard and the Sunday report) is free for every business. The first product is QAR 449 a month (D-032); **each product added is QAR 50 a month** (D-035 had 150). Chat and Bookings are QAR 499, with Accounts QAR 549.
- The plan screen shows what combining saves, as a real price: three products are QAR 549 against QAR 1,347 bought one by one, 59% off. The figure is always the products' own list prices against what is charged, never an invented "was" price, and nothing is shown when nothing is discounted.
- Payment is asked at go-live: the owner sets up, tries it as a customer, sees the plan and then pays the setup fee and the first period to go live. The readiness check `paid` is now "you paid to go live" and is part of "ready". Staff record payments, or waive one with a reason (a pilot, a demo).
- Every client who was waiting on a payment under D-051 is opened by the migration.

**Why.** The founder wants any owner to start alone and see ALYR work before being asked for money. It also matches the Figma onboarding plan of 16 Oct, which puts the plan after "it works".

**Kept.** The money-back promise is counted over the first 30 days after going live (D-034). ALYR never holds a shop's money (hard rule 3): this is the client paying ALYR. Only references are stored.

**Not decided yet** (asked of the founder): the setup fee for a self-serve client with no support visit; whether the first charge is taken the day the owner goes live or when WhatsApp is connected; the public site's "from QAR 449" text, changed in the repository but not published.

**Chosen over** unlocking only the guided setup before payment (a half-open product tells an owner nothing), and a free trial (D-034 has none; the money-back promise covers the risk).

**Revisit when** online payment for clients exists (ALY-5, ALY-188), and when the subscription is billed (ALY-85, ALY-218).

## D-056 · Search and AI visibility
**Date** 25 Oct 2026 · **Status** Accepted (founder: "improve and implement", 25 Oct) · Linear ALY-227 · Plan and audit: `docs/growth/visibility.md`

**Decision.**
- The goal is to be found, described correctly and contacted when an owner in Qatar, or someone asking for them, searches or asks an AI assistant, in Arabic and English.
- Global keywords are not a target; Qatar comes first, then the GCC.
- Authority (other people mentioning ALYR) is the biggest gap, so most of the work is off the site: profiles, Google Business Profile, forums, partners, press and original data, in that order.

**What changed in code.**
- The Organization's structured data gains a contact point: the email, and WhatsApp once its number is set.
- It also gains `sameAs` links to ALYR's profiles, listed in `NEXT_PUBLIC_ALYR_SAME_AS` and added only once each profile exists.
- Google Search Console and Bing verification tags can be set from `NEXT_PUBLIC_GOOGLE_SITE_VERIFICATION` and `NEXT_PUBLIC_BING_SITE_VERIFICATION`.

Nothing claims more than the page, as before.

**Kept.**
- `llms.txt` and the markdown copies stay, although Google ignores `llms.txt`: they cost nothing and agents read them.
- No fake reviews, no undisclosed posts, no AI claims about the product, no prices before the CR.

## D-057 · Sector pages under `/for/`, owner guides under `/guides/`
**Date** 25 Oct 2026 · **Status** Accepted (the founder, 28 Oct 2026, relayed by the coordinator: keep the `/for/` and `/guides/` addresses) · Linear ALY-232, ALY-233 · Plan: `docs/growth/visibility.md` (D-056) · Work: `docs/work/ALY-232-sector-pages/`

**Decision.**
- A page for one kind of business lives at `/for/<trade>`: `/for/bakeries`, `/for/salons`, `/for/groceries`, `/for/restaurants`, `/for/home-services`, `/for/fashion`.
- The owner guides live at `/guides` (the index) and `/guides/<what it does>`: `/guides/stop-losing-whatsapp-orders`, `/guides/cut-no-shows-with-reminders`, `/guides/keep-track-of-who-owes-you`.
- The Arabic pages add `/ar` in front and keep the same Latin slugs, as `/ar/chat` does.
- There is no `/for` index: the homepage's "By business" is that index, and each sector page's breadcrumb points there.

**Why.**
- One prefix per kind of page keeps an audience (`/for/restaurants`) apart from a product (`/chat`) and from any product name to come.
- "for bakeries" reads as what an owner searches; a guide's slug says what it helps with.
- Latin slugs in both languages keep one address per page across languages and avoid percent-encoded Arabic in links shared on WhatsApp.

**What it changed.** `PATHS` in `apps/web/app/_site/site.ts` lists the new pages (the sitemap, hreflang, the machine copies, the checks and `scripts/build-site.sh` all read it). The guides are signed "ALYR team" (D-043) and carry Article structured data; sector pages carry WebPage, BreadcrumbList and FAQPage.

**Revisit when** the site goes to a second country (ALY-241), or Gulf keyword research (ALY-234) shows owners search for a trade by another word.

---
## D-058 · The live Agent figure moves continuously
**Date** 25 Oct 2026 · **Status** Accepted (the founder, 25 Oct 2026, relayed in the work's brief) · Branch `aly-hero-live-motion` · Rules: `.claude/skills/alyr-design/motion.md`, "The one exception" · Log: `docs/framer-review/06-live-motion-log.md`

**Decision.**
- The ALYR Agent dashboard with the "ALYR · Running" feed beside it (the homepage hero, Qirfa Bakery, and `/agent`'s opening with its three samples) keeps moving, the way the workspace does, instead of playing once and stopping. It is the one named exception to "plays once" (alyr-design principle 10).
- Each sample plays a script of events the product really performs (order page, order received, order confirmation, ready message, welcome menu, booking page, booking confirmation and details, booking reminder, "Needs a look"), and the dashboard's numbers move with them and stay true to each other. Payment reminders are not automatic, so none is shown being sent.

**Conditions.**
- A pause button with its name in English and Arabic (WCAG 2.2.2).
- It stops off screen, in a hidden tab and with reduced motion; reduced motion and no scripts show the settled picture, and the first paint is that picture.
- About one event every 3 to 5 s; Volt only on what just became true, fading back; no flashing; transforms and opacity only; CLS stays 0.

**Revisit when** a visitor or the founder finds it distracting, or another figure asks to keep moving (that needs his word, not this decision).

---
## D-059 · Motion is always on: the site's figures keep playing
**Date** 26 Oct 2026 · **Status** Accepted (the founder, 26 Oct 2026, in his words, relayed in the work's brief: "animation is super fast now make it a bit slower, always it should be always on animations and motions") · Branch `aly-always-on`, stacked on `aly-pace-slower` (PR #142) · Rules: `.claude/skills/alyr-design/motion.md` rule 1 and "Figures that keep playing" · Log: `docs/framer-review/08-always-on-log.md`

**Decision.**
- "A bit slower" is the pace at 1.3 (PR #142); the live Agent figure's beat now follows it too (`--live-beat`: 5.2 s, 6.5 s on a phone).
- "Always on": the figures that show the product at work keep playing while they are on screen, instead of playing once and resting: the homepage's How we work cards (the return line drawn again with Improve), the products frame's six tiles, and the signature figures on `/shelf` and `/docs`. The flows, the demos and the live Agent figure already did. This replaces "plays once" (alyr-design principle 10) for figures, and widens D-058 beyond its one figure.
- Text and sections still arrive once, and the visitor's own controls (the business day's fold, `/chat`'s X-ray, tabs, hovers, presses) are unchanged: looping text would make the page unreadable, and a timer must not move a control under the visitor's hand.

**Conditions** (D-058's, for every looping figure).
- A Pause control per figure or section, its words in English and Arabic (WCAG 2.2.2), absent without scripts and with reduced motion.
- It stops off screen and in a hidden tab; reduced motion and no scripts show the finished picture.
- Its timing comes from the pace tokens, and each finished state holds while its words are read (at least `--dwell-min`).
- The numbers in a scene stay true to each other on every cycle; no layout shift; the homepage's Lighthouse no worse than before.

**Revisit when** a visitor or the founder finds it distracting, or a figure's cycle reads as too busy (its hold is one token away).

## D-060 · ALYR runs on Google Cloud in Doha; backups stay in Doha
**Date** 28 Oct 2026 · **Status** Accepted (the founder, 28 Oct: "instead of azure lets use google cloud as our hosting and cloud provider for alyr"; on the plan and its cost, "yeah go ahead"; on a backup copy outside Qatar, "ok keep in doha") · Linear ALY-10 · Replaces D-036 · Supersedes D-052 for real clients · Builds on D-013

**The decision.** Production runs in Google Cloud's Doha region (`me-central1`), project `alyr-prod`: the API, the web app and the worker on Cloud Run (two services and a worker pool), PostgreSQL 16 on Cloud SQL with a private address only, secrets in Secret Manager kept in Doha, images in Artifact Registry in Doha. Backups are Cloud SQL's own (14 nightly, 7 days of point-in-time recovery) and a nightly export to a bucket in Doha kept 35 days. No copy leaves Qatar. Steps in `infra/gcp/README.md`; what runs where in `docs/hosting.md`.

**Why.**
- Microsoft refused startup credits on the founder's identity on 26 Oct (LinkedIn check and then "not eligible for an Azure free account"); Azure would have been paid in full from day one.
- Google gives USD 300 of trial credit now, and USD 2,000 for a year under the Start tier, applied for on 28 Oct with the alyr.qa address. That covers the first year of hosting.
- Doha has everything ALYR needs, checked against Google Cloud itself on 28 Oct: Cloud Run services, jobs and worker pools, Cloud SQL for PostgreSQL 16, Artifact Registry, Cloud Scheduler.
- It keeps hard rule 2 for real clients' data, which the interim Cloudflare and Neon host (D-052) could not.

**Costs, said plainly.** About USD 100 to 105 a month at Doha list prices (database about 34, API about 14, web app about 14, worker about 37 because an always-on worker needs 1 vCPU, the rest a few dollars), against about USD 62 for the Azure plan. Doha's prices are higher than Google's US regions. A budget alerts at 50% and 90% of USD 150 and at a forecast of 100%.

**What stays the same.** The images, the worker heartbeat and the health checks from ALY-63 run unchanged; the API image now takes `api` or `worker` as its first argument, and with none runs both (the Cloudflare layout of D-052). Product photos stay on Cloudflare R2 (D-039).

**First deploy, 28 Oct.** Healthy from outside. Migrations run as Cloud SQL's `postgres`, which is not a superuser, so the owner now gives itself BYPASSRLS (the owner-run sign-up and back-office functions needed it; the application role never has it). An export restored into a fresh database matched all 20 tables of the demo shop row for row. Details in `infra/gcp/README.md`.

**Chosen over** Azure on full price (no credits; D-036), the interim Cloudflare and Neon host (outside Qatar; D-052), and a copy of backups on Cloudflare R2 in the EU (the founder chose Doha only).

**Revisit when** the startup credits are refused or run out, a paying client needs Cloud SQL's high availability (a standby in a second zone, about double the database's cost), or the database's CPU stays above 60%.

## D-090 · Production changes only by a released version: green CI, the founder's approval, a tag
**Date** 30 Oct 2026 · **Status** Proposed (ALY-269, the go-live audit of 29 Oct). The founder accepts it by merging the pull request and applying the GitHub settings in `docs/runbooks/release.md`. The number is provisional: D-069 to D-082 are claimed by open pull requests.

**Decision.** Nothing reaches production on a push or a merge. The app (`deploy-gcp`) and the public site (`site deploy`) are each started by hand from `main` with a version `v0.x.y`. A gate job first checks that the `ci` workflow finished green on that exact commit (its push run on `main`) and that the version is cut in `CHANGELOG.md` and unused. The deploy job then waits in the GitHub environment `production`, where the founder is the required reviewer and only `main` may deploy. The commit is tagged with the version after the health checks pass. The Cloudflare token and account ID are environment secrets: the production job reads them after the approval, previews read a narrower token from their own environment `preview`. Going back is a Cloud Run traffic split (`docs/runbooks/rollback.md`), rehearsed once before the first real client.

**Why.**
- On 28 Oct the `production` environment had no reviewer. Eight site publishes ran in three minutes with nobody asked, `deploy-gcp` could ship a commit whose CI later failed, and no release had a tag or a CHANGELOG section. The runbook said the opposite.
- The repository is public and the Cloudflare token reached every Worker in the account. A token readable by any branch's workflow is too widely held; one readable only after the founder's approval, from `main`, is not.
- A founder who merges many agents' pull requests needs one place where "this is what is live" is true and where going back is a single known command.

**Chosen over.**
- Keeping publish-on-push behind the reviewer: every merge would raise an approval for an untagged commit, and approving them one by one is how a gate turns into a habit.
- Deploying automatically when `ci` ends green on `main`: no human decides what goes out, and `ci` takes 35 minutes, so the tip moves under it.
- Laptop-only deploys: no record, no gate, and production credentials on a laptop.

**Cost, said plainly.** A change to the site or the app is live only after a release PR (one CHANGELOG commit), about 35 minutes of `ci` on the merge commit, and one click. A hotfix pays the same, so roll back first and then fix.

**Not decided here.** Whether pull requests must be up to date before merging, or use a merge queue (OPS-14); whether previews stay on, given that their token still reaches every Worker in the account; whether the Workers that carry production traffic move to a Cloudflare account the site token cannot reach (CLD-4).

**Revisit when** a second person can merge, a staging environment exists, or the release steps are done often enough to script the release PR.

## D-081 · Your account: switch business, change the sign-in email, download everything

Go-live checklist items 40 and 41 (tracked under ALY-266), spec 040.

**The problem.** A person who works for two businesses could only ever reach the first they joined. Nobody could change the address they sign in with without ALYR editing the database. And a client could take only the catalog's spreadsheet out of ALYR: not their customers, messages, orders or documents. That locks a client in, and leaves them unable to answer their own customers about their data.

**Decided.**
- **Your account** (`/app/account`) is a screen for every role, under Account in the navigation.
- **Switching** replaces this browser's session with one in the other business; the old one ends, so a cookie only ever opens the business on screen. The business switched to is kept on the person (`users.last_tenant_id`, migration 0072), and signing in opens it again.
- **The sign-in email** changes only with a code sent to the new address. The code is a sign-in code kept under its own key, so it cannot sign anyone in or crowd out the new address's own codes, and it is limited like one. The person's other sessions end, every business they work for records the change, and the old address is told, with the new one shown only in part. An address that already signs someone in is refused only after the code proves the person owns it, so the form tells nobody who has an account. ALYR's own staff change theirs through ALYR, because the back office knows them by address.
- **The download** is for owners. It holds every table with a business's rows, as CSV files Excel opens with Arabic intact, and the files themselves (document PDFs, logo, stamp, photos, what customers sent). A new table is in it without anyone adding it. Secrets are never in it: a list, and any column whose name says secret, password, token, credential, sealed or private key, or ends in `api_key` or `_hash`. Bytes never go into a CSV. Every owner is emailed each time, and it is on the activity record, so a stolen session cannot take the data quietly. Five downloads an hour per business.

**Chosen over** a download made in the background and emailed as a link (more moving parts, and a link to all of a business's data in someone's inbox; the download is written as it is sent, so its size is not held in memory), and asking ALYR for an export (the client waits on us, and we would handle their data by hand).

**Revisit when** a business is too large to download while the owner waits, or the terms (ALY-98) say what happens to a closed business's data.

## D-061 · Company mail moves to Zoho Mail
**Date** 28 Oct 2026 (the move was made on 25 Oct 2026) · **Status** Accepted (the founder, 25 Oct 2026: "i want zoho email", then "i want akmal@alyr.qa running and working receiving and sending") · Replaces the mail-in half of D-029

**Decision.**
- alyr.qa's mail goes to **Zoho Mail** (free plan, 5 licences, Zoho's `.com` data centre). MX `mx.zoho.com` (10), `mx2` (20), `mx3` (50); SPF `include:zohomail.com` added beside Cloudflare's; DKIM selector `zmail` (2048-bit), verified in Zoho on 26 Oct.
- One mailbox, `hello@alyr.qa` (the Zoho super administrator), with **akmal@** and **security@** as aliases that receive and send. A second mailbox, **beevi.jinan@alyr.qa**, for the company's registered owner, who holds the Meta business portfolio's admin role and receives Meta's business notices.
- **Resend still sends the product's email** (sign-in codes, reports, documents) from `send.alyr.qa`, as D-029 says. Its records are untouched.
- Cloudflare Email Routing is no longer used. Its rules still exist and do nothing (Cloudflare marks it "misconfigured" because the MX records are Zoho's).

**Why.** Forwarding to a personal Gmail could not send as @alyr.qa, and Meta's business verification needed company addresses that work both ways.

**Data.** Zoho is outside Qatar and may hold a customer's or a merchant's message when they write to us: a row in `docs/data-residency.md`. No merchant data is routed through it.

**Revisit when** ALYR needs shared inboxes or more than five mailboxes (Zoho's paid plan, or the startup programme's mail, ALY-55), or a lawyer says company mail must stay in Qatar (ALY-51).

---


## D-069 · One customer at a time per resource, not per shop
**Date** 28 Oct 2026 · **Status** Accepted (the founder's 28 Oct instruction to build the open items of ALY-27) · Linear ALY-258, step 2 of ALY-27 · Spec `specs/026-bookable-resources/spec.md`

**Where we were.** Since migration 0010 the database refused any two overlapping bookings of one shop. A salon with two chairs, a clinic with two doctors or a workshop with two technicians could take one customer at a time, and onboarding already offers these businesses a self-serve path (D-031).

**The decision.**
- A shop may list **resources** (a chair, a person, a room). The rule becomes one customer at a time **per resource**.
- A shop with **no resources behaves exactly as before**. Nothing was migrated; a shop opts in by adding its first resource, which takes over the bookings still to come so they keep blocking it.
- A time is free when at least one resource that does the service is free; a booking takes the first free one in the shop's order (or the one asked for), under the shop's lock; a move keeps its resource when it can.
- A service can be narrowed to some resources; none narrowed means all.
- A resource is switched off, not deleted (a booking points at it), and the last active one cannot be switched off.
- The database stays the last guard: `bookings_no_overlap` now holds per `coalesce(resource_id, tenant_id)`.
- Owners and admins change resources; agents can read them.

**Rejected.**
- *A capacity number per shop* ("2 at a time"). It cannot say which chair, whose calendar or which service needs which, and it would have to be thrown away for the first shop that needs a person's own diary.
- *Migrating every existing shop into one default resource.* Nothing to gain, and it would change what every existing shop's database rule means for a feature they did not ask for.
- *Letting customers choose the resource from day one.* The engine accepts a choice; the booking page offers none until a shop asks for it.

**Revisit when.** A shop needs a resource's own hours, days off or a login (a stylist's own calendar), or assignment by least busy instead of first free, which concentrates the day on the first chair.

## D-063 · Order businesses get a self-serve onboarding path, over the Catalog's own APIs
**Date** 28 Oct 2026 · **Status** Accepted (the founder, 28 Oct, in chat after the onboarding review: "it can be both in-person and auto, also focus on auto onboarding, in person I can just add through my admin console"; "ignore the money part, we will add it once our bank and payment stuff is done") · Linear ALY-164, ALY-168, epic ALY-163 · Spec `specs/027-order-onboarding/spec.md` · Builds on D-049 (one engine, three doors), D-053 (nothing is paid first) and D-055 (pay on collection)

**Where we were.** Every business that sells things (restaurant, bakery, grocery, shop, fashion) was created with the `assisted` way: one screen saying ALYR sets up the rest, and a setup request in `/ops`. Only appointment businesses could finish setup alone. The readiness check (D-049) already knows what an order business needs (a live item, a way to pay, a test order, a plan); what was missing was the screens, and a type could not even be switched to self-serve.

**The decision.**
- **A third way of working, `orders`,** for restaurant, bakery, grocery, shop and fashion: `products`, `handover`, `try`, `plan`, `golive`. Wholesale (credit, price groups) and travel (requests) stay assisted.
- **Thin screens over APIs that exist.** Each step calls the Catalog, the delivery settings, the features switch and the payment ways the workspace already uses, so there is one source of truth and nothing is built twice. The Catalog stays the place for photos, sizes and file import; `/start` links to it.
- **One flow for both doors.** A client who signs up alone and one the founder creates from the `/ops` console go through the same steps (D-049). The sales link and assisted mode (ALY-216, ALY-215) are later.
- **Nothing changes until the founder switches a type** in `/ops` (D-032). The default stays `with_alyr`; the switch can now be set to `self_serve` for an order type.
- **No hours step for order businesses.** The order page decides availability from each item's own schedule (`modules/items/schedule.py`), not from `business_hours`, and a type's starting notice rule is a starting value for new items, not a stored shop setting. Opening hours are required only for bookings (D-049). An hours screen would collect numbers nothing reads, so it waits until something does, or until a shop-level starting rule is stored.
- **Money waits** (founder, 28 Oct). The setup fee for a self-serve client, when the first charge is taken and the site's price text stay open until the bank and payment side exists. The plan and pay steps are as D-053 built them.
- **Test orders are flagged and cancelled** (ALY-168, D-064): `orders.is_test` marks an order made by the owner's test customer, ending the test cancels it and returns its stock, and a guard test fails if a query that counts orders ignores the flag, the same pattern as the contact merge (D-045). 19 files read the orders table, so the guard is what makes "test orders never count in reports, the Agent or the money-back result" stay true.

**Chosen over** rebuilding item entry inside `/start` (it would duplicate the Catalog and drift from it), a single "ask ALYR to do it" step for order businesses (the status quo; it does not scale past the founder's own hands and fails the "no support" promise), and a shop-wide ordering-hours setting (a second source of truth beside the item schedules).

**Revisit when** an owner needs more than a flat delivery fee at setup (zones are in the Catalog's Delivery screen), when wholesale needs its own path (price groups and credit), or when the onboarding agent (ALY-174, ALY-175) proposes the catalogue from a menu photo: it would fill this step's items, and the owner would still approve them.

---

## D-077 · The worker runs several jobs at once, one customer's in order
**Date** 29 Oct 2026 · **Status** Accepted (go-live checklist item 34 is Claude's, and the founder's instruction of 29 Oct was to finish the items in Claude's scope; the number is one setting) · Linear ALY-276 (PERF-4, PERF-11) · Changes how D-010's queue is run, not what it stores

**Where we were.** The worker ran one job at a time and opened a new HTTP connection to Meta for every send. A send mostly waits for Meta (about 300 ms), so the whole platform sent about 3 to 4 messages a second; the go-live audit measured a reply's p95 at 81 s at 5 messages a second. A deploy stopped the worker in the middle of a batch, and the jobs it had claimed waited five minutes to count as abandoned.

**The decision.**
- **Several jobs at once:** `ALYR_JOBS_CONCURRENCY`, 5 by default. A running job can hold two database connections at a moment, and a process has a pool of 10, so the number stays at most half the pool.
- **A customer's jobs stay in order.** A job about one customer names them in its payload (a send names the contact, a received message its sender); jobs with the same customer in one shop run one after another in the order they were queued, and the next batch is claimed only when this one is done. A job's time in the queue is the clock's, not its transaction's start, so two messages queued in one transaction keep their order too (before, they had the same time and could go either way). Jobs about no one in particular run on their own.
- **One HTTP client for Meta,** kept open between sends, with the same ten-second limit on a send.
- **On SIGTERM** the worker finishes the jobs it started, puts the ones it claimed but had not started back in the queue with their attempt unspent, and stops.

**Measured** with a stand-in for Meta at 300 ms a send: 40 sends to 40 customers took 12.2 s one at a time and 2.5 s five at a time.

**Chosen over** one worker process per job (more connections, which the database tier cannot spare: ALY-276 PERF-9), running a whole batch at once without lanes (two messages to one customer could arrive the wrong way round), and a lane column in the queue (the payload already says who a job is about).

**Revisit when** one worker is not enough at peak (then a second instance: lanes keep order within a process, not across two), or the database tier grows (then more at once).

## D-078 · Heavy work stays off the customer's path
**Date** 29 Oct 2026 · **Status** Accepted (go-live checklist item 35 is Claude's, and the founder's instruction of 29 Oct was to finish the items in Claude's scope) · Linear ALY-276 (PERF-5, PERF-6, PERF-8, PERF-12) · Builds on D-077 (several jobs at once) and D-076 (the read-only order page)

**Where we were.** The go-live audit found four ways heavy work got in a customer's way.
- At nine on Sunday every shop's weekly report is due at once, and the queue took jobs in the order they were due: 300 reports stood in front of a customer's message (p50 89 s, p95 166 s).
- A PDF was drawn in a thread of the API's own process, and the weekly card in the worker's event loop itself. Drawing holds the interpreter while it runs, so every request and job of that process waited (webhooks from Meta at p95 16 s during a burst).
- A document sent on WhatsApp was stored twice, in `document_files` and beside its message, and kept for good (at 300 shops the 10 GB disk filled in about six weeks).
- The order page took six connections from the pool and ran 46 statements for one page, and made every item's row to send 48.

**The decision.**
- **Customers first.** A job kind is registered as `background` when no customer waits for it: the weekly report, a photo for the store, photos from an import, an event for a shop's own system. The claim takes every customer's job that is due first, then no more background jobs than the runner runs at once. A background job that has waited 15 minutes takes its turn like any other, so a steady stream of messages delays a report and never stops it. The reports keep their time (nine on Sunday, as the site promises) rather than being spread over the hour: with this order and five jobs at once they no longer hold anyone up.
- **Drawing in a process of its own** (`core/drawing.py`): one process beside the API or the worker, started the first time something is drawn, and started again if it dies. Measured on one CPU, 24 receipts drawn four at a time: the event loop's delay was 65 ms at p95 with threads and 1 ms with the process, in the same total time. It costs about 60 MB.
- **A sent document's PDF is stored once.** The message points at the document whose file it carries (`message_media.document_id`, migration 0070); a picture with no other copy is still kept beside its message.
- **The order page in one transaction.** The router's module check keeps the shop it looked up, and the page reads the shop's features once and makes only the rows it sends (all of them for a search, which reads every item's words). 200 items, 48 on the page: 6 connections and 46 statements became 3 and 30; 32.8 ms became 23.9 ms (median, on a laptop).

**Still drawn while the number is held.** A document's PDF is drawn inside the transaction that takes its number, so the series stays locked (and a connection held) for the drawing, about 0.2 s. Drawing it after the commit would need the paper's look (the shop's colours, logo and stamp) copied onto each document, or a document could be drawn later with a newer logo. Documents are off for every shop until the product lead switches them on (`catalog.py`); this is to do before many shops use them.

**Chosen over** a priority column in the queue (the kind already says it, and a column would need every enqueue to set it), spreading the reports over the hour (the site says nine), more drawing processes (each instance has one CPU), and, for the order page, paging in SQL and a short cache of the catalog (the bigger change, measured against today's sizes first: the page now makes only the rows it sends; a shop's whole catalog is still read for each page).

**Revisit when** a shop's catalog passes about a thousand items or the load test before the fiftieth shop (go-live gate 3) shows the page as the limit (then paging in SQL, or a cache of a few seconds), or documents are switched on for many shops (then drawing after the commit, above).

## D-064 · The owner's test order is marked in the database, counted nowhere, and cancelled when the test ends
**Date** 28 Oct 2026 · **Status** Accepted (built under the founder's go-ahead for the order path, 28 Oct: "Start part 3"; the rules are the issue's own: test orders never count in reports, the Agent or the money-back result) · Linear ALY-168, epic ALY-163 · Spec `specs/028-order-test/spec.md` · Builds on D-031 (the private test line) and D-063 (the order path)

**Where we were.** An appointment business ends setup by booking a test visit on its private test line, and the test booking is cancelled when the owner opens the workspace. An order business had no test: the readiness check looked for an order by the test customer, but nothing made one safe. An order placed on the test line was an ordinary order: it was counted in the Agent, the weekly report and the margins, it held stock, and nothing took it back.

**The decision.**
- **The order says what it is.** `orders.is_test` (migration 0056), set by a **database trigger** when an order is inserted for a contact whose `wa_user_id` starts with `TEST.`. A trigger, not application code, so no way of making an order (the order page, the chat, a file import, connected mode, a seed) can forget it; nothing in the application writes the column, and a test checks that.
- **Counted nowhere, and a guard that keeps it so.** Every query that adds orders up leaves test orders out. A test reads every SQL string in `src/alyr` and fails for any query that reads `orders` without naming `is_test` unless it is on a short list with the reason it need not (one order by its ID, one customer's own history). The next report someone writes cannot forget the mark without a test failing and naming the query.
- **The owner's test chat is also left out of the customer and message counts** (the Agent's and the weekly inbox section's), because a test order cannot be "nothing" while its chat is a new customer and three messages. The workspace's own "unanswered" count still shows the open test chat while the owner tests, and finishing closes it, as for bookings.
- **No money, no documents, no refund.** A test order is pay on collection whatever the page offered, cannot be marked paid, never gets a receipt or an invoice (a number in the documents' gapless sequence is never spent on it), and cancelling it raises no refund.
- **Real stock, returned.** It takes stock like any order, so the owner sees the shop behave. Finishing cancels it whatever state it reached and returns the stock in the same transaction, without telling the test customer.
- **The path is built, and moves no one.** `presets.BUILT_WAYS` now lists `orders`, so the back office can switch an order type to self-serve. Every type stays set up with ALYR until the founder switches it in `/ops` (D-032, D-063).

**Chosen over** a flag set by the page that places the order (it would be forgotten by the chat and by every later way of making an order), marking the test customer's contact and joining to it in each report (every report would need the join, and a missed one is invisible), deleting the test order at the end (history and stock movements would disappear; a cancelled order with its stock returned is the booking test's own pattern), and a separate "test" table (the order page, the list and the messages would all need to learn a second kind of order).

**Revisit when** online payment can be tested on the pay page (the test then needs a stand-in that moves no money), when the customer-side counts (conversations, messages, new customers) are read by many more reports and a second guard is worth writing for contacts, or when a shop's numbering must be gapless for orders as well as documents.

---

## D-079 · Staff are told about a new order on WhatsApp, when the owner asks for it
**Date** 29 Oct 2026 · **Status** Accepted (go-live checklist item 42 is Claude's, and the founder's instruction of 29 Oct was to finish the items in Claude's scope) · Tracked under ALY-266 (Linear's free issue limit) · Spec `specs/039-new-order-alerts/spec.md` · Builds on D-039 (staff numbers, manager alerts) and D-064 (the test order)

**Where we were.** A new order showed only on an open workspace screen, so an order waited until somebody looked. The staff already talk to the shop's number (D-039), and the managers are told there about low stock and refunds.

**The decision.**
- **A "New orders" switch on each staff number** (`contacts.order_alerts`, migration 0071), beside "Manager" in the Catalog's settings and on the form that adds a number. Off by default, and **no fallback**: unlike the stock alerts, which fall back to the managers and then to the report's numbers, nobody is told until the owner marks a number, because a busy shop would otherwise be sent a message per order on numbers that never asked.
- **What is sent:** the order's number and total, the customer's name (not their number), up to eight lines, how it goes (pickup, or delivery with its area and day, and the table) and how it is paid, and the link to confirm it. In the staff member's language. Inside the number's 24-hour window it is ordinary text; outside it, the utility template `order_new_staff`, which Meta must approve first (ALY-172).
- **A job queued with the order**, only when some number is marked, so placing an order never waits for WhatsApp; the outbound layer checks consent and the window as for every other message.
- **Never for the owner's test order** (D-064).

**Chosen over** telling the managers by default (a message per order to people who did not ask), web push to the workspace (it goes through Google's and Apple's servers outside Qatar: a `docs/data-residency.md` entry and the founder's decision come first; the owner's own number is the shop's number under Meta coexistence, so marking a second number or the workspace reaches the owner meanwhile), and a quiet time at night (an order at 23:00 needs a restaurant open late to know at once).

**Revisit when** the template is approved and in use (then measure how many are sent outside the window, which Meta charges), the founder decides on web push, or shops ask for new bookings the same way.

## D-067 · Terms and the privacy notice are versions ALYR publishes; an owner accepts them at sign-up and again when a new one is published, in a record nobody can edit
**Date** 28 Oct 2026 · **Status** Accepted (built under the founder's instruction of 28 Oct to finish automatic onboarding; the shape is the issue's own) · Linear ALY-167, epic ALY-163 · Spec `specs/031-terms-acceptance/spec.md` · Builds on D-031 (self-serve sign-up) and D-049 (the readiness check)

**Where we were.** `/start` never showed or asked for acceptance of the customer agreement or the privacy notice. The privacy notice was published on 28 Oct (ALY-72); the customer agreement is a draft for the lawyer (ALY-98, ALY-51). Sign-up is closed in production, and it cannot open without a record that each owner was shown the terms.

**The decision.**
- **Versions are data ALYR publishes** (`terms_versions`, migration 0059): kind (customer agreement or privacy notice), version, the page in English and in Arabic, what changed. The newest of each kind is current. **A published version never changes**: the application's own database role has no update or delete on it, and a correction is a new version.
- **Acceptance is the owner's, recorded once per business and version** (`terms_acceptances`, append-only in the grants): who, when, the address (read by `ratelimit.client_address`, so a visitor cannot choose it) and the browser. A test tries to change and remove both tables' rows as the application's role and is refused.
- **No business without it.** Creating a business needs every current version ticked; without it nothing is created and the sign-up token is not spent. A new version asks every owner once: a banner in the workspace for the owner and admins until accepted, and a line on the go-live list (`readiness`, "terms") that is part of "ready".
- **The customer agreement is not seeded.** Its wording is the lawyer's. The privacy notice as published is version one, so owners accept that today; the founder publishes the agreement from the back office (`/ops/terms`) when it is ready, which asks every owner once. Nothing is claimed about an agreement before then.
- **Existing businesses are asked, not blocked.** The banner and the go-live line ask; their workspaces keep working. Blocking an owner who will not accept is for the founder and the lawyer.

**Chosen over** a single "accept" flag on the business (it cannot say which version, and a new version would need a migration), terms as files in the repository (publishing would be a deploy, and the record could not point at a version), accepting inside the same database function that creates the business (the version list would have to be passed in and trusted), and blocking existing owners at the door of the workspace (a legal call, not an engineering default).

**Data.** The address and browser of the owner are stored with the acceptance, in the Qatar database, as evidence, for as long as the business exists. Add this to the record of processing (ALY-120).

**Revisit when** the lawyer's agreement is ready (publish it), when a second person per business must accept for themselves (staff terms), or when an owner who will not accept must be stopped (the lawyer's call).

---

## D-068 · An owner who stops partway through setup gets two emails to come back, then none, and can stop them from the link
**Date** 28 Oct 2026 · **Status** Accepted (built under the founder's instruction of 28 Oct to finish automatic onboarding; the shape is the issue's own) · Linear ALY-171, epic ALY-163 · Spec `specs/032-resume-reminders/spec.md` · Builds on D-031, D-049 (the funnel, ALY-169) and D-029 (email)

**Where we were.** The step an owner stopped on was saved on the business, so `/start` reopened there, but nothing brought them back. The funnel could show where owners go quiet (ALY-169) and could do nothing about it.

**The decision.**
- **Two emails, then none.** One 24 hours after the owner last moved in setup, naming the next step with a link to `/start`; a second after three days (and a day after the first). Never a third, never after setup is finished or the business is live, never when the owner switched them off.
- **The owner's language, kept on the business.** The sign-up screen sends the language it is in, and `/start` keeps the record equal to the screen after every switch, so the email is written in the language they read (English or Arabic, not both). The words for every step of every way are in `core/resume.py`.
- **Stopping is one click from the email, no sign-in.** The link at the foot is a signed token for that business and that purpose (a fourth purpose beside order, booking and document; none opens another's page), valid a year, with no name or address in it. The record of reminders holds no address.
- **At most once.** The reminder is recorded before it is sent and never retried; a missed reminder is better than two. Which businesses are due is a database function that reads across every business as the table owner, because the worker has none in scope; a second worker cannot send the same one (unique per business and number).
- **Counted in the funnel.** The back office sees how many reminders went and how many owners came back (opened setup again after one).
- **Email only for now.** WhatsApp waits for ALYR's own live number and an approved template. The button opens `/start`, where the owner enters the code ALYR emails them; a one-tap sign-in link is not added.

**Chosen over** a daily digest of stuck businesses for the founder to chase by hand (it does not scale and the owner hears nothing), a drip of five or more emails (an owner who has not come back after two will not be won by more, and the sign-up address is ALYR's to protect), a magic sign-in link in the email (a sign-in token in an inbox is a bigger security decision than a reminder is worth), and guessing the language from the address or the business name.

**Revisit when** ALYR has its own live WhatsApp number (the same reminder there, as a template), when the funnel shows the second email brings nobody back (drop it) or the first brings few (change the wording or the time), or when a one-tap sign-in is wanted for other reasons.

## D-044 · Shops get paid online through their own account, opened from inside ALYR (model B), or one they already have (model A)
**Date** 20 Oct 2026 · **Status** Accepted (founder, 20 Oct, in the project thread: "plan model B ... as another option for model A", and that it happens at onboarding) · Linear ALY-155 (ALY-156, ALY-157, ALY-158, ALY-159, ALY-160; ALY-17 and ALY-5 updated) · Research: the Claude Doc "Alyr payment layer: analysis and strategy" (https://claude.ai/code/artifact/d555d6fb-7540-4188-9015-cbadd227cdcd) · Keeps hard rule 3 (non-custodial); changes only how a shop gets its account. (The number: D-043 is taken by the open pull request #87.)

**Where we were.** ALY-17 assumed each shop applies to SADAD, SkipCash or Dibsy by itself and pastes its keys into ALYR. That works for a bakery chain that already has a provider, and fails for a home baker who has never opened one: every shop would need coaching, and onboarding would not run without ALYR staff.

**The decision.**
- **Model B is the default.** The onboarding step "Get paid online" offers "Open my ALYR Payments account": one form inside ALYR (QID, home business licence or CR, IBAN), sent through the partner provider's API. The provider runs KYC and opens the account **in the shop's name**; its webhook moves the account to Live and payment links switch on by themselves. Staff see only rejected or stuck accounts, in /ops (ALY-158).
- **Model A stays as the other door.** "I already have SADAD, SkipCash, Dibsy or MyFatoorah" connects the shop's existing account (ALY-157).
- **One adapter for both** (ALY-17): open or connect an account, create a payment, read its status, refund, receive signed webhooks; authorize and capture later (ALY-160). The pay page, receipts and reports never know which door a shop used.
- **The shop is always the merchant of record.** Its name is on the customer's statement, the provider pays its own bank, and refunds and disputes are on its account. ALYR stores references and statuses, never card data or balances.
- **The step never blocks going live.** Until the account is approved the shop takes cash and transfers, recorded by hand (already built).
- **Partner order, to confirm in ALY-5:** Tap Payments first (QCB-licensed, licensed in all six GCC countries, the only Qatar-licensed provider found with public documentation for opening merchant accounts through a platform's API), SADAD second (published prices, direct NAPS), MyFatoorah reserve (supplier API with document upload and an approval webhook).
- **ALYR's income from payments:** a revenue share from the partner first; a platform fee inside the payment only where the provider supports it and the shop pays no more than it would directly; monthly billing for model A.

**Rejected.**
- *Model C, ALYR as the merchant of record that collects and splits (a marketplace).* ALYR would hold customers' money for days and carry chargebacks (Tap's marketplace documents say so), which looks like a payment service under QCB's Payment Services Regulation. Not planned; the lawyer is asked on ALY-32 whether it could serve marketplace orders later.
- *Model A only.* Every shop without a provider would need ALYR staff to get paid, which breaks self-service onboarding.
- *Stripe or another global provider.* Stripe does not accept Qatar businesses; the others serve large merchants and lack NAPS debit.

**Not confirmed.** Whether Tap's platform API opens Qatar accounts, its Qatar prices and NAPS routing, payout times, whether providers accept a home business licence instead of a CR, and whether a platform fee is possible: the 12 questions in ALY-5. Whether model B needs any licence for ALYR: ALY-32.

**Revisit when.** ALY-5's answers come back (SADAD or MyFatoorah may lead instead of Tap); the lawyer answers on ALY-32; ALYR enters another GCC country.

Updated by D-072 (28 Oct 2026): Tap is no longer the automatic first partner, and opening an account by API waits until a provider proves it opens the shop's own account.

## D-062 · The homepage hero is the explainer film
**Date** 28 Oct 2026 · **Status** Accepted (the founder, 28 Oct 2026, after reviewing four Framer prototypes of the hero, in his words, relayed in the work's brief: "go with D and publish to home page") · Branch `aly-hero-film` · Prototype: `docs/doodle-study/04-d-log.md` in the doodle worktree (`D:/alyr-doodle`) (05D, "Explainer") · Log: `docs/framer-review/09-hero-film-log.md`

**Decision.**
- The hero of `/` and `/ar` is a film of one afternoon at the fictional Qirfa Bakery, Thursday 15:58 to 16:20, told in ALYR's own screens on a Carbon plate cut by the 45° fold, beside the headline: orders #1440 to #1442 moving through New, Confirmed, Ready and Done, a booking and its reminder, credit owed and the balance that needs a look, three lanes (Orders, Bookings, Money) at once, ending on the ALYR Agent home: "Week so far: 50 orders, QAR 8,520". It loops (about 36 s at pace 1.3), as D-059 allows.
- **The hero's live ALYR Agent figure (D-058) leaves the hero.** The ALYR Agent section further down the homepage keeps its figure, and `/agent` keeps its live figure, unchanged.
- This is principle 6, "the product is the illustration", in motion: real screens, real words, one fictional business, nothing drawn that the product does not do.

**Conditions** (D-058's and D-059's, and these).
- A Pause control ("Pause" / «إيقاف»); it stops off screen and in a hidden tab; reduced motion and no scripts show one composed still (the ALYR Agent home at 16:20), which is also the HTML and the film's first frame.
- Every number agrees with the homepage's sample at 16:20 and with the others in every frame; the team confirms and moves the orders on, ALYR sends the messages; nothing is paid by link and no document is sent (ALYR Docs is off for every shop); one #1442 sitewide.
- The headline stays clear of the fold and is the page's slogan; the homepage's Lighthouse no worse than before.

**Revisit when** the founder or a visitor finds it busy or slow (`--pace` tunes all of it), or the product's screens change (the film draws them from the products frame's drawings and the real dashboard, so they follow).


## D-076 · A shop's rows are found without reading every other shop's
**Date** 29 Oct 2026 · **Status** Accepted (go-live checklist item 33 is Claude's, and the founder's instruction of 29 Oct was to finish the items in Claude's scope) · Linear ALY-275 (PERF-2, PERF-3, PERF-13) · Migration 0069 · Keeps D-002 (forced row-level security) and D-010 (the job queue in PostgreSQL)

**Where we were.** Row-level security adds "this shop only" to every query, but several tables had no index that starts with the shop. An order's lines were found by reading every shop's lines; the catalog's "sold" counts read them all too. Every job claim also looked through the whole queue for jobs left running by a process that died. The go-live audit (29 Oct, a copy at production sizes: 300 shops, 50k orders, 244k jobs) measured the order page at 26 requests a second and that look at 91% of the database's time in a burst of messages. And the order page could write: it made a shop's default price group on the first read that found none.

**The decision.**
- **Every table that holds a shop's rows has an index whose first column is `tenant_id`.** `tests/test_tenant_isolation.py` fails for a table without one. A partial index counts: it covers the rows the shop works with. Migration 0069 adds seventeen indexes: for the twelve tables that had none (the job queue among them), and for orders by customer and by date.
- **A query on `jobs` names the shop** (`jobs.THIS_SHOP`) as well as relying on the policy: the policy also lets the worker see every shop, and that "or" keeps PostgreSQL from using an index on the shop by itself.
- **The worker looks for abandoned jobs once a minute,** among the running ones only (`jobs_running`), not on every claim. A job counts as abandoned after five minutes, so a minute more changes nothing for anyone.
- **A shop is made with its default price group,** by the database (a trigger on `tenants`), whoever makes the shop: sign-up, the back office, a seed or a test. Shops without one got it in the migration. Reading the group never writes; a reset of a demo shop makes it again.
- **The customer's order page reads in a read-only transaction.** PostgreSQL refuses a write there, so a write that creeps into a page fails its tests instead of slowing every page.

**Measured** on a copy with 300 shops, 45k orders, 135k lines and 244k jobs, as the app role inside one shop, median of 15: an order's lines 13 ms → 0.2 ms; the catalog's sold counts 39 ms → 0.3 ms; the look for abandoned jobs 26 ms → 0.3 ms (and once a minute instead of on every claim); "is an alert for this item already waiting" 0.8 ms → 0.1 ms.

**Chosen over** an index on every column a query filters by (more writes on every insert for little gain at 50 shops), dropping the worker's "or" from the jobs policy (it touches tenant separation; naming the shop in the few queries that need it is enough), and making the default group lazily in a separate write before the page (the page would still depend on a write).

**Revisit when** a table grows past a few million rows (then measure the plans again), or the order page moves to a read replica (it is ready: it only reads).

## D-070 · Product analytics with PostHog, at two levels the visitor chooses
**Date** 28–29 Oct 2026 · **Status** Accepted. The founder set up PostHog (startup credits) and asked for "the best out of this solution" on 29 Oct, after checking that no Qatar rule forbids it.

**Decision.** ALYR measures alyr.qa, onboarding (`/start`) and the workspace (`/app`) with PostHog Cloud, EU region. A small consent prompt (English and Arabic) offers two levels.

*Until a choice is made, or after "No thanks": counted without cookies* (PostHog's cookieless server hash, project setting on). This level covers:
- page views;
- clicks (autocapture);
- errors and Core Web Vitals;
- named events:
  - `cta_click` (button, channel, page);
  - the onboarding steps (`onboarding_*`).

The browser keeps only the choice and, for the visit, the link's source code.

*After "Allow":*
- cookies, so a returning visitor is recognised;
- session recordings and heatmaps;
- surveys;
- a signed-in owner known by their user ID and their business's ID (group analytics).

**Never, at either level** (enforced in `apps/web/app/_analytics/posthog.ts` and in the PostHog project's settings):
- **Pages that never load PostHog:** the customer pages (`/s`, `/b`, `/pay`, `/t`) and the back office (`/ops`). They are also on the project's recording blocklist.
- **No recording of the inbox, ever.** This is the founder's rule that ALYR never sees customers' conversations.
- **In onboarding and the workspace, all text is masked in recordings and in captured clicks.** That covers labels too, so a click is known by its place on the screen, not by what it says.
- **Every input is masked everywhere.**
- **No names, emails or phone numbers as properties.**
- **No IDs or query strings in addresses** beyond the source codes. Addresses are cut to their path, with IDs replaced.
- **No network bodies or headers, and no console logs.**
- **IP addresses are discarded.**

Recordings are kept 30 days, and the shortest kept is 2 seconds.

**Is this allowed in Qatar?** No Qatar rule we found forbids analytics or recordings. The PDPPL (Law 13 of 2016) asks for transparency, a lawful purpose, security and respect for people's choices, and secondary sources read it as asking for consent to cookies and tracking. This setup meets the stricter reading: cookies and recordings only with consent, a notice that says what happens, and the choice can be changed on `/privacy`. The data sits in the EU, which the register lists. To confirm with the lawyer (ALY-51).

**How it travels.** Browsers send events to our own address, `/ingest`, which forwards them to PostHog's EU region: Next.js rewrites in the app, `site-worker.js` on alyr.qa. So the security policy stays "self only" and ad blockers do not break the counts. The worker strips cookies and passes the visitor's address only for the cookieless hash.

**Key.** `NEXT_PUBLIC_POSTHOG_KEY` (the project key, public by design) at build time:
- the repository variable `POSTHOG_PROJECT_KEY` for the Google Cloud deploy;
- `.env.local` for the site build.

Without it, analytics is off everywhere.

**Dashboard.** "ALYR growth" in PostHog, with 10 charts:
- site visits and page views;
- contact presses by channel, page and source;
- visit to contact press;
- the onboarding funnel from code sent to finish;
- steps reached;
- businesses created by type;
- workspace sections.

**Not yet:**
- server-side events from the API (booking made, order paid, the money-back promise);
- experiments (the homepage headline first);
- the first surveys.

## D-075 · A customer's data: a copy or forgetting, from the conversation; working copies kept 30 days
**Date** 29 Oct 2026 · **Status** Accepted (go-live checklist item 19 is Claude's, and the founder's instruction of 29 Oct was to finish the items in Claude's scope; the periods are constants in one file and change with one line) · Linear ALY-119 (with ALY-120) · Spec `specs/038-customer-data/spec.md` · Keeps D-042 (issued documents are immutable) and D-028 (the activity record)

**Where we were.** The published privacy notice promises that a business's customers can ask to see their data or to be deleted, with the business's agreement. Neither could be done: orders, bookings and credit accounts point at the customer, several tables are append-only, and nothing was ever deleted on a timer (an inbound job keeps the customer's message and number for good).

**The decision.**
- **The business decides, from the customer's conversation.** Owners and admins only: "Download their data" (a JSON file to check and send them) and "Forget this customer" (a check of what goes and what stays, then delete). Both are on the customer's activity record with who did it: that is the log of requests. A request that comes to ALYR is passed to the business.
- **Forgetting deletes the person and keeps the business's sales.** Their number, IDs, name, email, messages, notes, consent record, cart, watches, drafts and any job or sent event naming them go. Orders, bookings, the credit account and payment requests stay as "Forgotten customer · عميل محذوف", without addresses and notes. Issued receipts and invoices are not touched (the law requires the business to keep them; D-042). An open order or a booking to come must be finished first. Writing again makes a new customer.
- **One database function does it,** as the table owner and for the business in scope only, so the append-only tables stay append-only for the app role. A test reads every foreign key to `contacts` and fails if a table has not been decided.
- **Working copies are purged; records are not.** The worker deletes, once a day, jobs finished more than 30 days ago, jobs that failed for good more than 90 days ago, and handled WhatsApp message IDs older than 30 days (Meta resends for up to 7). A business's messages and records are kept while it uses ALYR, as the notice says.

**Chosen over** deleting the customer's sales with them (the business's books would stop adding up, and an invoice must be kept), blanking every field but leaving the messages (the messages are most of what a person would want gone), a back-office procedure run by ALYR staff (the notice says the business decides, and ALYR staff should not read a business's customers to find one), a timer on messages too (the notice promises none and the records are the business's), and keeping jobs for good (an inbound job is a second copy of every message, with the number).

**Revisit when** the lawyer answers ALY-51 (retention periods, what an invoice must keep), a business can stop using ALYR (item 39: its data goes 60 days later), or a customer can ask from WhatsApp directly.

*Updated by D-116 (30 Oct 2026): item 39's deletion is built (spec 042); "a business's messages and records are kept while it uses ALYR" is unchanged.*

## D-071 · The homepage plays like a video
**Date** 29 Oct 2026 · **Status** Accepted (the founder, 29 Oct 2026: "all animations should start right away. In the homepage also remove the pause button, it should feel like a video. Now it's taking a few seconds to start the motion"; asked how far, the founder chose "hide until hover or Tab") · Branch `aly-motion-now`

**Decision.**
- **The film starts at load,** not when the page is idle, and each of its steps waits a frame, not an idle moment. Its first frame (`STILL`, the HTML and the reduced-motion still) is the last moment of the ALYR Agent home before the fold closes, so it moves at once. Measured on this machine against main: the film started at about 0.7 s instead of 3.3 s on a desktop, and its first big move came about 0.35 s later instead of 2.8 s; with the CPU slowed 4x, about 3.4 s instead of 6.5 s.
- **The homepage's Pause controls are not on show** (the film's, How we work's, the products frame's and the flow's): each fades in while the pointer is over its figure, with keyboard focus, or while paused, as a video player's controls do. A click on the film pauses it and plays it again. This keeps a way to stop the motion (WCAG 2.2.2, D-059) without a control on screen.
- The product pages' Pause controls are unchanged.

**Cost.** The film's canvas is drawn inside the window Lighthouse measures: on the mobile run LCP is unchanged (2.41 s), Total Blocking Time rises (about 300 to 700 ms against 100 to 200 ms) and Speed Index too (the film moves), so the lowest Performance score of three runs falls from about 95 to between 80 and 95 (/ 80, /ar 95 on the last check; axe clean on both at 1440 and 390, light and dark). It changes D-062's condition "the homepage's Lighthouse no worse than before": the founder put the motion first. The re-styling cost of the homepage's `:root:has(...)` rules (task "Remove :root:has() style recalc cost on the site") is most of that blocking time.

**Revisit when** the `:root:has()` work lands (measure again), or the founder finds the hidden control hard to find.

## D-084 · Chairs and people with their own hours, the day from the screen, deposits by the shop's rule, and a review request with no gating
**Date** 29 Oct 2026 · **Status** Accepted (the founder's decision of 29 Oct to build ALY-27 before the salon sales demo, ALY-264; the review request added the same day by the product lead, with the instruction that there is no gating) · Linear ALY-27 · Spec `specs/033-bookings-chairs-deposits/spec.md` · Builds on D-069

**Where we were.** D-069 let a shop list resources and held one customer at a time per resource, in the engine only. A resource had no hours of its own, the customer could not choose one, staff could not add a walk-in or move a booking from the screen, nothing asked a deposit, and nothing asked for a review.

**The decision.**
- **A resource is a person or a place, with its own working hours** (none set: the shop's). Free times are computed per resource. The customer picks **"Anyone"** or one of the people or places that do the service. This reverses D-069's "no customer choice yet": the salon demo and every salon we spoke about book a stylist by name.
- **Staff run the day from the Bookings screen:** a day view by resource; add a walk-in or a booking taken by phone, at any minute; move to another time or resource; cancel; came or didn't come. Every action is on the activity record. Staff never double-book either: the same shop lock and the same database guard.
- **Deposits per service, optional,** a fixed amount or a percentage of the price, asked by **pay link**. The booking holds the time for the shop's pay-link hold (`hold_minutes`, 30 by default, the Catalog's); unpaid at the end, the time is released and the customer told. A paid deposit confirms the booking, makes a **deposit receipt** (Documents, where it is on) and **counts against the final bill**.
- **The shop's own rule** decides a paid deposit on a no-show and on a late cancel (keep or refund), with the hours that make a cancel late. **The customer is shown the rule before paying,** and the booking keeps the rule it was made under. ALYR never moves money (hard rule 3): "refund due" is a note to the shop, which refunds from its own account and marks it done.
- **The payment link is ALYR's stand-in until the shop's payment provider is connected,** and every place that shows it says so.
- **The review request:** per shop, off until the owner turns it on and gives the Google review link. One WhatsApp message when a booking is marked "came" or an order is done, in the customer's language, at most one per customer every 30 days, through the outbound layer (consent, stop, the 24-hour window or a utility template that names the visit). **Everyone is asked the same way: no gating.** ALYR does not first ask whether the customer was happy and send only the happy ones to Google, although ALY-27's first description said so: Google's review policy forbids selectively asking for positive reviews, and a shop caught doing it can lose its reviews. Anyone can reply in the chat, and the owner reads the reply in the inbox.
- **New templates are written, not submitted** to Meta (`booking_deposit_due`, `booking_deposit_paid`, `booking_released`, `booking_cancelled_deposit`, `review_request`): submitting is the founder's go. The resource rides inside the existing templates' blanks, so their approved wording does not change.

**Rejected.**
- *A booking that waits for the deposit before it holds the time.* Two customers could pay for the same slot; the hold is the Catalog's tested pattern.
- *Confirming the booking only when the deposit is paid, with no hold.* The same race, and a customer who has paid would find the time gone.
- *Asking "were you happy?" first, and sending only the happy ones to Google.* Review gating, against Google's policy (above).
- *Letting staff place bookings only on the 30-minute grid.* A walk-in arrives at 4:10.
- *Deposits for bookings staff make.* Staff can record a payment by hand (Documents); a link for a customer standing at the counter is not needed for the demo, and can follow.

**Revisit when.** A shop connects its own payment provider (the stand-in goes); a shop needs days off by date or buffers between visits; a stylist needs a login of her own; Meta refuses a template's category; or a shop asks for assignment by least busy rather than first free.

## D-083 · The per-address rate limits count the address the edge signs
**Date** 29 Oct 2026 · **Status** Proposed (built; the founder approves the production steps in the pull request) · Linear ALY-265, follow-up to ALY-116 · Runbook `docs/runbooks/client-address.md`

**Where we were.** ALY-116's per-address limits count only when `ALYR_CLIENT_IP_HEADER` names where the visitor's address is read from. In production on Google Cloud it names nothing, so they are off. The path is visitor, Cloudflare (`alyr-edge`), Cloud Run (`alyr-web`, which forwards `/api/*` and also calls the API from its server, and `alyr-api`), and the two `run.app` addresses are public.

**The decision.**
- **The edge Worker writes the address and signs it.** `x-alyr-client-ip` from `CF-Connecting-IP` (Cloudflare sets it; a visitor cannot), `x-alyr-client-ip-sig` the HMAC-SHA256 of the address with a key only the Worker and the API hold. Whatever a visitor sent in those two headers, `X-Forwarded-For` or `X-Real-IP` is dropped first.
- **The API believes an address only with a matching signature** (`ALYR_CLIENT_IP_KEYS`, a list so a key can be replaced with no gap). Every other request, with a made-up address, a wrong signature or none, is counted in **one shared bucket** (`unvouched`). A caller who skips the edge therefore cannot pick an address of their own (no fresh allowance per request) and cannot use anybody else's (no visitor who came through the edge is held up by them); the price is that such callers share 20 sign-in codes an hour between them, which is the point.
- **The web app holds no key and checks nothing.** It passes the two headers on: Next's `/api/*` rewrite carries every request header, and its own server-side calls (the order page) copy them from the request they answer, with a test that fails if a new server-side caller does not.
- **The connection's address is never the fallback once a header is named.** The API runs `uvicorn --forwarded-allow-ips '*'`, which makes `request.client` the first `X-Forwarded-For` entry, that is, what the caller wrote.
- **A read-only `GET /api/client-address`** says what the API sees (the address, where it came from, whether the limits are counting), so one script checks the whole path from outside, and a wrong key shows at once.
- **The per-email limits stay as they are** and do not depend on any of this.

**Chosen over** a plain shared-secret header (the secret itself would travel through the web app on every request; a signature is good for one address only), reading Cloud Run's `X-Forwarded-For` by position (Google does not document how it is built, it grows with every hop, and the API's uvicorn setting makes the first entry the caller's), allowing only Cloudflare's published addresses (anyone's Worker comes from them), Google's load balancer with Cloud Armor (about USD 18 a month, D-060), and falling back to the connection's address for unsigned requests (spoofable, above).

**Cost and risk.** One secret in Secret Manager (a few cents a month) and one in the Worker. If the two keys ever differ, every visitor is counted together until fixed, so the check runs the moment the API is switched on and switching off is one command. An API with a header and no keys still believes the header, as ALY-116 shipped (the interim Cloudflare host needs that), and says so when it starts.

**Not covered.** IPv6 is counted per full address, not per `/64`. Cloudflare's own rate-limit rules in front are not set.

**Revisit when** IPv6 visitors are common in the logs, when the interim Cloudflare host is retired for good (then a header without keys can be refused at start-up), or when the API leaves Cloud Run's public addresses for a private path.

---

## D-080 · The order tracking page and the pay page open by signed links that run out; an order's or a payment's ID alone opens nothing
**Date** 29 Oct 2026, the pay page's part 30 Oct · **Status** Accepted (go-live audit finding SEC-8, in ALY-271; Claude's scope under the founder's instruction of 29 Oct to finish the go-live items) · Changes spec 005's "The IDs that stay" for both pages · Builds on D-039 (a customer's signed links)

**Where we were.** The tracking page opened at `/t/<shop's ID>/<order's ID>`: two IDs and no token. ALY-133 kept that because the order's ID is random (122 bits) and cannot be guessed. But it does not have to be guessed. The order's ID is also in the workspace's addresses and in every request log that records them, and it can be forwarded with the link. A link made of it never ran out and could not be ended, so whoever held it saw the order's items, delivery address and staff member for good.

**The decision.**
- **A fifth purpose for signed links, `track`** (`core/links.py`).
  - The token names the order and the shop, and is signed over both.
  - It opens the tracking page only. An order, booking or document link opens nothing there, and a tracking link opens nothing on those pages.
  - It runs out after `ALYR_LINK_DAYS` (60 days). Each message about the order carries a fresh one.
- **The address is `/t/<shop's address name>?t=<token>`**, the shape of the other customer pages.
  - The page sends the token in the `X-Order-Link` header, so no request log of ours holds it. The API answers at `/api/track/<shop>`.
  - The old route by two IDs is gone.
- **A link that has run out, was edited, or belongs to another shop or page** opens a calm page that says what to do in both languages. Nothing in it names an order.
- **Nothing is kept for anyone else:** answers are `private, no-store` and `noindex`, and the page sends no referrer.
- **The pay page gets the same treatment** (SEC-8's second part, 30 Oct, after the payment adapters, ALY-17, PR #169, merged).
  - A sixth purpose, `pay`: the token names one payment request and the shop, opens the pay page only, and runs out after `ALYR_LINK_DAYS`.
  - The address is `/pay/<shop's address name>?t=<token>`; the API answers at `/api/pay/<shop>`, and the stand-in's Pay at `/api/pay/<shop>/complete` (a developer machine only) needs the same token. The old route by two IDs is gone.
  - Every link to it is signed: the order's message and the order page's answer, the credit account's "pay" in the chat, the payment reminders, and the address a provider sends the customer back to.
  - The two pages link to each other by fresh signed links: the tracking page's "Pay now", and the pay page's "Track this order", which is back.

**Chosen over:**
- *Keeping the old address beside the new one for links already sent.* Production has sent none (no WhatsApp traffic yet), and keeping it would keep the hole.
- *A token in the path* (`/t/<shop>/<token>`). The query keeps the shape, the header and the checks of the other customer pages.

**Revisit when** a shop prepares orders further ahead than 60 days, or lets a credit balance stand longer, and its customers find the link has run out.

## D-065 · Owners and staff manage the shop from WhatsApp as well as the portal, through one shared action layer
**Date** 18 Oct 2026 (numbered D-040 until 28 Oct, when it was renumbered: D-040 is ALYR's look) · **Status** Accepted (founder, 18 Oct, in chat: "implement this", after the plan was drawn in Figma https://www.figma.com/design/FymEODsZGzeQTXciYIvYWI) · Linear ALY-130 · Spec `specs/029-owner-actions/spec.md`

**Where we were.** An owner can only change anything in ALYR by signing in to the workspace. The only thing a staff WhatsApp number can do is ask for REPORT. A "staff" number is a flag on a contact (`contacts.role = 'staff'`) that only the seed data sets: nothing proves who holds the number, nothing links it to a login or to the owner, admin or agent role, and nothing says which door an action came through.

**The decision.**
- **One set of actions, several front doors.** Every thing an owner can do or ask is an *action* in `core/actions.py` that takes who is asking (a person, their role, and the channel: portal or WhatsApp). The portal and the WhatsApp commands call the same action, so permissions, modules and the record are written once.
- **A number is trusted only after the person proves it from the phone.** A signed-in person asks the workspace for a one-time code (eight digits, ten minutes, ten wrong guesses kill it) and sends `LINK <code>` from the phone to the shop's number. That links the number to their login. The role is read from their membership each time, so removing the person or changing their role takes effect at once.
- **The activity record says how.** `activity` gains a `channel` (portal, whatsapp, system). Linking and unlinking a number are on the record.
- **Phases.** 0: link a number, the permission table, the action layer. 1: read-only commands (TODAY, ORDERS, BOOKINGS, OWED, HELP; REPORT as before), in English and Arabic. 2 (edits that ask YES and offer UNDO), 3 (operate) and 4 (nudges, AI drafts) are separate issues.
- **No AI.** Commands are rules (D-012). A model only comes in phase 4, after the data-location answer (ALY-51).
- **Agents see no money** (D-035) in chat either: no totals, no amounts owed.

**What it changes in earlier decisions.** The rule "no new modules until 10 paying customers" (`operating-model.md`) was waived only for the Catalog (D-039). This is a second, smaller exception: it adds no new product, only a second way into the ones that exist, and only its first two phases are built. **The gate before phase 2 stays:** a named pilot owner says which five edits they want (ALY-58). Phases 2 to 4 are not built on a guess.

**Rejected.**
- *A separate WhatsApp bot with its own logic.* It would drift from the portal and need its own permissions and record.
- *Trusting any `staff` contact.* The flag proves nothing about who is typing; a recycled or shared number would hold the owner's keys.
- *Linking by phone number typed into the portal.* Phone numbers are optional in WhatsApp's user-ID world (D-009), so a typed number cannot be matched to the sender. A code sent from the phone works with either.
- *Letting AI interpret free text from day one.* Free tiers train on prompts (D-012); the data-location question is open.

**Revisit when.** Owners ask for commands the rules cannot understand (then phase 4 with a model), or a shop needs more than one number per person, or Meta's pricing makes nudges outside the 24-hour window too costly (ALY-64).

## D-091 · Recovery targets, and an alert counts only when it reaches a phone
**Date** 30 Oct 2026 · **Status** Proposed (written by Claude in ALY-277 for the founder to accept or change) · Linear ALY-277 · Builds on D-060

**The decision.**
- **Targets.** Data lost in a disaster: under 10 minutes (RPO). Time to be back from the decision to restore: about 15 minutes, planned as 30 (RTO). Measured on 30 Oct 2026 with the data as small as it is today (`docs/audit/restore-2026-10-30.md`); repeated at ten customers and after any change to the database tier.
- **A restore is always a point-in-time clone to a new instance**, never in place. The clone has a new private address and a new name, so both database secrets are rewritten and the API and worker restarted (`infra/gcp/restore.sh`, `docs/runbooks/restore-rehearsal.md`). No standby database until a paying client needs a firmer RTO.
- **An alert reaches a phone or it does not count.** Every alert policy and both budgets go to every notification channel that can deliver; email alone is a log. The phone is the Google Cloud app, added by the founder (`infra/gcp/README.md`, 8b); `infra/gcp/monitoring.sh test-fire` proves it.
- **What is watched, beyond the uptime checks:** the database's CPU (80% for 10 minutes), disk (80%) and connections (over 40 of 50), a failed automatic backup, no backup in 30 hours, the nightly export failing to start, no export file in 26 hours, and cost with credits excluded (USD 150 a month) beside the existing budget that counts them.

**Why.** The go-live audit of 29 Oct found alerts sent only to an email alias and never test-fired, nothing watching the database or the backups, a budget that cannot alert while credits pay, and a restore nobody had tried (OPS-5, OPS-8, CLD-5, CLD-8, CLD-9). The first rehearsal also found things nobody had written down: a clone gets a new address, inherits deletion protection, and takes its own first backup before it can be deleted.

**Costs.** Alert policies, log-based metrics and budgets are free. The rehearsal costs cents. A database with a standby in a second zone is roughly double the database's cost (about USD 34 a month today).

**Chosen over** SMS as the phone channel (Google does not publish which countries it reaches, so Qatar is unconfirmed), ntfy for the infrastructure alerts (D-073 uses it for the app's own alerts, where it fits; an outside service is not needed for Google's), and a standby database now (no client has paid for a response time).

**Revisit when** a paying client is promised a response time, the data reaches a gigabyte or ten clients, the tier changes, or the credits run out (then the "ALYR monthly" budget starts to count).

---

## D-074 · Clients can pay ALYR by card through Paddle, in US dollars (USD 129 + 15 per added product), recorded only from Paddle's signed webhook after reading the payment back
**Date** 29 Oct 2026 · **Status** Accepted (the founder chose Paddle for ALYR's own billing on 20 Oct, ALY-180, opened the Paddle account on 29 Oct and asked: "help me integrate paddle step by step i created a paddle account") · Linear ALY-180 · Spec `specs/035-card-billing/spec.md` · Branch `aly-180-paddle-billing`

**Where we were.** A client pays ALYR the setup fee and first period at go-live (D-053) only by transfer, cash or cheque, recorded by hand in `/ops`. Nothing renews by itself.

**The decision.**
- **Paddle takes card payments for ALYR's own service**, as merchant of record. This is ALYR's billing, never a shop's customer paying a shop (hard rule 3 is about the shop's money; D-044 and D-072 cover that).
- **US dollars, at prices ALYR sets.** Paddle has no Qatari riyal (checked 29 Oct). Each price-list item can carry a dollar price; the founder chose **USD 129 a month for the first product and USD 15 for each added one** (decision card, 29 Oct 2026, over 125 + 14 and 119 + 13). A line at its list price takes the item's dollar price; anything else (a line priced by hand, an item with no dollar price, such as the setup fee for now) is converted at the peg, QAR 3.64 to USD 1, rounded up to the cent. The client's payment row keeps both: what it covers in dirhams (so go-live and the books stay in riyals) and what Paddle took in cents with tax.
- **The owner never chooses what is charged.** The owner's request writes an empty checkout; ALYR's job fills the amounts from the accepted quote on a back-office connection, and row-level security refuses an owner's row with an amount in it.
- **A payment is recorded only from Paddle itself.** The webhook must carry a valid `Paddle-Signature` and only queues a job; the job reads the transaction back from Paddle's API and records it if the currency, the subtotal and the absence of a discount match exactly what ALYR asked. A different amount is marked for staff and never opens go-live. Paddle's transaction ID is unique, so retries record once. Renewals are recorded the same way, one period each.
- **Offered per client, by ALYR.** A platform switch (`ALYR_CARD_BILLING`) and a per-client one in `/ops` (on the audit log). Several billing providers can run side by side later: the switch takes another value per provider (a Qatari provider for clients in Qatar, D-072).
- **Only while nothing is paid by hand**, because a card pays the whole first payment and starts the renewals.
- **Sandbox first.** Live waits for Paddle's website approval, public terms, privacy and refund pages, and the customer agreement from the lawyer (ALY-98).

**Data.** Paddle (outside Qatar) receives what the owner types into Paddle's checkout (name, email, card, country and postcode for tax) and from ALYR only a checkout ID and the price lines. It is listed in `docs/data-residency.md`. No shop's customer data goes to Paddle.

**Rejected.**
- *Charging in riyals through Paddle.* Not offered by Paddle.
- *Trusting the webhook's body for the amount.* A signed body is Paddle's, but reading the transaction back gives its current state whatever order events arrive in, and the same path serves renewals.
- *Letting staff record card payments by hand.* Only the webhook writes the `card` method, so a card payment in the list always has Paddle's own record behind it.

**Revisit when** a Qatari card provider is added for clients in Qatar, the founder gives the setup fee a dollar price, or Paddle adds the riyal.


---

## D-082 · A client who stops paying keeps everything for 14 days with reminders; then ALYR pauses its automatic WhatsApp sending until they pay, never the workspace or the data; cancelling takes seven days
**Date** 29 Oct 2026 · **Status** Proposed: built on the recommended option of the founder's decision card while he decides · Linear ALY-218 (go-live item 39) · Spec `specs/040-subscription-states/spec.md` · Branch `aly-218-subscription-states`

**Where we were.** The setup fee and the first period are paid at go-live (D-053); card renewals arrive by themselves (D-074). Nothing said what happens when a later period is not paid, and D-053 says nothing closes a workspace.

**The decision.**
- **The plan's clock starts at go-live**, and periods are paid in advance. What was paid, less the setup fee, buys whole periods from the go-live day.
- **14 days of grace** after a missed period, with an email the day after the due date and three days before the pause. Everything works meanwhile.
- **Then ALYR pauses its own sending for the client's businesses**: automatic replies, notices and templates. A reply typed in the inbox still goes inside the 24-hour window. Sign-in, the workspace, the data and paying all stay. Nothing is deleted (D-033). Recording the payment lifts the pause at once.
- **Cancelling takes seven days** (D-034), recorded by staff with how the client asked. On the day, sending pauses the same way and a card subscription is cancelled at Paddle. It can be undone.
- Both values are settings (`ALYR_BILLING_GRACE_DAYS`, `ALYR_BILLING_PAUSE_SENDING`), so the founder's answer changes a number, not the code.

**Rejected.**
- *Closing the workspace or the sign-in.* Against D-053, and an owner who cannot sign in cannot pay or take their data.
- *Pausing typed replies too.* The shop's customers would be left unanswered for ALYR's dispute with the shop; with Meta coexistence the owner can answer from their phone anyway.
- *Deciding the state by hand in `/ops`.* The rules are a pure function of the price, the payments and the dates, checked every hour, so every client is treated the same.

**Revisit when** the founder answers the decision card (a different grace length, or nothing paused), a Qatari card provider is added, or refunds through ALYR are built.

*Updated by D-116 (30 Oct 2026): "nothing is deleted" holds for the 60 days after a cancellation takes effect; after them a stopped client's data is deleted.*

## D-073 · Alert rules live in the worker; health checks and uptime stay with the Google Cloud setup
**Date** 28 Oct 2026 (renumbered 29 Oct from D-062) · **Status** Accepted for review (the founder, 24 Oct 2026: "i wanna start free then pay once we scale"; ntfy parked, alert email later at ops@alyr.qa, he is on call) · Linear ALY-121 · Spec `specs/034-alert-rules/spec.md` · Runbook `docs/runbooks/monitoring.md` · Builds on D-060

**The decision.** The four alert rules (late queue, parked job, failing sends, quiet webhook) run inside the worker once a minute and keep their state in one platform table, `alert_state`. Alerts are log lines first, then a push through a free ntfy topic and an email through Resend once those are set. The health routes, the worker heartbeat and the uptime checks are D-060's (`/health/ready`, `/health/worker`, `worker_heartbeats`, Cloud Monitoring); this adds none of its own.

**Why.**
- An uptime check sees whether ALYR answers, not whether messages are going out; these rules see that, from our own tables.
- Hard rule 2: an alert carries counts and ages only, so ntfy and Resend receive no personal data. A test fails if a customer's phone number or message appears in one.
- One heartbeat and one set of health routes: the first version of this work (PR #120, 24 Oct) had its own, aimed at the Cloudflare host D-060 retired.

**Costs and risks, said plainly.** Free. ntfy has no delivery guarantee, so email is the second route and the log line the third. A dead worker cannot alert about itself; the uptime check on `/health/worker` covers that. Not yet sent to a real phone.

**Chosen over** an outside error tracker now (customer data abroad), and a second heartbeat table (two answers to one question).

**Revisit when** a client SLA exists (a paid pager), or a second worker instance runs (one evaluator, or a lock).

---

## D-072 · Three doors to the shop's own payment account
**Date** 28 Oct 2026 · **Status** Accepted (the founder chose "Three doors, apply to all three" on 28 Oct 2026, in the payment layer thread) · Linear ALY-5, ALY-17, ALY-156, ALY-157 · Research: the Claude Doc "Qatar payment partners: who to work with and how" (https://claude.ai/artifact/1aAdUxVz4ru8Z7X6vkHr56) · Updates D-044 · Spec `specs/033-payment-adapters/spec.md`

**What changed since D-044.** A second look at every Qatar provider found none that publicly shows an API that opens a shop's own merchant account, paid to its own IBAN. Tap's Platforms product might (its samples show the UAE and Saudi Arabia, not Qatar); Tap's Marketplace and MyFatoorah's suppliers both put the shop under the platform's account, which is model C. Noqoody publishes the lowest prices in Qatar (NAPS 1.45% + QAR 1, cards 2% + QAR 1) and has a partner programme with a technology tier; SADAD has the most complete public API and, with Dibsy, direct QA-RTGS settlement since September 2026.

**The decision.** Every door ends in an account in the shop's own name; hard rule 3 is unchanged.
1. **Connect your own account** (model A). Built first, because it needs no partner deal: the shop pastes its keys. ALY-17 builds the adapter interface, sealed keys, signed webhooks and a simulator provider; ALY-157 the screen.
2. **ALYR-assisted sign-up.** The shop fills one form in ALYR and ALYR submits it to a partner under a referral deal: Noqoody first, SADAD second. The account that comes back is connected through door 1.
3. **Opened by API** (D-044's model B). Only once a provider proves the shop gets its own merchant account and its own payouts.
- **ALYR's own billing** is a separate account, chosen by a live test between SADAD and Noqoody (save a card, charge it again, refund it, pay QAR 1 by NAPS); Tap when the first GCC shop arrives.
- **Apply now** to Noqoody, SADAD and Tap, naming ALYR (the CR is issued), with the same six questions; drafts in the project files, `payments/partner-applications-2026-10-28.md`.

**Rejected.** *Tap first for model B* (D-044): unproven for Qatar, and its Marketplace product is model C. *Waiting for a model B partner before building anything*: door 1 needs no deal and every other door ends in it.

**Revisit when** Tap says a Platforms lead in Qatar is the shop's own merchant (Tap becomes door 3); Noqoody's partner portal can submit applications (Noqoody becomes door 3); a provider stores data outside Qatar (it waits for a row in `docs/data-residency.md`).

## D-092 · No setup fee for now: a client pays only for their plan
**Date** 30 Oct 2026 · **Status** Accepted (the founder, 30 Oct 2026: "no setup fees now") · Changes the setup fee of D-017 and the "setup fee and first period" of D-053

**The decision.**
- **No client pays a setup fee for now**, whether they sign up themselves or are set up with ALYR. At go-live a client pays the first period of the plan they accepted, and nothing else.
- **Switched off where ALYR sets prices:** the `setup` line of the back office's price list is out of use (`/ops` → Price list, "In use" unticked). It is not deleted, so ticking it brings it back with its names. A quote already made keeps its lines: the price list never changes a quote that exists.
- **The screens follow the quote.** With no setup line, the plan shows only the monthly price, the go-live card shows only the first month, and the go-live step says "Pay your first month to go live". A card payment through Paddle already leaves out a setup item of 0 (D-074).
- **Not yet changed:** the public site's prepared offer copy (`apps/web/app/_site/copy.ts`: `price.setup`, `price.firstMonth` and the agreement's "If we miss it") still names a setup fee. It is not published (`NEXT_PUBLIC_ALYR_OFFER` is off) and changes before it is.

**Why.** The founder's call on 30 Oct 2026, the day the self-serve test showed a bakery owner who had set everything up themselves being asked QAR 2,500 for "number connection, data and training".

**Chosen over** a setup line of QAR 0 on every quote (the screens would show "Setup, once: QAR 0"), and deleting the line from the price list (its names and history would go with it).

**Revisit when** setup by ALYR is sold as a service of its own, for example training on site or bringing in a large catalogue.

## D-116 · A stopped client's data is deleted 60 days after its cancellation takes effect; until then nothing is, and the deletion only reports until the founder switches it on
**Date** 30 Oct 2026 · **Status** Proposed: built and tested, switched off; the founder switches the real deletion on once the lawyer has read D-118 · Linear ALY-119 (go-live item 39; ALY-51; Linear refused a new issue, "free issue limit") · Spec `specs/042-erase-stopped-client/spec.md` · Updates D-033, D-053, D-075 and D-082 (what "nothing is deleted" meant)

**Where we were.** The published privacy notice promises that "60 days after it stops, we delete its data, except what the law requires us to keep, such as our invoices to it", and that copies in backups are gone within 35 days after that. Nothing carried the promise: migration 0075, D-033, D-053 and D-082 all say nothing is deleted and the workspace never closes, and spec 038 deferred the job. The ALY-34 audit (30 Oct) found it.

**The decision.**
- **"Stops" is the day a cancellation takes effect** (`clients.cancels_on`, D-082). A client is due when that day plus `erase_after_days` (60) has come, in Qatar's calendar. The setting is never read below 31, so the 30 days to ask for a copy (D-081) are always over first.
- **For those 60 days nothing is deleted.** Sign-in, the workspace, the data and the download all stay; only ALYR's own sending is paused (D-082). This is what D-033 and D-053 meant: ALYR does not close a client out for not paying. It never meant the data lives for ever.
- **Coming back keeps everything.** Undoing the cancellation inside the 60 days empties `cancels_on`, and the client is never due: it is exactly as it was. The erasure and an undo cannot both win: each locks the client's row, and the erasure re-reads it. From the moment the first business of a client is erased the undo, and a new cancellation, are refused, even if the cap leaves other businesses for another night: a client half erased is not one to bring back (a hold keeps the rest).
- **A client is the unit.** All of its businesses are erased, each in its own transaction; the client's own contact details are blanked when the last one is gone.
- **Dry run by default; the real deletion is a switch that is off.** `ALYR_ERASE_STOPPED_CLIENTS` is false until the founder runs `infra/gcp/erase.sh enable`. With it off, or with `--dry-run`, the job reports what it would delete in a read-only transaction. A run erases at most three businesses a night, skips a client in a **hold** (a short reference, for a dispute or an authority; it travels in the job's arguments, which Google logs, so never a name) or with a **card subscription still running** at the provider or with a **business made after the cancellation was asked for** (an owner who signed up again under the same client; a business also cannot be moved into a cancelled client), never erases ALYR's own business, and stops entirely if the database has a table the rules do not name.
- **The owner is not emailed before it happens** in this change. That is the first follow-up, and the founder should decide it before switching the deletion on (the cancellation email of D-082 already tells them the day the plan ends).

**Why.** The promise is public and in two languages; a business that stops is entitled to it, and every month it is not kept is a month ALYR holds a business's customers' names and numbers without a reason. The 31-day floor, the cap, the hold and the dry run are there because this is the only thing in the product that deletes a client's data for good: a wrong date must not be able to do it quickly.

**Rejected.**
- *Deleting at the moment of cancelling.* The business would lose its 30 days to download and ALYR its answer to "I did not mean it".
- *Closing the workspace for the 60 days.* An owner who cannot sign in cannot download their data (D-053, D-082).
- *Counting from the last sign-in or the last message.* Nobody would know the date; the notice promises a date.
- *Deleting an abandoned sign-up the same way.* It has no cancellation and so no clock; whether and when is a question for the lawyer and the founder (spec 042).

**Revisit when** the lawyer answers ALY-51, a client asks for faster deletion (that would be an early run for that client, not a different rule), or a second kind of "stop" exists (a client closed by ALYR for abuse).

## D-117 · The deletion is a daily job under the database owner: one business per transaction, through one door in the guards of issued documents, the business's row really deleted, photos emptied by the worker from a list the job leaves
**Date** 30 Oct 2026 · **Status** Proposed · Linear ALY-119 · Spec `specs/042-erase-stopped-client/spec.md` · Migrations 0083, 0084 · Builds on D-042 (issued paper cannot be changed), D-060 (Cloud Run job, Doha) and ALY-268 (nothing always-on holds the owner's address)

**The decision.**
- **Who runs it.** A Cloud Run job `alyr-erase` (`python -m alyr.erase_job`) started daily by Cloud Scheduler, under the service account `alyr-migrate`, which already reads the owner's address and nothing more. The application's role cannot delete a business and the worker no longer holds the owner's address, so neither can run it. The job is written and **not applied** (`infra/gcp/erase.sh`): the schedule is created paused.
- **A rule for every table, as data.** `core/erase_rules.py` says for each of the 113 tables whether it is deleted, scrubbed, kept, about people, or global, and why. `tests/test_erase.py` reads the database's tables and foreign keys and fails when a table has none, in the style of `tests/test_forget.py`. The deletion order is worked out from the foreign keys, not written by hand. The run itself refuses to start when the rules and the database disagree.
- **One business, one transaction.** All of it or none. The client's row is locked and the conditions are checked again inside it.
- **One door through the guards (migration 0083).** Issued documents, their lines and PDFs, and recorded payments refuse deletion for everyone, the table owner included. Each trigger that covered DELETE is split: the original keeps its name and covers the rest; a new `*_delete_guard` covers DELETE with a `WHEN` condition that skips it only for a business named in `erasing_businesses`. Only the job can add a row there (the application's role has no privilege on it), and it does so inside the transaction and removes it before it commits, so no other session ever sees it. The guard functions are not touched, and every existing immutability test passes unchanged.
- **The business's row is deleted, not blanked.** Three foreign keys to `tenants` are dropped (migration 0084) so ALYR's kept records (quote lines, card checkouts, the terms record) name the business by ID, as the audit log already does. A blanked row left behind would have kept the business in every list and in every background loop that reads `tenants` (weekly reports, hold sweeps, the photo meters), each needing to remember to skip it.
- **People.** A person who belonged to no other business is deleted, or made anonymous when a record ALYR keeps points at them (the quote they accepted, the terms). Someone in another business, and ALYR's own staff, are never touched.
- **Photos.** In the same transaction the job writes `erasure_files`, a row per business with its prefix `shops/<id>/`. The worker, which holds the store's keys (the job holds none), empties the prefix every hour from a listing and finishes the row when a listing is empty. This also removes strays no record points at. R2's S3 API supports `ListObjectsV2` and `DeleteObject` (Cloudflare's page, 30 Oct 2026).
- **The receipt** (`erasure_receipts`, append-only) is counts only: tables and numbers, dates, the rules' fingerprint. A test searches every column of the database, and the receipt, for the made-up strings of the test business.

**Chosen over.**
- *A SECURITY DEFINER function the worker calls.* Those functions trust session settings (SEC-5 of the 29 Oct audit), the worker would still hold a path to delete any business, and a bug in it would be reachable from the always-on process.
- *Giving the worker the owner's address.* Undoes ALY-268.
- *Switching the guards off for the length of the job* (`alter table ... disable trigger`, or `session_replication_role`). A lock on four live tables for the whole of a business's erasure, and the guard off for everyone meanwhile.
- *A flag the application could set to pass the guard.* Anything the application can set, an attack through the application can set.
- *Listing keys from `media_assets` instead of the prefix.* Misses strays, and has no way to show the prefix is empty.

**Costs and risks, said plainly.** One long transaction per business; a business that cannot finish (a lock held by live traffic for more than 15 seconds) waits for the next night. The migration drops three foreign keys, so those records are no longer protected from naming a business that does not exist. A restore from a backup older than an erasure brings the data back and the next run erases it again. Not yet run on Google Cloud, on the real R2, or on Cloud SQL's owner role.

**Revisit when** a business is too big for one transaction, or the lawyer asks for the shop's documents to be kept (D-118: one rule moves from deleted to kept, and the door's `WHEN` conditions can go).

## D-118 · What ALYR keeps when it erases a client is data in one file, with ALYR's reading of the law; the lawyer's answers change lines, not code
**Date** 30 Oct 2026 · **Status** Proposed, pending the lawyer (ALY-51) · Spec `specs/042-erase-stopped-client/spec.md` · File `apps/api/src/alyr/core/erase_rules.py`

**The reading, until the lawyer answers.** "Except what the law requires us to keep, such as our invoices to it" means **ALYR's own records about the client**, not the shop's records about its customers.
- **Kept, untouched:** the quotes and their lines (what ALYR offered and the client accepted), the client's payments, the plan emails' dates and kinds, and the back office's audit log (the database refuses to change it, so it keeps what staff typed, such as how a client asked to cancel and an owner's email when the business was made). They name the business by ID.
- **Kept, with the personal details blanked:** the client's row keeps the name (the addressee of ALYR's invoices); the contact person's name, email and phone, ALYR's notes about them and the note of how the client asked to cancel go. A card checkout keeps its references and amounts, and loses who started it. The terms record keeps which version was accepted, when and by whom (a name as written); the address and browser go. The person who accepted is made anonymous in `users`; their name as written stays on the quote and the terms record.
- **Deleted:** everything the business holds, including **the receipts and invoices it issued to its own customers** and the payments it recorded. They are the business's records, the business could download every PDF for 30 days (D-081), and the law's duty to keep them is the business's.

**Why this, and what makes it provisional.** It keeps the smallest set that supports ALYR's own accounts and its defence in a dispute, and deletes the most that is plausibly not required. If the lawyer says ALYR must hold the shop's receipts too, that is one line in the file (and the door in migration 0083 for them stops being used); if the lawyer says a name on the quote is not needed, another. **16 rules are marked `lawyer=True`.** Questions for ALY-51: the retention period for ALYR's own records and when it starts; the accepter's name; whether a processor must keep a controller's issued invoices after the contract ends; whether a set-up that never went live is "a business that stops"; whether the 35-day backup tail needs more than the notice says.

**Revisit when** the lawyer answers.

---

## D-113 · The zone's edge layer on the Free plan: what is set, and what waits
**Date** 30 Oct 2026 · **Status** Proposed (written by Claude in the ALY-116 edge work for the founder to accept or change; the changes are live and each can be undone) · Linear ALY-116, ALY-219, ALY-266 (CLD-7, CLD-18)

**The decision.**
- **Set now:** SSL mode Full (strict); minimum TLS 1.2; Always Use HTTPS; CAA for the CAs Cloudflare issues from; an SPF without Email Routing's retired include; response-header rules that give the API and the media host the headers the web app already sends, and drop `x-powered-by`. The second domain, `alyr.online`, which sends no mail, gets SPF `-all` and DMARC `quarantine` (the founder said yes by name on 30 Oct).
- **HSTS stays out of the zone setting.** The site and the web app send their own one-year header; a zone-wide setting would overwrite both with one value for every host. A rule per host instead.
- **Not set:** an edge rate-limit rule (the Free plan has only Block, so "log or challenge first" cannot run; it waits for the founder's yes or a paid plan); Bot Fight Mode (it cannot be skipped for webhooks); DNSSEC (`.qa` is not signed); Access (Zero Trust asks for payment details and `ops.alyr.qa` is not built); `p=quarantine` or `p=reject` for DMARC until the reports are read (review 13 Nov 2026; `reject` is not planned).
- **The state is written down, not remembered:** rule definitions in `infra/cloudflare/zone/`, the numbers and the undo steps in `docs/runbooks/cloudflare-edge.md`, a check from outside in `scripts/check-edge.sh`.

**Why.**
- The audit (ALY-266) found plain HTTP on `app` and `api`, TLS 1.0 and 1.1 accepted, no CAA, a retired SPF include and an API with no security headers. Each of these is a setting, free, and reversible.
- Every change was one step with a check from outside before the next (`scripts/check-edge.sh`), and nothing changes what a customer sees except that a device speaking only TLS 1.1 or older can no longer connect.
- A rate limit that only blocks, on shared mobile addresses, is a decision about real customers; it is better asked than assumed.

**Costs and risks, said plainly.** Free. A CAA list that misses a CA Cloudflare switches to would stop a certificate renewal: Cloudflare published its own hidden records for the CAs we did not list, and the first renewals start about 27 Dec 2026, so check then. The changes were made in the dashboard's session, not by a token, so their history is in Cloudflare's audit log and the runbook, not in git.

**Chosen over** a zone-wide HSTS (it would weaken the site's header); applying a Block rate-limit rule without a yes (the brief said not to block first); `p=reject` for DMARC (a missed sender would be lost mail).

**Revisit when** the first paying client signs (a paid plan for log mode and the managed rules), `.qa` is signed (DNSSEC), or Zero Trust is onboarded (the back office behind Access, ALY-219).

---

## D-119 · The public site can lead with "Try it free", which opens the self-serve sign-up; "Book a check-up" stays beside it. A build-time switch, off until the founder turns it on at publish time
**Date** 30 Oct 2026 · **Status** Proposed (built and tested, switched off; the founder switches it on at publish time, after the sign-up behind it is open; the Arabic is a draft for ALY-66) · Linear ALY-211 (related; Linear refused a new issue) · Builds on D-031 (self-serve sign-up), D-053 (nothing is paid first), D-092 (no setup fee) and the founder's rule of 24 Oct 2026 (one name per action: "Book a check-up")

**The decision.**
- **A switch, `NEXT_PUBLIC_ALYR_TRY_FREE=on`, read when the site is built** (`TRY_FREE_LIVE` in `apps/web/app/_site/site.ts`, the same style as `NEXT_PUBLIC_ALYR_OFFER`). Off unless set, and then the built site is the one without the button. The publish workflow passes the repository variable `ALYR_TRY_FREE` to the build, so the founder turns it on by setting the variable and running the publish by hand (`docs/runbooks/go-live-checklist.md`, "Opening self-serve sign-up", last step). The build writes `try-free on|off` into `/version.txt`, so what is live can be read from outside.
- **Where it shows (on).** The header's button on every page; the opening's main button, the closing call and the phone's sticky bar on the homepage, the sector pages and the product pages. In the opening and the closing call "Try it free" is the one Volt button and "Book a check-up" is its outlined twin, so each view still has one Volt button and the check-up keeps its one name. The phone's menu keeps "Book a check-up" as a row. Guides, the company page and the privacy page keep their own closing call (it is about writing to us), with the header's and the bar's button only.
- **Where it leads.** `https://app.alyr.qa/start`, one constant (`TRY_FREE_URL`), nothing about the visitor and no `?from=` marker: `/start` reads none and the onboarding funnel (`admin_onboarding_funnel()`) records no source, so a marker would be a guess at an API. The site's existing click count (`SiteAnalytics`, the event `cta_click` with `cta` "try-free", "try-free-header" or "try-free-bar") tells how many pressed it, with no change to the API.
- **What the words say.** "Try it free" / «جرّب مجاناً», and under the opening's and the closing call's button, "Free to try. You pay only when you go live." / «التجربة مجانية. لا تدفع إلا عندما تبدأ العمل.», which is what `/start`'s Plan step says. Nothing about connection speed, Meta, payments or features that are not built, no price, and the banned-words check now refuses "free trial", "free pilot" and "free plan".
- **Both states are checked.** `scripts/site/tryfree-check.mjs` (in `pnpm site:check`) reads the build's stamp: off, no readable file carries a trace of the button; on, every page has the header's and the bar's button, every opening and closing call has the pair, and every link to the sign-up is the address alone. CI runs `site:check` a second time with the switch on.

**Why.** The founder asked on 30 Oct 2026 for a public way to create an account, set up a business and try it. The sign-up is built and closed in production (`ALYR_SIGNUP_OPEN`); the site's only action was "Book a check-up". The switch lets the button be reviewed and merged now, and shown only when the door behind it is open: a visitor who pressed it today would meet "New businesses are set up with an ALYR advisor".

**What is true, and what is not said.** "Free to try" holds because nothing is paid before go-live (D-053) and there is no setup fee (D-092). It is not a free trial period or a free plan: the first month is paid at go-live, and the pages say "when you go live", not "for 14 days". `honesty.md`'s rows on a free trial and on signing up are updated to say so.

**Chosen over** replacing "Book a check-up" (the owner-visit path stays for owners who want a person); a second Volt button beside it (one per view); a `?from=site` marker (nothing reads it); a page-specific closing call beside "Try it free" (its headline asks for a message, so it would sit above a button that is not one); showing the button in `/ops`-controlled state by a runtime check (the site is static files, no server code).

**Costs.** A second `site:check` in CI (about a minute and a half). With the switch on, the closing call on the homepage, the product pages and the sector pages is one generic pair instead of each page's own "Tell us how orders reach your bakery today."; the sector pages' own opening still carries the trade's words. Not decided: whether the guides' closing call should lead with "Try it free" too.

**Revisit when** sign-up is open and the first owners have used the button (look at `/ops` → Onboarding and the `cta_click` count, then whether the closing call should return to page-specific words), a source marker can be recorded (add it then, in one place), or the founder wants the guides to lead with it.

---

## D-121 · The owner is emailed once when ALYR publishes their price
**Date** 30 Oct 2026 · **Status** Proposed (ALY-163 and ALY-274, CJ-14 of the go-live audit; built and tested; the founder signs off the wording, the Arabic by a native reviewer, ALY-66). This is the first bullet of D-093 shipped on its own; the rest of D-093 stays in the held pull request #204, which carries the same code and the same migration file.

**Decision.** When a person in the back office publishes a client's quote, the owner gets one email: "Your ALYR price is ready: QAR 449 a month", English or Arabic as they signed up, with a plain-text twin and a link to `/app`. The send is claimed on the quote (`quotes.owner_notified_at`, migration 0077) before it goes out, so publishing again, taking the price back and publishing again, or two requests at once never send a second email. A provider that refuses the message releases the claim, so the next publish tries again; the publishing itself is never undone by a failed email. Nothing is sent where mail is not set up, for an address reserved for examples, or for a price already shown at sign-up (a type set to show its price at once).

**Why.** A new owner reaches the plan step and is told "ALYR is preparing your price. You can close this page". Nothing called them back when staff published it, so the first price waited for the owner to think of coming back. One email, once, ends the wait.

**Chosen over** emailing on every publish (a price edited five times would send five); sending from a worker after commit (one more moving part for a message that is at most one per client); waiting for the whole payment path to ship (the held pull request has no date).

**Not decided here.** A "price changed" email when staff edit a published price; the bank details and anything about paying (D-093 and its pull request).

**Revisit when** the held payment path (#204) merges: its decision then drops this bullet.

---

## D-122 · ALYR's own business keeps no test line
**Date** 30 Oct 2026 · **Status** Proposed (ALY-163, the end-to-end test of 30 Oct)

**Decision.** The "Try it" step of `/start` answers a business with no test line by saying so, in the language on screen: "The test line is not ready for this business. Skip this step or message ALYR", with `hello@alyr.qa`, and "Skip for now" stays beside it. Before this the API answered 409 and the page showed nothing. ALYR's own business, which the one-off `first_admin` job makes, still gets no test line, and the job does not create one.

**Why not create it.** ALYR's business is not a client: it has no sign-up to rehearse, and its inbox is ALYR's real one, where a simulator customer would sit beside real messages. A line appears on production only when someone re-runs the job there, which is a change to production data the founder should not need for a walk-through. Whoever wants to try the steps signs up a test business with another address, which is what a client does.

**If this is reversed,** the change is one insert in `first_admin.py` (`number_id` `sim-alyr`, channel `simulator`) and a re-run of the job, which is idempotent.

---

## D-123 · The workspace lists ALYR Shelf and ALYR Docs beside the other four products
**Date** 31 Oct 2026 · **Status** Proposed (built and tested; three questions are the founder's, below) · Linear ALY-205 · Follows D-046 (the public site's two new products), D-039 (the Catalog) and D-042 (Documents); keeps D-035's combination pricing and D-053's price as they are

**The decision.**
- **`catalog.py` registers two products.** ALYR Shelf is the Catalog module under its public name; ALYR Docs is the Documents module under its public name. The line-up is Chat, Bookings, Agent, Accounts, Shelf, Docs (D-046's order, appended, so the first four keep their places). Names stay in Latin; the Arabic descriptors are the site's («الأصناف والمخزون», «الإيصالات والفواتير»).
- **Both are `available`, not `included`.** An `included` product has no module and every business has it. The Catalog is not on for every business (a travel office has none, the back office can switch it off for one) and Documents is off for every shop, so "included" would have told a shop it has a screen it does not. D-046's "With every product" is a statement about price ("not priced on its own"), so Shelf carries a new flag, `bundled`, which says exactly that and nothing else.
- **`bundled` keeps Shelf out of the combination price.** A price item that names `product:shelf` is charged as written, but it is not counted as a product added to the first, so it can never become the "each extra product" price (`pricing._paid_product`). Without it a QAR 0 line for Shelf, written to show "included" on a quote as Agent's is, would have been charged QAR 50.
- **The wording says only what is built.** Docs: numbered receipts and invoices from orders, bookings and credit-account payments, Arabic and English, the shop's logo, colour and numbering, delivery in the WhatsApp chat while it is open or by email or a link, credit notes, and Connect another system; a shop with no commercial registration number gets receipts. It does not mention the standalone mode (PR #98, held), ALYR's own invoices (ALY-147) or an accountant export (ALY-143): none exists in the code. Shelf: items with photos, sizes and choices, stock taken by each sale, import from Excel or CSV.
- **The Products screen lists a product's own words when it has them** (`Product.parts`, as Agent already did) instead of the module's name, so Docs lists "Receipts and invoices" and not "Documents".
- **The confirm step says what switching off does.** The Catalog is also the customers' order page and the pricing pack: with it off, a shop that takes orders falls back to the older order page and its discounts, delivery fees and costs stop applying (`features.PRICING_PACK`, `OrderPage.tsx`). The back office could always do that; an owner one tap away from it must be told, so `Product.off_note` (and `off_note_when`, said only to a shop whose orders are on) replaces "Hide its screens from your team?" for Shelf, and Docs says it stops making receipts and invoices. Nothing is refused: the owner decides.
- **The Sunday report is untouched.** `week.products` named every product in use except Agent and fell through to the Accounts branch for any other, so it now names only the three it has numbers for (`REPORT_PRODUCTS`). Registering Shelf would otherwise have printed a "ALYR Shelf" line with the ledger's numbers.

**What does not change.** No row is written for any shop: a shop that has the Catalog now shows ALYR Shelf as in use (it is) and one that does not shows it as available; the same for Documents. No price item names either product, so every quote, the price list's totals and `extra_product` count exactly what they did (`tests/test_product_shelf_docs.py` compares drafts with and without the modules for six shapes of shop). The new-shop form in the back office lists both (the registry drives it); the Catalog is still added to every new business by `catalog_for_new_shops`, and Docs only when ticked. Sign-up (`/start`) is unchanged: no starting setup names either module.

**Open for the founder.**
1. **The price of Docs.** None is set. It is a price-list entry in the back office ("Businesses using ALYR Docs", D-032), not a code change. Under D-053's rule a product added to a dearer one costs the "each extra product" price (QAR 50) whatever its own price, so a price for Docs decides what a client pays only when Docs is their dearest product (alone, or priced above the rest); beside a dearer product it costs QAR 50.
2. **Whether Shelf is on for every business.** Today the Catalog is on for every new shop of a type that has one and for the shops that existed (migration 0032); the owner can now also switch it off or on from Products. If "with every product" is to mean every business has it and cannot switch it off, Shelf becomes `included` and the Catalog module is forced on: a change of behaviour for the shops that switched it off, so it is not done here.
3. **Whether new shops get Docs.** It is off for every shop, and an owner or admin can now switch it on from Products (before, only ALYR's back office could). From then on it issues numbered receipts when an order is paid; WhatsApp document templates are not approved by Meta (`ALYR_DOCUMENT_TEMPLATES_APPROVED` is off), so outside the 24-hour window a paper goes by email or link. If that is too early for owners to decide alone, the switch can go back to the back office alone.

**Chosen over** making Shelf `included` (a false statement for shops without a catalog), leaving the products unregistered and showing them only on the site (the founder found the gap on the Products screen), and a price item at QAR 0 for Shelf (the trap above).

**Revisit when** the founder prices Docs, ALY-143 (the accountant export, statements) or ALY-147 (ALYR's own invoices) is built and the words may grow, or Shelf is made included.


---

## D-130 · The inbox and the Orders screen read the newest rows off an index, so a refresh costs the same in a shop's first week and in its second year
**Date** 31 Oct 2026 · **Status** Accepted (a performance fix with no change to what a shop sees until it has more than 300 open conversations or has traded for over 30 days; the instruction was to make ALYR serve 50 shops with headroom) · Linear ALY-266 (PERF-1), ALY-121 · Migrations 0090 and 0091 · Builds on D-076 (shop-first indexes) · Measured in `docs/runbooks/capacity.md`

**Where we were.** 250 open workspace tabs (five in each of 50 shops) kept a 0.5-CPU database at its limit with no customer doing anything. The inbox list read every customer the shop had ever had, with the latest message and an unread count for each: 122 ms for a shop with 1,500 customers, growing with every customer. The Orders screen read every order and every line the shop had ever taken (no limit). The home's unread count and the team's waiting counts did the same. Each tab asks every 5 seconds.

**The decision.**
- **Each customer carries two times, kept by the database:** `contacts.last_message_at` (their latest message, either way) and `last_in_message_at` (their latest message to the shop). A trigger on `messages` sets them on insert and when messages move to another customer record (a merge, ALY-115), always to the later of the two. The migration fills them in for what exists (3 seconds for 900,000 messages).
- **The inbox lists at most 300 conversations, the ones with the newest messages,** off the new index `contacts_inbox`. `more: true` is in the answer only when older ones are left out, so a shop under the cap gets exactly the answer it always got. A conversation with a new message in it is back at the top. "Waiting for a first look" (the number on the Inbox tab and the home card) is counted from the two times, for all conversations, not only the 300. The per-row unread count is worked out only for a conversation that has something unread.
- **The Orders screen lists the orders of the last 30 days and every order still open** (new, confirmed, ready, or unpaid and not cancelled), at most 1,000, newest first; their lines and discounts are read for those orders only. Older finished orders stay in the Documents list, the customer's history, and the download of everything the business keeps. `orders_open` (migration 0091) finds the open ones without looking through the finished ones; `contacts_staff` finds staff phones.

**Chosen over** keeping the screens as they were and buying a bigger database (the cost of a refresh would still grow with every customer and order, so the bigger database would fill up too), paging in the screens (a web change in two languages for a problem no shop has yet; the cap and `more` are there for it), a counter of unread messages on each customer (it can drift from the messages; the two times cannot), and deleting old messages (the privacy notice says a business's records are kept while it uses ALYR).

**Revisit when** a shop has more than 300 open conversations in regular use (then a "show older" in the inbox, which the answer's `more` already supports), or an owner asks for orders older than 30 days on that screen.

## D-131 · What the workspace asks for again and again is kept for three seconds and shared between tabs
**Date** 31 Oct 2026 · **Status** Accepted (no change to what a shop sees; one setting turns it off) · Linear ALY-266 (PERF-1, PERF-6) · Builds on D-130 · Measured in `docs/runbooks/capacity.md`

**Where we were.** Every open tab asked for its screen every 5 seconds and each ask ran its own queries and wrote its own answer: a shop's five tabs ran the same queries five times. Each signed-in request also took three database connections (who is signed in, whether the module is on, then the route's own), with four connections to a process (D-132), and writing out a list of 600 orders took more of the API's one CPU than reading it from the database did.

**The decision.**
- **`core/pollcache.py`.** The answer to a question (the route, its arguments, and the person's role or ID where the answer differs by it) is kept for `ALYR_POLL_CACHE_SECONDS` (3 in production, 0 on a developer machine). Tabs that ask while one is being worked out wait for it (single flight). What is kept is the JSON already written, so a kept answer costs no encoding. It is kept under the shop's ID only, in a bounded table (2,000 answers); a refusal or a failure is never kept.
- **A change a person makes is never hidden from them.** Every write made through the API throws away that shop's kept answers once it is done. A change made elsewhere (a customer's message, the worker, another API instance) shows within the three seconds, which is less than a tab's own five.
- **Used for** the inbox list and conversation, the orders list, ALYR Agent's view (15 seconds: it is a summary of the week), the workspace shell and home cards, readiness, and the customer's order page, an item, its live poll and its share preview. A link posted where thousands see it costs the database one run of the page, not one each. The key of the order page holds the customer from their signed link and how the link reads, so no one is ever given another's page.
- **Who is signed in, and which modules a shop has on, are kept the same three seconds** (`core/shopcache.py`), per process. Signing out in a process ends the session in that process at once; a session ended or changed elsewhere (another instance, a person removed from the team) stops working within the three seconds. A made-up cookie or address is never kept.

**Chosen over** a shared cache service (a new paid part, and a place customer data would sit outside the database), caching in the browser (it cannot be shared between the people of a shop, and the server cannot throw a browser's copy away), a longer time (a customer's message would show later), and asking less often (a web change; the tab's own interval is already 5 seconds).

**Revisit when** an owner reports an answer that was behind (the time is one setting), or the API runs many instances (each keeps its own; a shop's tabs on two instances ask twice).

## D-132 · A process holds few database connections, gives up quickly and says "busy" instead of waiting; only so many documents are drawn at once
**Date** 31 Oct 2026 · **Status** Accepted (limits that do nothing below the load they are for; each is a setting) · Linear ALY-266 (PERF-5, PERF-8, PERF-9, PERF-10), ALY-121 · Builds on D-077 and D-078 · Measured in `docs/runbooks/capacity.md`

**Where we were.** Ten connections to a process, no limit on the wait for one, no limit on a statement. Three API instances and a worker hold up to 40 of `db-g1-small`'s 50 connections, and a Cloud Run rollout runs the old and the new revision side by side (up to six API instances and two workers, 80 connections). Past the knee nothing was refused: at 35 order-page visits a second a typical request took 2 s and 19 in 20 took 5.5 s, with every request answered. Drawing a receipt held a connection and a CPU for its whole time: at eight a second a receipt took 5.3 s (6.8 s for 19 in 20) and every connection was held. A weekly report batch kept all five of the worker's places busy, so a customer's message that arrived during it waited for the batch.

**The decision.**
- **The budget:** `db_pool_max` 4 for an API process, `db_pool_max_worker` 8. 6 x 4 + 2 x 8 = 40 of the 47 the application may use (3 are Cloud SQL's), leaving room for the migration job, a person's psql and the nightly export. Raise them only with the database's limit.
- **A request waits at most 3 seconds for a connection, and at most 24 may wait.** A request that cannot get one is answered **503 with `Retry-After: 2`** and a message in both languages (`code: "busy"`). The same answer goes for a statement PostgreSQL stopped (`statement_timeout` 15 s for the API, 120 s for the worker) or a transaction left idle over 60 seconds. A download of everything a business keeps lifts those limits for itself, and at most two run at once in a process, because it holds a connection for as long as the person takes to receive the file.
- **More than 60 requests in progress in one process are answered 503 with `Retry-After: 1`** at once (`ShedWhenBusy`), except health checks and Meta's webhooks. Cloud Run is to be set to send more than that to an instance (`--concurrency 80`, and a request timeout of 60 s, not the platform's 300), so it is the process that says "busy", not a platform queue that holds a request until it times out. `infra/gcp/setup.sh` carries both flags; they reach production at the next full deploy, with the founder's yes.
- **Drawing a document is admitted first** (`core/admission.py`): two at once, six waiting with no connection held, the rest told to try again. The routes that draw ask before they open a transaction. The hooks (a receipt when an order is paid) are not turned away: a skipped receipt for a paid order is worse than a slow one.
- **The worker keeps places for customers:** a batch holds at most half the places (two of five) for background work, so a customer's message finds a free place instead of waiting for a batch of weekly reports.
- **The claim picks its rows once.** `update jobs ... where id in (select ... for update skip locked limit N)` can, when the planner repeats the subquery for each row, update more than N rows. After a run of the test suite it did: the batch of "at most one report" became all eight that were due, and the rule above would have meant nothing. `core/jobs.py` now picks the rows in a `materialized` CTE, which PostgreSQL must run once. `test_job_lanes.py::test_customers_jobs_are_claimed_before_background_ones` caught it, after tests in a certain order.
- **The Sunday report stays at nine** (the site says "at 9:00"). `ALYR_REPORT_SPREAD_MINUTES` spreads the reports over that many minutes after nine, by shop (a fixed share from the shop's ID). It is 0. Turn it on at about a hundred shops, after the site's words change to "on Sunday morning".

**Chosen over** a connection pooler in front of Cloud SQL (a new part to run and pay for; managed pooling is on the scale-up list), a lock on every route (the cap on waiting does it), drawing documents after the commit (the paper's look would have to be copied onto each document; still open from D-078), and spreading the reports now (the promise on the site).

**Revisit when** the database tier changes (then the budget), a second worker instance runs, or documents are on for many shops (then drawing after the commit).

## D-133 · The database tier, Cloud Run's size and high availability: what to buy, when, and what each step costs (for the founder; nothing is applied)
**Date** 31 Oct 2026 · **Status** Proposed (a paid change needs the founder's yes: the working agreement is free tiers until 10 customers, D-053 and `docs/stack.md`) · Linear ALY-266 (PERF-7), ALY-121 · Numbers from `docs/runbooks/capacity.md` · Builds on D-060 (Google Cloud in Doha)

**What the measurements say.** With the changes of D-130 to D-132, today's database (`db-g1-small`, a shared half core) carries 50 shops with all five tabs of every shop looking, about half busy, with no room to spare; 100 tabs (20 shops of five, or 50 of two) keep it just over a quarter busy. 100 shops fit on a dedicated 2-vCPU database with three API instances, the database a third busy. A bigger database does nothing without the code changes (the old code on 2 vCPUs was still 3.5 s for a typical request), and more API instances do nothing while the database is the limit.

**What each step costs a month.** Doha list prices. `docs/stack.md` records USD 34 for `db-g1-small` and USD 14, 14 and 37 for the API's idle instance, the web app and the worker. I could not read Google's Doha table (the page is built by script, and I did not use the founder's Google account to ask the billing catalog), so the dedicated-tier figures are the list rate of about USD 0.041 per vCPU-hour and 0.007 per GB-hour that Google publishes for the Enterprise edition in a US region, over 730 hours, times 1.33, the ratio between `docs/stack.md`'s Doha USD 34 and the US list price of the same machine. **Treat them as estimates within about 15% and check them in Google's pricing calculator for `me-central1` before agreeing.**

| Step | A month | More than today | What it buys (measured) |
|---|---|---|---|
| Today: `db-g1-small`, shared half core, 1.7 GB | USD 34 | | 50 shops, thin; connection limit 50 |
| `db-custom-1-3840`: one dedicated vCPU, 3.75 GB | about USD 65 | +31 | twice the sustained CPU: 50 shops at about a quarter of the database (worked out) |
| `db-custom-2-7680`: two vCPU, 7.5 GB | about USD 131 | +97 | **100 shops, the database 35% busy (run)** |
| High availability for either (a standby in another zone) | double the database line: about USD 130 or 262 | +65 or +131 more | survives the loss of a zone; **no capacity** |
| Storage, 10 GB SSD growing about 7 GB a year | USD 2, then USD 1.4 a month more each year | | (twice that with high availability) |
| API `--min-instances=2` | about USD 14 | +14 | no dropped request when the one instance restarts; no capacity |
| API `--max-instances` 3 to 6 | USD 0 at rest | 0 | lets a busy hour use more than three; each instance costs about USD 40 for a month it runs all of |
| A larger worker, or a second | USD 0 to 37 | | not needed: the worker is 18% busy at 11 messages a second |

**The recommendation.**
1. **Now, and until about 25 shops are live: change nothing paid.** Merge and deploy D-130 to D-132. The half core carries 20 shops' tabs at p95 0.11 s, which is the whole of the free-tier period (10 customers) with room.
2. **Move to `db-custom-1-3840` (+USD 31 a month) when the first of these happens:** 25 shops are live; or the new alert "Database getting busy: CPU above 70% for 15 minutes" fires (apply `sql-cpu-warning.json` with `infra/gcp/monitoring.sh apply` first); or the API's 95th-percentile latency passes 1.5 s for ten minutes. It takes a restart of a minute or two; do it in the Friday 00:00 maintenance window and tell the shops the evening before.
3. **Move to `db-custom-2-7680` (USD 131 a month, +97) at about 70 shops,** or the first time the 70% alert fires on the 1-vCPU machine. At that size also turn on `ALYR_REPORT_SPREAD_MINUTES` (after the site says "on Sunday morning").
4. **Buy high availability when a paying client's agreement promises availability,** not before and not for speed. Ask the lawyer (ALY-51) whether the customer agreement does.
5. **Cloud Run:** keep `--max-instances=3` for the API and set `--concurrency=80 --timeout=60` at the next deploy (already in `infra/gcp/setup.sh`; `gcloud run services update alyr-api --concurrency=80 --timeout=60` does it alone). Do not buy a second always-on API instance for capacity.

**How to apply a step, when the founder says yes** (nothing here has been run): `gcloud sql instances patch alyr-db --tier=db-custom-1-3840` (or `-2-7680`), then `infra/gcp/setup.sh` is unchanged because it only creates the instance; update `docs/hosting.md` and `docs/stack.md` in the same pull request with the new size and price, and raise `db_pool_max` only after reading the instance's new `max_connections` (capacity.md, "The connection budget").

**Open for the founder.** (1) Whether to buy step 2 early, at the first paying client, for the margin; (2) whether high availability is a promise the customer agreement makes; (3) the Doha prices, once checked.

**Chosen over** moving to a managed Postgres elsewhere (data must stay in Qatar, D-060), a read replica (the load is the tabs' reads of fresh data, which a replica would lag), a connection pooler (connections are not the limit; CPU is), and buying the 2-vCPU machine now (USD 97 a month for headroom nobody is using yet).

**Revisit when** pilot data replaces the model of `capacity.md` (150 chats and five tabs a shop), the first 10 customers are live, or the tab polling is replaced by something cheaper (then the whole table moves).

---

---

## D-124 · The terms, the refund policy and the pricing page are public; the pricing page shows its prices whatever the offer switch says
**Date** 31 Oct 2026 · **Status** Accepted (the product lead, on the founder's instruction of 31 Oct 2026 to go ahead and do the right thing for the business; the open choices were settled in `docs/company/paddle/README.md`) · Linear ALY-301 · Follows D-074 (card payments through Paddle), D-092 (no setup fee) and D-034 (prices off the public site until the commercial registration)

**The decision.**
- **Three pages, each in English and Arabic:** `/terms` (terms of service), `/refund` (refund policy) and `/pricing`, with `/privacy` already live. Their words are `copyLegal.ts` and `copyPricing.ts`; the English is the final text of `docs/company/paddle/` (PR #222), the Arabic is formal Modern Standard Arabic and a draft until the native review (ALY-66). A Qatar-qualified lawyer reads them after they are live (ALY-51); changes follow as a new dated version, with the page's "Last updated" date.
- **Linked from every page:** the footer carries Pricing, Terms, Refund policy and Privacy; the main navigation (and the phone menu) carries Pricing. Paddle's domain review looks for exactly these, and for the legal name `alyr software W.L.L.` to match the registration.
- **The pricing page does not wait for the offer switch.** `NEXT_PUBLIC_ALYR_OFFER` stays off in production: the homepage's price section, the price in its hero facts and the product pages' price facts still need it, because that prepared copy still names a setup fee (D-092) and has not been re-read. `/pricing` is built whatever the switch says, and `scripts/site/allow/banned.json` ("pricePages") lets a price sit in that page's copy, built page and markdown copy and nowhere else.
- **The figures are the back office's list-price defaults**, not older copy: QAR 449 a month for the first product (migrations 0015, 0017, 0018), QAR 50 for each product added (0018 set 150, 0049 and D-053 made it 50), USD 129 and USD 15 by card (0064, D-074), ALYR Agent and ALYR Shelf included, no setup fee (D-092). The page names no price for ALYR Docs (D-123: none is set).
- **No Offer in the structured data.** The pricing page is a plain WebPage like the privacy policy; the price depends on the products a business chooses and a quote confirms it.

**What this changes in D-034.** D-034 kept every price off the public site until the commercial registration. The registration was issued on 26 Oct 2026 and the founder chose to publish. The homepage's other price lines stay behind the switch until their copy is re-read against D-092.

**Not said on purpose.** Whether the US dollar prices include or exclude sales tax: it is Paddle's setting for the product, not ours, and the page says only that Paddle "handles sales tax". Whether card payment is open to clients: it is built and off until the founder sets Paddle's live values; the page describes how payment works, and card becomes true on the page the day it is switched on.

**Chosen over** switching the whole offer on (it would also publish the prepared setup-fee lines), a pricing page behind the switch (Paddle could not see it), and one language first (the founder's pages are bilingual).

**Revisit when** the lawyer has read the pages, Paddle answers the domain review, ALYR Docs is priced, or the homepage's offer copy is brought in line with D-092 and the switch is turned on.

---

## D-125 · Requests from public authorities follow three written rules
**Date** 31 Oct 2026 · **Status** Accepted (the founder, 31 Oct 2026) · Linear ALY-262 · Text: `docs/company/authority-requests.md`

**Decision.** Any request from a public authority for personal data goes to the founder, who checks it is lawful before anything is handed over; ALYR gives only what the request names; and every request is recorded, outside this public repository.

**Why now.** Meta's App Review asks which policies ALYR has for these requests. It had none, so ticking any would have been untrue. The founder chose to adopt three rules ALYR can keep, on the day of the submission.

**What we told Meta.** Legality review, data minimisation and documentation are ticked. "Provisions for challenging these requests" is not: that needs a lawyer's advice (ALY-51, question 15 of the brief).

**Chosen over** answering "None of the above", which was true and needed no document, but would have left ALYR with no answer on the day a first request arrives. Whether either answer affects Meta's approval is not known.

**Revisit when** the lawyer has read it, or a first request arrives.

---

## D-135 · ALYR staff sign-in: a daily cap on wrong codes, and a note and an email for every sign-in from somewhere new
**Date** 31 Oct 2026 · **Status** Proposed (built and tested; the first of three parts of ALY-125, see D-136 and D-137) · Linear ALY-125 · Spec `specs/047-back-office-hardening/spec.md` · Migration 0095 · Builds on ALY-244 (five guesses a code), ALY-116 (five codes an email an hour)

**The decision.**
- **The cap.** For an email on the `platform_admins` list, every wrong code of the last 24 hours counts, over all codes. At 10 the account refuses every code, the right one too, until the oldest wrong code is a day old. The refusal has the same words and status as any wrong code, so a visitor cannot tell a locked staff account from an ordinary mistake. Counted in `rate_hits` (bucket `staff-wrong-code`), inside the transaction that holds the code's row, behind an advisory lock for the account, so parallel guesses cannot all see nine.
- **The announcement, once, when the cap is reached.** An entry `staff.locked` in the audit log, an email to the person (both languages, the time it lifts in Doha time) and an alert to ALYR's channels (`core/alerts.notify`: counts only, never the address).
- **A note of every staff sign-in, whichever door** (`/api/auth/verify` and the sign-up door `/api/onboarding/verify`). `staff.sign_in` in the audit log with a short device phrase ("Chrome on Windows"), the address the edge vouched for, and whether each is new. A device or an address this person has not signed in from before also sends them an email. "Seen before" lives in `staff_known` as SHA-256 hashes; the address is shown in the audit entry only.
- **Writing the note never refuses a sign-in.** A mail provider that is down is logged, and the audit entry says `send_failed`.

**Why.** The back office reads every client's data and its only door was one emailed six-digit code. The guess budget was about 600 a day on one account; at ten it is ten. The alert gives the founder the minute it happens, not the next audit.

**Costs and risks, said plainly.**
- **The cap can be used against the founder.** Someone who asks for codes and gets them wrong ten times keeps the founder from signing in with a code for a day (a rolling day: each wrong code ages out after 24 hours, so a patient attacker can keep it up). It gives them no access. The way through is `docs/runbooks/staff-sign-in.md`: the founder-run, logged break-glass script clears the lock. The second factor (D-136) makes a lock less of a loss, not a smaller one.
- **A new address is noisy when the founder travels or the phone changes networks.** One email each time; the audit entry is the record.
- **The addresses are the edge's.** Where the API cannot vouch for an address (`ALYR_CLIENT_IP_KEYS` mismatch) it is shown as "unknown", and only the device decides what is new.
- **Only staff are capped.** Every other account keeps the older limits (SEC-2 asks for the same cap for owners; the follow-up is to count the same bucket for every email, with a higher number).

**Chosen over** locking by address (the address is not trustworthy behind our own proxies and a mobile network moves), a cap that only slows (the audit asks for a lock), and a note only on a new device (an unknown address on a known device is the stolen-session case).

**Revisit when** a second staff member exists, an owner account needs the same cap, or the lock is used against the founder once.

---

---

## D-136 · A second factor for ALYR staff in the app: an authenticator app and recovery codes, enrolled before it is enforced, enforced behind a setting that is off until the founder has enrolled
**Date** 31 Oct 2026 · **Status** Proposed (built and tested; part 2 of 3 of ALY-125) · Linear ALY-125 · Spec `specs/047-back-office-hardening/spec.md` · Migration 0096 · Builds on D-135

**The decision.**
- **What it is.** RFC 6238 TOTP (HMAC-SHA1, 30-second steps, six digits: what every authenticator app speaks), written in `core/second_factor.py` with the standard library and `cryptography`, no new dependency. Ten recovery codes of twelve characters (60 bits, no 0, 1, I or O), each works once.
- **Where it is enforced.** On the `platform_admin` dependency (`routes/admin.py`), which every back-office route uses: with `ALYR_STAFF_2FA` on, a staff session must have passed the factor (`sessions.second_factor_at`, not earlier than the factor's `confirmed_at`, so replacing or removing the factor ends the sessions that relied on the old one). The routes that set it up (`/api/admin/factor`) use `staff_member`, the same check without the factor. The workspace and the person's own sign-in are not held up by it.
- **No lockout, by design.** (1) Enrolment is possible before enforcement and checked with *Check my app* while nothing asks for it. (2) `ALYR_STAFF_2FA` defaults to off, and `staff-access.sh require` refuses until every member of staff has an authenticator and a recovery code (`staff_breakglass ready`). (3) Recovery codes are shown once. (4) Unsetting the setting is instant, needs only the founder's Google Cloud sign-in, and puts everything back (`unrequire`). (5) The founder-run break-glass can reset a factor and open a 30-minute enrolment window. (6) A replacement keeps the working factor until its first right code. (7) A full laptop deploy keeps the setting (`setup.sh apps`).
- **Hostile cases, each tested.** A code works once (the newest accepted 30-second step is kept; two tries at once spend it once); one step of clock drift either way, not two; five wrong in ten minutes or twenty in a day pause the account, counted behind an advisory lock; passing the factor gives the session a new cookie and the old one dies (a cookie planted before sign-in is worth nothing); replacing, new recovery codes and turning off all need a current code even from a verified session; turning off is refused outright while required; while required, a member of staff with none cannot enrol by themselves (an enrolment window is opened by the break-glass only), so someone who only reads the mailbox cannot add their own phone.
- **The secret is sealed**, AES-256-GCM under a key derived (HKDF) from `ALYR_LINK_SECRET` with the email bound in; recovery codes are keyed hashes. No new secret to create or mount. Rotating `ALYR_LINK_SECRET` makes the sealed secrets unreadable; the runbook says what to do.
- **Screens** (`/ops/security`, and the door the console draws while the second step is not done), in English and Arabic with a switch, kept with the workspace's language choice. The setup square is drawn in the browser with the QR library the shop's QR cards already use (`qrcode-generator`); the secret and the recovery codes live in the page's memory only while shown.

**Why.** After D-135 a stranger needs the mailbox and has ten guesses a day; with the mailbox alone they still have every client's data. A second factor that the mailbox does not hold closes that, in the app, without waiting for Cloudflare Access (ALY-219, which can stand beside it).

**Costs and risks, said plainly.**
- **It is a rule the application keeps.** The application's database role can still write `sessions` and `staff_factors`, so someone who already runs SQL as the application can mint a verified session. Part 3 (separate database roles, SEC-5) is what narrows that; until it is applied, this stops the stolen-mailbox case, not the compromised-application case.
- **One person holds it.** The founder is the only staff account. A lost phone with no recovery code is a call to the break-glass or to `unrequire`, both founder-run. That is the point, and the cost.
- **Recovery codes are as safe as where they are kept.** The screen offers a download as a text file; the founder is told to keep them in a password manager.
- **`ALYR_LINK_SECRET` is now also the key to the authenticators.** A rotation is a bigger event than it was; `secret-rotation.md` says so.
- **TOTP is phishable.** A fake sign-in page that relays the code in time wins. Passkeys are the answer and are not built.

**Chosen over** SMS (SIM swapping, and a Qatar sender ID is a project), a code by email as the second factor (the same mailbox), a separate sealing key (a secret to create, mount and rotate for one account), enforcing at sign-in instead of on `platform_admin` (several doors sign a person in; the dependency is the one place every back-office request passes), and "enrol on first use" when enforcement is on (it gives the first stranger with the mailbox their own phone).

**Revisit when** a second member of staff exists (enrolment from the door needs the break-glass today), passkeys are wanted, or part 3 is applied (the check can then move into the database).

---

## D-137 · The back office and the worker are database logins, not a setting: `alyr_admin` and `alyr_worker`, behind a switch the founder turns on after both services have moved
**Date** 31 Oct 2026 · **Status** Proposed (built and tested; part 3 of 3 of ALY-125; **nothing applied to production**) · Linear ALY-125 (SEC-2, SEC-5 of the go-live audit) · Spec `specs/047-back-office-hardening/spec.md` · Migration 0097 · Runbook `docs/runbooks/database-roles.md` · Builds on ALY-268 (nothing always-on holds the owner's address), D-033 (the back office's declaration), D-117 (the erasure job's reasoning about `SECURITY DEFINER` guards)

**The decision.**
- **Two roles, each a member of `alyr_app`.** `alyr_admin` for the API's work that declares the back office, `alyr_worker` for the worker process. Membership gives them what the application role can do (a table granted later to `alyr_app` is theirs too); nothing else is granted. `alyr_app` is not a member of either and cannot become one. `migrate.py` creates them (NOLOGIN, or with a login when their address is in the migration job's environment), and never blocks a deploy when the host does not let it.
- **The guards ask for the login, behind a switch.** Migration 0097 adds `role_guard.enforced` (default **false**) and the functions `is_back_office_role()` and `is_worker_role()`. `is_back_office()` (the policy of every back-office table), `assert_platform_admin()` (every `admin_*` function) and the `jobs` policy keep reading the session setting and, while the switch is on, also require `session_user` to be `alyr_admin`, `alyr_worker` or the database's owner (`alyr_worker` only, for jobs). `session_user`, not `current_user`: inside a `SECURITY DEFINER` function `current_user` is the owner. Applying the migration changes nothing: the switch is off.
- **One helper finds the second login.** `core/roles.privileged(db)` returns `db.admin` (the API's second pool, from `ALYR_ADMIN_DATABASE_URL`) or `db` itself. The four places that declare the back office use it: `routes/admin.py` `_back_office`, `core/access.py` `office` (billing, card checkouts, the price notice), `core/subscription.py` `_cancel_at_provider`, `core/staff_security.py` `audit_event`. The worker needs no change: its login is its own `ALYR_DATABASE_URL`. With no admin address, the code behaves as before.
- **The switch is the owner's.** `python -m alyr.db_roles status | enforce | relax`, run as a job under the owner account by `infra/gcp/roles.sh`. `enforce` **refuses unless both new logins are connected right now**, so it cannot switch off the back office or the worker by being run too early; `relax` is always allowed. Both are logged in the audit log. The application's role cannot write `role_guard` (tested).
- **The order, each step undone by the one before it:** `create` (secrets and roles, nothing uses them) → `move` (the services use them, the guard is off) → `enforce`. Undo: `relax`, then `back`. A full laptop deploy (`setup.sh apps`) keeps the addresses.

**Why.** The audit's proof (29 Oct): as `alyr_app`, in a rolled-back transaction, `set_config('app.worker','on')` returned every business's jobs, `set_config('app.platform_admin','on')` returned every client, and `admin_add_staff` succeeded. That is "tenant separation rests on application code" (hard rule 1). With the second factor (D-136) and the cap (D-135), this is the third layer between a bug and every client's data.

**Tested against the real schema** (`tests/test_database_roles.py`): the roles exist, are members of `alyr_app`, are not superusers or `BYPASSRLS`; a table granted only to `alyr_app` is readable by both; **not enforced, the audit's attack still works (the test says so, so the switch is shown to be what matters)**; enforced, as `alyr_app` the setting opens nothing (the guard, `admin_add_staff`, `admin_staff()`, `clients`, a forged audit row, another business's jobs) and `set role alyr_admin` is refused; as `alyr_admin` the back office opens and the jobs do not; as `alyr_worker` the jobs and the back office open; the owner is not locked out; the application role cannot switch the guard off; back to off puts it back; the **whole product** (sign-up, publishing a quote, Today, Staff, the audit log, the workspace) works with the API on `alyr_admin` and the guard on; with the API *not* moved and the guard on the back office breaks (so `enforce` refuses); `enforce` refuses before the logins are connected, with no login, with no reason. Mutation-checked: five changes (the guard ignoring the login, the jobs policy ignoring it, the back office, billing or the worker on the wrong login) each fail tests.

**Costs and risks, said plainly.**
- **Not applied, and a partial fix.** `users`, `sessions` and `login_codes` are still open to `alyr_app` (so a session can still be minted by someone running SQL as the application), `memberships` and the connect keys still lean on a setting, and the API process holds both of its logins. The second factor stays a rule the application keeps until a separate sign-in role exists.
- **A wrong move stops the back office or the worker.** That is why `enforce` checks for live connections, why `relax` is one command and instant, and why the steps are separate.
- **A second pool of up to ten connections** from the API (`asyncpg` default pool, one connection until used). The database's connection limit is unchanged and far above it. The capacity work (50 clients) should count it.
- **The passwords are not rotated by a script.** The runbook says how by hand; a script is a follow-up.
- **A restore from a backup** brings the switch back as it was then; the runbook says to check `status`.

**Chosen over** a Cloud Run service of its own for the back office (the right end state; a new service, a new domain and a new deploy path, none of which is needed to close the proven hole), `SET ROLE` from the application's login (the application could do it too), keeping the setting and adding a shared secret in it (the application would hold the secret), granting the new roles table by table (every future table would need two more grants and one would be forgotten), and enforcing at once on release (a deploy that moves nothing would take the back office down).

**Revisit when** a separate role for sign-in exists (`users`, `sessions`, `login_codes`), the back office moves to a service of its own, or a second deployment target needs the roles created differently.

---

## D-140 · An owner or admin manages the services from the Bookings screen, and a booking keeps the price it was made at
**Date** 31 Oct 2026 · **Status** Proposed (built and tested; nothing deployed; waiting for the founder's yes) · Linear ALY-259, stage 1 · Builds on D-084 (people and chairs, deposits) and D-069 (resources)

**The decision.**
- **Services have a screen.** In the Bookings tab an owner or admin opens **Set up bookings**, which takes the place of the day until they go back (it is one part at a time: Services, People, Deposits). Services lists every service, hidden ones too, with its length, price, deposit and the number of bookings still to come. The owner can add a service, change its names (English and Arabic), length, price, deposit and which people or chairs do it, hide it from the booking page and show it again. This was API only; the earlier audit expected every salon to ask for it in the first week.
- **It is all one request, checked twice.** The page checks the form in its own language before sending (`bookingsServiceForm.ts`); the API checks it again, as a whole: a service is made with its deposit and its people in one transaction (nothing is half made), and a change is checked against the price the service will have, so a price cannot be lowered under a fixed deposit, and a share of the price needs a price (`deposit_needs_price`). A blank name is refused (`bad_name`); a shop may list up to 100 services (`too_many_services`).
- **Hiding is not deleting.** A hidden service leaves the booking page and cannot be booked; the bookings it has stay on their time, and the screen says how many before the owner confirms. Nothing is ever deleted from this screen, so a booking always has its service.
- **A booking keeps its price (migration 0100).** Every reader of a booking's price (what is left to pay, the receipt or invoice made from the booking, the Agent's value of the week ahead) read the service's price today, while the deposit was already worked out when the booking was made. With a screen that changes prices that would have moved a customer's bill after they booked. `bookings.price` is filled by a database trigger when an insert gives none, so every way a booking is made keeps it (the booking page, staff, the seeds), and the three readers now read `bookings.price`. Existing bookings are given their service's price at the migration.
- **The deposit's own words moved.** The per-service deposit list in the setup is gone; each service's deposit is set in its own form. The shop's deposit rule and the review request stay in the Deposits part.

**Not decided here, left for the founder.** Nothing is added to the activity record for a change of service or price (the record's subjects are conversation, order, booking and account; a settings subject is a migration and a wider change), so an owner cannot yet see who changed a price. The order of services is fixed (the order they were added); a way to reorder them is not built.

**Chosen over** reading the price from the service and warning the owner ("a price change applies to bookings not yet paid"), which would have told them about a trap instead of closing it; a trigger-free column set in `_insert` alone, which the seeds and any future insert would each have had to remember; asking the owner for dirhams (the unit the API stores): the form takes QAR, as an owner thinks of a price, and reads "12.5" as 1250 dirhams from the text, never through a float.

**Revisit when** a pilot owner asks for reordering or an audit trail of settings, or when a service needs a photo (not built).

---

## D-141 · Opening hours have a screen and a break is two periods; the shop, or one person, can have days off that customers cannot book and that never cancel a booking
**Date** 31 Oct 2026 · **Status** Proposed (built and tested; nothing deployed; waiting for the founder's yes) · Linear ALY-259, stage 2 · Builds on D-140 and D-084

**The decision.**
- **The week is edited a day at a time** in the Hours part of Set up bookings, for the shop and, with the same editor, for one person or chair. A day has one or more periods; a break in the middle of the day is two, with a gap. Two periods of one day may not overlap (`bad_hours_overlap`), and the API checks before it deletes, so a refused week leaves the old one in place.
- **A day off is a range of the shop's own calendar days** (`booking_closures`: first day, last day, for the whole shop or one resource, a reason in each language). Calendar days, not instants, for the reason opening hours are: "the 5th" must mean the shop's 5th whatever the server's clock says. A closure is made and removed, never edited; at most 366 days in one and 200 not yet over.
- **Customers cannot book a closed day; staff still can.** The engine takes a closed day out of `free_times` and out of `_working` (which `_pick_resource` also reads), so an old list of times cannot book it; a person on leave is not offered while the other chair still is. Staff may write a visit down on a closed day, as they may outside opening hours: a regular who comes by on Eid is the shop's call, not the engine's.
- **A closure never cancels or moves a booking.** Those inside it stay booked; the screen counts them, says so, and opens the day so the owner moves or cancels each, the customer told by the paths that already exist. Cancelling a customer's visit is the owner's decision each time, never a side effect of a settings change.
- **The booking page says why, and only for the whole shop.** A closed day reads "The shop is closed this day: Eid al-Fitr" in the customer's language. A person's leave is never listed on the page and its reason is never shown to customers: their times are not offered, nothing more.

**Not decided here.** A message to customers who already booked a day that is then closed (the owner moves each, and the usual move or cancel message goes); special hours on one date; shifts across midnight (a period closes by 23:59); repeating closures.

**Chosen over** cancelling the bookings inside a new closure (an owner adding Eid should never find customers cancelled by a settings screen); instants for the first and last day (the day would move with the server's zone); a closure that overrides staff as well (the shop could not write down a regular's visit on a day it is closed to everyone else).

**Revisit when** a pilot salon asks for special hours on one date, repeating closures, or a message to the customers of a day it closes.

---

## D-142 · The desk finds a customer the shop has, shows the free times for a move, and says whether the customer was told; staff cannot record a customer's consent for them
**Date** 31 Oct 2026 · **Status** Proposed (built and tested; nothing deployed; one question for the founder, below) · Linear ALY-259, stage 3 · Builds on D-084, D-141 and hard rule 5

**The decision.**
- **A customer the shop has is chosen, not retyped.** The walk-in form searches the shop's customers by name or part of a number (two letters, three digits; at most six; the owner's test customers never) and writes the booking in that customer's name. A new customer is still made from a name and a number.
- **A move shows the times it can take.** The booking's own service, on the day and for the person or chair asked for or anyone, from the same free-times engine the booking page uses, with the booking's own time not counted against it and a closed day said. Any other minute can still be typed: staff may, as for a walk-in.
- **The screen says what became of the message.** Moving, cancelling and a booking by phone return `told: {sent, reason, phone}` from the outbound layer's own answer, and the screen says it in plain words: told on WhatsApp, or not, why, and the number to call. The same is said before the action, from the customer's consent. The move or cancel always happens: a message that cannot go never holds a shop up.
- **No new template.** Every message uses what exists: `booking_confirmed`, `booking_moved`, `booking_cancelled` and, for a cancel that says something about a deposit, `booking_cancelled_deposit` (written in D-084, not submitted to Meta; inside the 24-hour window it goes as a plain message).
- **Staff cannot record a customer's consent for them.** A customer typed in at the desk has not agreed to messages (hard rule 5: consent before sending), so a booking by phone for them sends no confirmation or reminder until they write first. The form and the answer say so and give the number. This is the honest state of things, not the ideal one: a salon that takes a booking by phone would like to confirm it by WhatsApp.

**Open for the founder (and probably the lawyer, ALY-51).** Whether staff may record "the customer agreed on the phone to booking messages" as a consent record (source: staff, with the wording they were told), so a phone booking can be confirmed and reminded. It is a consent made on someone's behalf; ALYR does not do it today and nothing here builds it.

**Chosen over** saying "the customer is told" whatever happened (what the screen said before: false for any customer typed in at the desk); recording consent when staff tick a box (a legal question that is not ours to settle by a checkbox); a "send a message anyway" button (hard rule 5 has no such door); a new template for a phone booking (Meta's approval is the founder's).

**Revisit when** the founder answers the consent question, a template for phone bookings is approved, or a pilot salon asks for a walk-in with no number.

---

## D-143 · The people and chairs screen says what each does and has ahead, refuses a retirement that would strand a service, and lets the owner put the people and the services in order
**Date** 31 Oct 2026 · **Status** Proposed (built and tested; nothing deployed; waiting for the founder's yes) · Linear ALY-259, stage 4 · Builds on D-084, D-069, D-140

**The decision.**
- **A person's row says what they do and what they have ahead.** "Does every service" or the services' names, and the number of bookings still to come with them, from the same facts the engine uses (who does a service, and the bookings by resource). Who does a service stays set on the service: one place to change it, shown from both sides.
- **Retiring someone never strands a service.** Not taking bookings keeps what they have and stops new ones. A retirement that would leave a service the owner had limited to them with nobody is refused, naming the services, because the booking page would go on offering a service nobody can take. This is a refusal, not a warning: a warning only moves the surprise to a customer. The last active one still cannot be retired.
- **The order is the owner's.** The people's order is the day view's columns, the booking page's list and who "anyone" takes first (the engine already did: the first free one in the shop's order); the services' order is the booking page's list. Both are set by sending the whole list once each, so two staff members reordering at once cannot produce a half order (the second is refused with `bad_order` and reloads).
- **The first one added is said to take the bookings already made**, with the number, because until then they were all in the shop's one lane and the move is not visible.

**Chosen over** a warning instead of a refusal when a service would have nobody (see above); a "move this booking" arrow for the owner's up and down (a drag order is nicer and needs a library and a keyboard alternative anyway: buttons are 44 px, named, and work with a keyboard and a screen reader); renumbering one place at a time (a gap or two people with the same place is what the whole-list form cannot make).

**Revisit when** a pilot salon has more than a dozen people or chairs (a drag order or sections may then pay for itself), or wants assignment by least busy rather than by order.

---

## D-145 · A shop's WhatsApp line is checked, tested and kept on a trail; staff see every line on one screen
**Date** 31 Oct 2026 · **Status** Proposed (built and tested against a fake Meta; the first real check is the founder's, in the runbook) · Linear ALY-166 · Builds on D-050 and D-054 (attaching a number) · Spec 060

**Decision.**
- **Attaching a number is not the end.** After it, ALYR staff press **Check** (Meta is asked to read: the number, the account's numbers, the apps subscribed to its webhooks; ALYR's own records are read for a customer's message that arrived and one of ours that went out) and **Send test message**. A line reads `unchecked`, `problem`, `waiting` or `working`.
- **The test goes only to the shop's own staff.** One ordinary text, through the outbound layer (hard rule 5), to a `staff` contact who linked their phone and wrote to this number in the last 24 hours. Staff are chosen because they agreed to be messaged by this shop and are the people who would notice; a customer is never offered, and nothing is sent to a customer to "test the line".
- **A trail per line**, `whatsapp_line_events`: attached, detached, checked, test sent, with who did it. The app role can add to it, never change it. It holds states and counts, never a token, a customer's name or number, or words. The platform audit log still records each staff action; the trail is what a person reads per shop.
- **One screen** (`/ops/whatsapp`, English and Arabic) for every line. The check itself sends nothing and changes nothing at Meta.
- **Credentials do not move.** Numbers on ALYR's own account use the one system-user token in Secret Manager. A token for a shop's own account is spec 063's, and is sealed in the database with the key in Secret Manager, as a shop's payment keys are (D-072, `core/payment_keys.py`).

**Why.** The first fifty shops cannot be looked after by opening fifty chats. The cheapest way to know a line works both ways is to receive one message from a person we trust and send one back, and the cheapest person to trust is the shop's own owner, whom the go-live flow already asks to link their phone.

**Chosen over** a test to any phone number typed into the screen (it would put a message from a shop's number in front of someone who never agreed, and it would create a contact in the shop's records for ALYR's convenience), a test to the founder's own phone (it proves Meta delivers, not that this shop's line works with this shop's people), and a scheduled test (a message nobody asked for, every day).

**Not decided here.** Registering a number through the API with a PIN (Meta documents it as API-only; ALYR does not do it for numbers added in WhatsApp Manager, which the first shops will be), and subscribing the app to an account (spec 063).

**Revisit when** a number added in WhatsApp Manager stays unconnected until registered by the API, or when more than one number per shop is allowed.

---

---

## D-146 · Template status is kept per shop from Meta; submitting to Meta is off until the founder allows it; a template waiting for his go is never sent
**Date** 31 Oct 2026 · **Status** Proposed (built and tested against a fake Meta; no real submission) · Linear ALY-172 · Spec 061 · Builds on D-145

**Decision.**
- **Where each of ALYR's 76 templates stands, on each shop's account, is kept per shop** (`whatsapp_templates`) and shown on `/ops` → WhatsApp lines: not submitted, in review, approved, rejected (with Meta's reason and recommendation), paused, flagged, disabled. It is read from Meta on request and kept current by Meta's `message_template_status_update` and `template_category_update` notices, which are written for every shop whose number is on the account they name.
- **Reading is free; submitting is the founder's.** The only call that writes to Meta's template API is behind `ALYR_TEMPLATE_SUBMIT`, off by default; while off it refuses and nothing is sent. What it would send is always shown first. Turning the setting on is the founder's approval of a Meta-facing action.
- **A template written but not cleared is `held`.** The eight the code's own comments said were "NOT submitted to Meta: that is the founder's go" are now marked in `core/templates.py` (`held=HELD`), and neither the back office nor `templates_sync --create` will submit them. The founder lifts a hold by deleting the marker.
- **A template Meta recategorises is warned of.** A utility template Meta calls marketing is billed and limited as marketing and would, by ALYR's own rule, need marketing consent; the notice is on the line's trail as a warning. ALYR does not change its own category on Meta's say-so.
- **No new wording.** Nothing in `core/templates.py` was written or reworded; the Arabic is still unreviewed (ALY-66).

**Why.** The founder cannot run a command on a laptop per shop, and cannot tell from outside which of the 76 templates a shop is missing. The inventory answers that; keeping it per shop keeps row-level security the plain rule while the truth lives at the account.

**Chosen over** one global table per account (a second kind of table with its own isolation story, for the saving of copying a few dozen short rows per shop), submitting on first attach (the founder's yes is per Meta-facing action, D-007, and the Arabic has not been read by a native speaker), and storing the wording Meta approved (a second copy of wording that would drift from `core/templates.py`).

**Not decided here.** When to switch submitting on, which held templates to release and when, and whether to submit the Arabic before ALY-66. All are the founder's.

**Revisit when** the founder switches submitting on, Meta changes its template statuses or limits, or a second language is added.

---

## D-147 · A number's health comes from Meta's notices and a periodic read; an account's trouble is one item, a number's is one per shop; a flagged or restricted number reaches the founder's phone
**Date** 31 Oct 2026 · **Status** Proposed (built and tested against a fake Meta; no real Meta call) · Linear ALY-166 · Spec 062 · Builds on D-145 and D-146

**Decision.**
- **What is kept.** For each attached number: its quality rating, status, messaging limit, throughput, sending status and display-name decision; for its account: restrictions (with their end), a disable scheduled or lifted, a policy violation, a review decision, the business removing ALYR, active alerts. From these ALYR makes a severity (`ok`, `attention`, `critical`) and the reasons behind it.
- **How it arrives.** Meta's `phone_number_quality_update`, `phone_number_name_update`, `account_update`, `account_review_update` and `account_alerts` notices at the one signed webhook, and a read of every number (`GET /{number-id}`) by the worker every six hours (`ALYR_LINE_POLL_MINUTES`; 0 switches reading off) and when staff press Check. The quality rating is read, not pushed: no webhook Meta documents now carries it. Reading is the only thing this does at Meta.
- **One item for an account, one for a number.** ALYR's own account is shared by many shops, so a restriction on it is one Today item saying how many shops it reaches. A flag or a yellow rating on one number is one item for that shop.
- **A flag reaches the phone.** One alert (`line_health`) fires when any number is critical or any account is restricted, disabled or removed by its business. It carries counts only, like every alert (hard rule 2).
- **A flagged number reads "problem"** on the lines screen, checked or not.

**Why.** Meta is the only one who knows. A restricted number looks perfectly healthy from ALYR's side until a customer complains.

**Chosen over** reading only when staff press Check (nobody presses it for fifty shops), a webhook-only design (the quality rating is not pushed), one item per shop for an account trouble (fifty items for one cause), pausing a shop's sending automatically when its number is flagged (a decision about a shop's customers, the founder's), and messaging the owner (the owner did not cause an ALYR-account restriction and is not told about ALYR's accounts; the founder decides what an owner hears).

**Not decided here.** What to tell an owner whose number is flagged; whether to pause sending on a flag; Meta's phone number status values, which are not on a Meta page I could read (the code treats FLAGGED, RESTRICTED, BANNED, DELETED and DISCONNECTED as critical and anything else unusual as a look).

**Revisit when** Meta documents the `status` values or pushes the quality rating, when the first real flag arrives, or when more than ALYR's own account is in use (spec 063).

---

## D-148 · A business connects its own WhatsApp account through Meta's Embedded Signup, behind a flag that is off
**Date** 31 Oct 2026 · **Status** Proposed (built and tested against a fake Meta; the founder's steps in Meta come first) · Linear ALY-39 · Spec 063 · Builds on D-007, D-050 and D-145 to D-147

**Decision.**
- **The owner connects themselves, with Meta's own pop-up.** On the WhatsApp step of `/start`, for the ways that use it (`own_account`, `move_number`), when everything the way needs is ticked: Connect with Meta. The pop-up is Facebook Login for Business with a WhatsApp Embedded Signup configuration; ALYR never sees the owner's Facebook password.
- **Off until the founder says so** (`ALYR_EMBEDDED_SIGNUP`), and closed by every missing piece (app ID and secret, the configuration's ID, the key that seals tokens). It needs Tech Provider approval (ALY-52) and App Review (ALY-262) first; Meta does not let an unapproved app onboard customers.
- **The browser is not believed.** The code and the session message come from the owner's browser. The code is exchanged server to server, and every claim in the message (account, number) is read back from Meta with the business's own token before anything is stored.
- **Everything is done or nothing is.** Exchange, read back, register (not for a number moved from the WhatsApp Business app), subscribe the app to the account's webhooks, then seal the token and attach the number in one transaction. A failure is on the line's trail in Meta's words and told to the owner in Arabic or English.
- **ALYR staff attach numbers on ALYR's own account exactly as before** (D-050, D-054). `new_number` is not this.

**Why.** A person at a keyboard for every shop does not reach fifty, and cannot serve a shop with its own account or a number that must stay in the WhatsApp Business app. Meta built the pop-up for this and requires it of a Tech Provider.

**Chosen over** staff adding each shop's account by hand (no way to scale, no coexistence), a hand-built phone-number flow (Meta requires Embedded Signup of Tech Providers), and attaching automatically from a typed number (it proves nothing about who owns it).

**Not decided here.** When to switch it on; whether the token's lifetime (Meta's template for the configuration names a 60-day one) needs a refresh job before it is relied on; the coexistence message sync (history, echoes); what a business with a number on both ALYR and its own account does.

**Revisit when** Meta changes the flow (Embedded Signup v2 and v3 end on 15 Oct 2026; this is v4), or the first real business connects.

---

## D-149 · A business's own WhatsApp token is sealed in the database with the key in Secret Manager; every call about its number is made with it
**Date** 31 Oct 2026 · **Status** Proposed · Linear ALY-39 · Spec 063 · Follows D-072's sealing of a shop's payment keys (`core/payment_keys.py`)

**Decision.**
- **ALYR's own system-user token stays only in Secret Manager** and serves every number on ALYR's own account. It is unchanged.
- **A business's own token is sealed** (AES-256-GCM, the business's and the number's IDs bound in) in `channel_credentials`, under `ALYR_CHANNEL_KEYS_KEY`, a key that is itself in Secret Manager in Doha and never in the database. A copied value opens for neither another business nor another number. The database holds ciphertext only; `channel_credential_for()` returns nothing else.
- **The channel asks, per call, which token to use**: for the number or account the call is about, the business's own, else ALYR's (`MetaChannel(credentials=...)`, five minutes in memory). So sends, templates, health reads and media downloads of a business's own account are made with its own token, and nothing in a module changed.
- **The app role still does not write `channel_numbers`**: `signup_attach_whatsapp_number()` does, only for the caller's own business, only inside the sign-up code's setting, and only when credentials for that number are already stored.
- **The token is never logged, returned, put in a job's payload, on the trail or in the audit log.** Its end date is shown and its expiry is a health reason (two weeks before: needs a look; after: needs action).

**Why.** A token for a business's account is the one new secret ALYR must hold per business. It is no more dangerous than a payment key and is treated the same.

**Chosen over** one key per business in Secret Manager (a thousand secrets, a quota and a bill, and a call to the key vault on every send), storing the token in plain text behind row-level security (a database backup would hold fifty working tokens), and sending everything with ALYR's token (Meta refuses it on another business's account).

**Not decided here.** Refreshing or replacing an expiring token; rotating `ALYR_CHANNEL_KEYS_KEY` (it makes every own-account token unreadable: the businesses connect again, as for payment keys).

**Revisit when** Meta documents the token lifetime for the configuration the founder chooses.

---

---

## D-150 · The homepage drops what made it look machine-made

**Date** 31 Oct 2026 · **Status** Proposed (the founder's complaint and the technical cofounder's rulings; built in a pull request, not merged or published) · Linear ALY-303, under ALY-302 · Amends D-048 and ALY-226 (the line back to Check and "Then we check again."), D-062 in one respect (below), and the design skills' rules for buttons, links, rules and labels

The founder, 31 Oct 2026, of two screenshots of the homepage: "fix these items, it looks AI made and AI generated".

**Decision.**
- **A button is its words.** The Volt button and its outlined twin hold no icon and no corner arrow. It is one component, so this holds on every page. The 45° cut stays: the header's button shows it reads well with no arrow.
- **On the homepage a link is its words with a line under them,** with no arrow, and the six product tiles have none either.
- **On the homepage a label is sentence case in the page's own type.** Mono stays inside drawings of the product (and the agreement drawing, with the offer on). This is written for the homepage only, in `home.css`; the shared classes keep their mono for other pages.
- **No construction marks on the homepage:** no faint grid behind the hero, no dot field on the Carbon plate, no crosses on section rules (only the homepage used them, so they are gone from `kit.css`), no dashed line as decoration, no ticks or numbered discs outside a drawing, no boxed count.
- **The hero says it in words.** Two plain sentences that carry "we come to your shop in Qatar". The three-line facts list is gone from the page; its words stay in `copy.ts` for the social card only. The note under the button is one short line; the address stays in the closing call.
- **Checking again is a sentence in the last step,** "Then we check again." The line drawn back to Check, its Volt tick and the floating mono line are gone.
- **What we need from you is a sentence with the button under it.** The tally under One order is a sentence too, not a row of three big numbers, and the business tabs are names, not eight identical cards with icons.
- **In the hero film, a window that steps back goes out on the fold's side instead of dimming** (`SHOTS` in `filmScript.ts`). A dimmed window was cut by the plate's diagonal into a grey triangle beside the text, at every width with a fold, for about a third of the loop. Nothing else in the film changes.

**What this does not change.** The positioning, the headline, the claims and the Carbon and Volt look. It adds no gradient and no AI word.

**Not done, for the founder to decide.** Other pages keep their mono labels and link arrows; the footer and the Products menu keep their mono labels, because they are shared. The cards under How we work stay, since the founder approved them on the Framer prototype.

## D-151 · Made-up demo data can be loaded into one existing business, only a marked test business, only after a dry run, and taken out again exactly
**Date** 1 Nov 2026 · **Status** Proposed · Linear ALY-309 · Spec 064 · Follows D-042 (documents are immutable), D-116 to D-118 (erasure) and the seven demo shops

**Decision.**
- **A business is a test business only when ALYR staff say so** in the back office (`tenants.demo_data_allowed`, false for every business, audited). The command `python -m alyr.seed_into_business` refuses every other business.
- **A real load needs a dry run** of the same seed in the last day. The dry run is the whole load in a transaction that is always rolled back, so what it prints is exact.
- **It sends nothing.** Customers are on the business's private simulator line; every job the load made is deleted except the photo store's own writes; the Cloud Run job is given only the two database addresses.
- **The load is measured, not trusted:** primary keys of every table before and after. New keys are the load's, a changed row is allowed only in a short named list, anything else stops the load and takes it out. `--remove` deletes exactly the new keys and restores the changed columns, including the document numbering.
- **Existing rows are never deleted.** A business with activity of its own is refused unless `--replace`, which removes only the previous load after writing a copy.

**Why.** A client sees a working product only if it has history, and the founder must be able to show it from his phone on production without a second business, a laptop or a real customer. A flag, a dry run and an exact removal make it safe to keep on a production business that real people may also use.

**Chosen over** a separate demo business (the founder's own test business is the one the client signs in to, and its sign-in, team and plan are already real), a SQL dump (it names rows, so a removal would be a guess, and it breaks when a table changes), and letting the load delete what it finds (a mistake would destroy a real business).

**Not decided here.** Applying the Cloud Run job (`infra/gcp/demo-data.sh`, nothing of it has run on Google Cloud); loading into a business other than the founder's.

**Revisit when** a second person needs a demo business, or a table is added that the load must write (the load stops and says which).

---

## D-153 · The homepage's headline and flipping sub line

**Date** 3 Nov 2026 · **Status** Accepted (the founder, 3 Nov 2026, after the risks were set out) · Linear ALY-314, under ALY-302 · An exception to D-012 and `honesty.md` section 1

The founder, 3 Nov 2026: the headline becomes "The AI solution provider for your business." and the sub line "One agentic platform to [learn / operate / power / manage / scale] your business.", one word flipping at a time on a faint Volt highlight. Offered a plainer version for now, the founder chose this one and put the plain line in a later section.

**Decision.**
- The homepage's headline, sub line, title and description use that wording, in English and Arabic.
- Before the products, a statement: "Every business has an office, and yours is your phone." and "One platform for your [orders / bookings / stock / accounts / team]."
- The whole sentence is `lead`, for screen readers and machines. The words stack in one grid cell, so nothing beside them moves. The motion is CSS and starts with the page. A Pause stops it, it rests off screen, and with reduced motion or no scripts one word stays.

**What the founder weighed.** No AI model is in the product on this date. Meta's App Review is open and was told "software for small businesses in Qatar". Qatar's consumer law expects a service to match how it is announced. Paddle bars IT services not tied to software. The risk is accepted for this wording only.

**Scope.** It is an exception, not a change to the rule. Every other public line keeps to `honesty.md`. Each use is listed in `scripts/site/allow/banned.json`.

**Revisit when.** Meta answers, a lawyer reads the wording (ALY-51), or the first AI job goes live.

## D-154 · The homepage trimmed

**Date** 7 Nov 2026 · **Status** Accepted (the founder, 7 Nov 2026) · Under ALY-302 · Ends D-062; changes the sub line of D-153

The founder, 7 Nov 2026, on screenshots of the live homepage: "one agentic platform to discover, manage, scale remove the rest", "remove the video", and remove How we work's lead, "What we need from you" and the sentence under the order flow.

**Decision.**
- The hero is the headline, the sub line, the check-up and the note, with nothing beside them. The film of one afternoon at Qirfa Bakery (D-062) is gone from the page and its code is removed; it is in the history at `aa65402b` if it is wanted again.
- The sub line is "One agentic platform to [discover / manage / scale] your business." The Arabic is «منصة واحدة بوكلاء الذكاء الاصطناعي [لاستكشاف / لإدارة / لتوسيع] مشروعك.», a draft until ALY-66. With reduced motion or no scripts it rests on "manage". Its Pause was the film's; it now has its own, the Office line's control (WCAG 2.2.2).
- How we work opens on its heading and the four cards. Its lead ("You don't need to know anything technical…") and "What we need from you" with its button go.
- The order flow ends on its steps. The tally ("In Sara's order, ALYR sent 5 messages by itself…") goes.

**Scope.** D-153's exception is unchanged: the same four places, the same allowlist entries. The page's title and description are unchanged.

## D-155 · The light page is white

**Date** 7 Nov 2026 · **Status** Accepted (the founder, 7 Nov 2026: "make the background white") · Changes the light canvas set in D-040; the open question from 5 Nov (option A, B, C or today)

The page's light colour was Paper, #F6F7F3: a yellow-green tint (hue 118°) against Carbon and every muted text, which are blue-grey (hue about 258°). On 5 Nov the founder was shown four options; on 7 Nov they said to make the background white. That is option A.

**Decision.**
- `semantic.canvas` is #FFFFFF in light mode. Sheets (`surface`) were already white, so a section is now told from the page by its rule and its space, which the design already preferred to cards.
- The greys that carried the green tint go cool, from the Carbon family: `surface-subtle` #F1F3F5, `line` #E3E6EA, `line-strong`, `text-faint` and `pending` #83868B (3.65:1 on white; was 3:1 on Paper). `text-muted` #5F666D is unchanged (5.8:1 on white).
- `theme-color` follows `semantic.canvas`, so the browser bar is white too.
- Dark mode is unchanged. Whether it takes the cooler white text (#F2F4F7) or goes deeper is still the founder's question.

**Scope.** Site and product screens, through the semantic tokens. Not changed, on purpose: the printed documents (invoices, receipts, quotes keep their own greys, pinned in `documents/colours.py`, so nothing already issued changes), the report card and email (still Paper), and the drawn product screens (the drawings keep their tokens). Each can follow when the founder asks.

**Checked.** axe finds nothing on /, /ar and /chat in either theme at 1440 and 390; the drift check and the tokens' generated files agree.

## D-156 · The homepage rebuilt around the four stages

**Date** 8 Nov 2026 · **Status** Proposed (the founder asked for the rebuild on 8 Nov; the page is in a pull request and not published) · Linear ALY-330, under ALY-302 · Follows the plan of 8 Nov (ALY-302) · Replaces the section order of D-048 and removes the sections D-150 and D-153 added

The founder, 8 Nov 2026: rebuild the homepage with a modern approach, in the same design system, with new sections, content, animations and components, studying clay.com; focused explanations, more visual treats, very minimalist, easy to understand and optimised, and show the new product.

**Decision.**
- The spine is Discover, Convert, Manage, Scale. One panel for each, with a chapter index beside them on wide screens.
- The hero keeps the headline and sub line (D-153, D-154) and adds one drawn figure: an enquiry through four stations for the fictional Qirfa Bakery. A dashed card is a step our team does by hand; a solid card is a screen that runs today.
- The proof is what we measure, not what we claim: the five numbers a check-up records, as counts, drawn once as a captioned sample. No customer quotes, logos or results, because there are none.
- Each panel says what runs today (the product's name, a solid rule) and what our team does (a dashed rule). Discover has no software yet, so it is all "our team".
- Cut as sections: the Agent spotlight (its screen is Manage's visual), the Office statement, and "One order" (its flow is Convert's visual). Kept: By business, the products, How we work, the price, the questions, the closing call.

**What was taken from Clay, and what was not.** Taken: one positioning idea proved in order, one full panel per idea with a label, a headline, one sentence and one visual, proof straight under the first screen, and few repeated calls. Not taken: its illustration, customer logos, quotes and numbers (we have none), and any gradient, glow, bento icon grid or counter (the design system).

**Scope.** No new dependency, no new font, no change to the tokens. The Arabic is a draft until the native review (ALY-66). D-153's exception is unchanged: no other public line says "agentic" or AI.

**Revisit when.** The founder has seen the preview, the Discover tools exist (then Discover gets a "Runs today" list), or the plan's rules change (ALY-302, questions A to E).

## D-157 · The homepage, version 3: centred, a window for the film, a switch, a stack, a mosaic

**Date** 8 Nov 2026 · **Status** Proposed (the founder's brief; in PR #270, not published) · Linear ALY-330 · Follows D-156 and replaces its section order

- The page is, in order: a centred hero with a thick headline and the sub line's changing word in a chip; a window under it for the home film; the four stages as a segmented switch (Discover, Convert, Manage, Scale); how we work with you as four panels that stack as you scroll; one workspace for every kind of business as a mosaic of every product and what our team does; the footer and closing call.
- Off the page: the five numbers band, the business tabs with the day split, the price and the questions. The price stays on /pricing. The header's "Questions" link goes; it gains "Workspace".
- The window shows the drawn funnel figure until the film is switched on (`NEXT_PUBLIC_ALYR_HOME_VIDEO=on`, with `home.mp4`, `home-poster.jpg` and `home.vtt` in `apps/web/site-media/`). The film never starts by itself.
- New tokens: `radius.panel`, `radius.pill`, `weight.hero`. This is the first rounded panel and pill on the site; the founder asked for it with Apple, Notion and Clay as the references. The cut corner stays on buttons and drawn windows.
- The closing call no longer says someone comes to the shop (the check-up is remote, 5 Nov).
- The Arabic is a draft until ALY-66.

## D-158 · The homepage window at Notion's size, and animated scenes in the stage switch

**Date** 8 Nov 2026 · **Status** Proposed (the founder's brief; in a pull request, not published) · Linear ALY-330 · Follows D-157

- The window under the headline is the size and shape of the product window on notion.com, measured there at 1440 x 900 on 8 Nov 2026: 960 x 600 (16:10), centred, an 8 px radius, a hairline and six soft shadow layers, no title bar. New token `shadow.stage`. The film should be made at 1920 x 1200 so it is sharp at that size; until it is switched on the window shows the drawn figure.
- Discover shows a sample check-up of the fictional Qirfa Bakery: the score as a ring, four measured parts as bars (Google listing, website, WhatsApp, reviews: the parts Discovery measures, spec 065), one recommendation. A pointer presses "I did this" and then "Run check-up", the score counts from 58 to 71 and the two parts that changed fill in Volt. Instagram and TikTok are not parts of the score: Discovery does not measure them.
- Convert shows five places customers come from (Instagram and TikTok link in bio, a Google profile link, the order page's button, the counter QR card) drawn into one ALYR Chat inbox, the chats arriving one by one. Each chat is the customer's own words naming where they came from, so nothing says that ALYR tags or reads the source. Instagram and TikTok direct messages are not connected to Chat and the scene does not show them. No brand logos are used: the icons are generic.
- Scale shows the same fictional bakery's week: 50 orders against 45 on the same days last week (Sunday to Thursday, 8, 11, 10, 12 and 9 against 9, 8, 10, 9 and 9), the busiest day in Volt, then the three actions of the monthly review agreed one by one. It replaces the old Carbon plate, so no tab keeps the old look. The three actions are the words already on the page.
- All three scenes play once when the tab is opened, are complete in the HTML, and show only the end state with reduced motion or without scripts. Every time is a multiple of `--play-3`. The number counters animate a registered integer property (paint, not transform), a deliberate exception to "animate transform and opacity only", kept to these two scenes.
- The panels still share one height (the tallest, Manage), so the page below never moves when a tab changes.
- The Arabic is a draft until ALY-66.

## D-159 · The home film plays in the window; the homepage stops saying a person replies

**Date** 8 Nov 2026 · **Status** Accepted, 8 Nov 2026 (the founder said to publish the film as it is) · Linear ALY-330 · Follows D-158

- The window under the headline now plays the home film, `ALYR-your-business-1080.mp4` from the video studio (2:06, music and words on screen, no narration), as a web copy (1280 x 720, 30 fps, 18.6 MB, under Cloudflare's 25 MiB file limit; the studio's 1080p master is 48 MB) with a poster taken from its logo card. The film is on by default; `NEXT_PUBLIC_ALYR_HOME_VIDEO=off` brings the drawn figure back. It never starts by itself and has the browser's own controls. The film is 16:9 in a 16:10 window, so it is shown whole on its own background (new token `film`, #141819), never cropped.
- Cloudflare's static files answer a byte-range request with the whole file, so a browser could not jump to another minute of the film (checked on the PR preview: seeking to 1:10 went back to the start). `site-worker.js` now answers `/media/` range requests with a 206 and `Accept-Ranges: bytes`.
- The film has no captions file, because it has no speech. Add `home.vtt` and `captions` in `site.ts` if it ever does.
- The film is the founder's. It shows things that are not built today, all marked as sample figures: the "Agentic Workspace" title card; Instagram and Facebook rows and an "AI answers" row in the check-up score; an inbox with Instagram and Facebook chats; "Ask your workspace on WhatsApp"; the offers and reminders screens. The founder was told this and said on 8 Nov 2026 to publish the film as it is. The rest of it was not checked line by line against `honesty.md`.
- The homepage no longer says "A person from ALYR replies": the note under the hero buttons is gone and the closing call reads "Send us a message, and we show you what we would change first." The line stays on the other pages, in the pricing list and in the questions.
## D-161 · The Convert scene: WhatsApp, the real channel marks in colour, "every channel, every enquiry, one inbox"

**Date** 8 Nov 2026 · **Status** Proposed (the founder's brief; in a pull request, not published) · Linear ALY-330 · Follows D-158

- Convert now draws six places customers come from into one ALYR Chat inbox: Instagram, TikTok, WhatsApp, Google, the order page and the counter QR card. WhatsApp was missing; it is the channel Chat is built on. The headline reads "Every channel, every enquiry, one inbox." ("paid" is gone).
- The founder asked for the real marks in their own colours instead of black line icons. This is a recorded exception to the design system's "no WhatsApp logo, no WhatsApp green on ALYR's own surfaces", "no logo walls" and "no second accent", limited to this scene: Instagram, TikTok, WhatsApp and Google's G are drawn on their own colours (Simple Icons, CC0 1.0, and Devicon, MIT; the marks stay their owners' trademarks), the order page and the counter card on a Volt tile. The colours are tokens (`--ch-*`), the same in both themes. The footer disclaimer that ALYR is not affiliated with WhatsApp or Meta, which this exception relied on, was removed by the founder later the same day (D-164), and no message says a channel is "connected": each place is a link or a card that opens the same chat.
- Instagram and TikTok direct messages are still not connected to Chat. The scene shows links in a bio, a profile link, a button and a QR card opening the chat, and each chat is the customer's own words.
- "Runs today" is gone from the four stage panels (the founder: it does not sound professional). The solid and dashed rules still tell what runs from what our team does by hand; "Our team does" stays.
- The Arabic is a draft until ALY-66.

## D-162 · The Doha Corniche in line under every page's footer

**Date** 9 Nov 2026 · **Status** Accepted, 9 Nov 2026 (the founder chose it over the dusk footer after seeing both previews) · Follows D-157

- Every public page ends with a line drawing of the Doha Corniche (skyline, a dhow, the seawall) under the footer's last row, edge to edge, with nothing fading and no text on it. The founder chose the line style (moss on light, Volt on dark) from the Image Studio's concepts and said to remove the transition and update the footer with it.
- It is the design system's "no skylines, no dhows" rule (principle 6) set aside by the founder, for this one drawing. Everything else in that rule stands, and there is no gradient.
- The drawing is ALYR's own render (Qwen-Image-Edit of an engraving made with Qwen-Image on the laptop, Apache 2.0; no third-party photo). It is a transparent alpha mask (white lines), so one file serves both themes and the colour is the token `--footer-art` (moss, the focus colour, on light; Volt on dark). Two sizes: 1440 x 664 (112 KB) and 2880 x 1328 (304 KB) for screens of 1.5x and up.
- Decoration only: hidden from screen readers, no alt text, no link. It is a real place, so it is not mirrored in Arabic. On a phone it is cropped to the towers. No motion.
- The existing footer words and links are unchanged. The line "Built in Doha, for the businesses along this coast" from the concept is not used: the founder has not approved it.

## D-167 · The footer is four columns; the ALYR Agent's Arabic is corrected in the engine

**Date** 9 Nov 2026 · **Status** Accepted (the founder's instruction: "fix the Agent screens and Arabic"; "in the footer the details are written horizontally, make it vertical and organized like top tech landing pages") · Linear ALY-330

- **Footer.** The sign-off line stays on top; under it four columns, each with its own heading: Products, For your business, Company (Pricing, Guides, Company details, Staff sign-in), Legal (Terms, Refund policy, Privacy). Two across on a phone, four from 48 rem; mirrored in Arabic. The language link moves to the bottom bar beside the registration line. The Corniche line rises behind the foot of the footer (the founder: overlapping the image is fine), with the legal text kept clear of the drawing. New words: `footer.company` and `footer.legalTitle`, both languages.
- **Agent Arabic, fixed where it is made** (`apps/api/.../agent/insights.py`, `view.py`, `words.py`; `_agent/labels.ts`, `AgentDashboard.tsx`), then the six sample files regenerated with `python -m alyr.agent_samples` so the site and the workspace say the same: «أعلى/أقل بنسبة» and «بزيادة/بنقص» instead of «أكثر بـ», «مقارنةً بـ» instead of the calqued «عن»; «مستحقة على» and «أقدم مستحق» instead of «يدين بها» and «أقدم دين» (the term list steers away from «دين»); the longest wait reads «هو الأطول انتظاراً»; «اثنين» is spelled right; «الترتيب مقارنةً بالأيام الـ28 السابقة»; a no-break space between «و» and «ALYR»; "See all hours" has its verb back; the chart's spoken line uses the Arabic comma and says «لم يبدأ بعد» for a day with no figure yet.
- **Not touched:** the Sunday report card's caption and its Meta template example (`agent/week.py`, `core/templates.py`) say «أكثر بـ» too; changing that wording is a template change and goes through the WhatsApp message process. The sample data's own words (e.g. «خبز الهيل») are the native reviewer's call (ALY-66).

## D-165 · Onboarding starts with a call or a meeting; nobody visits the shop; the homepage's side labels go

**Date** 9 Nov 2026 · **Status** Accepted (the founder's instruction: "we will not go to their shop, we changed it, focusing on more autonomous onboarding or we first discuss on a call or set up a meeting"; "remove what's built, what runs today and other unwanted labels"; "fix Arabic"; "implement and publish") · Linear ALY-330 · Follows the 5 Nov decision that the check-up is a remote audit; updates D-048

- **How a business starts.** A call or a meeting first, to understand what is best for it; then ALYR sets the products up with the owner. No page, meta description, share card, structured-data line, mailto template or `llms` file says that ALYR comes to the shop or visits. Every product, sector, guide, Docs and Shelf closing call now reads "Send us a message, and we set up a call or a meeting to …". The first-message template asks for "Best time for a call". Prices and go-live dates are "quoted"/"agreed" after we first talk.
- **Labels removed from the homepage:** "Done by our team", "Our team does", the "runs today" / "built" product tags on the Products menu and workspace grid, "Set up for you" and "With every product". The stage header now reads "Choose a stage to see what ALYR does at each one."
- **Claims made to agree with each other:** the Convert scene's order is #1441 in both languages; the agent actions in the three drawings are the same three actions; "within the hour" and "within 30 minutes" became "the same day" (no response-time promise, `honesty.md`); step 3's time matches the screen it shows.
- **Structured data:** the homepage no longer carries a FAQPage block (its answers are on the page and in the sector and pricing pages).
- **Arabic fixes from the independent review** that live in the site's own copy (hero, footer, consent text, scale actions, the tab and aria names). The Arabic inside the Agent's drawn screens is generated by the API from captured samples and is left to the product lane. Arabic stays a draft until the native reviewer (ALY-66).
- **Still the founder's call:** the AI wording on the homepage (D-153 keeps it in the headline, sub-line, title and description only).

## D-164 · The footer no longer carries the WhatsApp and Meta disclaimer

**Date** 9 Nov 2026 · **Status** Accepted (the founder's instruction) · Linear ALY-330

- The footer's line "ALYR uses the WhatsApp Business Platform. ALYR is not affiliated with, or endorsed by, WhatsApp or Meta." (and its Arabic) is removed from every public page, and from the `llms.txt` files that repeated it.
- The design system had made that line the answer to "never imply WhatsApp or Meta affiliation" (`honesty.md`). The rule stands: the site still never says "partner", "official" or "Tech Provider", and nothing implies a partnership. The line was also what D-161 relied on for showing the WhatsApp mark in the Convert scene; D-161 now says so.
- The founder was told that Meta's brand rules ask a business that shows the WhatsApp mark not to suggest endorsement, and that the line was the plainest way to do that.

## D-160 · Discovery: one module, one agent, two doors

**Date** 7 Nov 2026 · **Status** Accepted (the founder, 7 Nov 2026: "yes agree, go ahead and start building it") · ALY-316, spec 065 · Builds on D-035 (the Agent), D-065 (the action layer), D-012 (no model required), D-152 (the agentic path)

Customers lose a business when its listing, hours, number, website and reviews disagree. Discovery checks that and turns it into a short list of fixes the owner can understand.

**Decision.**
- **One agent, two doors.** ALYR owns the layer: the tools (actions), the rules, the approval queue and the audit trail. Door one is ALYR Agent, in the workspace and on WhatsApp, which also runs scheduled work. Door two is the MCP connector (ALY-286): the owner's own Claude or ChatGPT calls the same actions. There is never a second agent and never a second copy of the logic. The model, where one is used, is replaceable and sits behind the actions.
- **Phase 1 is read-only and rule-based.** It reads through a connector (a fictional sample first, public listing data later), applies rules anyone can read, scores only what it measured, and explains with evidence. It changes nothing outside ALYR, sends nothing and calls no model with personal data (hard rule 2). A part that was not measured says so and is left out of the score.
- **Every public change is a proposal the owner approves** (Phase 2). Nothing is published without a yes, and the next run checks that it worked.
- **Off for every shop** until switched on, like Documents. The words keep the Agent's voice: by rule, with the evidence, no AI words until the product says it honestly.

**Why.** The founder's rule of 7 Nov (show the best product, build after signing) was overtaken by a go to build it now. The module reuses what exists (module switches, the Agent's registry, the action layer, the jobs worker), so Phase 1 is a module and four screens, not a platform. A model is the one part that needs a legal decision (ALY-329, ALY-51), so it is kept out of Phase 1 and the product does not wait for it.

**Reserved.** Migrations 0120 to 0129 and decisions D-160 to D-169 belong to Discovery.

## D-170 · The MCP connector: an owner's own Claude or ChatGPT calls ALYR, off by default, minimum data, in every plan

**Date** 9 Nov 2026 · **Status** Accepted (the founder said "build" on 9 Nov 2026, taken as accepting the recommended defaults of ALY-287) · ALY-286 (epic), ALY-287, ALY-288, ALY-289, ALY-293, spec 067 · Builds on D-160 (one agent, two doors), D-065 (the action layer), D-012 (no model in ALYR), D-001 (one deployable), D-073 (alert rules), D-083 (per-address limits) · The legal question is `docs/company/legal-opinion/mcp-connector-questions.md` (ALY-51)

An owner adds ALYR as a connector in their own Claude or ChatGPT account, signs in with the email code they already use, chooses the business, and their own app can then call a short list of ALYR actions for that one business. The workspace, WhatsApp and this connector are three doors onto one set of actions; there is no second copy of the logic.

**Decisions (the five answers of ALY-287).**
1. **Off by default; the owner opts in, per business.** Only an owner can switch it on, and only after confirming, in words, that what ALYR sends to their app leaves ALYR and is handled by the provider they use there, under their own account. The wording's version, who and when are kept and on the activity record. An owner or an admin can pause it at once (the kill switch) or end any connection; a setting (`ALYR_MCP_ENABLED`) switches it off for the whole installation and is **off in production until the founder switches it on**.
2. **What the app may see about a customer: a first name and the last three digits of the phone. Never a message body, an ID, a salary or an identity document.** The first name is itself written by the customer, so it is marked as untrusted data. An agent sees no amounts of money (D-035), here as everywhere. Fuller detail would be a setting of the business, later, and its own decision.
3. **Included in every plan for Phase 1.** It is not a product and has no price. Revisit for the later modules.
4. **Claude and ChatGPT both, one standard.** Both speak MCP. They differ in how they register (Claude by Dynamic Client Registration, ChatGPT by a client-ID metadata document) and in the revision they follow (the 2025 revisions; the current specification is 2026-07-28), so the server supports both registrations and both eras of the protocol on one endpoint (spec 067, "What the standards say today").
5. **It lives in the API, as a module, one deployable (D-001), served as `mcp.alyr.qa` through the edge Worker to the same Cloud Run service in Doha.** The specification does not force a separate service: it is HTTP and JSON, the load is a person asking questions, and it needs the same database login, limits and action layer. Revisit if its load ever needs its own scaling.

**How it is kept safe (ALY-293).** A changing tool does nothing on its first call; it returns a preview and a short-lived, single-use confirm token bound to the person's permission, the tool and the exact arguments, and changes only when called again with it. Text a customer wrote reaches the app only as cleaned, cut, marked data and no tool turns it into an action. Changes and customer sends have a daily cap per business, counted in the change's own transaction. Every call is on the activity record (channel `mcp`: person, app, tool, arguments, result; never the answer). Tokens are random and kept only as hashes; access tokens last 30 minutes, refresh tokens are rotated on every use and a reused one ends the permission; the person's membership, role and the business's switches are read again on every call. An unusual burst of changes, or an app connected from a new place, reaches the founder's phone with counts only.

**Why.** An owner who already lives in an assistant app should be able to ask it about their shop. The hard part (who may do what, the record, tenant isolation) already exists in the action layer. The cost is the sign-in, the transport and the safety rules, and those are the same for every tool that follows.

**What it does not do.** ALYR calls no model and holds no model key. The foundation has no tool that sends a message to a customer. A real person-in-the-loop prompt (elicitation) is not used: the preview, and the client's own confirmation for tools marked as changing, are the owner's yes.

**Rejected.** *Default on* (the data leaves Doha on the owner's ask, so the owner opts in). *Full customer detail by default* (not needed for the owner's questions). *A separate service now* (the same login, limits and actions would be copied). *A machine key instead of a person's sign-in* (it would not know the role or the person; a machine-key variant for a POS is separate). *Using an MCP SDK* (the server is small, the specification changed shape in July, and the dependency would carry a framework for a handful of methods).

**Not decided.** Whose responsibility the owner's own transfer is, and what the terms must say (ALY-51). Until the answer is in, production stays off.

**Revisit when** the lawyer answers; the first real tools land (ALY-290, ALY-291, ALY-327); a client needs a person-in-the-loop prompt; the connector's load matters.

**Reserved.** Migrations 0130 to 0139 and decisions D-170 to D-179 belong to the connector.

## D-171 · The connector's first tools: nineteen, all on the action layer, a scope for Discovery, an undo for stock

**Date** 9 Nov 2026 · **Status** Accepted as built (a decision of the product lane inside D-170's frame; the founder reviews it with the pull request) · ALY-290, ALY-291, ALY-327, spec 067 ("The tools") · Builds on D-170, D-160, D-065, D-035, D-039 (the Catalog's stock rules), D-012

**What was decided.**
1. **The tools are the owner's questions, not the database's.** Nine read tools (`hello`, `today`, `bookings`, `orders`, `owed`, `low_stock`, `sales_summary`, `insights`, `shop_info`), four stock tools (`mark_sold_out`, `mark_back_in_stock`, `set_stock`, `undo_stock_change`) and six Discovery tools (`discovery_overview`, `discovery_findings`, `discovery_reviews`, `discovery_report`, `discovery_mark_done`, `discovery_skip`). Each is an action of `core/actions.py`; the tool adds words, a schema and what an app may see. No number is worked out twice: sales and tips come from the dashboard's own facts and view, a closed week from the weekly report's reading, stock lists from the Catalog list's filters.
2. **A new scope, `discovery`, for the two Discovery changes.** The five scopes of the foundation had no honest word for "mark a finding done or skipped" (it is not stock, bookings or orders). The consent page says it in words: mark items on your Discovery list done or skipped, after you say yes. **An app can set a finding to "I did this" or "Skip" and nothing else, and can never approve anything**: the status is fixed in the door (`modules/mcp/discovery_actions.py`), not an argument, and no tool named or described as approving exists (a test fails if one does). Phase 2's approvals are decided in ALYR by the owner.
3. **Stock changes are small, logged and reversible, by the Catalog's own code.** An item is found by the Catalog's matching (the same as a staff member's WhatsApp message) or by its code; two that fit give a "did you mean" list and change nothing. The switch is `service.set_available`, a count is `service.record_stock`, so the stock log says who and `mcp`, and the activity record says `mcp` (one new optional argument, `channel`, on `set_available`). Each change is remembered in `mcp_stock_changes` (migration 0131) so `undo_stock_change` can put it back, only while nothing changed it again, only for the person who made it or an owner or admin. An undo is itself a changing tool: preview, confirm, cap. Anyone on the team may change stock through the connector, as in the workspace (D-039's permission table).
4. **The connector sends no customer a message of its own, and says when the Catalog will.** Bringing an item back (a switch, or a count that rises) lets the Catalog's existing "tell me when it is back" reaction run, as it does from the workspace and from WhatsApp: customers who asked and agreed get one message through the outbound layer. The preview says how many customers that is and that the message cannot be taken back. A count that falls may raise the managers' usual low-stock alert; the preview says that too. Sending pay links and reminders is ALY-295, not this.
5. **What an app is told about a customer is cut in the tool, in one place per tool (`present`).** First name (marked), last three digits; never a message, an ID or a full number; the tips' own sentences, which name customers, are left out and the tip's title, its rule and the first names it counts are given instead. What the Discovery check-up read from outside ALYR (a listing, a review, a reviewer's name, a place's name) is marked as data too.
6. **Agents see no money and are not offered the money tools.** `owed` and `sales_summary` are for owners and admins; `orders` and `today` leave amounts out for an agent, so there is nothing to hide afterwards.

**Why.** An owner asks "how is today", "who owes me", "I have no more pancake". Each question has one answer on the dashboard, in the weekly report or on the Catalog list; the connector says the same thing. A change made by a sentence to an app needs a way back as simple as the change.

**Rejected.** *A tool per table or a generic query tool* (a model would pick wrongly and the data minimum would be impossible to keep). *Reusing `staff_changes` for the undo* (it belongs to a staff phone number; a person signed in through the connector has no contact row). *Suppressing the Catalog's back-in-stock message when the change comes through the connector* (the owner asked for the item to be back; the message is what the customers asked for; it would make the connector different from the workspace; but see "Not decided"). *Using the `stock` scope for Discovery changes* (the consent page would say the wrong thing). *Giving an app the tip's own sentence* (it names customers in full).

**Not decided.** Whether the back-in-stock message should be held back for changes that arrive through the connector until a person reads it (the founder). Whether an agent should be able to undo a colleague's change (today: no).

**Revisit when** the founder reviews the tool words in a real client; Phase 2 of Discovery lands (its approvals do not come here); bookings and orders changes (ALY-294) and sends (ALY-295) arrive and need scopes of their own.

## D-166 · Discovery Phase 2: proposals, approvals and owner asks

**Date** 9 Nov 2026 · **Status** Proposed (the spec is written, nothing is built; the founder's yes starts the build) · ALY-324, ALY-325, spec 066 · Builds on D-160 (one agent, two doors; "every public change is a proposal the owner approves"), D-065 (the action layer), D-004 and D-020 (one outbound layer, consent and the 24-hour window), D-012 (no model required)

D-160 said Phase 2 would turn findings into proposals the owner approves. This fixes how, so backend and screens can be built in parallel.

**Decision.**
- **A proposal is one exact change to one place**, made by a rule from a finding, with its before and after stored and immutable. Its "after" comes only from a **fact** a person confirmed (the real hours, phone, category, name, WhatsApp number), the place's own WhatsApp number, or a fixed reply template. No model, no free text, no value copied from Google, a website or a review.
- **Approval is a person's tap on that exact change**, by an owner, an admin, or a branch manager for their own place; never by the engine, by ALYR Agent, by the owner's own AI through the MCP door, or by staff. The state lives in one row; WhatsApp and the workspace read and write it through the same action. A proposal expires after 14 days; a refused one is not asked again for 14 days.
- **Apply goes through a connector write interface** that checks the live value first, writes, and keeps a receipt. The `sample` connector changes the fictional business so a re-run shows the score going up; undo works for 7 days while the live value is still what ALYR wrote. A `google_business_profile` connector is specified as an interface and **not built**: it needs Google's API access (an application, a verified profile of 60 days or more, an OAuth consent screen), which is the founder's.
- **Asks on WhatsApp** go only to staff numbers linked to a login and marked by the owner, through the outbound layer (consent, the 24-hour window), outside quiet hours, at most 3 a day (adjustable 1 to 5), one at a time, one per proposal per person, never repeated. Inside the window they are buttons (Approve, Not now, See details); outside it a template that is written and **held until the founder submits it to Meta**. "Not now" leaves the proposal waiting. Nothing is ever sent to a customer.
- **The morning brief gets one line,** "N changes waiting for your approval", from `brief_line`, which the Agent's "Needs you now" uses now. The brief itself (ALY-134) is not built and is not part of this.

**Why.** An owner will not log in to fix a phone number, but will tap a button on a message that shows the exact before and after. Deriving every change from something the owner confirmed keeps the product rule-based and honest (D-012, D-035), and the guarantee "nothing is applied without your tap" is what makes it safe to let ALYR touch a public listing.

**Rejected.** Letting the owner approve by typing a word (it does not say which change). Letting a model draft review replies or hours (hard rule 2 and ALY-329 are unresolved). Inferring hours from Bookings (a good next step, but a person must still confirm). Building the Google connector now (no API access).

**Revisit when** Meta approves or refuses the ask template, Google grants API access, ALY-134 is built, or the Arabic review (ALY-66) changes the words.

**Taken from the reserved range:** D-166 (D-165 is taken by the homepage work, PR #281) and migrations 0121 to 0123.

## D-168 · Discovery Phase 3: counting whether a business is named in answers, on public questions only, rule-based, sample first

**Date** 10 Nov 2026 · **Status** Accepted for the build (the founder's brief of 10 Nov: "write the spec first, sample connector first, real engines only behind keys and a flag, off") · ALY-326, spec 068 · Builds on D-160 (one agent, two doors), D-166 (Phase 2), D-012 (no model required), D-035 (the honest voice), hard rule 2

**Decision.**
- **Only generic public questions leave ALYR, and nobody types them.** A question is built from a closed list of trades and cities and three fixed templates ("best car care in Doha"). It holds no business name, person, number or digit. The request an engine receives has exactly two fields, `text` and `lang`; a test fails if a field is added.
- **Counting is by rule.** Whether the business is named, where in the answer's list, and which other businesses are named, are text matching in ALYR. No model reads an answer, no personal data goes to any model, and an answer is third-party text stored and shown as quoted data.
- **The sample engine is the only engine built.** It is fictional (Nuqta Car Care and five made-up competitors), deterministic, marked as a sample everywhere, and has three improvement stages like the sample connector. Real engines are a contract (`LiveEngine`) and a gate (the flag `ALYR_DISCOVERY_AI_LIVE`, off; a key per engine; no key in the repository) with **no provider code**: nothing stands in for them. Tests trip every outside call.
- **The `ai` part of the score is measured only from four counted answers or more**, otherwise it stays "Not measured yet" and out of the total. It is shown as "Answers": "named in 4 of 6 answers", with the caution that answers change each time and a few points is not a trend.
- **Words.** Owner-facing text says "answer tools" and "answers", never "AI" or "assistant" (docs/honesty.md bans them for ALYR's own voice), never a product's name, and never says ALYR asked a model. The founder can change this in one file.
- **No findings and no proposals come from answers.** A count does not say what to fix; ALYR does not invent advice it cannot support.

**Why.** Owners will ask whether the chat tools name them. Measuring it without sending anything about the business, without a model and without a claim ALYR cannot back is possible now, on a fictional business, and leaves the real engines to the legal and provider decisions (ALY-51, ALY-329) that are the founder's.

**Rejected.** Sending the business's name in a question (it would put the business in a provider's logs and bias the answer). Letting an owner type their own questions (free text could carry a customer's name or number; it would need review). A model to find competitors in free text (hard rule 2 and ALY-329 are open; a list parser is enough and its limits are written on the screen). Findings such as "get more reviews so tools name you" (no evidence of cause).

**Revisit when** the founder picks providers and ALY-51 answers, when a real engine is added (its terms and region go in `docs/data-residency.md` first), or when the Arabic review (ALY-66) changes the words.

**Taken from the reserved range:** D-168 (D-167 is the footer's) and migration 0124.

## D-180 · The product UI follows the redesign's language

**Date** 13 Nov 2026 · **Status** Accepted (the founder's decision on the redesign of the product screens) · Amends D-150 for the product only; builds on D-040 (Carbon and Volt), D-092 (no setup fee), D-155 (the light page is white), D-039 (what is not ready stays hidden) · The work is `docs/design-system/02-product-ui.md`

The product's screens (the workspace, the back office, sign-in, sign-up and the customer pages) were redesigned as about 190 drawn screens. The written design rules, made for the public site, contradicted the drawings in 39 places. This records what the product now follows; the public site keeps its own system and is not touched.

**Decision.**
1. **The redesign's language is the product's,** with the resolution recorded for each of the 39 conflicts in `02-product-ui.md`. In short: hybrid numerals (mono for identifiers, times, phone numbers and money in tables and key-value rows; Instrument Sans tabular figures from 24 px and for amounts inside sentences); the Volt button's notch on the top inline-end corner as on the site, mirrored in Arabic, and every other button a 4 px rectangle; icons allowed on outlined and icon-only buttons and never on a Volt button (this amends D-150 for the product; the site keeps "a button is its words"); icons redrawn in the brand's geometry (24 px grid, square ends, mitred corners) and shown at 16 px; panels at 8 px with a hairline, dialogs at 10, no shadows except a menu and a dialog; 13 px body, 12 px captions, 11 px mono labels, 24 px page titles, Arabic one step up; a dashed slot for a first-run object and an empty state for a filtered list; the primary button on a shop's customer page in the shop's colour, with the footer "Set up by ALYR"; "Ask ALYR" renamed to what actually happens.
2. **One workspace is one place.** No place switch and no per-place column or filter in anything built, and no place model is invented.
3. **Staff with the agent role see per-order totals only.** Aggregates (the open-orders total, spent, owes, the band's figures) and margin are for owners and admins, enforced on the server.
4. **The pay-ALYR screens are drawn but not built.** There is no setup fee anywhere (D-092), and a price on any screen comes from the real price list, never typed in.

**Why.** The drawings are what the owner asked for, and are denser and calmer than the product's four button systems and five icon sets (`00-audit.md`, `components.md`). Rules that contradict the screens would make ten agents each "fix" the drawings back, or each choose a side. One set of rules, with the old ones edited where they conflicted, lets the parts be built once and the screens in parallel.

**What changed in the written rules.** `alyr-product-screen/ui-rules.md` (new), a "Product UI" section in `alyr-design/components.md`, `alyr-product-screen/screen-checklist.md` (new), `alyr-design/format.md` (new, linked from `voice.md`), and the old lines they contradicted in `alyr-design/SKILL.md`, `tokens.md`, `honesty.md`, `voice.md`, `alyr-product-screen/SKILL.md`, `design/README.md` and `docs/brand.md`. New tokens are added by the foundation change, add-only: none of an existing value changes.

**Not decided.** Sample-name checks, which price figures the drawings show, the pay-ALYR screens, a 12-hour clock, how many minutes an unpaid booking's slot is kept, marketing consent, merge rules for two records of one customer. The rules do not rely on any of them.

**Rejected.** *Editing the drawings to match the old rules* (the drawings are the intended product). *Two systems inside the product* (the old and the new, screen by screen, forever). *Restyling the public site to match* (it has its own look and its checks).

**Revisit when** a screen needs something the rules do not cover (a one-line request, then a rule), when the clock question is answered, or when the pay-ALYR screens are built.

**Reserved.** Decisions D-180 to D-199 belong to the product UI redesign (rules, kit, tokens, areas). Migrations: none.


---

## D-190 · A service that asks a deposit is bookable only where the shop can take it

**Date** 21 Nov 2026 · **Status** Accepted by the founder's instruction of 21 Nov 2026 (the first client's readiness work; the audit of the same day found the defect) · Linear: none given · Builds on D-084 (deposits), D-044 (each shop's own payment account), ALY-271 (a payment link only where it can take money); spec 043 "Stage 5"

**The defect.** In production a service with a deposit held the customer's time for 30 minutes and sent a pay link to ALYR's stand-in page. The stand-in's Pay button calls a route that answers 404 outside a developer machine, so the customer saw "failed" and the time was given back, with nobody told. No payment provider is connected anywhere yet, and the founder has the pay-ALYR and bank path on hold, so no shop could take a deposit by link. Every deposit test ran as a developer machine, so CI could not see it.

**Decision.**
1. **One rule, `deposits.can_take`,** the rule every payment link already follows (`pay_ways.online_possible`): the shop's own connected account, or the stand-in on a developer machine. Where it is false, a service that asks a deposit is **not bookable by a customer**: the API refuses it (409 `deposit_unavailable`) before anything is held, queued, sent or written, and the booking page shows the service with "Deposit needed: message the shop", does not let it be chosen, and offers the shop's WhatsApp button. It never draws a Pay button that cannot work.
2. **The pay page and its route** follow the same rule: no Pay button unless the stand-in exists, and `POST /api/pay/{slug}/complete` answers 404 unless it does.
3. **The owner is told** in the Services list, on the service and in its form that customers cannot book a service that asks a deposit until it is removed (or until the shop can take deposits). Saving a deposit is still allowed.
4. **Staff bookings are unchanged** (the desk writes a visit down with no deposit).

**Chosen over** booking such a service **without** its deposit (the shop asked for one for a reason, usually no-shows, and a booking that silently drops the rule is the opposite of what the owner set); hiding the service from the page (the customer would not know why a service they saw on the shop's menu is missing); refusing to save a deposit (an owner may prepare one before the shop can take it); building a real gateway or the pay-ALYR path (on hold, and not ours to start).

**Open for the founder.** Whether a salon that wants deposits before a provider is connected should take them by bank transfer **outside ALYR** and write them down (D-191), which is what the first client can do today, or wait for a provider. Also: when the first real provider lands, `deposits.ask` must make its link through `payments.request` (as orders do) so the link goes to the provider; today it makes the stand-in's, which is why `can_take` can only say yes on a developer machine.

**Revisit when** the first payment provider is connected for a shop (`catalog.py` gives the payments connection its `connected` rule and `deposits.ask` uses `payments.request`).

---

## D-191 · Staff write down a deposit paid by bank transfer; it is the shop's record, never ALYR's money

**Date** 21 Nov 2026 · **Status** Accepted by the founder's instruction of 21 Nov 2026 · Linear: none given · Builds on D-084, D-190, hard rule 3 (non-custodial payments); migration 0140; spec 043 "Stage 5"

**Decision.**
1. **An owner or admin can write down, on a booking still to come, a deposit the customer paid the shop by bank transfer** (`POST /api/bookings/{id}/deposit-received`: the amount, an optional reference). The booking's deposit becomes paid, with `deposit_method` `transfer`, the reference and when it was written down (three columns on `bookings`, migration 0140; no new table).
2. **It behaves as a deposit paid by link:** it counts against what is left to pay, the shop's rule for a no-show or a late cancel applies to it (the rule as it stands that moment, copied onto a booking that had none), a deposit receipt is made where Documents is on, the customer gets the same "we received the deposit" notice through the outbound layer, and a booking whose link was still waiting takes the transfer instead (the link expires).
3. **ALYR holds and moves no money.** The screen says so; the record is the shop's note that it received the money in its own account.

**Chosen over** recording it as a payment by hand in Documents' payments (it would not set the deposit's state, so the shop's no-show rule and the day view's deposit line would not know about it, and it needs Documents on); sending the customer the shop's bank details (not stored anywhere ALYR sends them, and the bank path is on hold); letting every member of staff do it (money: like marking a refund, it is for an owner or admin until the founder says otherwise).

**Not decided.** Correcting or voiding a deposit written down wrongly (today a refund marked by hand); a stylist-role member of staff writing one down (Documents has a setting for payments by hand, `agents_may_record_payments`, that this does not read); a QAR 30 deposit on a QAR 100 service for the first client is the owner's own setting under Services.

**Revisit when** the pay-ALYR or bank path resumes, or the first salon asks to take the deposit through the page.

**Reserved.** D-190 and D-191 were taken from the product UI redesign's range (D-180 to D-199) at the founder's instruction of 21 Nov 2026; migration 0140 from the range 0140 to 0141.

---

## D-194 · A message that cannot go fails where the shop can see it

**Date** 21 Nov 2026 · **Status** Accepted (a decision of the product lane for the first client; the founder reviews it with the pull request) · T6 of the first client's product audit · Builds on D-077 (jobs), spec 036 (the "Not sent" screen), spec 061 (templates per business), CLAUDE.md hard rule 5

**Problem.** A message ALYR starts outside the customer's 24-hour window can go only as a template Meta has approved on the shop's account. Nothing checked that when the message was queued. It was tried six times in about two and a half minutes and then marked failed, while the booking was already stamped as reminded and the customer had already used up their 30 days of the review request. The only place the failure showed was `/app/unsent`, which no menu linked to. For a salon, whose customers book days ahead, most reminders and every review request go outside the window.

**What was decided.**
1. **The outbound layer asks first.** When a message must go as a template, `core/template_approval.py` looks at what Meta said about that template on the account of the number the customer talks to (`whatsapp_templates`, spec 061). A template with a status other than `approved`, or one the account does not have after its list was read in full, is recorded as blocked with the reason `template_not_approved` and is never queued. When nothing is known (a number with no account ID saved, or an account whose list was never read), the message goes as before: refusing on a guess would stop every message of a shop whose templates nobody has read. The simulator is never checked.
2. **A refusal is not a send.** A booking whose reminder was refused is not marked as reminded. A review request whose message was refused, or failed after it was queued, does not count toward the customer's 30 days.
3. **A message Meta refuses is failed at once.** A 4xx answer about the message itself (a template Meta does not have, a number it will not write to) is marked failed on the first try with Meta's own words; a rate limit, a busy Meta and a wrong or expired access token are still tried again.
4. **"Not sent" is in the menu**, under the account group, for every member of staff, and says the new reason in both languages (the Arabic a draft until ALY-66). The reason can be sent again once Meta has approved the template.

**Rejected.** *Refusing whenever a template is not listed as approved* (a shop whose templates were never read would send nothing). *Checking again when the job runs* (the queue time is where the reason can be shown against the message). *Putting "Not sent" among the products or the core group* (the phone's tab bar shows the first four and a salon's Bookings would drop off it).

**Revisit when** templates are read automatically after a number is attached (T19), so that "nothing is known" stops being a normal state; or when an approved template can be sent from the inbox (T7).

**Not covered.** A reminder that was let through and then failed at Meta after being queued still has its time stamped; the message is on the "Not sent" screen and can be sent again. A reminder refused for lack of consent (a booking made by staff for a customer who never wrote) is now unstamped and shown as not sent, but the consent question (D-142) is the founder's.
## D-192 · The owner is told about bookings

**Date** 21 Nov 2026 · **Status** Accepted (the founder asked for the product to be ready for the first client, a Qatar salon; audit task T5) · Builds on D-079 (new-order alerts), D-065 (linking a staff number), D-064 (the owner's own test) · Spec `specs/069-owner-alerts` · Migration 0142

A salon's owner learned of a booking only by opening the Bookings tab, typing BOOKINGS or reading Sunday's report. Alerts existed for orders only.

**Decision.**
1. **A new booking a customer makes, and one a customer cancels, is told** to the staff numbers marked for it (`contacts.booking_alerts`) and to each owner who wants it by email (`memberships.booking_emails`, on for owners, switched off by the owner). Not for a booking made by staff, a cancellation by staff, a deposit hold running out, or the owner's own test booking.
2. **WhatsApp goes only inside the number's 24-hour window until Meta has approved the wording.** The templates `booking_new_staff` and `booking_cancelled_staff` are written in English and Arabic and **held** (`held=HELD`): not submitted. While held, a number whose window is closed is sent nothing, so there is no late failure in the Not sent list. The hold is the founder's to lift, as for every held template.
3. **The email carries the booking's number, the service with who does it and the time, never the customer's name or phone number.** Resend is in the EU (hard rule 2); the email is an interim door so an owner learns of a booking with no WhatsApp at all.
4. **Nobody is marked until an owner or admin links their phone** (which marks it) or marks a number: a busy shop is never sent a message per booking it did not ask for (as D-079).

**Why.** "Did anyone book?" is the signal a salon owner wants most, and at 11 pm nothing reached any phone. An email needs no Meta approval and no 24-hour window; the WhatsApp message is better where the window is open and costs nothing there.

**Rejected.** *Submitting the templates now* (the founder's go). *Sending outside the window and letting it fail* (a failure shows late, quietly, and in a list not in the navigation: audit risk 5). *A customer's name and phone in the email* (not listed for that in the data-residency register; the owner has the workspace for it). *Alerts for staff-made bookings* (the person making it knows).

**Not decided.** Whether an admin is emailed, a per-shop (rather than per-owner) email switch, a daily summary instead of one per booking for a very busy shop.

**Revisit when** Meta has approved the templates, a shop is busy enough that an email per booking is noise, or an owner asks for the customer's name in the email.

**Taken from the reserved range:** D-192 and migration 0142.

## D-193 · The weekly report reaches the owner, and stops when a person leaves

**Date** 21 Nov 2026 · **Status** Accepted (audit tasks T3 and T27 of the first client's readiness audit; the day is T4 and stays Sunday) · Builds on D-030 (the weekly report), D-065 (linking a staff number), D-035 (agents see no money)

`contacts.weekly_report` defaults to false and nothing set it, so no real owner was ever sent the WhatsApp report (the emailed copy worked). A person taken off the team kept their linked number as a staff number, still on the report's list and the alerts.

**Decision.**
1. **Linking a number that was a customer's, as an owner or an admin, switches the weekly report and the booking alerts on** for it and records the agreement to the shop's messages; a number that said STOP stays stopped, a number the shop already listed as staff keeps the owner's settings, and **an agent is never given the report** (it holds the shop's money).
2. **Registering a staff number takes the report and booking switches**; not said means off for a new number and unchanged for a number registered again.
3. **The owner switches them on the Team screen** ("What ALYR sends you": Weekly report for owners and admins, New bookings and Booking emails where Bookings is on) and per number in the staff numbers list.
4. **A person taken off the team, or a number taken off the staff list, stops being staff's** (`staff_link.stand_down`: customer role, login unlinked, report and every alert off, history kept), and an admin made an agent stops receiving the report.
5. **The report's day stays Sunday, 9:00, shop time.** The words (card, text, the home's line, the switches) say Sunday; a test fails if the places that name the day say Monday. Moving the day is the founder's decision and touches the places listed in the pull request.

**Why.** The report is the one message every owner is promised. Switching it on where the person proves their own phone, and letting them switch it off, is the honest default; leaving it to a column nobody could reach was the bug. An ex-colleague's phone receiving the shop's figures is a leak.

**Rejected.** *Switching it on for every registered staff number* (the registration form is also how a stylist's number is added; revenue is not hers). *Moving the report to Monday here* (the proposal says Monday, the code says Sunday: the founder decides which is true).

**Revisit when** the founder chooses a different report day, or a shop wants the report on a second phone by default.

**Taken from the reserved range:** D-193.
## D-195 · What the chat does with a message it cannot read

**Date** 21 Nov 2026 · **Status** Accepted (a decision of the product lane for the first client; the founder reviews it with the pull request) · T8 of the first client's product audit · Builds on D-065, D-084, ALY-272 (the order chat's `_hand_to_person`), CLAUDE.md hard rule 5

**Problem.** Meta's webhook says what kind of message a customer sent. ALYR kept the text and the caption of a photo and dropped everything else. A voice note became an empty message; the booking router answered it, and a "thumbs-up" reaction, with the welcome menu; the owner saw an empty bubble and no sign that a customer had asked something. A salon's customers send inspiration photos and voice notes every day.

**What was decided.**
1. **The parser keeps the kind.** Photos, audio, videos, files and stickers keep their caption and Meta's file ID (nothing downloads the file); a voice note is Meta's audio type with `voice: true` and is kept as `voice`; a reaction keeps its emoji as its text; a place, a contact card and a message Meta marks unsupported keep their kind.
2. **A message no module reads is left to a person.** In `modules/router.py`, after the Catalog's order chat (which already did this for its own shops) and before the booking chat, a customer's photo, voice note, audio, video, file, sticker, place, contact card or unsupported message writes "asked for a person" on the conversation and answers once with the Catalog's words ("Thank you, we received it. A person from {shop} will look at it and reply here."). A second one within ten minutes writes and says nothing. While a person is already handling the customer the assistant stays quiet, as before.
3. **A reaction is not answered.** It is stored and shown ("Reaction: a thumbs-up"), and it does not bring back the welcome menu.
4. **The inbox says what arrived**, in both languages and in both the classic and the redesigned screens, in the conversation and in the list's preview: "Voice note (not shown here yet)", "Photo (not shown here yet) · the caption". It says plainly that the file is not shown, so the person knows to ask the customer to write it down.

**Rejected.** *Downloading and storing the file now* (a store, a size limit, a retention rule and a privacy line for the lawyer; a later job). *Transcribing a voice note* (no model is in the product; D-012). *Acknowledging every photo* (a set of five photos would get five replies). *Answering a reaction with "thanks"* (a customer who reacts to a confirmation is not asking anything).

**Revisit when** media is stored and shown (the "not shown here yet" words go with it), or when a salon asks for a different first reply to a photo.

**Not checked.** A real voice note or photo from a real phone (the payloads are Meta's documented shapes); the Arabic by a native speaker (ALY-66).

## D-196 · A salon starts as a salon

**Date** 21 Nov 2026 · **Status** Accepted by the Product lane for the first client's preparation (the founder reviews it in the pull request) · Builds on D-031 (starting setups), D-069 (people and chairs), D-039 (the Catalog's types).

The "Salon & barber" starting setup began a new owner with five barber services and one chair, `/start` never asked for the people who work there, renaming a starting service left its old Arabic name on the Arabic booking page, and a business made in the back office had no test line.

**Decision.**
1. **The `salon` type is a beauty salon** ("Salon & beauty", «صالون وتجميل»), generic and not any one salon's: eleven bilingual services with example prices, the week's opening hours, three people, and retail samples for hair, skin and nails. The key stays `salon`, so no type, template or price setting moves. A pure barber deletes what he does not offer; there is no separate barber type.
2. **A salon starts with three people**, named "Team member 1" to "3" («عضو الفريق 1» to «3»), and the hours step of `/start` asks the owner to name them, add more and remove the rest. The placeholders are on the booking page until renamed.
3. **Arabic follows the English name.** Renaming a starting service or person without writing an Arabic name drops the Arabic of the old sample; one the owner wrote is kept. `/start` shows both names for every row.
4. **A business made in the back office has a test line** (migration 0148), and choosing a type's template for a business with Bookings seeds the type's starting services, hours and people.

**Why.** A three-stylist salon on one chair ran at a third of its capacity until the owner found Set up bookings, and customers on the Arabic page saw the wrong service name or the English one. An owner could not try a business ALYR set up for them.

**Not decided.** Whether three placeholders or none is the right start (three can overbook an owner who never renames; none repeats the one-chair start); Arabic names (a draft until ALY-66); deposits (still off, the pay page is a stand-in); businesses made in the back office before 0148 (left as they are).

**Rejected.** *A new `beauty` type* (it touches the price list, templates, the dashboard and the golden tests for a list that fits `salon`). *Clearing every Arabic name on any rename* (it would erase one the owner wrote).

**Revisit when** a real salon has signed up and shows whether the three placeholders get renamed.

**Migrations.** 0148 (`admin_create_business` adds the test line).

## D-169 · Discovery on a real business before Google is connected

**Date** 21 Nov 2026 · **Status** Proposed (the founder's brief for the first client, who wants only Discovery and Insights) · Audit `discovery-real` (private) · Builds on D-160, D-166 and D-168; spec 065 and 066.

**Decision.**
- **The fictional sample is only for demo shops.** `tenants.demo_data_allowed` (the mark ALYR staff already set in `/ops` for a test business, audited, written by a back-office function the app role can only call as staff) is the one flag. `PUT /api/discovery/connection` refuses to turn the sample on for a shop without it (409 `sample_not_allowed`, in both languages), a sample connection left on such a shop never produces a check-up (the start and a queued run both refuse), and `GET /connection` and the overview say `demo` so the screen draws the button only where it works. A shop that is not marked is shown "Discovery is not connected to your business yet. ALYR sets this up with you." and nothing to press. Turning anything off is always allowed.
- **A real business gets a `manual` source, recorded by ALYR staff.** ALYR staff record, at the back office and for exactly one business at a time, what a remote audit sees: the listing's facts, the site's facts and, for each review, a rating, a date and whether the owner replied. Each round has the date it was seen and who recorded it. The same twelve rules, scoring, findings and screens read it. Nothing is read from Google or any other outside source, no model is used, no scheduled check-up runs, nothing is sent.
- **What is never stored from a review:** its text and the reviewer's name. They are third-party personal data and Google's content; the rules need a rating, a date and whether it was answered.
- **A hand source makes no proposals and no asks.** Proposals exist only where a connector declares `writes`; the manual source declares none, so nothing can be approved, applied or asked on WhatsApp. A finding is closed with "I did this" and confirmed only by a new observation recorded after it.
- **The screens say where the facts came from and when:** "Recorded by ALYR on <date>", never "connected", "live" or "the next check-up looks again" while no one has looked again.

**Why.** Pressing the one Home button on a real shop would have shown it invented hours, phones and reviews under its own name. The first client's real source (Google Business Profile) needs Google's approval, which has no published timeframe; a hand-recorded source is the honest way to give a real business a real check-up this month without claiming a connection that does not exist.

**Rejected.** *A new "demo" flag on the shop owner's side* (the back office's mark already exists and is audited). *Hiding the button with CSS or a flag in the web only* (the route would still accept it). *Storing review text and reviewer names for the Reviews screen* (third-party personal data; the rule does not need them; the audit recommends no). *Letting the owner record observations* (week one is ALYR staff only, in the workspace of one business, every write audited). *A 13th rule for reply rate* (`check_registry` asserts twelve, and the gap is one condition of the rule that already exists: ten or more old reviews with not one reply fails `review_unanswered`; branch `aly-fc-disc-t9`).

**Revisit when** Google grants Business Profile access (ALY-325), the lawyer answers ALY-51 on keeping dated observations, or an owner should record their own.

**Taken from the reserved range:** D-169 and migration 0126.
## D-197 · A visits history lives in the bookings tables, marked, and never contacts anyone

**Date** 21 Nov 2026 · **Status** Accepted (the founder chose the place, option A of D1, on 21 Nov; the guards are the Product lane's, for the founder to review in the pull request) · Task I3 of the first client's Insights audit · Builds on D-084 (bookings), D-012 and D-170 (no model), CLAUDE.md hard rules 1, 2 and 5, spec 016 (the sales import), spec 070

**Problem.** The first client uses only Discovery and Insights, so the Agent, the weekly report and the MCP read tools have nothing to read: they read ALYR's own booking tables, and the Connect API writes documents, which nothing in Insights reads. The client's visit history is in another system. A file of it can be read, but a line in a customer's file is not someone who agreed to be messaged, and the booking tables are the ones that send reminders and review requests.

**What was decided.**
1. **The history is written into `bookings`, `contacts`, `services` and `booking_resources`**, every row marked by `history_import_id`, one `history_imports` row per file. Every reader of bookings reads it with no change.
2. **Final states only.** An imported booking is `completed`, `no_show` or `cancelled`. The database refuses `booked` for it (`bookings_history_final`), so a past visit is never "not marked yet", never reminded, never holds a time. A visit still to come, or marked came while in the future, is a problem in the file.
3. **Nothing is queued.** The import writes no message, reminder, review request, consent record, job or event. `core/outbound.py` also refuses every message to a client an import made who has never written to the shop (`imported_history`), for every kind and whatever the consent column says; the delivering job refuses; `reviews.after_visit` never asks one. When the person writes to the shop they are an ordinary customer. There is no broadcast or win-back path in the product to guard; the MCP connector only reads.
4. **No name or phone is needed.** A client is a key: an HMAC of the shop's client number, else phone, else name, with a secret of that business. By default neither name nor phone is stored or shown; staff may choose to keep them. A forgotten client loses their key. This is pseudonymisation, not anonymisation: the secret is in the same business's rows, so it keeps names and numbers off screens, logs and other businesses, and does not stop someone who can read those rows from testing a guess.
5. **History is not something to book.** Its services and stylists are switched off, `has_resources` ignores history stylists, so a shop's booking page and its one-lane rule are as they were.
6. **An import is one transaction with a hash-checked preview, and the newest one can be undone whole** (not when a receipt, invoice or payment was recorded against one of its visits). One applied import per file; a second file that overlaps adds only what is new.
7. **Only ALYR staff run it**, through the back office's door, every step audited with counts and the file's hash. A business without Bookings is refused unless staff switch it on as part of the import, after everything that could refuse has been checked.

**Why.** The existing readers are the value: eight booking rules, the busiest-hours grid, the weekly report's bookings section and the MCP tools all work on the first import. Doing it in the tables, with the guards in the database and the outbound layer, means no later code path can message a client from a file by forgetting a check.

**Rejected.** *Separate history tables* (nothing reads them: every card, report section and MCP tool would be new; revisit if the lawyer says no names may be held at all: the key-only mode is the step toward it, but `contacts` still holds a row per client). *The Connect CSV import* (every row becomes an issued document with a number and a hosted link, after the owner accepts terms that promise "no reminders, no marketing" for those documents only). *Importing a visit still to come as `booked`* (it would be reminded). *Keeping the file* (only what was read from it, only while it is a preview).

**Revisit when** the lawyer answers ALY-51 (whether a customer file may be held with names), a client wants to upload their own file (task I4), or a client moves their bookings into ALYR (the history is then the start of their own).

**Not checked.** A real export (the fixture is invented, shaped like a salon's booking or POS export; the client's own system and its columns are not known to ALYR yet); the Arabic wording (ALY-66); a file of 20,000 rows on production.

**Taken from the reserved range:** D-197, migrations 0150 and 0151.

## D-198 · What the Agent says of a shop whose bookings come from a file, and how staff run an import

**Date** 21 Nov 2026 · **Status** Accepted (Product lane, for the first client; the founder reviews it with the pull request) · Task I3 of the Insights audit · Builds on D-197, D-135 and D-136 (the back office), D-151 (how a staff-run load is done)

**Decided.**
1. **A shop's start is the earlier of its start in ALYR and its first imported visit.** `facts.started` decides "first week" and the first Sunday with a week to compare against; without this a client with six weeks of history waited a fortnight for its first comparison.
2. **A shop with no booking made in ALYR has no "thin days".** Nothing is booked ahead in ALYR for it, so "Tuesday is 0% booked" would be false. `Facts.live_bookings` is true once any booking is not from an import.
3. **A customer with no WhatsApp ID is a customer.** The Agent's customer filters compared `wa_user_id not like 'TEST.%'`, which is NULL when there is no ID, so a phone-only customer (a desk booking, a Connect sale) and every imported client were left out of quiet regulars, new customers and the counts beside them. They compare `coalesce(wa_user_id, '')`. This changes numbers for shops that already have such customers: they go up, to what is true.
4. **The report day stays Sunday, 9:00** (the founder's default, 21 Nov): nothing here touches it.
5. **Staff run an import through `POST /api/admin/businesses/{id}/visits-imports`** (docs/runbooks/visits-import.md): upload is the dry run, apply carries the preview's hash, undo takes back the newest. Signed in within 12 hours, past the second factor, audited (`history.previewed`, `history.applied`, `history.undone`, `history.discarded`, `module.on`). The commands use the staff member's own session; nothing is stored; there is no screen. A Cloud Run job like the demo-data load was rejected: the file would have to travel to it.

**Not done (task I5).** The Agent does not yet say "from your export up to <date>" (the date is recorded: `imports.data_from`), and for a shop with no live bookings its "Booked, next 7 days", the weekly report's "Booked for next week: 0" and "Reminders ALYR sent: 0" lines and the line "No number receives the Sunday report yet" still say what the database says. They must be fixed before the client is shown the dashboard.

**Revisit when** a client uploads their own file (I4) or the founder moves the report day.

**Taken from the reserved range:** D-198.

---

## D-200 · What happens to stock when a count is undone, counting stops, or a price changes by percent

**Date** 30 Nov 2026 · **Status** Accepted by the founder's "start P0" of 30 Nov 2026 for the fixes; he reviews these four choices with the pull request · Builds on D-039

**Decided.**
1. **An undo of a count is refused only after another count.** Sales, waste and receiving in between do not block it, since the undo moves the number by the same amount and keeps them. A later count, even one that agreed, blocks it: someone has looked at the shelf. This is the rule for WhatsApp and for connected apps.
2. **Stock that stops being counted is written off to nothing, with a line in the log** ("Choice removed", "Stock counting switched off"), and no low-stock alert. Counting switched on again starts at nothing instead of bringing back an old number. The number stays readable in the log.
3. **A percentage price change still changes only the price and the sale price.** The preview now says which items keep their size price differences or customer group prices.
4. **One line takes up to 100,000 grams or millilitres** (100 kg or 100 litres). Every other unit stays at 999.

**Why.** 1: refusing after any change would make Undo useless in a busy shop. 2: a number nobody can see or has checked is worse than nothing. 3: scaling other prices changes money the owner did not see asked for; saying what stays is the smaller step. 4: 999 g stopped a line short of a kilo.

**Rejected.** *Blocking a unit change or a rule change until the owner empties the stock by hand* for item 2 (the log keeps the number). *Scaling size and group prices* for item 3, until the founder asks for it.

**Not decided.** Whether unpaid pay-on-collection orders should release their stock after some hours (they hold it until someone cancels them).

**Revisit when** the stock ledger replaces the single number, or the founder wants percentage changes to scale every price.

---

## D-201 · The stock ledger is built beside the old number first, and can never stop a sale

**Date** 1 Dec 2026 · **Status** Accepted by the founder's "start P1" of 1 Dec 2026; he reviews these choices with the pull request · Builds on D-039, D-200 · Spec 071

**Decided.**
1. **Shadow first.** Every change to a running stock is also written to a ledger (what is physically there, what is promised to orders, and balanced entries). Nothing reads it yet. `item_variants.on_hand` and `stock_movements` stay the truth.
2. **A fault in the ledger costs only the ledger.** Each write is a savepoint inside the sale's or count's own transaction; a fault is logged and the daily check reports the size. The net goes in the change that makes the ledger the truth.
3. **Goods leave the shelf when an order is marked done, or is cancelled without putting stock back.** Until then they are on the shelf and promised. Paying moves nothing.
4. **No history is invented.** Each size opens with one posting: the number now plus what open orders hold.
5. **Daily limits stay out.** They are an allowance, not goods.
6. **P1 is three pull requests:** this ledger; then protection against repeated requests; then paged lists and moving reads over, one shop at a time.

**Why.** 2: shops sell through this code, and nothing depends on the ledger yet, so a missed line is cheaper than a refused order, as long as it cannot go unnoticed. 6: each part can be checked and rolled back alone.

**Rejected.** *Writing the ledger from database triggers:* the meaning of a change (a delivery, a return, a handover) is known to the code, not to the row. *Filling the ledger inside the migration:* the old app still serves while a migration runs, so openings made then could be wrong; sizes join from the running code.

**Revisit when** the production check has stayed clean long enough to switch reads (spec 071).

---

## D-202 · The pricing page shows no figures; "Talk to sales"

**Date** 21 Dec 2026 · **Status** Accepted by the founder ("go ahead and fix all these … do the content like the professional SaaS for pricing, we don't have to mention price, maybe add talk to sales") · Ends the published prices of ALY-301 (31 Oct 2026) · Builds on D-034, D-092, D-153

**Decided.**
1. **`/pricing` shows no price, currency, payment method or payment provider.** It says what a plan holds (ALYR Chat, ALYR Bookings, ALYR Accounts to choose; ALYR Agent, ALYR Shelf and Discovery with every plan), what every plan includes, four steps, the first-month refund and six questions. Its one action is "Talk to sales" (opening, header, phone bar and closing call), with its own WhatsApp message and email subject.
2. **The header is Products, How we work, Guides and Pricing.** "By business" (it went to the four stages) and "Workspace" are gone; the kinds of business stay in the footer. "See how we work" goes to How we work.
3. **The homepage's own words follow what is built:** the line under the headline names the four stages; the Discover sample counts the share of checks that match, not a score out of 100; Discovery is named under Discover; "the five numbers" are gone; "train your counter staff" is "show your team how it works" (no shop visits); the Agent sample on the site drops the "needs their marketing consent, which ALYR does not collect yet" status (the workspace keeps it).
4. **Terms 4.1** now says the price is the one given in writing before anything is paid, in place of "Prices are on our pricing page".

**Why.** Two currencies, two ways to pay and a provider's legal name in the price table read as unprofessional, and card payment is not live (Paddle sandbox) while bank transfer is on hold. Each business gets a plan and a price in writing anyway.

**Consequence.** Paddle's domain review wanted a visible price (D-074, ALY-301); if card payments go ahead, Paddle may ask for prices again. `scripts/site/allow/banned.json` no longer allows a price on `/pricing`, so the price check now holds every page.

**Revisit when** card payments are switched on, or the founder wants a "from" price shown.

