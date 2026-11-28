"""The words of the family checks (`packs/family_rules.py`), in English and Arabic, in the shape of
`words.py` and `words_firstparty.py`: each rule's title, rule, why, what happens and what is needed;
the labels, places and values of its evidence; the column heading and the sentence of each check.

`packs/__init__.py` merges these into `words.py`'s lookups (`TABLES`), and `check_sentences.py` asks
`check_sentence` for a family check's sentence. This file imports nothing from `words.py`.

The voice is the Agent's: it counts, compares and shows the rule. Nothing here says or implies AI or
claims ALYR changed a website. The Arabic is a draft for the native reviewer (ALY-66), each sentence
whole; counts agree through `counted()`.
"""

from alyr.core.words import Noun, counted

PAGES: Noun = (("page", "pages"), ("صفحة واحدة", "صفحتين", "صفحات", "صفحة"))
# What the names are, in English for `counted()`; the Arabic sentence gives the count after a colon.
SERVICES: Noun = (("service name", "service names"), ("اسم", "اسمان", "أسماء", "اسماً"))
STAFF: Noun = (("team member's name", "team members' names"), ("اسم", "اسمان", "أسماء", "اسماً"))
AREAS: Noun = (("area name", "area names"), ("اسم", "اسمان", "أسماء", "اسماً"))

_NOTHING = (
    "Nothing changes by itself, and ALYR does not change a website. Once the next check-up sees it "
    "there, this item closes.",
    "لا يتغير شيء من تلقاء نفسه، ولا تعدّل ALYR المواقع الإلكترونية. حين يظهر ذلك في الفحص "
    "التالي يُغلق هذا البند.",
)
_ADD_LINK = (
    "The owner, or the person who looks after the website, adds the link shown here.",
    "يضيف المالك، أو من يتولى الموقع الإلكتروني، الرابط المذكور هنا.",
)

