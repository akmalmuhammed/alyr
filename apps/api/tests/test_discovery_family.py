"""The checks each family of business has of its own (Discovery 2.0, plan item 1.4), pure: for every
rule one business that differs, one that matches and one that is not measured; the evidence is the
website's as it was looked at and the shop's own records; nothing is a proposal; and every word is
in both languages. `test_discovery_family_pages.py` is what a page shows, and
`test_discovery_family_api.py` the real path."""

import dataclasses
import inspect
import re

import pytest

from alyr.modules.discovery import check_sentences, engine, rules, scoring, words
from alyr.modules.discovery import words_family as fw
from alyr.modules.discovery.connectors.sample import STANDARD, WRITES
from alyr.modules.discovery.packs import data, family_rules
from alyr.modules.discovery.packs.family_rules import FamilyFacts
from alyr.modules.discovery.site_pages import SitePages
from discovery_support import NOW, listing, location, website
from discovery_support import place as base_place
from firstparty_support import BOOKING, ORDER, REAL_HOURS, context, facts
from test_discovery_words import ARABIC, BANNED

FAIL, PASS, NM = rules.FAIL, rules.PASS, rules.NOT_MEASURED
LATIN = "we are a small place in doha and we would love to see you here " * 8
SERVICES = (("Classic haircut", "قص شعر"), ("Beard trim", "تهذيب اللحية"))
AREAS = (("West Bay", "الخليج الغربي"), ("Lusail", "لوسيل"))
HAVE = FamilyFacts(BOOKING, ORDER, SERVICES, AREAS)
IDS = ("menu_link", "order_link", "booking_link", "services_shown", "areas_shown", "callout_hours",
       "catalogue_link", "enquiry_route", "delivery_page")


def pages(**more) -> SitePages:
    """A site looked at whole, with text and nothing a family check looks for."""
    base = {"pages_read": 5, "complete": True, "read_at": NOW,
            "text": re.sub(r"\W", "", LATIN), "links": ("https://nuqta.example/contact",)}
    return SitePages(**(base | more))


def said(*names: str) -> str:
    return re.sub(r"\W", "", LATIN) + "".join(re.sub(r"\W", "", n.casefold()) for n in names)


def outcome(rule_id, *, pg=None, have=HAVE, web=None, lst=None, hours=None, fp=True):
    loc = location()
    place = dataclasses.replace(
        base_place(loc, lst=lst, web=web if web is not None else website()), pages=pg)
    own = facts(family=have, confirmed_hours={loc.id: hours} if hours else {}) if fp else None
    found = family_rules.RULE_BY_ID[rule_id].check(context((loc, place), fp=own))
    assert len(found) == 1 and found[0].location_id == loc.id
    return found[0]


OTHER_HOURS = REAL_HOURS | {"sun": ("09:00", "17:00")}
BARE = website(phone="", whatsapp_link="")

# rule -> (differs, matches, not measured), each the arguments of `outcome`
CASES = {
    "menu_link": (
        {"pg": pages(), "have": FamilyFacts()},
        {"pg": pages(kinds={"menu": "https://nuqta.example/menu"}), "have": FamilyFacts()},
        {"pg": None, "have": FamilyFacts()},
    ),
    "order_link": (
        {"pg": pages()},
        {"pg": pages(links=(ORDER + "?from=site",))},
        {"pg": pages(), "have": FamilyFacts()},
    ),
    "booking_link": (
        {"pg": pages(links=("https://elsewhere.example/b/nuqta-car-care",))},
        {"pg": pages(links=("https://nuqta.example/", BOOKING + "/"))},
        {"pg": pages(), "have": FamilyFacts()},
    ),
    "services_shown": (
        {"pg": pages()}, {"pg": pages(text=said("Beard trim"))}, {"pg": pages(complete=False)},
    ),
    "areas_shown": (
        {"pg": pages()}, {"pg": pages(text=said("Lusail"))},
        {"pg": pages(), "have": FamilyFacts()},
    ),
    "callout_hours": (
        {"web": website(hours=OTHER_HOURS), "hours": REAL_HOURS, "lst": listing(hours=OTHER_HOURS)},
        {"web": website(hours=REAL_HOURS), "hours": REAL_HOURS},
        {"web": website(hours=OTHER_HOURS)},  # the owner confirmed none
    ),
    "catalogue_link": (
        {"pg": pages()}, {"pg": pages(kinds={"catalogue": "https://nuqta.example/shop"})},
        {"pg": pages(), "have": FamilyFacts()},
    ),
    "enquiry_route": (
        {"pg": pages(), "web": BARE}, {"pg": pages(routes=frozenset({"form"})), "web": BARE},
        {"pg": None, "web": BARE},
    ),
    "delivery_page": (
        {"pg": pages()}, {"pg": pages(kinds={"delivery": "https://nuqta.example/returns"})},
        {"pg": pages(), "have": FamilyFacts()},
    ),
}


