import { useTranslation } from 'react-i18next';
import { motion, useReducedMotion } from 'motion/react';
import { Link } from 'react-router-dom';
import { lessonsByTopic } from '@/content';
import { TOPICS, TOPIC_ORDER } from '@/content/topics';
import { pick } from '@bench/content/localize';
import { useLocale } from '@/app/providers';
import { useProgress, type AchievementId } from '@/progress/store';
import { useContinue, useCourseProgress, useNextLesson, useQuizAccuracy, useTopicProgress } from '@/progress/selectors';
import { CourseCard } from '@/course/CourseCard';
import { visibleCourses } from '@/course/registry';
import { pickLocalized } from '@/course/strings';
import { Icon } from '@bench/ui/Icon';
import { Card } from '@bench/ui/Card';
import { LinkButton } from '@bench/ui/Button';
import { ProgressRing } from '@bench/ui/ProgressRing';
import { HeroSignature } from '@bench/components/HeroSignature';
import { LessonSignature } from '@bench/components/LessonSignature';
import { HERO_CURVE } from '@/math/heroCurve';
import { lessonSignature } from '@/math/lessonSignature';
import type { Lesson, TopicId } from '@/content/schema';
import type { NextLesson } from '@/progress/selectors';

function LessonCard({ lesson, index, isDone, here }: { lesson: Lesson; index: number; isDone: boolean; here: 'stopped' | 'next' | null }) {
  const { t } = useTranslation();
  const { locale } = useLocale();
  const reduceMotion = useReducedMotion();
  const draw = lessonSignature(lesson);
  const title = pick(lesson.title, locale);
  const aria =
    here === 'stopped' ? t('home.hereStoppedAria', { title }) : here === 'next' ? t('home.hereNextAria', { title }) : isDone ? t('home.reviewAria', { title }) : t('home.startAria', { title });

  return (
    <motion.div
      initial={reduceMotion ? undefined : { opacity: 0, y: 10 }}
      animate={reduceMotion ? undefined : { opacity: 1, y: 0 }}
      transition={{ duration: 0.32, delay: index * 0.04, ease: [0.2, 0.8, 0.2, 1] }}
    >
      <Link
        to={`/lesson/${lesson.id}`}
        aria-label={aria}
        className="elev-1 is-link group flex flex-col gap-3 p-4 md:p-5 min-h-[172px]"
      >
        <div className="flex items-center gap-2">
          <span className="num shrink-0 w-[30px] h-[30px] rounded-pill bg-accent-soft text-ink-2 grid place-items-center font-mono text-[15px] font-semibold">
            {isDone ? <Icon name="check" size={15} /> : lesson.order}
          </span>
          <span className="text-[12.5px] text-muted">{t('home.questionsCount', { count: lesson.quiz.length })}</span>
          {here && (
            <span className="ms-auto inline-flex items-center gap-1.5 h-7 px-2.5 rounded-pill text-[12.5px] font-semibold bg-accent-soft text-ink-2">
              <span className="w-1.5 h-1.5 rounded-pill bg-accent" aria-hidden="true" />
              {here === 'stopped' ? t('home.hereStopped') : t('home.hereNext')}
            </span>
          )}
          {isDone && <span className="ms-auto text-[12.5px] font-semibold text-good">{t('home.done')}</span>}
        </div>
        <div>
          <div className="font-display font-bold text-[19px] text-ink leading-snug [display:-webkit-box] [-webkit-box-orient:vertical] [-webkit-line-clamp:2] overflow-hidden">
            {pick(lesson.title, locale)}
          </div>
          <div className="text-sm text-ink-2 mt-1">{pick(lesson.subtitle, locale)}</div>
        </div>
        <div className="flex items-center gap-2 mt-auto">
          <div className="flex-1 min-w-0" style={{ direction: 'ltr' }}>
            <LessonSignature draw={draw} className="overflow-visible" />
          </div>
          <span
            className={
              'shrink-0 w-10 h-10 rounded-pill grid place-items-center transition-transform duration-[220ms] group-hover:translate-x-[3px] rtl:group-hover:-translate-x-[3px] ' +
              (isDone ? 'bg-good-soft text-good' : 'bg-accent text-accent-ink')
            }
          >
            <Icon name={isDone ? 'refresh' : 'arrow'} size={18} className={isDone ? undefined : 'rtl:-scale-x-100'} />
          </span>
        </div>
      </Link>
    </motion.div>
  );
}

