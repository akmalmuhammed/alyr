"""Discovery's words, in English and Arabic (spec 065, `docs/agent-dashboard/06-messaging.md`).

The voice is the Agent's: it counts, compares and shows the rule. No first person, no "smart",
"intelligent", "learns", "predicts", "notices"; nothing here says or implies AI, and nothing says
ALYR changed something outside ALYR, because in Phase 1 it changes nothing. A test fails on an
empty string, on an ellipsis in either language and on a banned word.

The Arabic is a draft until ALY-66 (a native reviewer), written whole for each sentence (agreement
through `counted()` and `agree()`), never joined from fragments.
"""

from alyr.core.words import Noun, counted
from alyr.modules.agent.words import DAY_SHORT, MONTHS, agree
from alyr.modules.discovery import answer_words, places_words

PROBLEMS: Noun = (
    ("problem", "problems"),
    ("مشكلة واحدة", "مشكلتان", "مشكلات", "مشكلة"),
)
THINGS: Noun = (
    ("thing to do", "things to do"),
    ("أمر واحد", "أمران", "أمور", "أمراً"),
)

# rule id -> (title, rule, why, what_happens, what_is_needed), each (English, Arabic).
RULE_WORDS: dict[str, dict[str, tuple[str, str]]] = {
    "listing_missing": {
        "title": (
            "This place has no listing on Google Maps",
            "لا توجد لهذا الفرع صفحة على خرائط Google",
        ),
        "rule": (
            "a place on your list has no listing on Google Maps",
            "فرع في قائمتك ليست له صفحة على خرائط Google",
        ),
        "why": (
            "A customer who searches for this place finds nothing, or finds someone else first.",
            "العميل الذي يبحث عن هذا الفرع لا يجد شيئاً، أو يجد غيركم أولاً.",
        ),
        "what_happens": (
            "Nothing changes by itself. When the listing exists, the next check-up "
            "finds it and this item closes.",
            "لا يتغير شيء من تلقاء نفسه. حين تُنشأ الصفحة يجدها الفحص التالي ويُغلق هذا البند.",
        ),
        "what_is_needed": (
            "The owner creates the listing and verifies it with Google.",
            "ينشئ المالك الصفحة ويوثّقها لدى Google.",
        ),
    },
    "listing_unclaimed": {
        "title": (
            "The listing is not claimed by the business",
            "صفحة الفرع على Google غير مُوثّقة باسم المنشأة",
        ),
        "rule": (
            "a listing exists but the business has not claimed it",
            "للفرع صفحة على Google لكن المنشأة لم تطالب بملكيتها",
        ),
        "why": (
            "Until it is claimed, the business cannot correct its hours, number or photos, "
            "and anyone can suggest changes to it.",
            "ما دامت الصفحة غير مُوثّقة، لا تستطيع المنشأة تصحيح ساعاتها أو رقمها أو صورها، "
            "ويستطيع أي شخص اقتراح تعديلات عليها.",
        ),
        "what_happens": (
            "Nothing changes by itself. Once the listing is claimed, the next "
            "check-up confirms it and this item closes.",
            "لا يتغير شيء من تلقاء نفسه. حين تُوثَّق الصفحة يؤكد ذلك الفحص التالي ويُغلق هذا البند.",
        ),
        "what_is_needed": (
            "The owner claims the listing and finishes Google's verification.",
            "يطالب المالك بملكية الصفحة ويُكمل التوثيق لدى Google.",
        ),
    },
    "hours_missing": {
        "title": ("Opening hours are missing on Google", "ساعات العمل غير مذكورة على Google"),
        "rule": ("the listing has no opening hours", "صفحة الفرع على Google بلا ساعات عمل"),
        "why": (
            "A customer cannot tell whether you are open, and the listing shows less than "
            "the ones around it.",
            "لا يعرف العميل إن كنتم مفتوحين، وتعرض الصفحة معلومات أقل من الصفحات المجاورة.",
        ),
        "what_happens": (
            "Nothing changes by itself. Mark it done after the hours are on "
            "Google; the next check-up looks again.",
            "لا يتغير شيء من تلقاء نفسه. علّمه منجزاً بعد إضافة الساعات إلى Google، "
            "وسيتحقق الفحص التالي.",
        ),
        "what_is_needed": (
            "The opening hours for each day, from the owner.",
            "ساعات العمل لكل يوم، من المالك.",
        ),
    },
    "hours_conflict": {
        "title": (
            "The listing and the website show different hours",
            "ساعات العمل على Google تختلف عن ساعات الموقع الإلكتروني",
        ),
        "rule": (
            "the listing and the website show different opening hours",
            "صفحة Google والموقع الإلكتروني يعرضان ساعات عمل مختلفة",
        ),
        "why": (
            "A customer who trusts the wrong hours arrives at a closed door.",
            "العميل الذي يعتمد على الساعات الخاطئة يصل والباب مغلق.",
        ),
        "what_happens": (
            "Nothing changes by itself. Once both show the same hours, the next "
            "check-up closes this item.",
            "لا يتغير شيء من تلقاء نفسه. حين يعرض الاثنان الساعات نفسها يُغلق "
            "الفحص التالي هذا البند.",
        ),
        "what_is_needed": ("The owner says which hours are right.", "يحدد المالك الساعات الصحيحة."),
    },
    "phone_conflict": {
        "title": (
            "The listing and the website show different phone numbers",
            "رقم الهاتف على Google يختلف عن الرقم في الموقع الإلكتروني",
        ),
        "rule": (
            "the listing and the website show different phone numbers",
            "صفحة Google والموقع الإلكتروني يعرضان رقمين مختلفين",
        ),
        "why": (
            "Calls go to the wrong number, or to none.",
            "تذهب المكالمات إلى رقم خاطئ أو لا تصل.",
        ),
        "what_happens": (
            "Nothing changes by itself. Once both show the same number, the next "
            "check-up closes this item.",
            "لا يتغير شيء من تلقاء نفسه. حين يعرض الاثنان الرقم نفسه يُغلق الفحص التالي هذا البند.",
        ),
        "what_is_needed": ("The owner says which number is right.", "يحدد المالك الرقم الصحيح."),
    },
    "name_conflict": {
        "title": (
            "The business is spelled differently on its listings",
            "اسم المنشأة مكتوب بأكثر من صيغة على صفحاتها",
        ),
        "rule": (
            "the business name is spelled differently between its listings",
            "اسم المنشأة مكتوب بصيغ مختلفة بين صفحاتها",
        ),
        "why": (
            "Customers and search treat different spellings as different businesses, so "
            "reviews and searches are split between them.",
            "يعامل العملاء ومحركات البحث الصيغ المختلفة كأنها منشآت مختلفة، فتتوزع "
            "المراجعات وعمليات البحث بينها.",
        ),
        "what_happens": (
            "Nothing changes by itself. Once every listing uses one spelling, the "
            "next check-up closes this item.",
            "لا يتغير شيء من تلقاء نفسه. حين تعتمد كل الصفحات صيغة واحدة يُغلق "
            "الفحص التالي هذا البند.",
        ),
        "what_is_needed": (
            "The owner chooses one spelling for every branch, and each branch uses it.",
            "يختار المالك صيغة واحدة للاسم في كل الفروع، ويلتزم بها كل فرع.",
        ),
    },
    "category_missing": {
        "title": ("The listing has no main category", "لا يوجد تصنيف رئيسي لصفحة الفرع"),
        "rule": ("the listing has no primary category", "صفحة الفرع بلا تصنيف رئيسي"),
        "why": (
            "Google shows a listing for the searches its category matches. Without one it "
            "can be missed.",
            "تعرض Google الصفحة في عمليات البحث التي يطابقها تصنيفها، وبدونه قد لا تظهر.",
        ),
        "what_happens": (
            "Nothing changes by itself. Mark it done after the category is set; "
            "the next check-up looks again.",
            "لا يتغير شيء من تلقاء نفسه. علّمه منجزاً بعد تحديد التصنيف، وسيتحقق الفحص التالي.",
        ),
        "what_is_needed": (
            "The category that describes the main service, from the owner.",
            "التصنيف الذي يصف الخدمة الرئيسية، من المالك.",
        ),
    },
    "photos_few": {
        "title": ("The listing has fewer than 5 photos", "على صفحة الفرع أقل من 5 صور"),
        "rule": ("the listing has fewer than 5 photos", "على صفحة الفرع أقل من 5 صور"),
        "why": (
            "Customers use photos to judge a place before they visit. A listing with few "
            "photos shows them little.",
            "يحكم العملاء على المكان من صوره قبل أن يزوروه، والصفحة القليلة الصور تُريهم القليل.",
        ),
        "what_happens": (
            "Nothing changes by itself. Once there are 5 or more, the next "
            "check-up closes this item.",
            "لا يتغير شيء من تلقاء نفسه. حين تبلغ الصور 5 أو أكثر يُغلق الفحص التالي هذا البند.",
        ),
        "what_is_needed": (
            "Photos of the place, taken by the owner or the team.",
            "صور للمكان، يلتقطها المالك أو الفريق.",
        ),
    },
    "website_location_missing": {
        "title": (
            "This place is missing from the website",
            "هذا الفرع غير مذكور في الموقع الإلكتروني",
        ),
        "rule": (
            "a place is not on the website, or has no page of its own",
            "فرع غير مذكور في الموقع الإلكتروني، أو لا صفحة خاصة به",
        ),
        "why": (
            "A customer who looks for this branch on your website cannot find its address "
            "or hours.",
            "العميل الذي يبحث عن هذا الفرع في موقعكم لا يجد عنوانه ولا ساعاته.",
        ),
        "what_happens": (
            "Nothing changes by itself. Once the website has a page for it, the "
            "next check-up closes this item.",
            "لا يتغير شيء من تلقاء نفسه. حين يصبح للفرع صفحة في الموقع يُغلق "
            "الفحص التالي هذا البند.",
        ),
        "what_is_needed": (
            "The person who looks after the website adds a page for this place.",
            "يضيف من يتولى الموقع الإلكتروني صفحة لهذا الفرع.",
        ),
    },
    "whatsapp_link_missing": {
        "title": ("There is no working WhatsApp link", "لا يوجد رابط واتساب صحيح"),
        "rule": (
            "the website or the listing has no WhatsApp link, or it points to a different number",
            "الموقع الإلكتروني أو صفحة Google بلا رابط واتساب، أو الرابط يشير إلى رقم آخر",
        ),
        "why": (
            "A customer who wants to write to you on WhatsApp has no direct way to, or "
            "writes to a number that is not yours.",
            "العميل الذي يريد مراسلتكم على واتساب لا يجد طريقاً مباشراً، أو يراسل رقماً ليس رقمكم.",
        ),
        "what_happens": (
            "Nothing changes by itself. Once the link points to the business's "
            "number, the next check-up closes this item.",
            "لا يتغير شيء من تلقاء نفسه. حين يشير الرابط إلى رقم المنشأة يُغلق "
            "الفحص التالي هذا البند.",
        ),
        "what_is_needed": (
            "The person who looks after the website adds the link for the "
            "business's WhatsApp number.",
            "يضيف من يتولى الموقع الإلكتروني رابط واتساب لرقم المنشأة.",
        ),
    },
    "review_unanswered": {
        "title": ("Reviews are waiting for an answer", "مراجعات تنتظر رداً"),
        "rule": (
            "3 or more reviews of 3 stars or fewer, older than 7 days, have no reply, or 10 or "
            "more reviews older than 7 days and not one of them has a reply",
            "3 مراجعات أو أكثر بتقييم 3 نجوم أو أقل، مضى عليها أكثر من 7 أيام، بلا رد، أو "
            "10 مراجعات أو أكثر مضى عليها أكثر من 7 أيام ولم يُرد على أي منها",
        ),
        "why": (
            "A reply shows the next customer that someone pays attention to what is written. "
            "A complaint with no reply looks ignored, and so does a page where nothing has "
            "ever been answered.",
            "الرد يُري العميل التالي أن أحداً يقرأ ما يُكتب. والشكوى بلا رد تبدو مهملة، "
            "وكذلك صفحة لم يُردّ فيها على شيء قط.",
        ),
        "what_happens": (
            "Nothing is sent for you. Mark it done after the replies are written; "
            "the next check-up counts again.",
            "لا يُرسل شيء نيابةً عنك. علّمه منجزاً بعد كتابة الردود، وسيعدّ الفحص التالي من جديد.",
        ),
        "what_is_needed": (
            "The owner or a manager writes replies on Google, starting with the lowest reviews.",
            "يكتب المالك أو المدير ردوداً على Google، بدءاً بأقل المراجعات تقييماً.",
        ),
    },
    "rating_low": {
        "title": ("The rating is below 4.0", "التقييم أقل من 4.0"),
        "rule": (
            "the rating is below 4.0 with at least 10 reviews",
            "التقييم أقل من 4.0 مع 10 مراجعات على الأقل",
        ),
        "why": (
            "Customers often compare ratings when they choose between places.",
            "يقارن العملاء غالباً بين التقييمات حين يختارون بين الأماكن.",
        ),
        "what_happens": (
            "Nothing changes by itself. The rating moves only as new reviews come "
            "in; each check-up measures it again.",
            "لا يتغير شيء من تلقاء نفسه. يتحرك التقييم بوصول مراجعات جديدة، وكل فحص يقيسه من جديد.",
        ),
        "what_is_needed": (
            "The owner goes through the low reviews and decides what to change at the branch.",
            "يقرأ المالك المراجعات المنخفضة ويقرر ما يتغير في الفرع.",
        ),
    },
}