# rule id -> (title, rule, why, what_happens, what_is_needed), each (English, Arabic).
RULE_WORDS: dict[str, dict[str, tuple[str, str]]] = {
    "menu_link": {
        "title": (
            "The website has no menu to open",
            "لا توجد في الموقع الإلكتروني قائمة طعام تُفتح",
        ),
        "rule": (
            "every page of the website was looked at, and none has a link to a menu or the word "
            "menu",
            "شمل الفحص كل صفحات الموقع الإلكتروني، ولا رابط في أي منها لقائمة الطعام ولا ذكر لها",
        ),
        "why": (
            "A customer choosing where to eat looks for the menu first, and may choose a place "
            "that shows one.",
            "العميل الذي يختار أين يأكل يبحث عن قائمة الطعام أولاً، وقد يختار مكاناً يعرضها.",
        ),
        "what_happens": _NOTHING,
        "what_is_needed": (
            "The owner, or the person who looks after the website, adds a link to the menu.",
            "يضيف المالك، أو من يتولى الموقع الإلكتروني، رابطاً إلى قائمة الطعام.",
        ),
    },
    "order_link": {
        "title": (
            "The website does not link to the order page",
            "لا يوجد في الموقع الإلكتروني رابط إلى صفحة الطلب",
        ),
        "rule": (
            "the business has an order page on ALYR, and no page of the website that was looked at "
            "links to it",
            "للمنشأة صفحة طلب على ALYR، ولا رابط إليها في صفحات الموقع الإلكتروني التي شملها الفحص",
        ),
        "why": (
            "A customer on the website who wants to order has to call or search again, instead of "
            "tapping once.",
            "العميل الذي يريد الطلب من الموقع الإلكتروني يضطر إلى الاتصال أو البحث مجدداً، بدلاً "
            "من نقرة واحدة.",
        ),
        "what_happens": _NOTHING,
        "what_is_needed": _ADD_LINK,
    },
    "booking_link": {
        "title": (
            "The website does not link to the booking page",
            "لا يوجد في الموقع الإلكتروني رابط إلى صفحة الحجز",
        ),
        "rule": (
            "the business has a booking page on ALYR, and no page of the website that was looked "
            "at links to it",
            "للمنشأة صفحة حجز على ALYR، ولا رابط إليها في صفحات الموقع الإلكتروني التي شملها الفحص",
        ),
        "why": (
            "A customer on the website who wants an appointment has to call or search again, "
            "instead of tapping once.",
            "العميل الذي يريد موعداً من الموقع الإلكتروني يضطر إلى الاتصال أو البحث مجدداً، بدلاً "
            "من نقرة واحدة.",
        ),
        "what_happens": _NOTHING,
        "what_is_needed": _ADD_LINK,
    },
    "services_shown": {
        "title": (
            "The website names none of the services in ALYR",
            "لا يذكر الموقع الإلكتروني أياً من الخدمات المسجلة في ALYR",
        ),
        "rule": (
            "every page of the website was looked at, and no service name is written there as it "
            "is in ALYR",
            "شمل الفحص كل صفحات الموقع الإلكتروني، ولم يظهر فيها اسم أي خدمة كما هو مكتوب في ALYR",
        ),
        "why": (
            "A customer who does not see the service on the website may take it that the business "
            "does not offer it.",
            "العميل الذي لا يرى الخدمة في الموقع الإلكتروني قد يظن أن المنشأة لا تقدمها.",
        ),
        "what_happens": _NOTHING,
        "what_is_needed": (
            "The owner, or the person who looks after the website, lists the services by the names "
            "customers book them by.",
            "يذكر المالك، أو من يتولى الموقع الإلكتروني، الخدمات بالأسماء التي يحجزها بها العملاء.",
        ),
    },
    "staff_shown": {
        "title": (
            "The website names none of the team that takes bookings",
            "لا يذكر الموقع الإلكتروني أحداً من الفريق الذي يستقبل الحجوزات",
        ),
        "rule": (
            "every page of the website was looked at, and no name of a person who takes bookings "
            "is written there as it is in ALYR",
            "شمل الفحص كل صفحات الموقع الإلكتروني، ولم يظهر فيها اسم أي شخص يستقبل الحجوزات كما "
            "هو مكتوب في ALYR",
        ),
        "why": (
            "Customers often ask for a person by name. The booking page shows the team; the "
            "website does not.",
            "كثيراً ما يطلب العملاء شخصاً باسمه. صفحة الحجز تعرض الفريق، والموقع الإلكتروني لا "
            "يعرضه.",
        ),
        "what_happens": _NOTHING,
        "what_is_needed": (
            "If the team agrees to be named, the owner, or the person who looks after the website, "
            "adds their names.",
            "إذا وافق أفراد الفريق على ذكر أسمائهم، يضيفها المالك أو من يتولى الموقع الإلكتروني.",
        ),
    },
    "areas_shown": {
        "title": (
            "The website names none of the areas served",
            "لا يذكر الموقع الإلكتروني أياً من المناطق التي تصلها الخدمة",
        ),
        "rule": (
            "every page of the website was looked at, and no area name is written there as the "
            "owner set it in ALYR",
            "شمل الفحص كل صفحات الموقع الإلكتروني، ولم يظهر فيها اسم أي منطقة كما حددها المالك في "
            "ALYR",
        ),
        "why": (
            "A customer who needs someone to come first checks whether the business comes to "
            "their area.",
            "العميل الذي يحتاج من يأتي إليه يتأكد أولاً من أن المنشأة تصل إلى منطقته.",
        ),
        "what_happens": _NOTHING,
        "what_is_needed": (
            "The owner, or the person who looks after the website, lists the areas served.",
            "يذكر المالك، أو من يتولى الموقع الإلكتروني، المناطق التي تصلها الخدمة.",
        ),
    },
    "callout_hours": {
        "title": (
            "The website's hours are not the hours the owner confirmed",
            "الساعات في الموقع الإلكتروني ليست الساعات التي أكدها المالك",
        ),
        "rule": (
            "the website shows other hours than the ones the owner confirmed in ALYR, or none",
            "يعرض الموقع الإلكتروني ساعات غير التي أكدها المالك في ALYR، أو لا يعرض أي ساعات",
        ),
        "why": (
            "A customer with a job that cannot wait calls whoever says they come at that hour.",
            "العميل الذي لا يحتمل عمله الانتظار يتصل بمن يذكر أنه يأتي في تلك الساعة.",
        ),
        "what_happens": _NOTHING,
        "what_is_needed": (
            "The owner, or the person who looks after the website, writes the confirmed hours on "
            "it, or the owner confirms other hours in ALYR.",
            "يكتب المالك، أو من يتولى الموقع الإلكتروني، الساعات المؤكدة فيه، أو يؤكد المالك "
            "ساعات أخرى في ALYR.",
        ),
    },
    "catalogue_link": {
        "title": (
            "The website has no catalogue or price list to open",
            "لا يوجد في الموقع الإلكتروني كتالوج أو قائمة أسعار تُفتح",
        ),
        "rule": (
            "the business has items on its ALYR page, every page of the website was looked at, and "
            "none links to that page, a catalogue or a price list",
            "للمنشأة أصناف على صفحتها في ALYR، وشمل الفحص كل صفحات الموقع الإلكتروني، ولا رابط "
            "فيها إلى تلك الصفحة أو إلى كتالوج أو قائمة أسعار",
        ),
        "why": (
            "A customer who cannot see what is sold, and for how much, has to ask, or goes "
            "elsewhere.",
            "العميل الذي لا يرى ما يُباع وبكم يضطر إلى السؤال، أو يذهب إلى غيركم.",
        ),
        "what_happens": _NOTHING,
        "what_is_needed": _ADD_LINK,
    },
    "enquiry_route": {
        "title": (
            "The website gives no way to enquire",
            "لا توجد في الموقع الإلكتروني وسيلة للاستفسار",
        ),
        "rule": (
            "every page of the website was looked at, and none has a phone number to tap, a form, "
            "an email link or a WhatsApp link",
            "شمل الفحص كل صفحات الموقع الإلكتروني، ولا رقم هاتف يُنقر في أي منها ولا نموذج ولا "
            "رابط بريد أو واتساب",
        ),
        "why": (
            "A customer who is ready to ask cannot do it from the website.",
            "العميل المستعد للسؤال لا يستطيع ذلك من الموقع الإلكتروني.",
        ),
        "what_happens": _NOTHING,
        "what_is_needed": (
            "The owner, or the person who looks after the website, adds a phone number, a form or "
            "a WhatsApp link.",
            "يضيف المالك، أو من يتولى الموقع الإلكتروني، رقم هاتف أو نموذجاً أو رابط واتساب.",
        ),
    },
    "delivery_page": {
        "title": (
            "The website says nothing about delivery or returns",
            "لا يذكر الموقع الإلكتروني شيئاً عن التوصيل أو الإرجاع",
        ),
        "rule": (
            "the business takes orders on ALYR, every page of the website was looked at, and none "
            "links to delivery or returns information or mentions it",
            "تستقبل المنشأة الطلبات عبر ALYR، وشمل الفحص كل صفحات الموقع الإلكتروني، ولا رابط "
            "فيها إلى معلومات التوصيل أو الإرجاع ولا ذكر لها",
        ),
        "why": (
            "A customer who buys without seeing the shop asks first how it arrives and whether it "
            "can go back.",
            "العميل الذي يشتري دون أن يرى المحل يسأل أولاً كيف يصله الطلب وهل يمكن إرجاعه.",
        ),
        "what_happens": _NOTHING,
        "what_is_needed": (
            "The owner, or the person who looks after the website, adds a page with the delivery "
            "and returns terms.",
            "يضيف المالك، أو من يتولى الموقع الإلكتروني، صفحة بشروط التوصيل والإرجاع.",
        ),
    },
}

