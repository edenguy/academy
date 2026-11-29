import { useEffect, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { Blocks } from './Blocks';
import { Reveal } from './Reveal';
import { markSelfCheck, useProgress } from '@/progress/store';
import type { SelfCheckMark, SelfCheckMarks } from '@/progress/selfCheck';
import type { Block, SelfCheckItem } from './schema';

const NO_MARKS: SelfCheckMarks = {};

function Question({ lessonId, item, mark }: { lessonId: string; item: SelfCheckItem; mark?: SelfCheckMark }) {
  const { t } = useTranslation();
  const [shown, setShown] = useState(false);
  const set = (value: SelfCheckMark) => markSelfCheck(lessonId, item.n, value);
  const choice = (value: SelfCheckMark, label: string) => (
    <button type="button" className="cl-btn cl-mark" aria-pressed={mark === value} onClick={() => set(value)}>
      {label}
    </button>
  );
  return (
    <li className="elev-0 cl-well">
      <div className="cl-example-head">
        <span className="cl-key num" dir="ltr">{item.n}</span>
        {mark === 'review' && <span className="cl-chip cl-review" dir="auto">{t('clesson.check.reviewChip')}</span>}
      </div>
      <div className="cl-prose lesson-prose"><Blocks blocks={item.question} /></div>
      <Reveal show={t('clesson.check.show')} hide={t('clesson.check.hide')} onChange={setShown}>
        <div className="cl-prose lesson-prose"><Blocks blocks={item.answer} /></div>
      </Reveal>
      {shown && (
        <div className="cl-marks">
          {choice('knew', t('clesson.check.knew'))}
          {choice('review', t('clesson.check.review'))}
        </div>
      )}
    </li>
  );
}

/**
 * The self-marked check (spec 4.4). The app cannot grade an open answer and does not pretend to:
 * the learner reveals the model answer and marks "knew it" or "not yet" (changeable). The lesson
 * is completed once every question is marked, either way. No score, no colour judgement, and
 * nothing here touches `attempts`.
 */
export function SelfCheck({ lessonId, items, lead }: { lessonId: string; items: SelfCheckItem[]; lead?: Block[] }) {
  const { t } = useTranslation();
  const hydrated = useProgress((s) => s.hydrated);
  const marks = useProgress((s) => s.selfCheck[lessonId]) ?? NO_MARKS;
  const completeLesson = useProgress((s) => s.completeLesson);

  const total = items.length;
  const done = items.filter((q) => marks[q.n]).length;
  const review = items.filter((q) => marks[q.n] === 'review').length;
  const finished = total > 0 && done === total;

  // Waits for hydration so a completion is never written against a not-yet-merged snapshot;
  // completeLesson ignores a lesson that is already done, so this runs its effect once.
  useEffect(() => {
    if (hydrated && finished) completeLesson(lessonId);
  }, [hydrated, finished, lessonId, completeLesson]);

  return (
    <>
      {lead && <div className="cl-prose lesson-prose"><Blocks blocks={lead} /></div>}
      <p className="cl-legend">{t('clesson.check.intro')}</p>
      <p className="cl-count" dir="auto">{t('clesson.check.count', { done, total })}</p>
      <ol className="cl-wells">
        {items.map((q) => (
          <Question key={q.n} lessonId={lessonId} item={q} mark={marks[q.n]} />
        ))}
      </ol>
      <div role="status" className="cl-done" data-fab-avoid="">
        {hydrated && finished && (
          <>
            <p>{t('clesson.done')}</p>
            {review > 0 && <p>{t('clesson.doneReview', { count: review })}</p>}
          </>
        )}
      </div>
    </>
  );
}