# ── every rule: differs, matches, not measured ────────────────────────────────────────────


def test_there_is_a_case_for_every_rule_and_the_ids_are_the_engine_s():
    assert tuple(r.id for r in family_rules.FAMILY_RULES) == IDS and set(CASES) == set(IDS)
    assert [r for r in engine.ALL_RULES if r.id in IDS] == list(family_rules.FAMILY_RULES)


@pytest.mark.parametrize("rule_id", IDS)
def test_one_that_differs_one_that_matches_one_not_measured(rule_id):
    differs, matches, unmeasured = (outcome(rule_id, **case) for case in CASES[rule_id])
    assert (differs.state, matches.state, unmeasured.state) == (FAIL, PASS, NM)
    assert differs.evidence and not matches.evidence and not unmeasured.evidence


@pytest.mark.parametrize("rule_id", IDS)
def test_with_no_source_at_all_nothing_is_measured(rule_id):
    for case in ({"pg": None, "web": website(phone=None, whatsapp_link=None, hours=None)},
                 {"pg": None, "web": website(reachable=False, hours=OTHER_HOURS),
                  "hours": REAL_HOURS}):
        assert outcome(rule_id, **case).state == NM
    if rule_id not in ("menu_link", "enquiry_route"):  # these two need nothing from ALYR
        assert outcome(rule_id, pg=pages(), fp=False).state == NM


@pytest.mark.parametrize("rule_id", [i for i in IDS if i != "callout_hours"])
def test_a_site_built_by_script_or_not_looked_at_whole_never_proves_absence(rule_id):
    case = CASES[rule_id][0]
    script = dataclasses.replace(case["pg"], script_built=True)
    assert outcome(rule_id, **(case | {"pg": script})).state == NM
    part = outcome(rule_id, **(case | {"pg": dataclasses.replace(case["pg"], complete=False)}))
    # one exact address is said to be missing from the pages that were looked at; nothing wider is
    assert part.state == (FAIL if rule_id in ("order_link", "booking_link") else NM)


# ── the finer points ──────────────────────────────────────────────────────────────────────


def test_a_link_of_the_shop_s_own_page_comes_from_its_records_never_from_the_site():
    got = outcome("booking_link", pg=pages())
    assert [(e.label, e.value, e.where) for e in got.evidence] == [
        ("fam_booking_link", "~fam_missing", "site_pages"),
        ("fam_pages_seen", "5", "site_pages"),
        ("fp_expected_booking", BOOKING, "alyr_pages"),
    ]
    # another shop's ALYR page on the same host is not this shop's
    other = BOOKING.replace("nuqta-car-care", "another-shop")
    assert outcome("booking_link", pg=pages(links=(other,))).state == FAIL