/** The progress dashboard — course-progress ring, quiz accuracy, a "continue where you left
 * off" CTA and earned achievement badges. Replaces the old static catalog-style home: the
 * hero signature graph above is unchanged, everything below now reflects the learner's own
 * stored state (apps/math/src/progress/store.ts) instead of the lesson list alone. */
function ProgressSection() {
  const { t } = useTranslation();
  const { locale } = useLocale();
  const course = useCourseProgress();
  const accuracy = useQuizAccuracy();
  const next = useContinue();
  const achievements = useProgress((s) => s.achievements);
  const unlocked = (Object.entries(achievements) as [AchievementId, number][]).sort((a, b) => b[1] - a[1]);

  return (
    <section className="space-y-4">
      {next ? (
        <Card variant="bench" className="flex flex-col sm:flex-row sm:items-center gap-4">
          <div className="min-w-0 flex-1">
            <div className="text-[12.5px] font-semibold uppercase tracking-[0.1em] text-accent mb-1">
              {next.resumed ? t('dashboard.continueTitle') : t('dashboard.startTitle')}
            </div>
            {next.kind === 'course' ? (
              <>
                <div className="font-display font-bold text-ink text-[19px] leading-snug">
                  <bdi lang="he" dir="rtl">{next.course.publishedTitles[next.lesson.id]}</bdi>
                </div>
                <div dir="auto" className="text-sm text-ink-2 mt-0.5">{pickLocalized(next.course.card.title, locale)}</div>
              </>
            ) : (
              <>
                <div className="font-display font-bold text-ink text-[19px] leading-snug">{pick(next.lesson.title, locale)}</div>
                <div className="text-sm text-ink-2 mt-0.5">{pick(TOPICS[next.lesson.topic].title, locale)}</div>
              </>
            )}
          </div>
          <div className="shrink-0" data-fab-avoid>
            <LinkButton to={`/lesson/${next.lesson.id}`} size="lg">
              <Icon name="play" size={18} /> {next.resumed ? t('dashboard.continueCta') : t('dashboard.startCta')}
            </LinkButton>
          </div>
        </Card>
      ) : (
        <Card variant="bench" className="flex items-center gap-3">
          <span className="grid place-items-center w-11 h-11 rounded-pill bg-good-soft text-good shrink-0">
            <Icon name="check" size={22} />
          </span>
          <div className="font-display font-bold text-ink text-[17px]">{t('achievements.all-complete.title')}</div>
        </Card>
      )}

      <div className="grid gap-4 sm:grid-cols-3">
        <Card className="flex items-center gap-4">
          <ProgressRing value={course.fraction} size={64} stroke={7} className="shrink-0">
            <span className="readout text-[15px] font-bold text-ink">{Math.round(course.fraction * 100)}%</span>
          </ProgressRing>
          <div className="min-w-0">
            <div className="font-semibold text-ink text-[15px]">{t('dashboard.progressTitle')}</div>
            <div className="text-sm text-muted num">{t('dashboard.lessonsDone', { done: course.done, total: course.total })}</div>
          </div>
        </Card>
        <Card className="flex items-center gap-4">
          <ProgressRing value={accuracy.fraction ?? 0} size={64} stroke={7} color="var(--accent-2)" className="shrink-0">
            <span className="readout text-[15px] font-bold text-ink">{accuracy.fraction === null ? '—' : `${Math.round(accuracy.fraction * 100)}%`}</span>
          </ProgressRing>
          <div className="min-w-0">
            <div className="font-semibold text-ink text-[15px]">{t('dashboard.accuracyTitle')}</div>
            <div className="text-sm text-muted num">
              {accuracy.total === 0 ? t('dashboard.accuracyEmpty') : t('dashboard.accuracyStat', { correct: accuracy.correct, total: accuracy.total })}
            </div>
          </div>
        </Card>
        <Card>
          <div className="font-semibold text-ink text-[15px] mb-2 flex items-center gap-2">
            <Icon name="trophy" size={17} className="text-accent-2" /> {t('dashboard.achievementsTitle')}
          </div>
          {unlocked.length === 0 ? (
            <p className="text-sm text-muted">{t('dashboard.achievementsEmpty')}</p>
          ) : (
            <ul className="flex flex-wrap gap-1.5">
              {unlocked.map(([id]) => (
                <li
                  key={id}
                  title={t(`achievements.${id}.body`)}
                  className="inline-flex items-center gap-1.5 text-[12.5px] font-semibold bg-accent-2-soft text-accent-2 rounded-pill px-2.5 h-7"
                >
                  <Icon name="trophy" size={13} /> {t(`achievements.${id}.title`)}
                </li>
              ))}
            </ul>
          )}
        </Card>
      </div>
    </section>
  );
}

