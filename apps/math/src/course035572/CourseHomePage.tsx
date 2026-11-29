import './course.css';
import { useEffect, useMemo, useState } from 'react';
import { Link, Navigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Icon } from '@bench/ui/Icon';
import { LinkButton, buttonClass } from '@bench/ui/Button';
import { ProgressRing } from '@bench/ui/ProgressRing';
import { useLocale } from '@/app/providers';
import { useProgress } from '@/progress/store';
import { HebrewOnlyNote } from './HebrewOnlyNote';
import { COURSE, LESSONS, ORDERS, TOPICS, type OrderId, type OutlineLesson, type TopicId } from './outline';
import { computeTrackNext, computeTrackProgress, readCourseOrder, writeCourseOrder } from './progress';

const isOpen = (id: string) => COURSE.published.includes(id);
const he = (s: string) => (
  <bdi lang="he" dir="rtl">
    {s}
  </bdi>
);

// Wide layout: every topic group is open and has no toggle (the same 900 px as course.css's two columns).
const WIDE = '(min-width: 900px)';
function useWide(): boolean {
  const get = () => typeof window !== 'undefined' && typeof window.matchMedia === 'function' && window.matchMedia(WIDE).matches;
  const [wide, setWide] = useState(get);
  useEffect(() => {
    if (typeof window.matchMedia !== 'function') return;
    const mq = window.matchMedia(WIDE);
    const on = () => setWide(mq.matches);
    on();
    mq.addEventListener('change', on);
    return () => mq.removeEventListener('change', on);
  }, []);
  return wide;
}

/** `#/course/035572`: every topic and lesson of the course. Published lessons are plain links
 * (never locked); the rest are rows marked "being written". Spec 3.2. */