LABELS: dict[str, tuple[str, str]] = {
    "listing_status": ("Listing", "الصفحة"),
    "claimed": ("Claimed by the business", "موثّقة باسم المنشأة"),
    "listing_hours": ("Hours on the listing", "الساعات على صفحة Google"),
    "website_hours": ("Hours on the website", "الساعات في الموقع الإلكتروني"),
    "hours_differ": ("Days that differ", "الأيام المختلفة"),
    "listing_phone": ("Phone on the listing", "الهاتف على صفحة Google"),
    "website_phone": ("Phone on the website", "الهاتف في الموقع الإلكتروني"),
    "listing_name": ("Name on the listing", "الاسم على صفحة Google"),
    "categories": ("Categories on the listing", "التصنيفات على صفحة Google"),
    "photos": ("Photos on the listing", "الصور على صفحة Google"),
    "website_location": ("This place on the website", "هذا الفرع في الموقع الإلكتروني"),
    "website_whatsapp": ("WhatsApp link on the website", "رابط واتساب في الموقع الإلكتروني"),
    "listing_whatsapp": ("WhatsApp link on the listing", "رابط واتساب على صفحة Google"),
    "expected_whatsapp": ("The business's WhatsApp number", "رقم واتساب المنشأة"),
    "unanswered_reviews": (
        "Reviews of 3 stars or fewer, over 7 days old, with no reply",
        "مراجعات بتقييم 3 نجوم أو أقل، مضى عليها أكثر من 7 أيام، بلا رد",
    ),
    "oldest_unanswered": ("The oldest, in days", "أقدمها، بالأيام"),
    "replies_seen": (
        "Reviews over 7 days old that have a reply from the business",
        "مراجعات مضى عليها أكثر من 7 أيام ورد عليها النشاط",
    ),
    "rating": ("Rating on the listing", "التقييم على صفحة Google"),
    "review_count": ("Reviews on the listing", "عدد المراجعات على صفحة Google"),
}
WHERE: dict[str, tuple[str, str]] = {
    "listing": ("Google listing", "صفحة Google"),
    "website": ("Website", "الموقع الإلكتروني"),
    "reviews": ("Google reviews", "مراجعات Google"),
    "business": ("The business's details in ALYR", "بيانات المنشأة في ALYR"),
}
# What happens next, for a finding that came from a source ALYR staff recorded by hand (D-169). A
# check-up of such a source only re-reads what was recorded, so no sentence may say "the next
# check-up looks again" or "closes this item": the item closes when ALYR records a new look that
# shows it fixed.
HAND_WHAT_HAPPENS = (
    "Nothing changes by itself. Mark it done after the change is made; this item closes only when "
    "ALYR records a new look that shows it fixed.",
    "لا يتغير شيء من تلقاء نفسه. علّمه منجزاً بعد إجراء التعديل، ولا يُغلق هذا البند إلا حين "
    "تسجّل ALYR نظرة جديدة تُظهر أنه عولج.",
)
HAND_WHAT_HAPPENS_BY_RULE: dict[str, tuple[str, str]] = {
    "review_unanswered": (
        "Nothing is sent for you. Mark it done after the replies are written; this item closes "
        "only when ALYR records a new look that shows them.",
        "لا يُرسل شيء نيابةً عنك. علّمه منجزاً بعد كتابة الردود، ولا يُغلق هذا البند إلا حين "
        "تسجّل ALYR نظرة جديدة تُظهرها.",
    ),
    "rating_low": (
        "Nothing changes by itself. The rating moves only as new reviews come in; ALYR measures it "
        "again each time it records a new look.",
        "لا يتغير شيء من تلقاء نفسه. يتحرك التقييم بوصول مراجعات جديدة، وتقيسه ALYR من جديد كلما "
        "سجّلت نظرة جديدة.",
    ),
}
# Said beside where a fact came from when the source is the fictional sample, or ALYR's own look.
# rule id -> what passing looks like, in a few words: the heading of its column where every place is
# set against every check (spec 065, "Checks per place"). (English, Arabic.)
CHECK_NAMES: dict[str, tuple[str, str]] = {
    "listing_missing": ("On Google Maps", "على خرائط Google"),
    "listing_unclaimed": ("Claimed", "مُوثّقة باسم المنشأة"),
    "hours_missing": ("Hours shown", "ساعات العمل مذكورة"),
    "hours_conflict": ("Hours match", "ساعات العمل متطابقة"),
    "phone_conflict": ("Phone matches", "رقم الهاتف متطابق"),
    "name_conflict": ("Name spelled one way", "الاسم بصيغة واحدة"),
    "category_missing": ("Main category", "التصنيف الرئيسي"),
    "photos_few": ("5 photos or more", "5 صور أو أكثر"),
    "website_location_missing": ("On the website", "مذكور في الموقع الإلكتروني"),
    "whatsapp_link_missing": ("WhatsApp link", "رابط واتساب"),
    "review_unanswered": ("Reviews answered", "الرد على المراجعات"),
    "rating_low": ("Rating 4.0 or more", "التقييم 4.0 أو أكثر"),
}