def test_one_missing_link_is_one_finding_for_food():
    """The ALYR order page is the menu too: unlinked, it is the order link's finding alone."""
    states = {r: outcome(r, pg=pages()).state for r in ("menu_link", "order_link")}
    assert states == {"menu_link": NM, "order_link": FAIL}
    linked = pages(links=(ORDER,))
    assert {outcome(r, pg=linked).state for r in ("menu_link", "order_link")} == {PASS}
    menu = pages(kinds={"menu": "https://nuqta.example/menu.pdf"})
    assert outcome("menu_link", pg=menu).state == PASS
    # a page that says "menu" with no link to one may show it there
    assert outcome("menu_link", pg=pages(words=frozenset({"menu"})),
                   have=FamilyFacts()).state == NM


def test_a_catalogue_is_the_alyr_page_or_the_site_s_own():
    assert outcome("catalogue_link", pg=pages(links=(ORDER,))).state == PASS
    got = outcome("catalogue_link", pg=pages())
    assert got.evidence[-1] == rules.Evidence("fp_expected_order", ORDER, "alyr_pages")
    assert outcome("catalogue_link", pg=pages(words=frozenset({"catalogue"}))).state == NM


def test_names_are_counted_never_quoted_and_one_name_alone_is_not_looked_for():
    for rule_id, names in (("services_shown", SERVICES), ("areas_shown", AREAS)):
        got = outcome(rule_id, pg=pages())
        assert [e.value for e in got.evidence] == ["~of:0:2", "5"]
        text = repr(got)
        assert not any(n and n in text for pair in names for n in pair)
        one = dataclasses.replace(HAVE, **{rule_id.removesuffix("_shown"): names[:1]})
        assert outcome(rule_id, pg=pages(), have=one).state == NM


def test_no_check_is_about_a_person_s_name_and_none_is_read():
    """Publishing a team member's name is not ours to ask for: it is personal data."""
    assert {f.name for f in dataclasses.fields(FamilyFacts)} == {
        "booking_page", "order_page", "services", "areas"}
    source = inspect.getsource(family_rules)
    assert "booking_resources" not in source and "contacts" not in source
    assert not any("staff" in r or "team" in r for r in IDS)


def test_a_name_in_a_script_the_site_is_not_written_in_is_not_looked_for():
    arabic_only = (("", "قص شعر"), ("", "تهذيب اللحية"))
    have = dataclasses.replace(HAVE, services=arabic_only)
    assert outcome("services_shown", pg=pages(), have=have).state == NM
    arabic_site = pages(text="اهلاوسهلابكمفيموقعنا" * 20)
    assert outcome("services_shown", pg=arabic_site, have=have).state == FAIL
    # hamza, ta marbuta and diacritics are one letter each way
    assert outcome("services_shown", have=have, pg=pages(
        text=arabic_site.text + "تهذيباللحيه")).state == PASS


def test_the_text_of_a_site_is_in_no_repr_and_no_evidence():
    secret = pages(text=said("a private sentence"))
    assert "private" not in repr(secret)
    for rule_id in IDS:
        assert "privatesentence" not in repr(outcome(rule_id, pg=secret))


def test_call_out_hours_need_the_owner_and_leave_google_against_the_website_to_the_core():
    shows_none = outcome("callout_hours", web=website(hours={}), hours=REAL_HOURS)
    assert shows_none.state == FAIL and shows_none.evidence[0].value == "~none"
    # the reader of a site never says "no hours" (None): not measured
    assert outcome("callout_hours", web=website(hours=None), hours=REAL_HOURS).state == NM
    core = outcome("callout_hours", web=website(hours=OTHER_HOURS), hours=REAL_HOURS,
                   lst=listing(hours=STANDARD | {"mon": None}))
    assert core.state == NM  # Google and the website differ: hours_conflict


def test_any_one_way_to_enquire_is_enough_and_a_hand_recorded_site_can_only_match():
    for web in (website(phone="+974 5555 0110", whatsapp_link=""), website(phone="")):
        assert outcome("enquiry_route", pg=None, web=web).state == PASS
    assert outcome("enquiry_route", pg=pages(routes=frozenset({"mail"})), web=BARE).state == PASS
    assert outcome("enquiry_route", pg=None, web=BARE).state == NM


