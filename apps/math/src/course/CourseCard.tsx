import { useMemo } from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Icon } from '@bench/ui/Icon';
import { ProgressRing } from '@bench/ui/ProgressRing';
import { buttonClass } from '@bench/ui/Button';
import { useProgress } from '@/progress/store';
import { useLocale } from '@/app/providers';
import type { CourseCore } from './types';
import { pickLocalized } from './strings';
import { computeTrackNext, computeTrackProgress, readCourseOrder } from './progress';

const chip = 'inline-flex items-center h-7 px-3 rounded-pill text-[12.5px] font-semibold bg-surface-3 text-ink-2';

/** The home page's one card for the 035572 course (spec 3.1). The whole card is a link to the
 * course page; it never deep-links into a lesson. Not rendered while nothing is published. */
export function CourseCard({ course: COURSE }: { course: CourseCore }) {
  const { t } = useTranslation();
  const { locale } = useLocale();
  const completed = useProgress((s) => s.lessonsCompleted);
  const last = useProgress((s) => s.lastVisited);
  const p = useMemo(() => computeTrackProgress(COURSE, completed), [completed]);
  const next = useMemo(
    () => computeTrackNext(COURSE, completed, last, readCourseOrder(COURSE)),
    [completed, last],
  );
  const published = COURSE.published.length;
  if (published === 0) return null;

  const requiredPublished = COURSE.published.filter((id) => COURSE.lessons.some((l) => l.id === id && !l.optional)).length;
  const state = next?.resumed || p.done + p.optionalDone > 0 ? (next ? 'continue' : 'review') : 'start';
  const fraction = p.required === 0 ? 0 : p.done / p.required;

  return (
    <Link to={`/course/${COURSE.code}`} className="elev-2 is-link group flex flex-col gap-4 p-5 md:p-6">
      <div className="flex flex-wrap gap-2">
        <span className={chip} dir="auto">{pickLocalized(COURSE.card.eyebrow, locale)}</span>
        <span className={chip} dir="auto">{t('course.hebrewOnlyChip')}</span>
      </div>
      <div>
        <h3 dir="auto" className="font-display font-bold text-ink text-[21px] md:text-[24px] leading-snug">{pickLocalized(COURSE.card.title, locale)}</h3>
        <p dir="auto" className="text-sm md:text-[15px] text-ink-2 mt-1.5 max-w-[62ch]">{pickLocalized(COURSE.card.body, locale)}</p>
      </div>
      <div className="flex flex-wrap items-center gap-x-4 gap-y-3">
        <ProgressRing value={fraction} size={56} stroke={6} className="shrink-0" label={`${Math.round(fraction * 100)}%`}>
          <span className="readout text-[13px] font-bold text-ink">{Math.round(fraction * 100)}%</span>
        </ProgressRing>
        <div className="min-w-0 flex-1 basis-40 text-sm">
          <div className="font-semibold text-ink num">{t('course.progress', { done: p.done, total: p.required })}</div>
          {p.optionalDone > 0 && <div className="text-ink-2">{t('course.optionalDone', { count: p.optionalDone })}</div>}
          {requiredPublished < p.required && <div className="text-ink-2">{t('course.publishedSoFar', { count: published })}</div>}
        </div>
        <span className={buttonClass(state === 'review' ? 'secondary' : 'primary', 'md', 'shrink-0')}>
          <Icon name={state === 'review' ? 'refresh' : 'play'} size={17} /> {t(`course.${state}`)}
        </span>
      </div>
    </Link>
  );
}
