import { useId, useRef, useState, type KeyboardEvent, type ReactNode } from 'react';
import { useTranslation } from 'react-i18next';
import { Blocks } from './Blocks';
import { Reveal, SourceLine } from './Reveal';
import { TagChip, TagLegend } from './TagChip';
import type { PracticeItem, PracticeLevel } from './schema';

function PracticeItemView({ item }: { item: PracticeItem }) {
  const { t } = useTranslation();
  return (
    <li className="elev-0 cl-well">
      <div className="cl-example-head">
        <span className="cl-key num" dir="ltr">{item.key}</span>
        <TagChip tag={item.tag} />
      </div>
      <SourceLine source={item.source} citation={item.citation} />
      <div className="cl-prose lesson-prose"><Blocks blocks={item.problem} /></div>
      <Reveal show={t('clesson.showSolution')} hide={t('clesson.hideSolution')}>
        <div className="cl-prose lesson-prose"><Blocks blocks={item.solution} /></div>
      </Reveal>
    </li>
  );
}

/**
 * The graded practice (spec 4.2 item 6.5): a level control (tablist, arrow keys, roving
 * tabindex; default level a) and the items of the selected level. A level's items, and so their
 * formulas, exist only while that level is selected.
 */
export function Practice({ levels, lead }: { levels: PracticeLevel[]; lead?: ReactNode }) {
  const { t } = useTranslation();
  const uid = useId();
  const [selected, setSelected] = useState<PracticeLevel['level']>(levels[0]?.level ?? 'a');
  const tabs = useRef<Record<string, HTMLButtonElement | null>>({});
  const current = levels.find((l) => l.level === selected) ?? levels[0];
  if (!current) return null;

  const select = (level: PracticeLevel['level'], focus: boolean) => {
    setSelected(level);
    if (focus) tabs.current[level]?.focus({ preventScroll: true });
  };
  const onKeyDown = (e: KeyboardEvent<HTMLDivElement>) => {
    const i = levels.findIndex((l) => l.level === selected);
    const rtl = getComputedStyle(e.currentTarget).direction === 'rtl';
    // Arrows follow the visual order: in RTL the first tab is at the right.
    const step = e.key === 'ArrowRight' ? (rtl ? -1 : 1) : e.key === 'ArrowLeft' ? (rtl ? 1 : -1) : 0;
    let next = -1;
    if (step) next = (i + step + levels.length) % levels.length;
    else if (e.key === 'Home') next = 0;
    else if (e.key === 'End') next = levels.length - 1;
    if (next < 0) return;
    e.preventDefault();
    select(levels[next]!.level, true);
  };

  return (
    <>
      {lead}
      <TagLegend />
      <div role="tablist" aria-label={t('clesson.levelsLabel')} className="cl-seg" onKeyDown={onKeyDown}>
        {levels.map((lv) => {
          const on = lv.level === current.level;
          return (
            <button
              key={lv.level}
              ref={(el) => {
                tabs.current[lv.level] = el;
              }}
              type="button"
              role="tab"
              id={`${uid}-tab-${lv.level}`}
              aria-selected={on}
              aria-controls={`${uid}-panel`}
              tabIndex={on ? 0 : -1}
              className="cl-seg-btn"
              dir="auto"
              onClick={() => select(lv.level, false)}
            >
              {t(`clesson.level.${lv.level}`)}
            </button>
          );
        })}
      </div>
      <div role="tabpanel" id={`${uid}-panel`} aria-labelledby={`${uid}-tab-${current.level}`} className="cl-level">
        {current.lead && <div className="cl-prose lesson-prose"><Blocks blocks={current.lead} /></div>}
        <ul className="cl-wells">
          {current.items.map((item) => (
            <PracticeItemView key={item.key} item={item} />
          ))}
        </ul>
      </div>
    </>
  );
}
