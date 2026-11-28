import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { COURSE_LESSONS } from '@/content';
import { pick } from '@bench/content/localize';
import { useLocale } from '@/app/providers';
import { lessonPosition } from '@bench/content/position';
import { useProgress } from '@/progress/store';

/** "Lesson 4 of 7 · 3 more after this" and a segmented bar of the whole course. Every segment links to its lesson. */
export function LessonPosition({ lessonId }: { lessonId: string }) {
  const { t } = useTranslation();
  const { locale } = useLocale();
  const completed = useProgress((s) => s.lessonsCompleted);
  const pos = lessonPosition(COURSE_LESSONS, lessonId, completed);
  if (!pos) return null;
  const doneCount = Object.keys(completed).filter((id) => COURSE_LESSONS.some((l) => l.id === id)).length;
  const after = pos.after === 0 ? t('lesson.position.last') : pos.after === 1 ? t('lesson.position.afterOne') : t('lesson.position.afterMany', { count: pos.after });
  return (
    <nav aria-label={t('lesson.position.aria')} className="space-y-2">
      <p className="text-[14px] text-ink-2 flex flex-wrap items-baseline gap-x-2">
        <span className="font-semibold text-ink">{t('lesson.position.of', { n: pos.n, total: pos.total })}</span>
        <span aria-hidden="true">·</span>
        <span>{after}</span>
        <span aria-hidden="true">·</span>
        <span>{t('lesson.position.done', { done: doneCount, total: pos.total })}</span>
      </p>
      <ol className="flex items-center gap-1.5 list-none p-0 m-0">
        {pos.segments.map((s) => {
          const title = pick(COURSE_LESSONS[s.n - 1]!.title, locale);
          return (
          <li key={s.id} className="flex-1">
            <Link
              to={`/lesson/${s.id}`}
              title={`${s.n}. ${title}`}
              aria-current={s.state === 'current' ? 'page' : undefined}
              aria-label={t('lesson.position.segment', { n: s.n, title, state: t(`lesson.position.state.${s.state}`) })}
              className="flex items-center h-6"
            >
              <span
                className={
                  'block w-full rounded-pill ' +
                  (s.state === 'current' ? 'h-2.5 bg-accent' : s.state === 'done' ? 'h-1.5 bg-accent-2' : 'h-1.5 bg-surface-3 border border-line')
                }
              />
            </Link>
          </li>
          );
        })}
      </ol>
    </nav>
  );
}
