"""What the pages of a business's own website hold for the family checks (Discovery 2.0, item 1.4,
`packs/family_rules.py`): the links a customer can open, the kinds of page they lead to, and the
ways to write to the business. `website.py` is what reaches the pages; this file only looks at a
page it was handed, and has no I/O and no network library.

* **Links are kept as addresses**, so a rule can ask one question: is the shop's own ALYR page (its
  address comes from ALYR's records, never from here) linked from these pages?
* **A kind of page** (a menu, a price list, delivery or returns) is told by a short list of words,
  in English and Arabic, in a link's address or as the whole text of a link. A link whose page did
  not open (an answer that is not 2xx) is not a page a customer can open and is left out.
* **The text of the pages** is kept folded (no spaces, no punctuation, one form of each Arabic
  letter) for the length of one check-up only, so a rule can look for a name the shop itself keeps
  in ALYR. It is never stored, logged or quoted: `repr` leaves it out, and no evidence holds it.
* **Absence needs a whole reading.** `complete` is True only when every page of the site that a link
  led to was looked at; a rule that says "there is none" asks for it unless it looks for one exact
  address. A site built by script in the browser says nothing about what is missing.

None, as everywhere in Discovery, means "not measured" (`base.py`).
"""

import re
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from datetime import datetime

MAX_LINKS = 1000
MAX_TEXT = 600_000
# A script (Latin or Arabic letters) a site is written in: fewer letters than this is a brand name
# or a phone label, and the absence of a name in that script says nothing.
SCRIPT_NEEDS = 200
MIN_NAME = 4  # letters: a shorter name is found inside other words

# kind -> (words of an address's path or fragment, the whole text of a link, words anywhere in the
# pages' folded text). The last one never proves a page: it only stops a rule from saying "there is
# none".
_KINDS: dict[str, tuple[str, str, str]] = {
    "menu": (
        r"menus?|food-?menu|(?:ال)?منيو|قائمة-(?:ال)?طعام",
        r"(?:(?:see|view|open|download)\s)?(?:our\s|the\s)?(?:full\s|food\s|drinks?\s)?menus?"
        r"(?:\s\(?pdf\)?)?|(?:ال)?منيو|قائمة\s(?:ال)?(?:طعام|مأكولات)|قائمة\sطعامنا",
        r"menu|منيو|قائمهالطعام",
    ),
    "order": (
        r"orders?|order-?online|order-?now|اطلب|اطلب-الآن",
        r"order(?:\s(?:now|online|here|food))?|اطلب(?:\s(?:الآن|أونلاين|عبر\sالإنترنت))?",
        r"ordernow|orderonline|اطلبالان|اطلباونلاين",
    ),
    "catalogue": (
        r"shop|products?|catalog(?:ue)?s?|collections?|price-?list|prices|pricing|المنتجات|المتجر"
        r"|الأسعار|(?:ال)?كتالوج",
        r"shop(?:\s(?:now|all|online))?|(?:our\s|all\s)?products|(?:our\s)?catalog(?:ue)?"
        r"|(?:our\s)?price\slist|prices|المنتجات|منتجاتنا|المتجر|تسوق(?:\sالآن)?|(?:ال)?كتالوج"
        r"|قائمة\sالأسعار|الأسعار",
        r"catalog|pricelist|كتالوج|قائمهالاسعار",
    ),
    "delivery": (
        r"(?:delivery|shipping|returns?|refunds?|exchanges?)(?:-[\w-]+)?"
        r"|(?:ال)?(?:توصيل|شحن|إرجاع|استرجاع|استبدال)",
        r"(?:.{0,30}\s)?(?:delivery|shipping|returns?|refunds?|exchanges?)(?:\s.{0,30})?"
        r"|(?:.{0,30}\s)?(?:و?ال)?(?:توصيل|شحن|إرجاع|استرجاع|استبدال)(?:\s.{0,30})?",
        r"delivery|shipping|returns|refund|توصيل|الشحن|ارجاع|استرجاع|استبدال",
    ),
}
KINDS = tuple(_KINDS)
_PATH = {k: re.compile(rf"(?:^|[/#])(?:{v[0]})(?:[/.#?]|$)", re.I) for k, v in _KINDS.items()}
_TEXT = {k: re.compile(v[1], re.I) for k, v in _KINDS.items()}
_WORDS = {k: re.compile(v[2], re.I) for k, v in _KINDS.items()}
# An ALYR page written in a page's own script (a button a script draws keeps its address there).
_OWN_PAGE = re.compile(r"(?:https?:)?//[\w.-]+(?::\d+)?/(?:b|s)/[\w-]+", re.I)
_ARABIC_FORMS = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ة": "ه", "ى": "ي",
                               "ـ": None})
_ARABIC = re.compile(r"[ء-ي]")


def fold(text: str) -> str:
    """Text for looking for a name in: letters and digits only, lower case, one form of each Arabic
    letter (أ إ آ as ا, ة as ه, ى as ي), no tatweel and no marks."""
    return re.sub(r"[\W_]+", "", (text or "").casefold()).translate(_ARABIC_FORMS)