SAMPLE_NOTE = ("sample data", "بيانات تجريبية")
MANUAL_NOTE = ("recorded by ALYR on {day}", "سجّلته ALYR بتاريخ {day}")
VALUES: dict[str, tuple[str, str]] = {
    "~not_found": ("Not found", "غير موجودة"),
    "~no": ("No", "لا"),
    "~none": ("None", "لا شيء"),
    "~not_listed": ("Not listed", "غير مذكور"),
    "~no_page": ("Listed, with no page of its own", "مذكور، بلا صفحة خاصة به"),
    # Google's text is kept at most 30 days (`retention.py`); what was seen is no longer kept.
    "~removed": ("Removed after 30 days (Google's terms)", "حُذف بعد 30 يومًا (وفق شروط Google)"),
}

# A piece of evidence that found nothing is said as a whole sentence, never as a label followed by
# "None" (QA, Discovery 2.0): (label, marker) -> (English, Arabic).
MISSING: dict[tuple[str, str], tuple[str, str]] = {
    ("website_whatsapp", "~none"): (
        "Your website has no WhatsApp link.", "لا يوجد رابط واتساب في موقعك."),
    ("listing_whatsapp", "~none"): (
        "The listing has no WhatsApp link.", "لا يوجد رابط واتساب على الصفحة."),
    ("listing_hours", "~none"): (
        "The listing shows no opening hours.", "لا تعرض الصفحة ساعات العمل."),
    ("website_hours", "~none"): (
        "Your website shows no opening hours.", "لا يعرض موقعك ساعات العمل."),
    ("listing_phone", "~none"): (
        "The listing shows no phone number.", "لا تعرض الصفحة رقم هاتف."),
    ("website_phone", "~none"): (
        "Your website shows no phone number.", "لا يعرض موقعك رقم هاتف."),
    ("categories", "~none"): (
        "The listing has no main category.", "لا تصنيف رئيسياً على الصفحة."),
    ("listing_status", "~not_found"): (
        "No listing was found for this place.", "لم يُعثر على صفحة لهذا الفرع."),
    ("claimed", "~no"): (
        "The listing is not claimed by the business.", "الصفحة غير موثّقة باسم المنشأة."),
    ("website_location", "~not_listed"): (
        "Your website does not list this place.", "لا يذكر موقعك هذا الفرع."),
    ("website_location", "~no_page"): (
        "Your website lists this place, with no page of its own.",
        "يذكر موقعك هذا الفرع، بلا صفحة خاصة به."),
}
# Any other label with nothing found: a sentence of its own, never "label None".
MISSING_ANY = ("Nothing was found for: {label}.", "لم يُعثر على شيء لـ: {label}.")

