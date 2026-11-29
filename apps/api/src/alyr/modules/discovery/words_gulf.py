"""The words of the Gulf checks (`gulf.py`), in English and Arabic, in the shape of
`words_firstparty.py`: each rule's title, rule, why, what happens and what is needed; the labels,
places and values of its evidence; a sentence per check; and what the owner's forms answer.

`engine.py` puts them into `words.py`'s tables through `merge_into`; `words_firstparty.value_text`
words the markers through `value_text` here. This file imports neither at import time.

The voice is the Agent's: it compares and shows the rule, and nothing here implies anything else
does. ALYR cannot see a delivery app: every sentence about one says what the owner recorded and on
which day. No app is named beyond its plain name. The Arabic is a draft for the native reviewer
(ALY-66), whole per sentence, Western digits.
"""

from datetime import date

from alyr.modules.agent.words import MONTHS

# rule id -> (title, rule, why, what_happens, what_is_needed), each (English, Arabic).
RULE_WORDS: dict[str, dict[str, tuple[str, str]]] = {
    "app_hours": {
        "title": (
            "A delivery app shows other hours than the ones you confirmed",
            "تطبيق توصيل يُظهر ساعات غير التي أكدتها",
        ),
        "rule": (
            "the hours you recorded from a delivery app in the last 30 days are not the hours "
            "you confirmed in ALYR, or your Google listing shows other hours than both",
            "الساعات التي سجّلتها من تطبيق توصيل خلال آخر 30 يوماً ليست التي أكدتها في ALYR، أو "
            "تُظهر صفحتك على Google ساعات غيرهما",
        ),
        "why": (
            "A customer who opens the app sees closed while the kitchen is open, or orders when "
            "nobody is there to prepare it.",
            "العميل الذي يفتح التطبيق يرى أنكم مغلقون والمطبخ يعمل، أو يطلب في وقت لا أحد فيه "
            "ليجهّز الطلب.",
        ),
        "what_happens": (
            "Nothing changes by itself. ALYR cannot see or change a delivery app: it compares the "
            "hours you recorded, with the day you looked.",
            "لا يتغير شيء من تلقاء نفسه. لا ترى ALYR تطبيقات التوصيل ولا تغيّر فيها شيئاً: تقارن "
            "الساعات التي سجّلتها أنت، مع اليوم الذي نظرت فيه.",
        ),
        "what_is_needed": (
            "Type the hours shown here where they differ, then record the app's hours again in "
            "Set up. The next check-up compares them.",
            "اكتب الساعات المذكورة هنا حيث تختلف، ثم سجّل ساعات التطبيق من جديد في الإعداد. "
            "يقارنها الفحص التالي.",
        ),
    },
    "season_hours": {
        "title": (
            "The listing does not show the hours in force now",
            "صفحة Google لا تُظهر الساعات المعمول بها الآن",
        ),
        "rule": (
            "while a season lasts, the listing shows other hours than the ones confirmed for it; "
            "before and after it, other hours than the usual ones",
            "خلال الموسم تُظهر صفحة Google ساعات غير التي أُكدت له، وقبله وبعده ساعات غير "
            "الساعات المعتادة",
        ),
        "why": (
            "Customers look up the hours most when they change. A listing with the wrong ones "
            "sends them to a closed door, or keeps them away from an open one.",
            "أكثر ما يبحث العملاء عن الساعات حين تتغير. والصفحة التي تُظهر ساعات خاطئة ترسلهم "
            "إلى باب مغلق، أو تُبعدهم عن باب مفتوح.",
        ),
        "what_happens": (
            "Nothing changes by itself. The season's dates come from ALYR's calendar, which ALYR "
            "staff keep from what is officially announced.",
            "لا يتغير شيء من تلقاء نفسه. تأتي تواريخ الموسم من تقويم ALYR الذي يحتفظ به فريق ALYR "
            "مما يُعلن رسمياً.",
        ),
        "what_is_needed": (
            "Type the hours shown here on your listing. If you already set them on Google as "
            "special hours, set this item aside.",
            "اكتب الساعات المذكورة هنا على صفحتك. وإن كنت قد ضبطتها على Google ساعاتٍ خاصة فضع "
            "هذا البند جانباً.",
        ),
    },
}
LABELS: dict[str, tuple[str, str]] = {
    "fp_app_shown": ("Hours on the delivery app", "الساعات على تطبيق التوصيل"),
    "fp_hours_to_type": ("The hours to type", "الساعات التي تُكتب"),
    "fp_season_now": ("Hours in force now", "الساعات المعمول بها الآن"),
}
WHERE: dict[str, tuple[str, str]] = {
    "owner_recorded": ("What you recorded", "ما سجّلته أنت"),
}
CHECK_NAMES: dict[str, tuple[str, str]] = {
    "app_hours": ("Delivery-app hours", "ساعات تطبيقات التوصيل"),
    "season_hours": ("Hours in season", "الساعات في الموسم"),
}
APP_NAMES: dict[str, tuple[str, str]] = {
    "talabat": ("Talabat", "Talabat"),
    "snoonu": ("Snoonu", "Snoonu"),
    "keeta": ("Keeta", "Keeta"),
    "other": ("Another delivery app", "تطبيق توصيل آخر"),
}
# An app inside a sentence, where a Latin name is isolated in Arabic.
APP_IN_SENTENCE: dict[str, tuple[str, str]] = APP_NAMES | {
    "other": ("the other delivery app", "تطبيق التوصيل الآخر"),
}
NOW_NAMES: dict[str, tuple[str, str]] = {
    "ramadan": ("Ramadan hours", "ساعات رمضان"),
    "eid_al_fitr": ("Eid al-Fitr hours", "ساعات عيد الفطر"),
    "eid_al_adha": ("Eid al-Adha hours", "ساعات عيد الأضحى"),
    "national_day": ("Qatar National Day hours", "ساعات اليوم الوطني لقطر"),
    "usual": ("Usual hours", "الساعات المعتادة"),
}
APP_VALUE = (
    "{app}: {hours}. You recorded this on {day}.",
    "{app}: {hours}. سجّلت هذا في {day}.",
)
RECORDED_ON = ("You recorded this on {day}.", "سجّلت هذا في {day}.")
NOT_USED = ("You recorded that this place does not use it.", "سجّلت أن هذا الفرع لا يستخدمه.")
SAME_HOURS = ("Same as usual.", "كالمعتاد.")