function TopicSection({ topicId, next, completed }: { topicId: TopicId; next: NextLesson | null; completed: Record<string, number> }) {
  const { t } = useTranslation();
  const { locale } = useLocale();
  const topic = TOPICS[topicId];
  const lessons = lessonsByTopic(topicId);
  const progress = useTopicProgress(topicId);

  return (
    <section>
      <div className="plate mb-4">
        <div className="flex items-baseline justify-between flex-wrap gap-2 mb-1.5">
          <div className="flex items-baseline gap-3 min-w-0">
            <h2 className="text-[22px] md:text-[26px] font-bold text-ink">{pick(topic.title, locale)}</h2>
            <span className="text-[12.5px] font-semibold text-ink-2">
              <span className="num">{progress.done}</span> {t('home.of')} <span className="num">{progress.total}</span>
            </span>
          </div>
          <span className="elev-0 text-[12.5px] font-semibold text-ink-2 bg-surface-3 rounded-pill px-3 h-7 inline-flex items-center">
            {pick(topic.curriculumBadge, locale)}
          </span>
        </div>
        <p className="text-sm text-ink-2">{pick(topic.description, locale)}</p>
      </div>
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {lessons.map((lesson, i) => (
          <LessonCard
            key={lesson.id}
            lesson={lesson}
            index={i}
            isDone={Boolean(completed[lesson.id])}
            here={next?.lesson.id === lesson.id ? (next.resumed ? 'stopped' : 'next') : null}
          />
        ))}
      </div>
    </section>
  );
}

export function HomePage() {
  const { t } = useTranslation();
  const completed = useProgress((s) => s.lessonsCompleted);
  const next = useNextLesson();

  return (
    <div className="space-y-10 md:space-y-14">
      <section className="grid grid-cols-1 min-[900px]:grid-cols-[1.1fr_1fr] gap-8 min-[900px]:gap-10 items-center">
        <div className="plate">
          <div className="inline-flex h-7 items-center gap-1.5 px-3 rounded-pill bg-accent-2-soft text-ink-2 text-[12.5px] font-semibold">
            <span className="w-1.5 h-1.5 rounded-pill bg-accent-2" aria-hidden="true" /> {t('home.eyebrowNew')}
          </div>
          <h1
            className="font-display font-extrabold text-ink mt-3"
            style={{ fontSize: 'clamp(30px, 8.6vw, 56px)', lineHeight: 1.08, textWrap: 'balance' }}
          >
            {t('home.heroTitle')} <span className="text-accent">{t('home.heroTitle2')}</span>
          </h1>
          <p className="mt-4 text-[17px] md:text-[19px] leading-[1.55] text-ink-2 max-w-[34ch]">{t('home.heroBody')}</p>
          <p className="mt-3 text-[13px] text-muted max-w-[34ch]">{t('home.curriculumNote')}</p>
        </div>
        <div>
          <div className="elev-2 aspect-[16/7] min-[900px]:aspect-[4/3] overflow-hidden">
            <HeroSignature curve={HERO_CURVE} />
          </div>
          <div className="mt-3 text-center hidden [@media(hover:none)]:block">
            <p className="plate-chip inline-block text-[12.5px] text-ink-2">{t('hero.signatureHint')}</p>
          </div>
        </div>
      </section>

      {visibleCourses().length > 0 && (
        <section className="space-y-4">
          <header className="plate">
            <h2 className="text-[22px] md:text-[26px] font-bold text-ink">{t('home.tracksTitle')}</h2>
          </header>
          {visibleCourses().map((c) => (
            <CourseCard key={c.code} course={c} />
          ))}
        </section>
      )}

      <section className="space-y-10 md:space-y-14">
        <header className="plate">
          <h2 className="text-[22px] md:text-[26px] font-bold text-ink">{t('home.syllabusTitle')}</h2>
          <p className="text-sm text-ink-2 mt-1 max-w-[52ch]">{t('home.syllabusLead')}</p>
        </header>
        {TOPIC_ORDER.map((topicId) => (
          <TopicSection key={topicId} topicId={topicId} next={next} completed={completed} />
        ))}
      </section>

      <ProgressSection />

      <footer className="plate text-xs text-muted max-w-3xl space-y-1">
        <p>{t('footer.disclaimer')}</p>
        <p>
          <a href="https://edenguy.github.io" rel="author" className="hover:text-ink">
            {t('footer.credit')}
          </a>
        </p>
      </footer>
    </div>
  );
}