LABELS: dict[str, tuple[str, str]] = {
    "fam_pages_seen": (
        "Pages of the website looked at", "صفحات الموقع الإلكتروني التي شملها الفحص"),
    "fam_menu_link": ("Link to a menu", "رابط قائمة الطعام"),
    "fam_order_link": ("Link to the order page", "رابط صفحة الطلب"),
    "fam_booking_link": ("Link to the booking page", "رابط صفحة الحجز"),
    "fam_services_shown": ("Service names on the website", "أسماء الخدمات في الموقع الإلكتروني"),
    "fam_staff_shown": ("Team names on the website", "أسماء الفريق في الموقع الإلكتروني"),
    "fam_areas_shown": ("Area names on the website", "أسماء المناطق في الموقع الإلكتروني"),
    "fam_catalogue_link": ("Link to a catalogue or price list", "رابط كتالوج أو قائمة أسعار"),
    "fam_enquiry_route": ("A way to enquire", "وسيلة للاستفسار"),
    "fam_delivery_page": (
        "Link to delivery or returns information", "رابط معلومات التوصيل أو الإرجاع"),
}
WHERE: dict[str, tuple[str, str]] = {"site_pages": ("Website", "الموقع الإلكتروني")}
VALUES: dict[str, tuple[str, str]] = {"~fam_missing": ("Not there", "غير موجود")}
# (label, value) -> the whole sentence on a difference's card.
MISSING: dict[tuple[str, str], tuple[str, str]] = {
    ("fam_menu_link", "~fam_missing"): (
        "Your website has no link to a menu.", "لا يوجد في موقعك رابط إلى قائمة الطعام."),
    ("fam_order_link", "~fam_missing"): (
        "Your website has no link to your order page.", "لا يوجد في موقعك رابط إلى صفحة الطلب."),
    ("fam_booking_link", "~fam_missing"): (
        "Your website has no link to your booking page.", "لا يوجد في موقعك رابط إلى صفحة الحجز."),
    ("fam_catalogue_link", "~fam_missing"): (
        "Your website has no link to a catalogue or price list.",
        "لا يوجد في موقعك رابط إلى كتالوج أو قائمة أسعار."),
    ("fam_enquiry_route", "~none"): (
        "Your website shows no phone, form, email or WhatsApp link.",
        "لا يعرض موقعك هاتفاً ولا نموذجاً ولا رابط بريد أو واتساب."),
    ("fam_delivery_page", "~fam_missing"): (
        "Your website has no link to delivery or returns information.",
        "لا يوجد في موقعك رابط إلى معلومات التوصيل أو الإرجاع."),
}
# rule id -> what passing looks like, in a few words (the column heading per place).
CHECK_NAMES: dict[str, tuple[str, str]] = {
    "menu_link": ("Menu on the website", "قائمة الطعام في الموقع"),
    "order_link": ("Order link", "رابط الطلب"),
    "booking_link": ("Booking link", "رابط الحجز"),
    "services_shown": ("Services named", "الخدمات مذكورة"),
    "staff_shown": ("Team named", "الفريق مذكور"),
    "areas_shown": ("Areas named", "المناطق مذكورة"),
    "callout_hours": ("Call-out hours shown", "ساعات الزيارة مذكورة"),
    "catalogue_link": ("Catalogue or price list", "كتالوج أو قائمة أسعار"),
    "enquiry_route": ("A way to enquire", "وسيلة للاستفسار"),
    "delivery_page": ("Delivery or returns", "التوصيل أو الإرجاع"),
}
# A business ALYR staff look at by hand: its website is still looked at by every check-up.
HAND_WHAT_HAPPENS_BY_RULE: dict[str, tuple[str, str]] = {
    rule_id: (
        "Nothing changes by itself, and ALYR does not change a website. Mark it done after the "
        "change is made; this item closes when a check-up sees it there.",
        "لا يتغير شيء من تلقاء نفسه، ولا تعدّل ALYR المواقع الإلكترونية. علّمه منجزاً بعد إجراء "
        "التعديل، ويُغلق هذا البند حين يظهر ذلك في أحد الفحوص.",
    )
    for rule_id in RULE_WORDS if rule_id != "callout_hours"
}
TABLES = ("RULE_WORDS", "LABELS", "WHERE", "VALUES", "MISSING", "CHECK_NAMES",
          "HAND_WHAT_HAPPENS_BY_RULE")

