import './i18n';
import { useCallback, useEffect, useRef, useState, type ReactNode } from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import 'katex/dist/katex.min.css';
import './course.css';
import { useLocale } from '@/app/providers';
import { Icon } from '@bench/ui/Icon';
import { LinkButton } from '@bench/ui/Button';
import { useProgress } from '@/progress/store';
import { Blocks, Inlines } from './Blocks';
import { CoursePosition } from './CoursePosition';
import { HebrewOnlyNote } from './HebrewOnlyNote';
import { Practice } from './Practice';
import { Reveal, SourceLine } from './Reveal';
import { SelfCheck } from './SelfCheck';
import { SectionNav, useActiveSection } from './SectionNav';
import { TagChip, TagLegend } from './TagChip';
import { TexActive } from './Tex';
import { minutesCount, sectionDomId, withoutNotesHeading, type SectionId } from './blocksUtil';
import { pickLocalized } from './strings';
import { useCourseDetail } from './useCourseDetail';
import { computeTopicPosition, courseLessonRoute, courseNeighbors, readCourseOrder } from './progress';
import type { CourseLesson, Example } from './schema';
import type { CoreLesson, CourseCore, CourseDetail } from './types';

const pad2 = (n: number) => String(n).padStart(2, '0');
const isOpen = (id: string) => courseLessonRoute(id, { dev: import.meta.env.DEV }) === 'course';

type Load = { status: 'loading' } | { status: 'error' } | { status: 'ready'; lesson: CourseLesson };

function useCourseLesson(detail: CourseDetail, id: string): { state: Load; retry: () => void } {
  const [state, setState] = useState<Load>({ status: 'loading' });
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    let live = true;
    setState({ status: 'loading' });
    const load = detail.loaders[id];
    if (!load) {
      setState({ status: 'error' });
      return;
    }
    load().then(
      (lesson) => live && setState({ status: 'ready', lesson }),
      () => live && setState({ status: 'error' }),
    );
    return () => {
      live = false;
    };
  }, [detail, id, attempt]);
  return { state, retry: useCallback(() => setAttempt((n) => n + 1), []) };
}

/** A formula typesets once its section is within a viewport of the screen (spec 6.2). */
function Sheet({ id, title, children }: { id: SectionId; title: string; children: ReactNode }) {
  const ref = useRef<HTMLElement>(null);
  const [near, setNear] = useState(typeof IntersectionObserver === 'undefined');
  useEffect(() => {
    const el = ref.current;
    if (near || !el) return;
    const io = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting)) {
          setNear(true);
          io.disconnect();
        }
      },
      { rootMargin: '100% 0px' },
    );
    io.observe(el);
    return () => io.disconnect();
  }, [near]);
  const dom = sectionDomId(id);
  return (
    <section id={dom} ref={ref} aria-labelledby={`${dom}-h`} className="plate read cl-sheet">
      <h2 id={`${dom}-h`} tabIndex={-1} dir="auto">{title}</h2>
      <TexActive.Provider value={near}>{children}</TexActive.Provider>
    </section>
  );
}

function ExampleView({ ex }: { ex: Example }) {
  const { t } = useTranslation();
  return (
    <article className="cl-example">
      <div className="cl-example-head">
        <span className="cl-key num" dir="ltr">{ex.n}</span>
        <TagChip tag={ex.tag} />
      </div>
      <h3><Inlines c={ex.title} /></h3>
      <SourceLine source={ex.source} />
      <div className="cl-prose lesson-prose"><Blocks blocks={ex.problem} /></div>
      {ex.solution.length > 0 && (
        <>
          <p className="cl-caption" dir="auto">{t('clesson.solution')}</p>
          <div className="cl-prose lesson-prose"><Blocks blocks={ex.solution} /></div>
        </>
      )}
    </article>
  );
}

