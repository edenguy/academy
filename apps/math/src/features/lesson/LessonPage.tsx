import { Suspense, lazy, useEffect } from 'react';
import { Navigate, useParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { COURSE_LESSONS, getLesson, lessonNeighbors } from '@/content';
import { TOPICS } from '@/content/topics';
import { pick } from '@bench/content/localize';
import { useLocale } from '@/app/providers';
import { useProgress } from '@/progress/store';
import { Card } from '@bench/ui/Card';
import { Icon } from '@bench/ui/Icon';
import { LinkButton } from '@bench/ui/Button';
import { Rich } from '@bench/ui/Rich';
import { LessonExplorer } from '@/components/LessonExplorer';
import { Quiz } from '@bench/components/Quiz';
import { LessonPosition } from '@bench/components/LessonPosition';

import { lessonSignature } from '@/math/lessonSignature';
import { courseLessonRoute } from '@/course/progress';
import { courseOfLesson, loadCourseDetail } from '@/course/registry';

const CourseLessonPage = lazy(() => import('@/course/CourseLessonPage'));

/** `#/lesson/:id`: one of the six YAML lessons, a published course lesson, or a redirect. */
export function LessonPage() {
  const { lessonId } = useParams<{ lessonId: string }>();
  if (lessonId && getLesson(lessonId)) return <YamlLessonPage />;
  // Not a YAML lesson. A course lesson opens only if it is on the published list, or on the
  // Vite dev server, where every course lesson opens so a plan can be read before it ships.
  const route = courseLessonRoute(lessonId, { dev: import.meta.env.DEV });
  const course = courseOfLesson(lessonId);
  if (route === 'course' && lessonId && course) {
    void loadCourseDetail(course.code).catch(() => undefined);
    return (
      <Suspense fallback={null}>
        <CourseLessonPage key={lessonId} id={lessonId} course={course} />
      </Suspense>
    );
  }
  return <Navigate to={route === 'unpublished' && course ? `/course/${course.code}` : '/'} replace />;
}

function YamlLessonPage() {
  const { t } = useTranslation();
  const { locale } = useLocale();
  const { lessonId } = useParams<{ lessonId: string }>();
  const hydrated = useProgress((s) => s.hydrated);
  const visitLesson = useProgress((s) => s.visitLesson);
  const completeLesson = useProgress((s) => s.completeLesson);
  const recordAttempt = useProgress((s) => s.recordAttempt);
  const completedLessons = useProgress((s) => s.lessonsCompleted);
  const lesson = lessonId ? getLesson(lessonId) : undefined;

  // Record the visit only after hydration. A visit before that is overwritten when the
  // saved snapshot is merged in, and the hub then treats the course as never started.
  useEffect(() => {
    if (hydrated && lesson) visitLesson(lesson.id);
  }, [hydrated, lesson, visitLesson]);

  if (!lesson) return <Navigate to="/" replace />;

  const { prev, next } = lessonNeighbors(lesson.id);

  return (
    <div className="space-y-6">
      <LinkButton to="/" variant="ghost" size="sm" className="plate-chip">
        <Icon name="arrow" size={16} className="rotate-180 rtl:rotate-0" /> {t('lesson.backHome')}
      </LinkButton>

      <div className="plate-chip"><LessonPosition lessons={COURSE_LESSONS} lessonId={lesson.id} completed={completedLessons} locale={locale} /></div>

      <div className="plate read space-y-6">
        <header className="flex items-start gap-3">
          <span className="hidden md:grid shrink-0 num w-9 h-9 rounded-pill bg-accent-soft text-accent place-items-center font-mono text-[15px] font-semibold mt-1">
            {lesson.order}
          </span>
          <div>
            <div className="flex items-center gap-2 mb-1">
              <span className="text-sm font-semibold text-accent">{pick(lesson.subtitle, locale)}</span>
              <span className="elev-0 text-[12.5px] font-semibold text-ink-2 bg-surface-3 rounded-pill px-2 h-6 inline-flex items-center">
                {pick(TOPICS[lesson.topic].curriculumBadge, locale)}
              </span>
            </div>
            <h1 className="font-display font-extrabold text-[28px] md:text-[40px] leading-[1.12] text-ink">{pick(lesson.title, locale)}</h1>
          </div>
        </header>

        <div className="lesson-prose space-y-4 max-w-[68ch]">
          {lesson.intro.map((p, i) => (
            <Rich key={i} text={pick(p, locale)} />
          ))}
        </div>
      </div>

      {lesson.explorers?.map((explorer, i) => (
        <div key={i} className="my-8">
          <LessonExplorer config={explorer} locale={locale} />
        </div>
      ))}

      <Card variant="card" className="read space-y-3">
        <div className="flex items-center gap-2 font-semibold text-[15px] text-ink">
          <Icon name="pin" size={20} className="text-accent-2" /> {t('lesson.keyPointsTitle')}
        </div>
        <ul className="space-y-2">
          {lesson.keyPoints.map((kp, i) => (
            <li key={i} className="flex gap-2.5 text-ink-2 text-[15px]">
              <span className="shrink-0 w-1.5 h-1.5 rounded-pill bg-accent-2 mt-[0.6em]" aria-hidden="true" />
              <Rich text={pick(kp, locale)} />
            </li>
          ))}
        </ul>
      </Card>

      <section>
        <div className="mb-3">
          <h2 className="plate-chip text-xl text-ink inline-flex items-center gap-2">
            <Icon name="target" size={20} className="text-accent" /> {t('lesson.quizTitle')}
          </h2>
        </div>
        <Quiz
          key={lesson.id}
          questions={lesson.quiz}
          locale={locale}
          onAnswer={(questionId, correct) => recordAttempt({ lessonId: lesson.id, questionId, correct, at: Date.now() })}
          onAllDone={() => completeLesson(lesson.id)}
          signature={lessonSignature(lesson)}
        />
      </section>

      <nav className="flex items-center justify-between pt-2 gap-3" data-fab-avoid>
        {prev ? (
          <LinkButton to={`/lesson/${prev.id}`} variant="secondary" size="md">
            <Icon name="arrow" size={16} className="rotate-180 rtl:rotate-0" /> {t('lesson.prevLesson')}
          </LinkButton>
        ) : (
          <span />
        )}
        {next ? (
          <LinkButton to={`/lesson/${next.id}`} size="md">
            {t('lesson.nextLesson')} <Icon name="arrow" size={16} className="rtl:-scale-x-100" />
          </LinkButton>
        ) : (
          <LinkButton to="/" variant="secondary" size="md">
            {t('lesson.backToLessons')}
          </LinkButton>
        )}
      </nav>
    </div>
  );
}
