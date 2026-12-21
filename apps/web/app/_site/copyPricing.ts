// The words of the pricing page (/pricing, /ar/pricing), English and Arabic (ALY-301, reworked
// 21 Dec 2026). The founder decided on 21 Dec 2026 that the page shows no figures: each plan is
// put together with the business and priced in writing, so the page says what a plan holds and
// leads to "Talk to sales". No price, currency, payment provider or payment method appears here;
// the terms (copyLegal.ts, clause 4) and the refund policy hold how a price is set and paid.
//
// What a plan holds comes from the price list (the back office): ALYR Chat, ALYR Bookings and
// ALYR Accounts are chosen; ALYR Agent and ALYR Shelf come with every product (D-123), and so
// does Discovery in the workspace (D-160). ALYR Docs is built and off for shops, so it is not
// offered here (D-039). No setup fee: D-092. The included list follows clause 2.2 of the
// customer agreement draft (PR #47); the weekly report is left out (built, not yet sent). The
// first-month refund and the stop terms follow copyLegal.ts word for word in substance.
// A line may hold a link as [label](address) (Linked.tsx).
//
// The Arabic, below the English, is formal Modern Standard Arabic and a DRAFT for the native
// review (ALY-66); it uses the legal terms of copyLegal.ts.

import type { ContactMessage } from "./Contact";

/** One product in the plan: the name as it is written everywhere, and one line. `page` names a
 * product page to link to; Discovery has none. */
export type PlanItem = { name: string; line: string; page?: "chat" | "bookings" | "accounts" | "agent" | "shelf" };

export type PricingPage = {
  eyebrow: string;
  /** Two lines: the first in ink, the second in Concrete. */
  title: [string, string];
  lead: string;
  /** The page's one action, on its button, in the header and in the closing call. */
  action: string;
  /** The header's button on a phone. */
  short: string;
  /** The message the button fills in (WhatsApp) or the email's subject. */
  message: ContactMessage;
  /** Under the button. */
  note: string;
  plan: {
    /** The plan panel's name and its one line. */
    name: string;
    price: string;
    priceNote: string;
    chooseTitle: string;
    choose: PlanItem[];
    includedTitle: string;
    included: PlanItem[];
    /** The panel's list name for screen readers. */
    label: string;
  };
  includes: { title: string; items: string[] };
  steps: { title: string; items: { name: string; body: string }[] };
  refund: { title: string; body: string; link: string };
  questions: { title: string; items: { q: string; a: string }[] };
  /** The closing call at the foot of the page. */
  final: { title: string; body: string };
  /** One small line at the end: who sells ALYR, and the documents that apply. */
  seller: string;
};

// =================================================================== ENGLISH