# ── a sentence per check ──────────────────────────────────────────────────────────────────

NOT_MEASURED = ("{subject}: Not measured.", "{subject}: لم يُقَس.")
SUBJECTS: dict[str, tuple[str, str]] = {
    "menu_link": ("A menu on your website", "قائمة الطعام في موقعك الإلكتروني"),
    "order_link": (
        "The link to your ALYR order page on your website",
        "رابط صفحة الطلب على ALYR في موقعك الإلكتروني",
    ),
    "booking_link": (
        "The link to your ALYR booking page on your website",
        "رابط صفحة الحجز على ALYR في موقعك الإلكتروني",
    ),
    "services_shown": (
        "Your services in ALYR against your website",
        "خدماتك في ALYR مقارنةً بموقعك الإلكتروني",
    ),
    "staff_shown": (
        "Your team in ALYR against your website", "فريقك في ALYR مقارنةً بموقعك الإلكتروني"),
    "areas_shown": (
        "Your areas in ALYR against your website", "مناطقك في ALYR مقارنةً بموقعك الإلكتروني"),
    "callout_hours": (
        "Your website's hours against the hours you confirmed",
        "الساعات في موقعك الإلكتروني مقارنةً بالساعات التي أكدتها",
    ),
    "catalogue_link": (
        "A catalogue or price list on your website",
        "كتالوج أو قائمة أسعار في موقعك الإلكتروني",
    ),
    "enquiry_route": ("A way to enquire on your website", "وسيلة للاستفسار في موقعك الإلكتروني"),
    "delivery_page": (
        "Delivery or returns information on your website",
        "معلومات التوصيل أو الإرجاع في موقعك الإلكتروني",
    ),
}
PASSES: dict[str, tuple[str, str]] = {
    "menu_link": (
        "Your website has a link to a menu or to your ALYR order page.",
        "في موقعك الإلكتروني رابط إلى قائمة الطعام أو إلى صفحة الطلب على ALYR.",
    ),
    "order_link": (
        "Your website links to your order page on ALYR.",
        "موقعك الإلكتروني يربط بصفحة الطلب الخاصة بك على ALYR.",
    ),
    "booking_link": (
        "Your website links to your booking page on ALYR.",
        "موقعك الإلكتروني يربط بصفحة الحجز الخاصة بك على ALYR.",
    ),
    "services_shown": (
        "Your website names services you have in ALYR.",
        "موقعك الإلكتروني يذكر خدمات مسجلة لديك في ALYR.",
    ),
    "staff_shown": (
        "Your website names people who take bookings in ALYR.",
        "موقعك الإلكتروني يذكر أشخاصاً يستقبلون الحجوزات في ALYR.",
    ),
    "areas_shown": (
        "Your website names areas you set in ALYR.",
        "موقعك الإلكتروني يذكر مناطق حددتها في ALYR.",
    ),
    "callout_hours": (
        "Your website shows the hours you confirmed.",
        "موقعك الإلكتروني يعرض الساعات التي أكدتها.",
    ),
    "catalogue_link": (
        "Your website links to a catalogue, a price list or your ALYR order page.",
        "موقعك الإلكتروني يربط بكتالوج أو قائمة أسعار أو بصفحة الطلب على ALYR.",
    ),
    "enquiry_route": (
        "Your website gives customers a way to enquire.",
        "موقعك الإلكتروني يتيح للعملاء وسيلة للاستفسار.",
    ),
    "delivery_page": (
        "Your website links to delivery or returns information.",
        "موقعك الإلكتروني يربط بمعلومات التوصيل أو الإرجاع.",
    ),
}
# A difference with no evidence left to quote (an older check-up).
DIFFERS: dict[str, tuple[str, str]] = {
    "menu_link": (
        "Your website has no menu to open.", "لا توجد في موقعك الإلكتروني قائمة طعام تُفتح."),
    "order_link": (
        "Your website does not link to your order page on ALYR.",
        "موقعك الإلكتروني لا يربط بصفحة الطلب الخاصة بك على ALYR.",
    ),
    "booking_link": (
        "Your website does not link to your booking page on ALYR.",
        "موقعك الإلكتروني لا يربط بصفحة الحجز الخاصة بك على ALYR.",
    ),
    "services_shown": (
        "Your website names none of your services as they are in ALYR.",
        "موقعك الإلكتروني لا يذكر أياً من خدماتك كما هي في ALYR.",
    ),
    "staff_shown": (
        "Your website names none of the people who take bookings in ALYR.",
        "موقعك الإلكتروني لا يذكر أحداً ممن يستقبلون الحجوزات في ALYR.",
    ),
    "areas_shown": (
        "Your website names none of the areas you set in ALYR.",
        "موقعك الإلكتروني لا يذكر أياً من المناطق التي حددتها في ALYR.",
    ),
    "callout_hours": (
        "Your website does not show the hours you confirmed.",
        "موقعك الإلكتروني لا يعرض الساعات التي أكدتها.",
    ),
    "catalogue_link": (
        "Your website has no catalogue or price list to open.",
        "لا يوجد في موقعك الإلكتروني كتالوج أو قائمة أسعار تُفتح.",
    ),
    "enquiry_route": (
        "Your website gives no way to enquire.", "لا توجد في موقعك الإلكتروني وسيلة للاستفسار."),
    "delivery_page": (
        "Your website says nothing about delivery or returns.",
        "موقعك الإلكتروني لا يذكر شيئاً عن التوصيل أو الإرجاع.",
    ),
}
# Differences that quote how much was looked at. Each template is whole per language.
LOOKED = (
    "{sentence} ALYR looked at {pages} of it.",
    "{sentence} شمل الفحص {pages} منه.",
)
NAMES_LOOKED: dict[str, tuple[str, str, Noun]] = {
    "services_shown": (
        "ALYR looked for {names} on {pages} of your website, as they are written in ALYR, and "
        "found none.",
        "شمل الفحص {pages} من موقعك الإلكتروني، ولم يظهر هناك أي من أسماء خدماتك في ALYR. عدد "
        "الأسماء التي بُحث عنها: {n}.",
        SERVICES),
    "staff_shown": (
        "ALYR looked for {names} on {pages} of your website, as they are written in ALYR, and "
        "found none.",
        "شمل الفحص {pages} من موقعك الإلكتروني، ولم يظهر هناك أي من أسماء فريقك في ALYR. عدد "
        "الأسماء التي بُحث عنها: {n}.",
        STAFF),
    "areas_shown": (
        "ALYR looked for {names} on {pages} of your website, as they are written in ALYR, and "
        "found none.",
        "شمل الفحص {pages} من موقعك الإلكتروني، ولم يظهر هناك أي من أسماء مناطقك في ALYR. عدد "
        "الأسماء التي بُحث عنها: {n}.",
        AREAS),
}