# code -> (English, Arabic). `status` is the route's choice (errors.py).
ERRORS: dict[str, tuple[str, str]] = {
    "module_off": (
        "Discovery is not switched on for this business.",
        "ميزة الاكتشاف غير مفعّلة لهذه المنشأة.",
    ),
    "forbidden": (
        "Only the owner or an admin can do this.",
        "المالك أو المدير فقط يستطيع فعل ذلك.",
    ),
    "not_found": ("There is no such item in this business.", "لا يوجد هذا العنصر في هذه المنشأة."),
    "bad_status": (
        "A finding can be set aside, put back on the list or marked done; nothing else.",
        "يمكن تأجيل البند أو إعادته إلى القائمة أو تعليمه منجزاً، ولا شيء غير ذلك.",
    ),
    "run_too_soon": (
        "A check-up was started a moment ago. Try again later.",
        "بدأ فحص قبل لحظات. حاول مرة أخرى لاحقاً.",
    ),
    # Discovery is on but no source is connected (QA): say so, and who sets it up (D-169).
    "no_connection": (
        "No source is connected yet. ALYR sets it up with you.",
        "لا مصدر مربوطاً بعد. تجهّزه ALYR معك.",
    ),
    "no_locations": ("Add at least one place first.", "أضف فرعاً واحداً على الأقل أولاً."),
    "too_many_locations": ("A business can have at most 50 places.", "الحد الأقصى لعدد الفروع 50."),
    "name_required": ("Every place needs a name.", "لكل فرع اسم لا بد منه."),
    "bad_url": (
        "A web address must start with http:// or https://.",
        "يجب أن يبدأ عنوان الموقع بـ http:// أو https://.",
    ),
    "bad_number": (
        "A WhatsApp number must be written as +, the country code and the number.",
        "يُكتب رقم واتساب بعلامة + ثم رمز الدولة ثم الرقم.",
    ),
    "unknown_place": (
        "One of the places is not on this business's list.",
        "أحد الفروع ليس في قائمة هذه المنشأة.",
    ),
    "bad_connector": ("That source is not available.", "هذا المصدر غير متاح."),
    # The sample is a made-up business. A shop that is not a marked demo shop never gets it
    # (D-169): the Home button, the route and the check-up all refuse.
    "sample_not_allowed": (
        "The sample business is only for demo shops. ALYR sets Discovery up with you, "
        "from your own listing and website.",
        "النشاط التوضيحي للمحلات التجريبية فقط. تجهّز ALYR الاكتشاف معك، "
        "من قائمتك وموقعك الفعليين.",
    ),
    # The manual source (D-169): ALYR staff record what they saw and run the check-up.
    "manual_staff_runs": (
        "ALYR runs this check-up after recording a new look at your business.",
        "تُجري ALYR هذا الفحص بعد تسجيل نظرة جديدة على منشأتك.",
    ),
    "nothing_recorded": (
        "Nothing has been recorded for these places yet.",
        "لم يُسجَّل شيء عن هذه الفروع بعد.",
    ),
    "bad_month": (
        "A month is written as year-month, for example 2026-11.",
        "يُكتب الشهر هكذا: السنة-الشهر، مثل 2026-11.",
    ),
    "run_budget_exceeded": (
        "The check-up was stopped because it passed its limit of steps or cost.",
        "أُوقف الفحص لأنه تجاوز حدّه من الخطوات أو الكلفة.",
    ),
    "too_many_findings": (
        "The check-up was stopped because it found more than 200 things.",
        "أُوقف الفحص لأنه وجد أكثر من 200 بند.",
    ),
    "run_interrupted": (
        "The check-up was interrupted before it finished. Start another.",
        "انقطع الفحص قبل أن يكتمل. ابدأ فحصاً آخر.",
    ),
    "connector_unavailable": ("That source is not available.", "هذا المصدر غير متاح."),
    "finding_closed": ("A check-up has already closed this item.", "أغلق فحص سابق هذا البند."),
    "run_in_progress": (
        "A check-up is running. Wait for it to finish, then change the places.",
        "هناك فحص يعمل الآن. انتظر انتهاءه ثم عدّل الفروع.",
    ),
    "run_failed": ("The check-up could not finish. Try again.", "تعذّر إكمال الفحص. حاول مرة أخرى."),
    # Phase 2 (spec 066): proposals, facts, managers, settings.
    "proposal_closed": (
        "This change is closed. Nothing was applied.", "أُغلق هذا التعديل. لم يُطبَّق شيء."),
    # An ask from before v0.3.29 that would change the owner's own website (DECISIONS #8).
    "owner_step": (
        "ALYR does not change your website, so this one is your step. Nothing was changed.",
        "لا تغيّر ALYR موقعك، لذلك هذه خطوة تقوم بها أنت. لم يتغير شيء."),
    "proposal_decided": (
        "This change was already approved, so it cannot be declined.",
        "سبقت الموافقة على هذا التعديل، فلا يمكن رفضه."),
    "proposal_changed": (
        "This change was updated. Reload to see the current one.",
        "تغيّر هذا التعديل. أعد تحميل الصفحة لترى الحالي."),
    "proposal_not_applied": (
        "Only a change that was applied can be undone.", "لا يمكن التراجع إلا عن تعديل طُبّق."),
    "undo_window_over": (
        "The time to undo this change has passed.", "انتهت مهلة التراجع عن هذا التعديل."),
    "undo_not_possible": (
        "This cannot be undone now: it changed again, or the source cannot put it back.",
        "لا يمكن التراجع الآن: تغيّر مرة أخرى، أو لا يستطيع المصدر إرجاعه."),
    "retry_limit": (
        "This change has been tried three times. Decline it, or wait for the next check-up.",
        "جُرّب هذا التعديل ثلاث مرات. ارفضه، أو انتظر الفحص التالي."),
    "needs_fact": (
        "Confirm the real details first. Nothing is proposed until a person has confirmed them.",
        "أكّد التفاصيل الصحيحة أولاً. لا يُقترح شيء قبل أن يؤكدها شخص."),
    "bad_hours": (
        "Hours are written as an opening and a closing time, like 07:00 and 22:00, with the "
        "closing after the opening, for each of the seven days.",
        "تُكتب الساعات بوقت فتح ووقت إغلاق، مثل 07:00 و22:00، ويكون الإغلاق بعد الفتح، "
        "لكل يوم من الأيام السبعة."),
    "bad_phone": (
        "A number is written as +, the country code and the number.",
        "يُكتب الرقم بعلامة + ثم رمز الدولة ثم الرقم."),
    "bad_fact": ("That value is not valid.", "هذه القيمة غير صالحة."),
    "nothing_to_propose": (
        "There is no change ALYR can prepare for this item.",
        "لا يوجد تعديل تستطيع ALYR إعداده لهذا البند."),
    "connector_cannot_write": (
        "This source cannot be changed from here.",
        "لا يمكن تعديل هذا المصدر من هنا."),
    "bad_manager": (
        "Only members of the team with the staff role can manage a place.",
        "يستطيع إدارة الفرع أعضاء الفريق من دور الموظف فقط."),
    "bad_setting": ("That setting is not valid.", "هذا الإعداد غير صالح."),
    "proposal_in_flight": (
        "A change is being applied at this place. Take the place off after that.",
        "يجري تطبيق تعديل في هذا الفرع. احذف الفرع بعد ذلك."),
}