# ── a sentence per check ────────────────────────────────────────────────────────────────────

NOT_MEASURED = ("{subject}: Not measured.", "{subject}: لم يُقَس.")
NOT_MEASURED_WHY = ("{subject}: Not measured: {why}.", "{subject}: لم يُقَس: {why}.")
SUBJECTS: dict[str, tuple[str, str]] = {
    "app_hours": (
        "The delivery-app hours you recorded", "ساعات تطبيقات التوصيل التي سجّلتها"),
    "season_hours": (
        "Your listed hours against the hours in force", "ساعاتك المنشورة مقارنةً بالمعمول بها"),
}
WHY: dict[str, tuple[str, str]] = {
    "old": ("recorded over 30 days ago", "سُجّلت قبل أكثر من 30 يوماً"),
    "none_recorded": ("none recorded for this place", "لم يُسجَّل شيء لهذا الفرع"),
    "hours_not_confirmed": (
        "your opening hours are not confirmed yet", "لم تُؤكَّد ساعات عملك بعد"),
    "other_season": (
        "recorded while other hours were in force", "سُجّلت حين كانت ساعات أخرى معمولاً بها"),
    "season_unknown": (
        "the season's official dates are not on ALYR's calendar yet",
        "تواريخ الموسم الرسمية ليست في تقويم ALYR بعد"),
    "no_season_hours": ("no season hours are confirmed", "لم تُؤكَّد ساعات لأي موسم"),
    "special_days": (
        "Google's weekly hours do not show special days",
        "ساعات Google الأسبوعية لا تُظهر الأيام الخاصة"),
}
PASSES: dict[str, tuple[str, str]] = {
    "app_hours": (
        "The delivery-app hours you recorded are the hours you confirmed.",
        "ساعات تطبيقات التوصيل التي سجّلتها هي الساعات التي أكدتها.",
    ),
    "season_hours": (
        "Your Google listing shows the hours in force now.",
        "صفحتك على Google تُظهر الساعات المعمول بها الآن.",
    ),
}
DIFFERS: dict[str, tuple[str, str]] = {
    "app_hours": (
        "The delivery-app hours you recorded are not the hours you confirmed.",
        "ساعات تطبيقات التوصيل التي سجّلتها ليست الساعات التي أكدتها.",
    ),
    "season_hours": (
        "Your Google listing does not show the hours in force now.",
        "صفحتك على Google لا تُظهر الساعات المعمول بها الآن.",
    ),
}
APP_DIFFERS = (
    "{app} shows {shown} (you recorded this on {day}), not the hours you confirmed. Type these on "
    "{app}: {right}.",
    "يُظهر {app} ({shown}، سجّلت هذا في {day}) ساعات غير التي أكدتها. اكتب هذه على {app}: {right}.",
)
LISTING_DIFFERS = (
    "Your Google listing shows {shown}, not the hours you confirmed. Type these there: {right}.",
    "تُظهر صفحتك على Google ({shown}) ساعات غير التي أكدتها. اكتب هذه عليها: {right}.",
)
SEASON_DIFFERS = (
    "Your Google listing shows {shown}. The hours in force now ({season}): {right}.",
    "تُظهر صفحتك على Google ({shown}). الساعات المعمول بها الآن ({season}): {right}.",
)