def _pick(pair: tuple[str, ...], lang: str) -> str:
    return pair[1] if lang == "ar" else pair[0]


def _value(evidence: list[dict], label: str) -> str | None:
    value = next((e.get("value") for e in evidence if e.get("label") == label), None)
    return value if isinstance(value, str) and value else None


def _quoted(rule_id: str, evidence: list[dict], lang: str) -> str | None:
    seen = _value(evidence, "fam_pages_seen")
    if seen is None or not seen.isdigit() or int(seen) < 1:
        return None
    pages = counted(int(seen), PAGES, lang)
    if rule_id not in NAMES_LOOKED:
        return _pick(LOOKED, lang).format(sentence=_pick(DIFFERS[rule_id], lang), pages=pages)
    asked = (_value(evidence, f"fam_{rule_id}") or "").split(":")[-1]
    if not asked.isdigit():
        return None
    template = NAMES_LOOKED[rule_id]
    return _pick(template, lang).format(
        names=counted(int(asked), template[2], "en"), n=int(asked), pages=pages)


def check_sentence(rule_id: str, state: str, evidence: list[dict] | None, lang: str) -> str | None:
    """What a family check looked at and what it showed, as one or two sentences in the reader's
    language, or None for a state this module does not word."""
    if state == "pass":
        return _pick(PASSES[rule_id], lang)
    if state == "fail":
        return _quoted(rule_id, list(evidence or []), lang) or _pick(DIFFERS[rule_id], lang)
    if state == "not_measured":
        return _pick(NOT_MEASURED, lang).format(subject=_pick(SUBJECTS[rule_id], lang))
    return None


def install(words) -> None:
    """Join these tables to `words.py`'s, as the engine joins the first-party ones."""
    for name in TABLES:
        getattr(words, name).update(globals()[name])


def all_texts() -> list[str]:
    """Every string this file can say, for the tests that look for gaps, ellipses and banned
    words."""
    out: list[str] = []
    for fields in RULE_WORDS.values():
        for pair in fields.values():
            out.extend(pair)
    for table in (LABELS, WHERE, VALUES, MISSING, CHECK_NAMES, HAND_WHAT_HAPPENS_BY_RULE, SUBJECTS,
                  PASSES, DIFFERS):
        for pair in table.values():
            out.extend(pair)
    for template in NAMES_LOOKED.values():
        out.extend(template[:2])
    out.extend((*NOT_MEASURED, *LOOKED))
    return out
