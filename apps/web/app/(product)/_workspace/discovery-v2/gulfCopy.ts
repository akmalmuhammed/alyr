// The words of the Gulf forms on Set up (plan item 1.5), in English and Arabic: the hours shown on
// delivery apps, which the owner types, and the hours of a season. Components hold no text. ALYR opens
// none of those apps and says so. No first person and no AI words; Western digits. The Arabic is a
// careful draft for the native reviewer (ALY-66).

import { counted, isolate, type Noun } from "../../../_ui/format.ts";
import type { DayKey } from "../discoveryApi.ts";
import { keep, type D2Lang } from "./copy.ts";

const ar = (text: string) => isolate(keep(text));
const DAY: Noun = { en: ["day", "days"], ar: ["يوم واحد", "يومين", "أيام", "يوماً"] };

export type GulfCopy = {
  seasonTitle: string; seasonSub: string; same: string; change: string; changeAgain: string; saving: string;
  seasonSave: string; seasonSaved: string; lastDay: string; lastDayHint: string; asked: string; answered: string;
  appsTitle: string; appsSub: (days: number) => string; needHours: string; record: string; recordAgain: string; remove: string;
  notRecorded: string; old: (days: number) => string; lookedOn: string; saveApp: (app: string) => string; appSaved: string; appRemoved: string;
  about: (action: string, app: string) => string;
  weekLabel: string; dayLabel: string; daysLabel: string; weekHint: string; spread: (day: string) => string; closed: string;
  opensOn: (day: string) => string; closesOn: (day: string) => string; cancel: string; badTime: string; sameTime: string; allClosed: string; failed: string;
  days: Record<DayKey, string>;
};

export const TG: Record<D2Lang, GulfCopy> = {
  en: {
    seasonTitle: "Your hours in the season",
    seasonSub: "Write the hours down only if they change. ALYR compares your listing with them while the season lasts, and with your usual hours before and after it. Nothing is changed for you.",
    same: "Same as usual", change: "Write the hours", changeAgain: "Change the hours", saving: "Saving",
    seasonSave: "Confirm these hours", seasonSaved: "Confirmed.",
    lastDay: "Last day of these hours", lastDayHint: "They start on the first day announced.",
    asked: "Waiting for you", answered: "Confirmed",
    appsTitle: "Hours on delivery apps",
    appsSub: (days) => `Look at each app you use and type the hours it shows. ALYR does not open these apps: it compares what you type with the hours you confirmed. After ${counted(days, DAY, "en")}, look again.`,
    needHours: "Confirm the opening hours of this place first, so there is something to compare with.",
    record: "Type the hours", recordAgain: "Type them again", remove: "Not used any more",
    notRecorded: "Nothing recorded", old: (days) => `Recorded over ${counted(days, DAY, "en")} ago: not compared`,
    lookedOn: "The day you looked", saveApp: (app) => `Save the hours on ${app}`, appSaved: "Saved. The next check compares them.", appRemoved: "Taken off.",
    about: (action, app) => `${action}: ${app}`,
    weekLabel: "Hours of the week", dayLabel: "Hours of the day", daysLabel: "Hours of these days", weekHint: "24-hour times, like 10:00 and 23:00. A closing time after midnight is fine, like 02:00.",
    spread: (day) => `Use ${day}'s hours on every day`, closed: "Closed",
    opensOn: (day) => `${day}, opens`, closesOn: (day) => `${day}, closes`, cancel: "Cancel",
    badTime: "Write both times, like 10:00 and 23:00.", sameTime: "The two times are the same.", allClosed: "At least one day is open.", failed: "It was not saved. Try again.",
    days: { sat: "Saturday", sun: "Sunday", mon: "Monday", tue: "Tuesday", wed: "Wednesday", thu: "Thursday", fri: "Friday" },
  },
  ar: {
    seasonTitle: "ساعاتك في الموسم",
    seasonSub: "اكتب الساعات فقط إن كانت ستتغير. تقارن ALYR صفحتك بها خلال الموسم، وبساعاتك المعتادة قبله وبعده. ولا يتغير شيء نيابةً عنك.",
    same: "كالمعتاد", change: "اكتب الساعات", changeAgain: "غيّر الساعات", saving: "جارٍ الحفظ",
    seasonSave: "أكّد هذه الساعات", seasonSaved: "تأكّدت.",
    lastDay: "آخر يوم لهذه الساعات", lastDayHint: "تبدأ من أول يوم مُعلن.",
    asked: "بانتظارك", answered: "مؤكَّدة",
    appsTitle: "الساعات على تطبيقات التوصيل",
    appsSub: (days) => `انظر في كل تطبيق تستخدمه واكتب الساعات التي يُظهرها. لا تفتح ALYR هذه التطبيقات: تقارن ما تكتبه بالساعات التي أكدتها. بعد ${counted(days, DAY, "ar")} انظر من جديد.`,
    needHours: "أكّد ساعات عمل هذا الفرع أولاً ليكون هناك ما يُقارن به.",
    record: "اكتب الساعات", recordAgain: "اكتبها من جديد", remove: "لم يعد مستخدماً",
    notRecorded: "لا شيء مسجَّل", old: (days) => `سُجّلت قبل أكثر من ${counted(days, DAY, "ar")}: لا تُقارن`,
    lookedOn: "اليوم الذي نظرت فيه", saveApp: (app) => `احفظ الساعات على ${ar(app)}`, appSaved: "حُفظت. يقارنها الفحص التالي.", appRemoved: "أُزيل.",
    about: (action, app) => `${action}: ${ar(app)}`,
    weekLabel: "ساعات الأسبوع", dayLabel: "ساعات اليوم", daysLabel: "ساعات هذه الأيام", weekHint: "أوقات بنظام 24 ساعة، مثل 10:00 و23:00. ويصح أن يكون الإغلاق بعد منتصف الليل، مثل 02:00.",
    spread: (day) => `استخدم ساعات ${day} لكل الأيام`, closed: "مغلق",
    opensOn: (day) => `${day}، يفتح`, closesOn: (day) => `${day}، يغلق`, cancel: "إلغاء",
    badTime: "اكتب الوقتين، مثل 10:00 و23:00.", sameTime: "الوقتان متطابقان.", allClosed: "يوم واحد على الأقل مفتوح.", failed: "لم يُحفظ. حاول مرة أخرى.",
    days: { sat: "السبت", sun: "الأحد", mon: "الاثنين", tue: "الثلاثاء", wed: "الأربعاء", thu: "الخميس", fri: "الجمعة" },
  },
};
