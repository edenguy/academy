import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { useLocale } from '@/app/providers';
import type { TopicPosition } from './progress';
import { pickLocalized } from './strings';
import type { Localized } from './types';

/** "Lesson 2 of 15 in Vectors" and a segmented bar of this topic. Same states and aria pattern as LessonPosition. */
export function CoursePosition({
  pos,
  topicTitle,
  titles,
  isOpen,
}: {
  pos: TopicPosition;
  topicTitle: Localized;
  titles: Record<string, string>;
  isOpen: (id: string) => boolean;
}) {
  const { t } = useTranslation();
  const { locale } = useLocale();
  // First-strong isolate: a Hebrew-only course's topic title stays RTL inside an English sentence.
  const topic = `\u2068${pickLocalized(topicTitle, locale)}\u2069`;
  return (
    <nav aria-label={t('clesson.positionAria')} className="space-y-2">
      <p className="text-[14px] font-semibold text-ink">{t('clesson.position', { n: pos.n, total: pos.total, topic })}</p>
      <ol className="flex items-center gap-[3px] list-none p-0 m-0">
        {pos.segments.map((s) => {
          const title = titles[s.id] ?? '';
          const label = `${s.number}. ${title} (${t(`lesson.position.state.${s.state}`)}${s.optional ? `, ${t('course.optionalChip')}` : ''})`;
          const bar = (
            <span
              className={
                'block w-full rounded-pill ' +
                (s.state === 'current'
                  ? 'h-2.5 bg-accent'
                  : s.state === 'done'
                    ? 'h-1.5 bg-accent-2'
                    : s.optional
                      ? 'h-1.5 border border-dashed border-line-strong'
                      : 'h-1.5 bg-surface-3 border border-line')
              }
            />
          );
          return (
            <li key={s.id} className="flex-1 min-w-0">
              {isOpen(s.id) ? (
                <Link to={`/lesson/${s.id}`} title={label} aria-label={label} aria-current={s.state === 'current' ? 'page' : undefined} className="flex items-center h-6">
                  {bar}
                </Link>
              ) : (
                <span title={label} role="img" aria-label={label} aria-current={s.state === 'current' ? 'page' : undefined} className="flex items-center h-6">
                  {bar}
                </span>
              )}
            </li>
          );
        })}
      </ol>
    </nav>
  );
}