@dataclass
class Marks:
    """What one page, then a whole site, showed. `add` joins a page's to the site's."""

    links: dict[str, None] = field(default_factory=dict)  # in the order they were seen
    kinds: dict[str, list[str]] = field(default_factory=dict)  # kind -> addresses
    routes: set[str] = field(default_factory=set)  # "form", "mail"
    broken: set[str] = field(default_factory=set)  # addresses that did not open
    complete: bool = False

    def add(self, other: "Marks") -> None:
        self.links.update(other.links)
        for kind, found in other.kinds.items():
            self.kinds.setdefault(kind, []).extend(found)
        self.routes |= other.routes


@dataclass(frozen=True)
class SitePages:
    """What a rule may ask about the pages of a site that were looked at."""

    pages_read: int
    complete: bool = False
    script_built: bool = False
    read_at: datetime | None = None  # None: not a live read (the sample)
    links: tuple[str, ...] = ()
    kinds: Mapping[str, str] = field(default_factory=dict)  # kind -> one address of it
    words: frozenset[str] = frozenset()  # kinds whose words are somewhere in the text
    routes: frozenset[str] = frozenset()
    text: str = field(default="", repr=False)
    # The sample business only. Its made-up site cannot link to the page of the shop it is shown
    # on, nor name that shop's services, so it says which of the shop's own things it stands for
    # showing ("booking", "order", "services", "staff", "areas"). None for every real site.
    stands_for: frozenset[str] | None = None

    @property
    def measured(self) -> bool:
        """Pages were looked at and what is missing from them means something."""
        return self.pages_read > 0 and not self.script_built

    @property
    def whole(self) -> bool:
        return self.measured and self.complete

    def names(self, names: Iterable[tuple[str, str]]) -> tuple[int, int]:
        """How many of the shop's own names (English, Arabic) are written on the pages, of how many
        that could be: a name is asked about only when the pages hold enough text in one of the
        scripts it is kept in."""
        arabic = len(_ARABIC.findall(self.text))
        latin = len(re.findall(r"[a-z]", self.text))
        found = asked = 0
        for pair in names:
            keys = [k for k in (fold(n) for n in pair) if len(k) >= MIN_NAME]
            keys = [k for k in keys
                    if (arabic if _ARABIC.search(k) else latin) >= SCRIPT_NEEDS]
            if keys:
                asked += 1
                found += any(k in self.text for k in keys)
        return found, asked


def _same_address(link: str) -> str:
    return re.sub(r"^https?://(?:www\.)?", "", link.split("#", 1)[0], flags=re.I).rstrip("/")


def _unquoted(path: str) -> str:
    """A path with its percent signs decoded (an Arabic address is written with them)."""
    try:
        return re.sub(rb"%([0-9a-fA-F]{2})", lambda m: bytes([int(m.group(1), 16)]),
                      path.encode("utf-8")).decode("utf-8")
    except UnicodeDecodeError:
        return path


def collect(tree, join: Callable[[str], str], raw: str) -> Marks:
    """The marks of one page. `tree` is its parsed HTML (lxml), `join` turns a link as written into
    a whole address, `raw` is the page as it came."""
    marks = Marks()
    for anchor in tree.iter("a", "area", "iframe"):
        href = (anchor.get("href") or anchor.get("src") or "").strip()
        low = href.lower()
        if low.startswith("mailto:") and "@" in low:
            marks.routes.add("mail")
        if not href or href == "#" or low.startswith(("mailto:", "tel:", "javascript:", "data:")):
            continue
        try:
            link = join(href)
        except ValueError:
            continue
        if not link.lower().startswith(("http://", "https://")) or len(link) > 500:
            continue
        if len(marks.links) < MAX_LINKS:
            marks.links.setdefault(link)
        words = " ".join((anchor.text_content() or "").split()).casefold()
        path = _unquoted(re.sub(r"^https?://[^/?#]*", "", link, flags=re.I))
        if href.startswith("#"):  # inside this page: only its own name says what it leads to
            path, words = href, ""
        for kind in KINDS:
            if _PATH[kind].search(path) or (words and _TEXT[kind].fullmatch(words)):
                marks.kinds.setdefault(kind, []).append(link)
    for found in _OWN_PAGE.findall(raw.replace("\\/", "/")):
        marks.links.setdefault(found if found.lower().startswith("http") else "https:" + found)
    for form in tree.iter("form"):
        kinds = [(i.get("type") or "text").lower() for i in form.iter("input")]
        if "password" in kinds or "search" in kinds:
            continue
        typed = sum(k in ("text", "email", "tel") for k in kinds)
        if any(True for _ in form.iter("textarea")) or "tel" in kinds or typed >= 2:
            marks.routes.add("form")
    return marks


def build(facts, read_at: datetime) -> SitePages | None:
    """The pages of one site (`website.SiteFacts`) as the rules see them, or None when none was
    looked at."""
    if not facts.pages_read:
        return None
    marks: Marks = facts.marks
    broken = {_same_address(b) for b in marks.broken}
    text = facts.text[:MAX_TEXT].translate(_ARABIC_FORMS)
    kinds = {}
    for kind, links in marks.kinds.items():
        opens = [link for link in links if _same_address(link) not in broken]
        if opens:
            kinds[kind] = opens[0]
    return SitePages(
        pages_read=facts.pages_read,
        complete=marks.complete and len(facts.text) <= MAX_TEXT,
        script_built=facts.script_built,
        read_at=read_at,
        links=tuple(marks.links),
        kinds=kinds,
        words=frozenset(k for k in KINDS if _WORDS[k].search(text)),
        routes=frozenset(marks.routes),
        text=text,
    )
