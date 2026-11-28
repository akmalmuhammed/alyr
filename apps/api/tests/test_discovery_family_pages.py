"""What a page of a business's own website shows the family checks (`connectors/site_pages.py`), on
saved pages served by a fake transport through the real reader (`website.py`): the kinds of link in
English and Arabic, ways to enquire, a link that does not open, whether the whole site was looked
at, and that a hand-recorded round keeps its word beside it. No real call is made (`no_network`)."""

import dataclasses

import pytest

from alyr.modules.discovery import rules
from alyr.modules.discovery.connectors import Listing, PlaceSnapshot, Snapshot, Website
from alyr.modules.discovery.connectors import website as site
from alyr.modules.discovery.packs import family_rules
from alyr.modules.discovery.packs.family_rules import FamilyFacts
from firstparty_support import BOOKING, ORDER, context, facts
from test_discovery_website import (  # noqa: F401 - no_network is an autouse fixture
    ALLOW_ALL,
    HTML,
    NOW,
    crawl,
    no_network,
    place,
    run,
    serve,
)

TEXT = "<p>" + "A long enough paragraph about the place and what it does for people. " * 6 + "</p>"


def look(monkeypatch, home: str, robots: str = ALLOW_ALL, **more):
    routes = {"https://shop.example/robots.txt": (200, robots, {"content-type": "text/plain"}),
              "https://shop.example/": (200, f"<html><body>{home}{TEXT}</body></html>", HTML)}
    for path, answer in more.items():
        status, body = answer if isinstance(answer, tuple) else (200, answer)
        routes[f"https://shop.example/{path}"] = (
            status, f"<html><body>{body}{TEXT}</body></html>", HTML)
    serve(monkeypatch, routes)
    loc = place("https://shop.example")
    snapshot = run(crawl(loc))
    return loc, snapshot, snapshot.places[0].pages


@pytest.mark.parametrize("kind,link", [
    ("menu", '<a href="/menu">Food</a>'), ("menu", '<a href="/files/m1.pdf">Our menu (PDF)</a>'),
    ("menu", '<a href="/ar/x">قائمة الطعام</a>'), ("menu", '<a href="#menu">See it</a>'),
    ("menu", '<a href="/%D9%85%D9%86%D9%8A%D9%88">x</a>'),
    ("order", '<a href="/order-online">Go</a>'), ("order", '<a href="/x">اطلب الآن</a>'),
    ("catalogue", '<a href="/collections/abaya">Abaya</a>'),
    ("catalogue", '<a href="/x">قائمة الأسعار</a>'),
    ("delivery", '<a href="/shipping-policy">Policy</a>'),
    ("delivery", '<a href="/x">التوصيل والإرجاع</a>'),
    ("delivery", '<a href="/x">Delivery and returns</a>'),
])
def test_a_kind_of_page_is_told_by_its_address_or_its_link_in_either_language(
        monkeypatch, kind, link):
    paths = ("menu", "ar/x", "x", "منيو", "order-online", "collections/abaya", "shipping-policy")
    _, _, pages = look(monkeypatch, link, **dict.fromkeys(paths, ""))
    assert kind in pages.kinds, pages


@pytest.mark.parametrize("link", [
    '<a href="#">Menu</a>', '<a href="#nav">Menu</a>', '<a href="javascript:open()">Menu</a>',
    "<button>Menu</button>", '<a href="/workshops">Workshops</a>', '<a href="/about">القائمة</a>',
    '<a href="/reordering">Reordering stock</a>', '<a href="/stores">Stores</a>',
])
def test_a_navigation_button_or_a_word_inside_another_is_not_a_page(monkeypatch, link):
    _, _, pages = look(monkeypatch, link)
    assert dict(pages.kinds) == {}