ERRORS: dict[str, tuple[str, str]] = {
    "bad_week": (
        "Write an opening and a closing time, like 18:00 and 02:00, or closed, for each of the "
        "seven days, with at least one day open.",
        "اكتب وقت فتح ووقت إغلاق، مثل 18:00 و02:00، أو مغلق، لكل يوم من الأيام السبعة، مع يوم "
        "واحد مفتوح على الأقل.",
    ),
    "bad_days": (
        "Write the hours of the season's own days, or closed, and no other day.",
        "اكتب ساعات أيام الموسم نفسها، أو مغلق، دون غيرها من الأيام.",
    ),
    "bad_app": ("That app is not in the list.", "هذا التطبيق ليس في القائمة."),
    "bad_looked_on": (
        "Give the day you looked: today or a day in the last 30.",
        "اذكر اليوم الذي نظرت فيه: اليوم أو يوماً من آخر 30 يوماً.",
    ),
    "app_not_recorded": (
        "Nothing is recorded for that app at this place.",
        "لا شيء مسجَّل لهذا التطبيق في هذا الفرع.",
    ),
    "season_not_open": (
        "ALYR is not asking about that season now.", "لا تسأل ALYR عن هذا الموسم الآن."),
    "bad_last_day": (
        "Give the last day of these hours: from the first day of the Eid, at most 14 days.",
        "اذكر آخر يوم لهذه الساعات: من أول أيام العيد، وبحد أقصى 14 يوماً.",
    ),
}

_ISOLATE = ("⁨", "⁩")


def _pick(pair: tuple[str, str], lang: str) -> str:
    return pair[1] if lang == "ar" else pair[0]


def _iso(text: str, lang: str) -> str:
    return f"{_ISOLATE[0]}{text}{_ISOLATE[1]}" if lang == "ar" else text


def day_text(iso: str, lang: str) -> str:
    """ "20 Nov 2026", «20 نوفمبر 2026»; Western digits."""
    day = date.fromisoformat(iso)
    return f"{day.day} {MONTHS[lang][day.month - 1]} {day.year}"


def app_name(app: str, lang: str) -> str:
    return _pick(APP_NAMES[app], lang)


def _app(app: str, lang: str) -> str:
    name = _pick(APP_IN_SENTENCE[app], lang)
    return name if app == "other" else _iso(name, lang)


def hours_text(packed: str, lang: str) -> str:
    """A packed week (`gulf.pack`) as one line: "Sat to Thu 10:00 to 23:00; Fri closed"."""
    from alyr.modules.discovery import gulf, proposal_words

    hours = gulf.unpack(packed)
    if len(hours) == len(gulf.WEEK):
        return proposal_words.hours_text(hours, lang)
    # A few special days: each said by itself, from the first of the run (Thu, Fri, Sat), and the
    # days it is not about are not called closed.
    week = list(gulf.WEEK)
    start = next((i for i, d in enumerate(week) if d in hours and week[i - 1] not in hours), 0)
    names = proposal_words.DAY_LONG_AR if lang == "ar" else proposal_words.DAY_SHORT_EN
    parts = [f"{names[week.index(d)]} {proposal_words._span(hours[d], lang)}"
             for d in week[start:] + week[:start] if d in hours]
    return ("؛ " if lang == "ar" else "; ").join(parts)