def test_a_place_the_source_said_nothing_about_is_not_measured():
    loc = location()
    ctx = dataclasses.replace(context(fp=facts(family=HAVE)), locations=[loc])
    for rule in family_rules.FAMILY_RULES:
        assert [(o.location_id, o.state) for o in rule.check(ctx)] == [(loc.id, NM)]


# ── the owner's step, the score, the packs ────────────────────────────────────────────────


def test_every_family_check_is_the_owner_s_and_none_can_become_a_proposal():
    for rule in family_rules.FAMILY_RULES:
        assert rule.kind == "owner" and rule.part == "website" and rule.id not in rules.PROPOSES
        assert rules.writable(rule.id, WRITES) == ()
        assert rules.effective_kind(rule, WRITES) == "owner"


def test_the_weights_and_what_a_difference_costs():
    assert {r.id: r.weight for r in family_rules.FAMILY_RULES} == {
        "menu_link": 1, "order_link": 2, "booking_link": 2, "services_shown": 1,
        "areas_shown": 1, "callout_hours": 2, "catalogue_link": 1, "enquiry_route": 2,
        "delivery_page": 1}
    loc = location()
    core = [rules.Outcome("website_location_missing", loc.id, PASS),
            rules.Outcome("category_missing", loc.id, PASS)]
    one = scoring.score([*core, rules.Outcome("booking_link", loc.id, FAIL)])
    # website: 2 of 4 passes (50); total (40 x 100 + 15 x 50) / 55 = 86
    assert (one[1]["website"]["value"], one[0]) == (50, 86)
    for rule in family_rules.FAMILY_RULES:  # not measured is out of the score and of the counts
        assert scoring.score([*core, rules.Outcome(rule.id, loc.id, NM)]) == scoring.score(core)


def test_each_family_brings_its_own_checks_and_trades_show_different_numbers():
    reg = engine.PACKS
    core = len(reg.select(None).rule_ids)
    own = {f.id: reg.expand(f) for f in reg.families()}
    assert own == {
        "food": ("menu_link", "order_link"),
        "appointments": ("booking_link", "services_shown"),
        "home_services": ("areas_shown", "callout_hours"),
        "retail": ("catalogue_link",),
        "stays_schools": ("enquiry_route",),
        "online_only": ("enquiry_route", "delivery_page"),
    }
    assert set(IDS) == {r for rs in own.values() for r in rs}  # none without a family
    assert not set(IDS) & set(reg.select(None).rule_ids)
    counts = {t.key: len(reg.select(f.id, t.key).rule_ids) - core
              for f in reg.families() for t in f.trades}
    assert counts == dict.fromkeys(("restaurant", "cafe", "bakery"), 2) | dict.fromkeys(
        ("salon", "barber", "spa", "gym", "car_care", "travel"), 2) | {"clinic": 1} | (
        dict.fromkeys(("home_services", "ac_repair", "cleaning", "contractor"), 2)) | (
        dict.fromkeys(("shop", "fashion", "grocery", "electronics", "pharmacy"), 1)) | (
        dict.fromkeys(("hotel", "apartments", "school", "nursery"), 1)) | {
        "online_seller": -4, "freelancer": -4, "wholesale": 2}


def test_a_clinic_is_never_asked_to_change_its_services_text():
    reg = engine.PACKS
    clinic = reg.select("appointments", "clinic")
    assert "services_shown" not in clinic.rule_ids
    assert "booking_link" in clinic.rule_ids
    for key in ("salon", "barber"):
        assert "services_shown" in reg.select("appointments", key).rule_ids
    # no family check, of any trade with the health overlay, is about text it guards
    guarded = set(reg.by_id["health"].never_edit)
    for family, trade in (("appointments", "clinic"), ("retail", "pharmacy")):
        for rule_id in reg.select(family, trade).rule_ids:
            assert not {f for _, f, _ in rules.PROPOSES.get(rule_id, ())} & guarded
            assert "services" not in rule_id and "offer" not in rule_id