# What each step of a run says in the log: one plain sentence, in English.
_TALLY = "{passed} passed, {failed} found, {unmeasured} not measured."
STEP_SUMMARIES = {
    "run.start": "Started the check-up.",
    "connector.snapshot": "Got {places} from {source}.",
    # A hand-recorded source (D-169): who recorded it and which day, never "got from".
    "connector.snapshot.manual": "Took {places} as recorded by ALYR staff, seen on {day}.",
    "connector.snapshot.manual.missing": "Nothing is recorded yet for {others}.",
    "connector.snapshot.manual.old": "The newest observation is {days} days old.",
    "rules.presence": "Checked the listings: " + _TALLY,
    "rules.reviews": "Checked the reviews: " + _TALLY,
    "rules.website": "Checked the website: " + _TALLY,
    "rules.whatsapp": "Checked the WhatsApp links: " + _TALLY,
    "findings.save": "Saved the list: {new} new, {kept} still there, {closed} closed.",
    "reviews.save": "Saved {n} reviews.",
    "score.compute": "Worked out the score from the parts that were measured.",
    "proposals.build": "Prepared changes for approval: {made} new, {kept} already waiting, "
    "{closed} closed.",
    "proposals.verify": "Looked at applied changes: {confirmed} confirmed, {again} still found.",
}