function LessonSections({ lesson }: { lesson: CourseLesson }) {
  const { t } = useTranslation();
  const notes = withoutNotesHeading(lesson.notes);
  return (
    <div className="cl-content" lang="he" dir="rtl">
      <Sheet id="goals" title={t('clesson.sec.goals')}>
        <div className="cl-prose lesson-prose"><Blocks blocks={lesson.goals} /></div>
      </Sheet>
      <Sheet id="prereq" title={t('clesson.sec.prereq')}>
        <div className="cl-prose lesson-prose"><Blocks blocks={lesson.prerequisites} /></div>
      </Sheet>
      <Sheet id="explain" title={t('clesson.h.explain')}>
        {lesson.explanationLead && <div className="cl-prose lesson-prose"><Blocks blocks={lesson.explanationLead} /></div>}
        {lesson.explanation.map((part, i) => (
          <div key={i} className="cl-part">
            <h3><Inlines c={part.title} /></h3>
            <div className="cl-prose lesson-prose"><Blocks blocks={part.body} /></div>
          </div>
        ))}
      </Sheet>
      <Sheet id="examples" title={t('clesson.h.examples')}>
        {lesson.examplesLead && <div className="cl-prose lesson-prose"><Blocks blocks={lesson.examplesLead} /></div>}
        <TagLegend />
        {lesson.examples.map((ex) => (
          <ExampleView key={ex.n} ex={ex} />
        ))}
      </Sheet>
      <Sheet id="practice" title={t('clesson.h.practice')}>
        <Practice
          levels={lesson.practice}
          lead={lesson.practiceLead && <div className="cl-prose lesson-prose"><Blocks blocks={lesson.practiceLead} /></div>}
        />
      </Sheet>
      <Sheet id="mistakes" title={t('clesson.sec.mistakes')}>
        <ol className="cl-wells">
          {lesson.mistakes.map((m, i) => (
            <li key={i} className="elev-0 cl-well">
              <div className="cl-example-head"><span className="cl-key num" dir="ltr">{i + 1}</span></div>
              <div className="cl-prose lesson-prose"><Blocks blocks={m} /></div>
            </li>
          ))}
        </ol>
      </Sheet>
      <Sheet id="check" title={t('clesson.sec.check')}>
        <SelfCheck lessonId={lesson.id} items={lesson.selfCheck} lead={lesson.selfCheckLead} />
      </Sheet>
      <Sheet id="sources" title={t('clesson.sec.sources')}>
        <div className="cl-prose lesson-prose"><Blocks blocks={lesson.sources} /></div>
        {notes.length > 0 && (
          <Reveal show={t('clesson.notes')} hide={t('clesson.notes')}>
            <div className="cl-prose lesson-prose"><Blocks blocks={notes} /></div>
          </Reveal>
        )}
      </Sheet>
    </div>
  );
}

function LessonHeader({
  course,
  detail,
  outline,
  lesson,
}: {
  course: CourseCore;
  detail: CourseDetail;
  outline: CoreLesson;
  lesson: CourseLesson | null;
}) {
  const { t } = useTranslation();
  const { locale } = useLocale();
  const title = detail.titles[outline.id] ?? '';
  const minutes = lesson ? minutesCount(lesson.meta.minutes) : null;
  const prereqs = (detail.requires[outline.id] ?? [])
    .map((id) => course.lessons.find((l) => l.id === id))
    .filter((l): l is CoreLesson => !!l);
  return (
    <header className="plate read cl-header">
      <div className="cl-chips">
        <span className="cl-chip num" dir="auto">{t('clesson.lessonChip', { n: pad2(outline.number) })}</span>
        <span className="cl-chip" dir="auto">{pickLocalized(detail.topics[outline.topic]!.title, locale)}</span>
        {minutes !== null && <span className="cl-chip" dir="auto">{t('clesson.minutes', { count: minutes })}</span>}
        {outline.optional && <span className="cl-chip cl-tag cl-tag-curriculum" dir="auto">{t('course.optionalChip')}</span>}
      </div>
      <h1 lang="he" dir="rtl">{lesson ? <Inlines c={lesson.title} /> : title}</h1>
      {lesson && (
        <>
          <dl className="cl-facts">
            <dt dir="auto">{t('clesson.syllabusItems')}</dt>
            <dd lang="he" dir="rtl"><Inlines c={lesson.meta.syllabusItems} /></dd>
            <dt dir="auto">{t('clesson.before')}</dt>
            <dd lang="he" dir="rtl">
              {prereqs.length === 0 ? (
                <Inlines c={lesson.meta.prerequisitesLine} />
              ) : (
                <ul className="cl-prereqs">
                  {prereqs.map((p) => (
                    <li key={p.id}>
                      {isOpen(p.id) ? <Link to={`/lesson/${p.id}`} className="cl-link"><span className="num">{pad2(p.number)}</span> {detail.titles[p.id]}</Link> : <span><span className="num">{pad2(p.number)}</span> {detail.titles[p.id]}</span>}
                    </li>
                  ))}
                </ul>
              )}
            </dd>
          </dl>
          {lesson.enrichmentStatus && (
            <div className="elev-0 cl-well cl-prose lesson-prose" lang="he" dir="rtl"><Blocks blocks={lesson.enrichmentStatus} /></div>
          )}
          <div className="cl-disclaimer" lang="he" dir="rtl"><Blocks blocks={lesson.disclaimer} /></div>
        </>
      )}
    </header>
  );
}