export const pricingEn: PricingPage = {
  eyebrow: "Pricing",
  title: ["One plan,", "shaped around your business."],
  lead: "Choose the products your business needs. We set them up with you, and you get your price in writing before you pay anything.",
  action: "Talk to sales",
  short: "Sales",
  message: {
    prefill: "Hello ALYR, I'd like a plan and a price for my business.",
    subject: "A plan and a price for my business",
  },
  note: "A person from ALYR replies. A message commits you to nothing.",
  plan: {
    name: "The ALYR plan",
    price: "Priced for your business",
    priceNote: "Month\u00a0to\u00a0month · No\u00a0setup\u00a0fee · No\u00a0commission",
    chooseTitle: "Choose what you need",
    choose: [
      { name: "ALYR Chat", line: "Orders and questions from WhatsApp, in one team inbox.", page: "chat" },
      { name: "ALYR Bookings", line: "Appointments from the chat, with a reminder before each.", page: "bookings" },
      { name: "ALYR Accounts", line: "Who owes you, for how long, and reminders when you press Send.", page: "accounts" },
    ],
    includedTitle: "Included with every plan",
    included: [
      { name: "ALYR Agent", line: "What needs you today, and your week in numbers.", page: "agent" },
      { name: "ALYR Shelf", line: "Your items with prices, sizes and stock.", page: "shelf" },
      { name: "Discovery", line: "How customers find you, checked, and what to fix next." },
    ],
    label: "What a plan holds",
  },
  includes: {
    title: "Every plan includes",
    items: [
      "Setup with you: your menu, services, prices and opening hours loaded for you",
      "Every update, with nothing to install",
      "Sign-ins for your whole team",
      "Arabic and English, for you and for your customers",
      "A person from ALYR who answers your messages",
      "Changes to your menu, prices and hours whenever you ask",
      "Your own order or booking page, with a QR card for your counter",
      "A monthly review: what changed, and three things to do next",
    ],
  },
  steps: {
    title: "How it works",
    items: [
      { name: "Talk to sales", body: "Tell us what you sell, how customers reach you and what takes your time." },
      { name: "The check-up", body: "We look at how customers find you and how orders, bookings and credit are kept today." },
      { name: "Your plan, in writing", body: "The products, your price and one result we agree to reach together." },
      { name: "Go live", body: "You pay nothing until you go live. After that, month to month." },
    ],
  },
  refund: {
    title: "Your first month back if the result is missed",
    body: "Before we start, we agree one result with you in writing, for example a number of orders or bookings taken through the chat. It is counted in your workspace over the 30 days after you go live. If the result is missed, your first month is refunded in full.",
    link: "Read the refund policy",
  },
  questions: {
    title: "Questions about the plan",
    items: [
      { q: "How much does ALYR cost?", a: "It depends on the products your business uses. Talk to sales, and you get your price in writing before you pay anything." },
      { q: "Is there a setup fee?", a: "No. Setting up with you is part of the plan." },
      { q: "Do you take a commission?", a: "No. ALYR takes no commission on your orders, bookings or payments." },
      { q: "Is there a long contract?", a: "No. The plan runs month to month. You can stop at the end of any month by telling us at least 7 days before it ends; in your first month, up to its last day." },
      { q: "Who pays for WhatsApp messages?", a: "Meta decides which messages carry a fee and bills them to your business at its own rates. ALYR adds nothing to them." },
      { q: "Can my price change?", a: "Only with at least 30 days' notice in writing, and you can stop before a new price applies." },
    ],
  },
  final: {
    title: "Talk to sales.",
    body: "Tell us about your business, and we come back with a plan and a price in writing.",
  },
  seller: "ALYR is run by alyr software W.L.L., commercial registration 255539, Doha, Qatar. The [terms of service](/terms), the [refund policy](/refund) and the [privacy policy](/privacy) apply.",
};

// =================================================================== ARABIC
// FORMAL MODERN STANDARD ARABIC, A DRAFT FOR THE NATIVE REVIEW (ALY-66). Same sections, rows
// and links as the English above; edit them together.