# Phase 3 (spec 068): the Answers check's refusals and its step sentences.
ERRORS.update(answer_words.ERRORS)
STEP_SUMMARIES.update(answer_words.STEP)
# Discovery 2.0 (workstream F): the Google Places live read.
ERRORS.update(places_words.ERRORS)
STEP_SUMMARIES.update(places_words.STEP)

STATUSES = ("open", "skipped", "owner_done", "verified", "gone")


def pick(pair: tuple[str, str], lang: str) -> str:
    return pair[1] if lang == "ar" else pair[0]


def rule_text(rule_id: str, field: str, lang: str, by_hand: bool = False) -> str:
    """A rule's words in the reader's language. For a finding from a source ALYR staff recorded,
    what happens next is said for that source (`HAND_WHAT_HAPPENS`): nothing there looks again by
    itself."""
    if by_hand and field == "what_happens":
        return pick(HAND_WHAT_HAPPENS_BY_RULE.get(rule_id, HAND_WHAT_HAPPENS), lang)
    return pick(RULE_WORDS[rule_id][field], lang)


def error_text(code: str, lang: str) -> str:
    return pick(ERRORS.get(code, ERRORS["run_failed"]), lang)


def day_list(keys: str, lang: str) -> str:
    """ "sat,sun" as "Sat, Sun" or «سبت، أحد»."""
    names = ("sun", "mon", "tue", "wed", "thu", "fri", "sat")
    parts = [DAY_SHORT[lang][names.index(k)] for k in keys.split(",") if k in names]
    return ("، " if lang == "ar" else ", ").join(parts)