function LessonNav({
  id,
  order,
  course,
  detail,
}: {
  id: string;
  order: ReturnType<typeof readCourseOrder>;
  course: CourseCore;
  detail: CourseDetail;
}) {
  const { t } = useTranslation();
  const { prev, next, skipTo } = courseNeighbors(id, course, order, isOpen);
  const item = (l: CoreLesson, label: string, dir: 'prev' | 'next') => (
    <Link to={`/lesson/${l.id}`} className={`cl-pn cl-pn-${dir}`}>
      <span className="cl-pn-label">{label}</span>
      <span className="cl-pn-title" lang="he" dir="rtl"><span className="num">{pad2(l.number)}</span> {detail.titles[l.id]}</span>
      {l.optional && <span className="cl-chip cl-tag cl-tag-curriculum" dir="auto">{t('course.optionalChip')}</span>}
    </Link>
  );
  return (
    <nav className="cl-pnav" data-fab-avoid="" aria-label={t('clesson.sectionsNav')}>
      {prev && item(prev, t('clesson.prev'), 'prev')}
      {next && item(next, t('clesson.next'), 'next')}
      {skipTo && (
        <Link to={`/lesson/${skipTo.id}`} className="cl-pn cl-pn-skip">
          <span className="cl-pn-label">{t('clesson.skipTo', { n: pad2(skipTo.number) })}</span>
          <span className="cl-pn-title" lang="he" dir="rtl">{detail.titles[skipTo.id]}</span>
        </Link>
      )}
      <LinkButton to={`/course/${course.code}`} variant="ghost" size="md" className="cl-pn-all plate-chip">{t('clesson.back')}</LinkButton>
    </nav>
  );
}

/** `#/lesson/:id` of a course: loads the course's detail chunk, then shows the lesson. */
export default function CourseLessonPage({ id, course }: { id: string; course: CourseCore }) {
  const detail = useCourseDetail(course.code);
  return detail ? <LessonView id={id} course={course} detail={detail} /> : null;
}

function LessonView({ id, course: COURSE, detail }: { id: string; course: CourseCore; detail: CourseDetail }) {
  const { t } = useTranslation();
  const { dir } = useLocale();
  const outline = COURSE.lessons.find((l) => l.id === id);
  const { state, retry } = useCourseLesson(detail, id);
  const hydrated = useProgress((s) => s.hydrated);
  const visitLesson = useProgress((s) => s.visitLesson);
  const completed = useProgress((s) => s.lessonsCompleted);
  const active = useActiveSection(state.status === 'ready');
  const order = readCourseOrder(COURSE);

  // Record the visit only after hydration. A visit before that is overwritten when the saved
  // snapshot is merged in, and the hub then treats the course as never started (CLAUDE.md,
  // "Your courses"). A test reads this effect, so keep its `hydrated` guard.
  const known = !!outline;
  useEffect(() => {
    if (hydrated && known) visitLesson(id);
  }, [hydrated, known, id, visitLesson]);

  // Warm the next lesson's chunk when the browser is idle (not under Save-Data).
  const nextId = outline ? courseNeighbors(id, COURSE, order, isOpen).next?.id : undefined;
  useEffect(() => {
    if (!nextId || state.status !== 'ready') return;
    const conn = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection;
    if (conn?.saveData) return;
    const ric = window.requestIdleCallback ?? ((f: () => void) => window.setTimeout(f, 1500));
    const cancel = window.cancelIdleCallback ?? window.clearTimeout;
    const h = ric(() => void detail.loaders[nextId]?.().catch(() => undefined));
    return () => cancel(h);
  }, [nextId, state.status, detail]);

  if (!outline) return null;
  const titles = Object.fromEntries(
    COURSE.lessons.filter((l) => l.topic === outline.topic).map((l) => [l.id, detail.titles[l.id] ?? '']),
  );
  const pos = computeTopicPosition(id, hydrated ? completed : {}, COURSE.lessons);

  return (
    <div className="space-y-5 cl-page" dir={dir}>
      <LinkButton to={`/course/${COURSE.code}`} variant="ghost" size="sm" className="plate-chip">
        <Icon name="arrow" size={16} className="rotate-180 rtl:rotate-0" /> {t('clesson.back')}
      </LinkButton>
      {pos && (
        <div className="plate-chip cl-poschip">
          <CoursePosition pos={pos} topicTitle={detail.topics[pos.topic]!.title} titles={titles} isOpen={isOpen} />
        </div>
      )}
      <LessonHeader course={COURSE} detail={detail} outline={outline} lesson={state.status === 'ready' ? state.lesson : null} />
      <HebrewOnlyNote />

      {state.status === 'error' && (
        <div className="plate read cl-error" role="alert">
          <p>{t('clesson.loadError')}</p>
          <button type="button" className="cl-btn" onClick={retry}>{t('clesson.retry')}</button>
        </div>
      )}
      {state.status === 'loading' && (
        <div aria-busy="true" aria-label={t('clesson.loading')} className="space-y-5">
          {[0, 1, 2].map((i) => (
            <div key={i} className="plate read cl-skeleton" aria-hidden="true" />
          ))}
        </div>
      )}
      {state.status === 'ready' && (
        <div className="cl-layout">
          <SectionNav active={active} />
          <LessonSections lesson={state.lesson} />
        </div>
      )}
      {state.status === 'ready' && <LessonNav id={id} order={order} course={COURSE} detail={detail} />}
    </div>
  );
}