export const pricingAr: PricingPage = {
  eyebrow: "الأسعار",
  title: ["خطة واحدة،", "تُصمَّم حول نشاطك."],
  lead: "اختر المنتجات التي يحتاجها نشاطك. نجهّزها معك، ويصلك سعرك مكتوباً قبل أن تدفع أي مبلغ.",
  action: "تواصل مع المبيعات",
  short: "المبيعات",
  message: {
    prefill: "مرحباً ALYR، أريد خطة وسعراً لنشاطي.",
    subject: "خطة وسعر لنشاطي",
  },
  note: "يردّ عليك شخص من ALYR. ولا تُلزمك الرسالة بشيء.",
  plan: {
    name: "خطة ALYR",
    price: "سعر يناسب نشاطك",
    priceNote: "اشتراك\u00a0شهري · بلا\u00a0رسوم\u00a0تجهيز · بلا\u00a0عمولة",
    chooseTitle: "اختر ما تحتاجه",
    choose: [
      { name: "ALYR Chat", line: "الطلبات والأسئلة من واتساب، في صندوق واحد لفريقك.", page: "chat" },
      { name: "ALYR Bookings", line: "مواعيد من المحادثة، مع تذكير قبل كل موعد.", page: "bookings" },
      { name: "ALYR Accounts", line: "من عليه مستحقات لك ومنذ متى، وتذكيرات تُرسل حين تضغط «إرسال».", page: "accounts" },
    ],
    includedTitle: "مشمول في كل خطة",
    included: [
      { name: "ALYR Agent", line: "ما يحتاجك اليوم، وأسبوعك بالأرقام.", page: "agent" },
      { name: "ALYR Shelf", line: "أصنافك بأسعارها ومقاساتها ومخزونها.", page: "shelf" },
      { name: "الاكتشاف", line: "فحص لطريقة وصول العملاء إليك، وما يجب إصلاحه بعد ذلك." },
    ],
    label: "ما تشمله الخطة",
  },
  includes: {
    title: "تشمل كل خطة",
    items: [
      "التجهيز معك: نُدخل قائمتك وخدماتك وأسعارك وساعات عملك",
      "كل التحديثات، وبلا تثبيت",
      "حسابات دخول لفريقك كله",
      "العربية والإنجليزية، لك ولعملائك",
      "شخص من ALYR يردّ على رسائلك",
      "تعديل قائمتك وأسعارك وساعات عملك متى طلبت",
      "صفحة طلب أو حجز خاصة بك، مع بطاقة QR عند الكاونتر",
      "مراجعة شهرية: ما الذي تغيّر، وثلاث خطوات تالية",
    ],
  },
  steps: {
    title: "كيف نبدأ",
    items: [
      { name: "تواصل مع المبيعات", body: "أخبرنا بما تبيعه، وكيف يصل إليك العملاء، وما الذي يأخذ وقتك." },
      { name: "الفحص", body: "ننظر في طريقة وصول العملاء إليك، وكيف تُدار الطلبات والحجوزات والحسابات الآجلة اليوم." },
      { name: "خطتك، مكتوبة", body: "المنتجات، وسعرك، ونتيجة واحدة نتفق على تحقيقها معاً." },
      { name: "بدء التشغيل", body: "لا تدفع شيئاً قبل بدء التشغيل. وبعده، اشتراك شهري." },
    ],
  },
  refund: {
    title: "يُسترد شهرك الأول إن لم تتحقق النتيجة",
    body: "قبل أن نبدأ، نتفق معك كتابةً على نتيجة واحدة، مثل عدد الطلبات أو الحجوزات التي تصلك عبر المحادثة. وتُحتسب في مساحة عملك خلال الـ 30 يوماً التي تلي بدء التشغيل. وإن لم تتحقق النتيجة، يُسترد اشتراك شهرك الأول كاملاً.",
    link: "اقرأ سياسة الاسترداد",
  },
  questions: {
    title: "أسئلة عن الخطة",
    items: [
      { q: "كم تكلّف ALYR؟", a: "يعتمد ذلك على المنتجات التي يستخدمها نشاطك. تواصل مع المبيعات، ويصلك سعرك مكتوباً قبل أن تدفع أي مبلغ." },
      { q: "هل توجد رسوم تجهيز؟", a: "لا. التجهيز معك جزء من الخطة." },
      { q: "هل تأخذون عمولة؟", a: "لا. ALYR لا تأخذ أي نسبة من طلباتك أو حجوزاتك أو مدفوعاتك." },
      { q: "هل يوجد عقد طويل؟", a: "لا. الخطة اشتراك شهري. يمكنك الإيقاف في نهاية أي شهر بإبلاغنا قبل انتهائه بـ 7 أيام على الأقل، وفي شهرك الأول حتى آخر يوم فيه." },
      { q: "من يدفع رسوم رسائل واتساب؟", a: "تحدد Meta الرسائل التي تترتب عليها رسوم، وتحتسبها على نشاطك بأسعارها. ولا تضيف ALYR عليها شيئاً." },
      { q: "هل يمكن أن يتغير سعري؟", a: "فقط بإشعارك كتابةً قبل 30 يوماً على الأقل، ولك أن تتوقف قبل سريان السعر الجديد." },
    ],
  },
  final: {
    title: "تواصل مع المبيعات.",
    body: "أخبرنا عن نشاطك، ونعود إليك بخطة وسعر مكتوبين.",
  },
  seller: "تدير ALYR شركةُ alyr software ذ.م.م. (الير للبرمجيات)، سجل تجاري رقم 255539، الدوحة، قطر. وتسري [شروط الخدمة](/ar/terms) و[سياسة الاسترداد](/ar/refund) و[سياسة الخصوصية](/ar/privacy).",
};
