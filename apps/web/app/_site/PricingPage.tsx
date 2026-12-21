import { Shell } from "./Shell";
import { ContactButton } from "./Contact";
import { copy, type Locale } from "./copy";
import type { PlanItem } from "./copyPricing";
import { Icon } from "./brand";
import { linked } from "./Linked";
import { PATHS, productPath } from "./site";
import { rich } from "./Text";
import "./legal.css";

// The pricing page (ALY-301; reworked on the founder's word of 21 Dec 2026): what a plan holds
// and how it starts, with no figures, leading to "Talk to sales". Every word is in
// copyPricing.ts. The opening's button is the page's one Volt button, so the header's is its
// outlined twin (Shell's `data-hero`); the closing call says the same action.

function Item({ item, locale }: { item: PlanItem; locale: Locale }) {
  const name = <bdi>{item.name}</bdi>;
  return (
    <li className="prc-item">
      {item.page ? (
        <a className="prc-name" href={productPath(item.page, locale)}>
          {name}
          <Icon name="arrow-right" className="ico ico-flip" />
        </a>
      ) : (
        <span className="prc-name">{name}</span>
      )}
      <span className="prc-line">{item.line}</span>
    </li>
  );
}

export function PricingPage({ locale }: { locale: Locale }) {
  const t = copy[locale];
  const v = t.pricing;
  return (
    <Shell
      locale={locale}
      page="pricing"
      cta={{ title: v.final.title, body: v.final.body, action: v.action, short: v.short, message: v.message }}
    >
      <article className="co prc" aria-labelledby="prc-title">
        <div className="wrap">
          <header className="prc-head">
            <p className="co-eyebrow">{v.eyebrow}</p>
            <h1 className="co-title prc-title" id="prc-title">
              <span>{v.title[0]}</span> <span className="prc-title-2">{v.title[1]}</span>
            </h1>
            <p className="co-lead prc-lead">{v.lead}</p>
            <div className="prc-actions" data-hero-cta>
              <ContactButton locale={locale} label={v.action} message={v.message} />
              <p className="prc-note">{v.note}</p>
            </div>
          </header>

          <section className="prc-plan" aria-label={v.plan.label}>
            <div className="prc-plan-top">
              <p className="prc-plan-name">{v.plan.name}</p>
              <p className="prc-plan-price">{v.plan.price}</p>
              <p className="prc-plan-note">{v.plan.priceNote}</p>
            </div>
            <div className="prc-plan-cols">
              <div className="prc-col">
                <h2 className="prc-k">{v.plan.chooseTitle}</h2>
                <ul className="prc-items">{v.plan.choose.map((item) => <Item key={item.name} item={item} locale={locale} />)}</ul>
              </div>
              <div className="prc-col">
                <h2 className="prc-k">{v.plan.includedTitle}</h2>
                <ul className="prc-items">{v.plan.included.map((item) => <Item key={item.name} item={item} locale={locale} />)}</ul>
              </div>
            </div>
          </section>

          <section className="prc-section" id="includes" aria-labelledby="prc-includes">
            <h2 className="prc-h2" id="prc-includes">{v.includes.title}</h2>
            <ul className="prc-checks">
              {v.includes.items.map((item) => (
                <li key={item}><span className="prc-tick" aria-hidden="true" /><span>{rich(item)}</span></li>
              ))}
            </ul>
          </section>

          <section className="prc-section" id="how" aria-labelledby="prc-how">
            <h2 className="prc-h2" id="prc-how">{v.steps.title}</h2>
            <ol className="prc-steps">
              {v.steps.items.map((step, index) => (
                <li key={step.name}>
                  <span className="prc-n" aria-hidden="true">{String(index + 1).padStart(2, "0")}</span>
                  <h3>{step.name}</h3>
                  <p>{step.body}</p>
                </li>
              ))}
            </ol>
          </section>

          <section className="prc-section prc-refund" id="refund" aria-labelledby="prc-refund">
            <h2 className="prc-h2" id="prc-refund">{v.refund.title}</h2>
            <p>{v.refund.body}</p>
            <a className="link" href={PATHS.refund[locale]}>
              <span>{v.refund.link}</span>
              <Icon name="arrow-right" className="ico ico-flip" />
            </a>
          </section>

          <section className="prc-section" id="questions" aria-labelledby="prc-questions">
            <h2 className="prc-h2" id="prc-questions">{v.questions.title}</h2>
            <dl className="prc-faq">
              {v.questions.items.map((item) => (
                <div key={item.q}>
                  <dt>{item.q}</dt>
                  <dd>{rich(item.a)}</dd>
                </div>
              ))}
            </dl>
          </section>

          <p className="prc-seller pv-section">{linked(v.seller)}</p>
        </div>
      </article>
    </Shell>
  );
}
