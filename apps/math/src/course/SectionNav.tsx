import { useEffect, useRef, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { SECTION_IDS, activeSection, sectionDomId, type SectionId } from './blocksUtil';

const reduceMotion = () => typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/** Which section the learner is reading: the last one whose top has passed a line under the sticky bars. */
export function useActiveSection(enabled: boolean): SectionId {
  const [active, setActive] = useState<SectionId>('goals');
  useEffect(() => {
    if (!enabled) return;
    let raf = 0;
    const measure = () => {
      raf = 0;
      const tops = {} as Record<SectionId, number>;
      for (const s of SECTION_IDS) {
        const el = document.getElementById(sectionDomId(s));
        tops[s] = el ? el.getBoundingClientRect().top : Number.POSITIVE_INFINITY;
      }
      setActive(activeSection(tops, 150));
    };
    const onScroll = () => {
      if (!raf) raf = requestAnimationFrame(measure);
    };
    measure();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    return () => {
      window.removeEventListener('scroll', onScroll);
      window.removeEventListener('resize', onScroll);
      if (raf) cancelAnimationFrame(raf);
    };
  }, [enabled]);
  return active;
}

/** Buttons, not `#` links: the app uses HashRouter and a fragment link would replace the route. */
export function jumpToSection(s: SectionId) {
  const sec = document.getElementById(sectionDomId(s));
  if (!sec) return;
  sec.scrollIntoView({ block: 'start', behavior: reduceMotion() ? 'auto' : 'smooth' });
  const h2 = sec.querySelector<HTMLElement>('h2');
  h2?.focus({ preventScroll: true });
}

/** One element, two looks: a sticky scrolling strip below `lg`, a sticky side list from `lg`. */
export function SectionNav({ active }: { active: SectionId }) {
  const { t } = useTranslation();
  const listRef = useRef<HTMLUListElement>(null);

  // Keep the active chip in view inside the strip (never moves the page).
  useEffect(() => {
    const ul = listRef.current;
    const chip = ul?.querySelector<HTMLElement>('[aria-current="true"]');
    if (!ul || !chip || ul.scrollWidth <= ul.clientWidth) return;
    const c = chip.getBoundingClientRect();
    const u = ul.getBoundingClientRect();
    ul.scrollBy({ left: c.left + c.width / 2 - (u.left + u.width / 2), behavior: reduceMotion() ? 'auto' : 'smooth' });
  }, [active]);

  const label: Record<SectionId, string> = {
    goals: t('clesson.sec.goals'),
    prereq: t('clesson.sec.prereq'),
    explain: t('clesson.sec.explain'),
    examples: t('clesson.sec.examples'),
    practice: t('clesson.sec.practice'),
    mistakes: t('clesson.sec.mistakes'),
    check: t('clesson.sec.check'),
    sources: t('clesson.sec.sources'),
  };
  return (
    <nav aria-label={t('clesson.sectionsNav')} className="cl-secnav">
      <ul ref={listRef}>
        {SECTION_IDS.map((s) => (
          <li key={s}>
            <button type="button" className="cl-secchip" aria-current={active === s ? 'true' : undefined} onClick={() => jumpToSection(s)}>
              {label[s]}
            </button>
          </li>
        ))}
      </ul>
    </nav>
  );
}