def value_text(value: str, lang: str) -> str:
    if value.startswith("~fp_"):  # the first-party checks' own markers (`words_firstparty.py`)
        from alyr.modules.discovery import words_firstparty

        return words_firstparty.value_text(value, lang) or value
    if value.startswith("~of:"):  # "0 of 12", «0 من 12»
        part, whole = value[len("~of:") :].split(":")
        return f"{part} {'من' if lang == 'ar' else 'of'} {whole}"
    if value.startswith("~days:"):
        return day_list(value[len("~days:") :], lang)
    if value in VALUES:
        return pick(VALUES[value], lang)
    return value


# Evidence that is a phone number: shown as people write it (+974 5555 0112), never as stored.
# The first-party checks name theirs in `words_firstparty.PHONE_LABELS`.
PHONE_LABELS = frozenset({"listing_phone", "website_phone", "expected_whatsapp"})


def _phone_value(label: str, value: str) -> str:
    from alyr.modules.discovery import words_firstparty
    from alyr.modules.discovery.proposal_words import format_number

    if value.startswith("~") or label not in PHONE_LABELS | words_firstparty.PHONE_LABELS:
        return value
    return format_number(value)


def _own(where: str) -> bool:
    """ALYR's own records, pages and calendar: a check-up of a source staff recorded by hand reads
    them too, and nobody looked at a public page for them, so they never carry that look's date."""
    from alyr.modules.discovery import words_firstparty

    return where == "business" or where in words_firstparty.WHERE