def test_a_menu_link_that_does_not_open_is_not_one_a_customer_can_open(monkeypatch):
    _, _, pages = look(monkeypatch, '<a href="/menu">Menu</a>', menu=(404, "gone"))
    assert pages.pages_read == 1 and "menu" not in pages.kinds and pages.complete
    _, _, pages = look(monkeypatch, '<a href="/menu">Menu</a>', menu="Karak 5")
    assert pages.kinds["menu"] == "https://shop.example/menu" and pages.complete


def test_absence_is_only_whole_when_every_page_a_link_led_to_was_looked_at(monkeypatch):
    _, _, pages = look(monkeypatch, '<a href="/a">A</a>', a="")
    assert pages.complete and pages.whole and pages.pages_read == 2
    refused = "User-agent: *\nDisallow: /a\n"
    _, _, pages = look(monkeypatch, '<a href="/a">A</a>', robots=refused, a="")
    assert not pages.complete
    many = "".join(f'<a href="/p{n}">P{n}</a>' for n in range(site.MAX_PAGES + 2))
    _, _, pages = look(monkeypatch, many, **{f"p{n}": "" for n in range(site.MAX_PAGES + 2)})
    assert pages.pages_read == site.MAX_PAGES and not pages.complete


def test_the_shop_s_own_page_is_seen_in_a_link_a_frame_or_a_script(monkeypatch):
    for html in (f'<a href="{BOOKING}?t=1">Book</a>', f'<iframe src="{BOOKING}"></iframe>',
                 f'<script>var u = "{BOOKING.replace("/", chr(92) + "/")}";</script>'):
        loc, snapshot, pages = look(monkeypatch, html)
        ctx = dataclasses.replace(context(fp=facts(family=FamilyFacts(booking_page=BOOKING))),
                                  snapshot=snapshot, locations=[loc])
        got = family_rules.RULE_BY_ID["booking_link"].check(ctx)
        assert [o.state for o in got] == [rules.PASS], html


def test_ways_to_enquire(monkeypatch):
    def routes(html):
        return look(monkeypatch, html)[2].routes

    assert routes('<a href="mailto:hi@shop.example">Write</a>') == {"mail"}
    assert routes("<form><input name=a><textarea></textarea></form>") == {"form"}
    assert routes('<form><input type="tel"></form>') == {"form"}
    # a newsletter box, a search box and a sign-in form are not a way to ask something
    for html in ('<form><input type="email"></form>', '<form><input type="search"></form>',
                 '<form><input type="text"><input type="password"></form>'):
        assert routes(html) == frozenset()


def test_a_shell_built_by_script_says_nothing_about_what_is_missing(monkeypatch):
    serve(monkeypatch, {
        "https://shop.example/robots.txt": (200, ALLOW_ALL, {"content-type": "text/plain"}),
        "https://shop.example/": (
            200, "<html><body><div id=app></div><script src=/a.js></script></body></html>", HTML)})
    pages = run(crawl(place("https://shop.example"))).places[0].pages
    assert pages.script_built and not pages.measured and not pages.whole


def test_a_site_that_was_not_read_has_no_pages(monkeypatch):
    serve(monkeypatch, {})
    assert run(crawl(place("https://shop.example"))).places[0].pages is None
    assert run(crawl(place("https://inside.example"))).places[0].pages is None


def test_what_staff_recorded_keeps_its_word_and_the_pages_are_added_beside_it(monkeypatch):
    loc, snapshot, pages = look(monkeypatch, f'<a href="{ORDER}">x</a>')
    recorded = Website("https://shop.example", True, phone="+974 5555 0110")
    manual = Snapshot("manual", NOW, [PlaceSnapshot(loc.id, Listing(found=True), recorded)])
    merged = site.merge(manual, snapshot)
    assert merged.source == "manual" and merged.places[0].website is recorded
    assert merged.places[0].pages is pages and pages.read_at is not None


def test_no_text_of_a_page_is_kept_anywhere_it_could_be_written(monkeypatch):
    _, snapshot, pages = look(monkeypatch, "<p>a very private sentence</p>")
    assert "averyprivatesentence" in pages.text  # in memory, for the length of the check-up
    assert "private" not in repr(snapshot)