export default function CourseHomePage() {
  const { t } = useTranslation();
  const { dir } = useLocale();
  const completed = useProgress((s) => s.lessonsCompleted);
  const last = useProgress((s) => s.lastVisited);
  const [order, setOrder] = useState<OrderId>(readCourseOrder);
  const wide = useWide();
  // Narrow screens: a group is a disclosure. Until the learner taps one, exactly one is open
  // (the group of the next lesson, else the first in the chosen order); after that, their choices rule.
  const [opened, setOpened] = useState<TopicId[] | null>(null);
  const p = useMemo(() => computeTrackProgress(COURSE, completed), [completed]);
  const next = useMemo(() => computeTrackNext(COURSE, COURSE.published, completed, last, order), [completed, last, order]);

  if (COURSE.published.length === 0) return <Navigate to="/" replace />;

  const fraction = p.required === 0 ? 0 : p.done / p.required;
  const started = p.done + p.optionalDone > 0 || !!next?.resumed;
  const cta = next ? (next.resumed ? 'continue' : started ? 'continue' : 'start') : 'review';
  const target = next?.lesson ?? LESSONS.find((l) => isOpen(l.id));
  const publishedTopics = new Set(COURSE.published.map((id) => LESSONS.find((l) => l.id === id)?.topic)).size;
  const defaultOpen: TopicId = next?.lesson.topic ?? ORDERS[order][0];
  const isGroupOpen = (id: TopicId) => wide || (opened ? opened.includes(id) : id === defaultOpen);
  const toggle = (id: TopicId) =>
    setOpened((cur) => {
      const base = cur ?? [defaultOpen];
      return base.includes(id) ? base.filter((x) => x !== id) : [...base, id];
    });
  const pick = (o: OrderId) => {
    setOrder(o);
    writeCourseOrder(o);
  };

  const row = (l: OutlineLesson) => {
    const done = !!completed[l.id];
    const here = next?.resumed && next.lesson.id === l.id;
    const inner = (
      <>
        <span className="cl-key shrink-0 num">{l.number}</span>
        <span className="cl-row-title">{he(l.title)}</span>
        {l.optional && <span className="cl-chip shrink-0">{t('course.optionalChip')}</span>}
        {here && <span className="cl-chip cl-tag-curriculum shrink-0">{t('course.hereStopped')}</span>}
        {done && (
          <span className="cl-row-done shrink-0">
            <Icon name="check" size={16} /> <span className="sr-only sm:not-sr-only">{t('course.rowDone')}</span>
          </span>
        )}
        {!isOpen(l.id) && <span className="cl-chip shrink-0">{t('course.inWritingChip')}</span>}
      </>
    );
    return (
      <li key={l.id}>
        {isOpen(l.id) ? (
          <Link to={`/lesson/${l.id}`} className="cl-row cl-row-link">
            {inner}
          </Link>
        ) : (
          <div className="cl-row cl-row-off">{inner}</div>
        )}
      </li>
    );
  };

  return (
    <div className="space-y-5 cl-page" dir={dir}>
      <LinkButton to="/" variant="ghost" size="sm" className="plate-chip">
        <Icon name="arrow" size={16} className="rotate-180 rtl:rotate-0" /> {t('course.back')}
      </LinkButton>

      <header className="plate read cl-header">
        <div className="cl-chips">
          <span className="cl-chip cl-tag-curriculum">{t('course.eyebrow')}</span>
          <span className="cl-chip">{t('course.hebrewOnlyChip')}</span>
        </div>
        <h1>{t('course.title')}</h1>
        <p className="cl-disclaimer m-0">{t('course.disclaimer')}</p>
        <p className="text-[15px] text-ink-2 m-0 max-w-[68ch]">{t('course.lede', { total: LESSONS.length })}</p>
      </header>

      <HebrewOnlyNote />

      <section className="plate read cl-track" aria-label={t('course.progress', { done: p.done, total: p.required })}>
        <ProgressRing value={fraction} size={64} stroke={7} className="shrink-0" label={`${Math.round(fraction * 100)}%`}>
          <span className="readout text-[14px] font-bold text-ink">{Math.round(fraction * 100)}%</span>
        </ProgressRing>
        <div className="min-w-0 flex-1 basis-44 text-sm">
          <div className="font-semibold text-ink num">{t('course.progress', { done: p.done, total: p.required })}</div>
          {p.optionalDone > 0 && <div className="text-ink-2">{t('course.optionalDone', { count: p.optionalDone })}</div>}
          <div className="text-ink-2">{t('course.publishedSoFar', { count: COURSE.published.length })}</div>
        </div>
        {target && (
          <Link to={`/lesson/${target.id}`} className={buttonClass(cta === 'review' ? 'secondary' : 'primary', 'md')} data-fab-avoid>
            <Icon name={cta === 'review' ? 'refresh' : 'play'} size={17} /> {t(`course.${cta}`)}
          </Link>
        )}
      </section>

      {publishedTopics >= 2 && !started && (
        <section className="plate read">
          <h2 className="text-[17px] font-bold text-ink m-0">{t('course.whereToStart')}</h2>
          <p className="text-[15px] text-ink-2 mt-1 mb-0 max-w-[68ch]">{t('course.whereToStartBody')}</p>
        </section>
      )}

      <section className="plate read">
        <div role="radiogroup" aria-label={t('course.orderLabel')} className="cl-seg">
          {(Object.keys(ORDERS) as OrderId[]).map((o) => (
            <button
              key={o}
              type="button"
              role="radio"
              aria-checked={order === o}
              className="cl-seg-btn"
              onClick={() => pick(o)}
            >
              {t(o === 'curriculum' ? 'course.orderCurriculum' : 'course.orderLayout')}
            </button>
          ))}
        </div>
        {order === 'layout' && <p className="text-[14px] text-ink-2 m-0 max-w-[68ch]">{t('course.orderNote')}</p>}
      </section>

      {ORDERS[order].map((id) => {
        const topic = TOPICS.find((x) => x.id === id)!;
        const lessons = LESSONS.filter((l) => l.topic === id);
        const required = lessons.filter((l) => !l.optional);
        const extra = lessons.filter((l) => l.optional);
        const tp = p.byTopic[id];
        const open = isGroupOpen(id);
        const meta = (
          <span className="text-[13px] text-ink-2 num">
            {t('course.topicHours', { hours: topic.hours })} · {t('course.topicProgress', { done: tp.done, total: tp.total })}
          </span>
        );
        return (
          <section key={id} className="plate read cl-topic" aria-labelledby={`cl-topic-${id}`}>
            {wide ? (
              <div className="cl-topic-head">
                <h2 id={`cl-topic-${id}`}>{t(`course.topic.${id}`)}</h2>
                {meta}
              </div>
            ) : (
              <h2 id={`cl-topic-${id}`} className="cl-topic-h">
                <button
                  type="button"
                  className="cl-topic-toggle"
                  aria-expanded={open}
                  aria-controls={`cl-body-${id}`}
                  onClick={() => toggle(id)}
                >
                  <span className="cl-topic-name">{t(`course.topic.${id}`)}</span>
                  {meta}
                  <Icon name="arrow" size={18} className="cl-topic-chev shrink-0" />
                </button>
              </h2>
            )}
            <div id={`cl-body-${id}`} hidden={!open} className={wide ? '' : 'cl-topic-body'}>
              <ol className="cl-rows cl-rows-2" style={{ ['--cl-rows' as string]: Math.ceil(required.length / 2) }}>{required.map(row)}</ol>
              {extra.length > 0 && (
                <>
                  <p className="cl-caption">{t('course.optionalCaption')}</p>
                  <ol className="cl-rows">{extra.map(row)}</ol>
                </>
              )}
            </div>
          </section>
        );
      })}
    </div>
  );
}