def value_text(value: str, lang: str) -> str | None:
    """A Gulf marker in the reader's language, or None when `value` is not one."""
    if value.startswith("~fp_week:"):
        return hours_text(value[len("~fp_week:"):], lang)
    if value.startswith("~fp_app:"):
        app, day, packed = value[len("~fp_app:"):].split(":", 2)
        return _pick(APP_VALUE, lang).format(
            app=app_name(app, lang), hours=hours_text(packed, lang), day=day_text(day, lang))
    if value.startswith("~fp_now:"):
        return _pick(NOW_NAMES[value[len("~fp_now:"):]], lang)
    return None


def recorded_on(day: str, lang: str) -> str:
    return _pick(RECORDED_ON, lang).format(day=day_text(day, lang))


def _quoted(evidence: list[dict], label: str) -> list[str]:
    return [e["value"] for e in evidence if e.get("label") == label
            and isinstance(e.get("value"), str) and e["value"] != "~removed"]


def _week(evidence: list[dict], label: str) -> str | None:
    found = next((v for v in _quoted(evidence, label) if v.startswith("~fp_week:")), None)
    return found[len("~fp_week:"):] if found else None


def _app_sentence(evidence: list[dict], lang: str) -> str | None:
    from alyr.modules.discovery import gulf

    right = _week(evidence, "fp_hours_to_type")
    if right is None:
        return None
    hours = hours_text(right, lang)
    said = []
    for value in _quoted(evidence, "fp_app_shown"):
        app, day, packed = value[len("~fp_app:"):].split(":", 2)
        wanted = gulf.unpack(right)
        if gulf.differ(gulf.unpack(packed), wanted, frozenset(wanted)):
            said.append(_pick(APP_DIFFERS, lang).format(
                app=_app(app, lang), shown=hours_text(packed, lang), day=day_text(day, lang),
                right=hours))
    listing = _week(evidence, "listing_hours")
    if listing is not None:
        said.append(_pick(LISTING_DIFFERS, lang).format(
            shown=hours_text(listing, lang), right=hours))
    text = " ".join(said)
    return text[:1].upper() + text[1:] if text else None


def _season_sentence(evidence: list[dict], lang: str) -> str | None:
    right, listing = _week(evidence, "fp_hours_to_type"), _week(evidence, "listing_hours")
    now = next(iter(_quoted(evidence, "fp_season_now")), "")
    if right is None or listing is None or not now.startswith("~fp_now:"):
        return None
    return _pick(SEASON_DIFFERS, lang).format(
        shown=hours_text(listing, lang), season=value_text(now, lang),
        right=hours_text(right, lang))


_SENTENCES = {"app_hours": _app_sentence, "season_hours": _season_sentence}


def check_sentence(
    rule_id: str, state: str, evidence: list[dict] | None, lang: str, why: str | None = None
) -> str | None:
    """What a Gulf check looked at and what it showed. `why` is the reason a check could not tell
    (kept with the run): "Not measured: recorded over 30 days ago."."""
    if state == "pass":
        return _pick(PASSES[rule_id], lang)
    if state == "fail":
        try:
            found = _SENTENCES[rule_id](list(evidence or []), lang)
        except (ValueError, IndexError, KeyError, TypeError):
            found = None  # evidence in a shape this code does not know: the plain sentence
        return found or _pick(DIFFERS[rule_id], lang)
    if state != "not_measured":
        return None
    subject = _pick(SUBJECTS[rule_id], lang)
    if why in WHY:
        return _pick(NOT_MEASURED_WHY, lang).format(subject=subject, why=_pick(WHY[why], lang))
    return _pick(NOT_MEASURED, lang).format(subject=subject)


def merge_into(words) -> None:
    """Put this file's words into `words.py`'s tables (called once, by the engine)."""
    for table in ("RULE_WORDS", "LABELS", "WHERE", "CHECK_NAMES", "ERRORS"):
        getattr(words, table).update(globals()[table])


def all_texts() -> list[str]:
    """Every string this file can say, for the tests that look for gaps, ellipses and banned
    words."""
    out: list[str] = []
    for fields in RULE_WORDS.values():
        for pair in fields.values():
            out.extend(pair)
    for table in (LABELS, WHERE, CHECK_NAMES, APP_NAMES, APP_IN_SENTENCE, NOW_NAMES, SUBJECTS,
                  WHY, PASSES, DIFFERS, ERRORS):
        for pair in table.values():
            out.extend(pair)
    for pair in (APP_VALUE, RECORDED_ON, NOT_USED, SAME_HOURS, NOT_MEASURED, NOT_MEASURED_WHY,
                 APP_DIFFERS, LISTING_DIFFERS, SEASON_DIFFERS):
        out.extend(pair)
    return out