def evidence_view(item: dict, lang: str) -> dict:
    """One piece of stored evidence as the reader sees it: `{label, value, where, seen_at}`,
    all plain text."""
    where = pick(WHERE.get(item["where"], (item["where"], item["where"])), lang)
    if item.get("source") == "sample":
        where = f"{where} ({pick(SAMPLE_NOTE, lang)})"
    elif item.get("source") == "google":
        # Read live on Google's public listing: Google's terms ask for "Google Maps" beside it.
        where = f"{where} ({pick(places_words.PLACES_NOTE, lang)})"
    elif item.get("source") == "manual" and not _own(item["where"]):
        # Whose look it was and which day: "Google listing (recorded by ALYR on 20 Nov 2026)".
        where = f"{where} ({pick(MANUAL_NOTE, lang).format(day=date_text(item['seen_at'], lang))})"
    label = pick(LABELS.get(item["label"], (item["label"], item["label"])), lang)
    sentence = ""
    if (item["label"], item["value"]) in MISSING:
        sentence = pick(MISSING[(item["label"], item["value"])], lang)
    elif item["value"] in ("~none", "~not_found"):
        sentence = pick(MISSING_ANY, lang).format(label=label)
    return {
        "label": label,
        "value": _phone_value(item["label"], value_text(item["value"], lang)),
        # A whole sentence when the evidence found nothing; "" otherwise.
        "sentence": sentence,
        "where": where,
        "seen_at": None if item.get("source") == "manual" and _own(item["where"])
        else item["seen_at"],
        # A recorded observation is a day, not a moment (its `seen_at` is noon of that day): the
        # screen shows the day in `where` and never a time of day nobody looked.
        "day_only": item.get("source") == "manual",
    }


def date_text(iso: str, lang: str) -> str:
    """The day of an ISO date or timestamp as the reader writes it: "20 Nov 2026", «20 نوفمبر 2026»;
    Western digits in both."""
    year, number, day = iso[:10].split("-")
    return f"{int(day)} {MONTHS[lang][int(number) - 1]} {year}"


def month_label(month: str, lang: str) -> str:
    year, number = month.split("-")
    return f"{MONTHS[lang][int(number) - 1]} {year}"


def overview_headline(open_count: int, high: int, has_run: bool, lang: str) -> str:
    """One sentence by rule for the home screen."""
    if not has_run:
        return pick(("No check-up has run yet.", "لم يُجرَ أي فحص بعد."), lang)
    if open_count == 0:
        return pick(("Nothing is open on your list.", "لا شيء مفتوح في قائمتك."), lang)
    if lang == "ar":
        text = f"{counted(open_count, THINGS, 'ar')} في قائمتك"
        if high:
            text += f"، منها {counted(high, THINGS, 'ar')} " + agree(
                high, "عالي الأولوية", "عاليا الأولوية", "عالية الأولوية"
            )
        return text + "."
    text = f"{counted(open_count, THINGS, 'en')} on your list"
    if high:
        text += f", {high} of them high priority"
    return text + "."


def report_headline(
    month: str,
    start: int | None,
    end: int | None,
    runs: int,
    fixed: int,
    still_open: int,
    lang: str,
) -> str:
    """The report's one sentence, a template filled with numbers."""
    when = month_label(month, lang)
    if runs == 0:
        return pick((f"No check-up was run in {when}.", f"لم يُجرَ أي فحص في {when}."), lang)
    if lang == "ar":
        if end is None:
            first = f"لم يُقَس شيء في {when}."
        elif start is None or start == end or runs == 1:
            first = f"النتيجة {end} في {when}."
        else:
            verb = "ارتفعت" if end > start else "انخفضت"
            first = f"{verb} النتيجة من {start} إلى {end} في {when}."
        done = (
            "لم يُصلَح شيء بعد"
            if fixed == 0
            else f"{counted(fixed, PROBLEMS, 'ar')} "
            + agree(fixed, "تم إصلاحها", "تم إصلاحهما", "تم إصلاحها")
        )
        left = (
            "ولا شيء مفتوح"
            if still_open == 0
            else f"و{counted(still_open, PROBLEMS, 'ar')} "
            + agree(still_open, "لا تزال مفتوحة", "لا تزالان مفتوحتين", "لا تزال مفتوحة")
        )
        return f"{first} {done}، {left}."
    if end is None:
        first = f"Nothing could be measured in {when}."
    elif start is None or start == end or runs == 1:
        first = f"Score {end} in {when}."
    else:
        first = f"Score {'up' if end > start else 'down'} from {start} to {end} in {when}."
    done = "Nothing fixed yet" if fixed == 0 else f"{counted(fixed, PROBLEMS, 'en')} fixed"
    left = (
        "nothing left open"
        if still_open == 0
        else f"{counted(still_open, PROBLEMS, 'en')} still open"
    )
    return f"{first} {done}, {left}."


def all_texts() -> list[str]:
    """Every string the module can say, for the tests that look for gaps, ellipses and banned
    words."""
    out: list[str] = []
    for words in RULE_WORDS.values():
        for pair in words.values():
            out.extend(pair)
    for table in (LABELS, WHERE, VALUES, ERRORS):
        for pair in table.values():
            out.extend(pair)
    for pair in CHECK_NAMES.values():
        out.extend(pair)
    out.extend(SAMPLE_NOTE)
    out.extend(MANUAL_NOTE)
    out.extend(HAND_WHAT_HAPPENS)
    for pair in HAND_WHAT_HAPPENS_BY_RULE.values():
        out.extend(pair)
    out.extend(STEP_SUMMARIES.values())
    return out