def test_an_online_seller_is_not_asked_for_a_listing_but_its_links_are_checked():
    seller = engine.PACKS.select("online_only", "online_seller").rule_ids
    for rule_id in ("website_location_missing", "listing_missing", "listing_unclaimed",
                    "hours_missing", "category_missing", "photos_few"):
        assert rule_id not in seller
    assert {"whatsapp_link_missing", "own_links_present", "phone_conflict", "enquiry_route",
            "delivery_page"} <= set(seller)


def test_every_family_rule_a_pack_names_exists():
    named = {r for p in data.PACKS for r in p["rules"]}
    assert set(IDS) <= named


# ── the words ─────────────────────────────────────────────────────────────────────────────


def every_difference():
    return [outcome(rule_id, **CASES[rule_id][0]) for rule_id in IDS]


def test_every_rule_is_worded_in_both_languages_with_no_ai_word():
    for table in (fw.RULE_WORDS, fw.CHECK_NAMES, fw.SUBJECTS, fw.PASSES, fw.DIFFERS):
        assert set(table) == set(IDS)
    for text in fw.all_texts():
        assert text.strip() and "…" not in text and "..." not in text
        assert not BANNED.search(text), text
        assert not re.search(r"[٠-٩]", text), text
    for table in (fw.LABELS, fw.MISSING, fw.CHECK_NAMES, fw.SUBJECTS, fw.PASSES, fw.DIFFERS):
        for key, (en, ar) in table.items():
            assert not ARABIC.search(en) and ARABIC.search(ar), key


def test_the_evidence_of_every_difference_is_worded():
    for got in every_difference():
        for e in got.evidence:
            assert e.label in words.LABELS and e.where in words.WHERE, e
            item = {"label": e.label, "value": e.value, "where": e.where,
                    "seen_at": NOW.isoformat(), "source": "website"}
            for lang in ("en", "ar"):
                view = words.evidence_view(item, lang)
                assert all(view[k] for k in ("label", "value", "where")), (e, lang)
                assert "~" not in view["value"] and "~" not in view["sentence"]


def test_each_check_is_a_sentence_in_both_languages_whatever_it_showed():
    for rule_id, got in zip(IDS, every_difference(), strict=True):
        evidence = [dataclasses.asdict(e) for e in got.evidence]
        said_ = set()
        for state, proof in (("pass", None), ("fail", evidence), ("fail", None),
                             ("fail", [{"label": "fam_pages_seen", "value": "~removed"}]),
                             ("not_measured", None)):
            both = check_sentences.sentences(rule_id, state, proof)
            assert both and ARABIC.search(both["sentence_ar"])
            for text in both.values():
                assert "{" not in text and "~" not in text and not BANNED.search(text)
            said_.add(both["sentence_en"])
        assert len(said_) >= 3
        assert check_sentences.sentences(rule_id, "something else", None) is None


def test_a_difference_says_how_many_pages_were_looked_at_and_the_count_agrees():
    def sentence(rule_id, lang, *pairs):
        proof = [{"label": label, "value": value} for label, value in pairs]
        return check_sentences.sentence(rule_id, "fail", proof, lang)

    assert sentence("booking_link", "en", ("fam_pages_seen", "1")) == (
        "Your website does not link to your booking page on ALYR. ALYR looked at 1 page of it.")
    assert sentence("booking_link", "en", ("fam_pages_seen", "5")).endswith("at 5 pages of it.")
    assert "صفحتين" in sentence("booking_link", "ar", ("fam_pages_seen", "2"))
    assert "5 صفحات" in sentence("booking_link", "ar", ("fam_pages_seen", "5"))
    assert sentence("services_shown", "en", ("fam_services_shown", "~of:0:6"),
                    ("fam_pages_seen", "3")) == (
        "ALYR looked for 6 service names on 3 pages of your website, as they are written in ALYR, "
        "and found none.")
    arabic = sentence("services_shown", "ar", ("fam_services_shown", "~of:0:6"),
                      ("fam_pages_seen", "3"))
    assert "3 صفحات" in arabic and arabic.endswith(": 6.")  # no count after a preposition
