import { useReducer } from 'react';
import { useTranslation } from 'react-i18next';
import { clsx } from 'clsx';
import { pick } from '../content/localize';
import type { BenchQuestion, Locale } from '../content/types';
import { Button } from '../ui/Button';
import { Icon } from '../ui/Icon';
import { Rich } from '../ui/Rich';
import { Card } from '../ui/Card';
import { LessonSignature, type SignatureDraw } from './LessonSignature';
import { canCheckDraft, initialQuizState, isAnswerCorrect, quizReducer } from './quizMachine';

const HE_LETTERS = ['א', 'ב', 'ג', 'ד', 'ה', 'ו'];
const EN_LETTERS = ['A', 'B', 'C', 'D', 'E', 'F'];

export function Quiz({
  questions,
  locale,
  onAllDone,
  onAnswer,
  signature,
  resultTone = 'status',
}: {
  questions: BenchQuestion[];
  locale: Locale;
  onAllDone?: () => void;
  /** Called once per check, with the question's id and whether that check was correct — the
   * lesson page wires this into the progress store's `recordAttempt` (an answer that's
   * retried after "try again" is a second attempt, same as a learner really re-answering). */
  onAnswer?: (questionId: string, correct: boolean) => void;
  /** The lesson's own LessonSignature drawing, shown drawing itself in on the finished state
   * instead of a trophy (§5.7 #7) — computed by the calling page's per-subject mapping. */
  signature?: SignatureDraw;
  /** Colour of the "Correct" / "Not quite" heading: green / red by status, or plain ink. */
  resultTone?: 'status' | 'ink';
}) {
  const { t } = useTranslation();
  // One tagged state instead of five flags: see quizMachine.ts for the states and events.
  const [state, dispatch] = useReducer(quizReducer, questions.length, initialQuizState);

  const total = questions.length;
  const letters = locale === 'he' ? HE_LETTERS : EN_LETTERS;

  function check(q: BenchQuestion) {
    if (state.kind !== 'answering') return;
    const correct = isAnswerCorrect(q, state.choice, state.text);
    dispatch({ type: 'check', correct });
    onAnswer?.(q.id, correct);
  }

  function next() {
    if (state.kind !== 'right') return;
    dispatch({ type: 'next', total });
    if (state.index + 1 >= total) onAllDone?.();
  }

  if (state.kind === 'finished') {
    return (
      <Card variant="card" className="read text-center space-y-4">
        <div className="relative mx-auto w-14 h-14 rounded-pill bg-good-soft grid place-items-center">
          <Icon name="check" size={28} className="text-good anim-pop" />
        </div>
        <p className="text-ink font-semibold text-[17px]">{t('quiz.finished')}</p>
        {signature && (
          <div className="h-10">
            <LessonSignature draw={signature} drawIn />
          </div>
        )}
        <Button variant="secondary" onClick={() => dispatch({ type: 'retake' })}>
          <Icon name="refresh" size={16} /> {t('quiz.retake')}
        </Button>
      </Card>
    );
  }

  const { index, choice: mcqChoice, text: numericInput, wiggle: wiggleKey } = state;
  const checked = state.kind === 'wrong' || state.kind === 'right';
  const isCorrect = state.kind === 'right';
  const q = questions[index]!;
  const canCheck = canCheckDraft(q, mcqChoice, numericInput);

  return (
    <Card variant="card" className="read space-y-4">
      <div className="flex items-center gap-3" aria-live="polite">
        <div className="flex-1 flex gap-1.5" aria-hidden="true">
          {Array.from({ length: total }).map((_, i) => (
            <span
              key={i}
              className={clsx(
                'h-1.5 flex-1 rounded-pill transition-colors duration-[220ms]',
                i < index ? 'bg-good-fill' : i === index ? 'bg-accent' : 'bg-surface-3',
              )}
            />
          ))}
        </div>
        <span className="text-[12.5px] text-muted shrink-0">{t('quiz.progress', { current: index + 1, total })}</span>
      </div>

      <Rich text={pick(q.prompt, locale)} className="text-ink font-medium text-[17px] lesson-prose" />

      {q.type === 'mcq' ? (
        <div className="space-y-2">
          {q.choices.map((choice, i) => {
            const picked = mcqChoice === i;
            const showState = checked && picked;
            const letter = letters[i] ?? String(i + 1);
            return (
              <button
                key={i}
                type="button"
                disabled={checked && isCorrect}
                onClick={() => dispatch({ type: 'choose', choice: i })}
                className={clsx(
                  'elev-0 w-full text-start rounded-[var(--r-md)] px-4 py-3 flex gap-3 items-start text-[15px] transition-[border-color,background-color,transform] duration-[160ms]',
                  showState && isCorrect && 'border-2 border-good-fill bg-good-soft',
                  showState && !isCorrect && 'border-2 border-critical-fill bg-critical-soft',
                  !showState && picked && 'border-2 border-accent bg-accent-soft',
                  !picked && 'border border-line bg-surface-2 hover:border-line-strong hover:-translate-y-px',
                )}
              >
                <span
                  key={wiggleKey}
                  className={clsx(
                    'num shrink-0 w-[26px] h-[26px] rounded-pill grid place-items-center font-mono text-[13px] font-semibold',
                    showState && isCorrect && 'bg-good-fill text-white',
                    showState && !isCorrect && 'bg-critical-fill text-white anim-wiggle',
                    !showState && picked && 'bg-accent text-accent-ink',
                    !picked && 'bg-surface-3 text-ink-2',
                  )}
                >
                  {showState && isCorrect ? <Icon name="check" size={14} /> : showState && !isCorrect ? <Icon name="x" size={14} /> : letter}
                </span>
                <Rich text={pick(choice, locale)} className="text-ink-2" />
              </button>
            );
          })}
        </div>
      ) : (
        <input
          type="text"
          inputMode="decimal"
          value={numericInput}
          onChange={(e) => dispatch({ type: 'edit', text: e.target.value })}
          placeholder={t('quiz.numericPlaceholder')}
          className="elev-0 num w-full h-12 px-4 text-lg font-semibold text-ink outline-none focus:border-accent focus:ring-4 focus:ring-accent-soft transition-shadow"
        />
      )}

      {checked && (
        <div className={clsx('rounded-[var(--r-md)] p-4 flex gap-3 anim-pop', isCorrect ? 'bg-good-soft' : 'bg-critical-soft')}>
          <Icon name={isCorrect ? 'check' : 'alert'} size={20} className={clsx('shrink-0 mt-0.5', isCorrect ? 'text-good-fill' : 'text-critical-fill')} />
          <div className="min-w-0">
            <div className={clsx('font-semibold', resultTone === 'ink' ? 'text-ink' : isCorrect ? 'text-good' : 'text-critical')}>
              {isCorrect ? t('quiz.correct') : t('quiz.incorrect')}
            </div>
            <Rich text={pick(q.explanation, locale)} className="text-ink-2 text-sm mt-1" />
          </div>
        </div>
      )}

      <div className="flex justify-end gap-3" data-fab-avoid>
        {!checked && (
          <Button onClick={() => check(q)} disabled={!canCheck} className="w-full sm:w-auto">
            {t('quiz.check')}
          </Button>
        )}
        {checked && !isCorrect && (
          <Button variant="secondary" onClick={() => dispatch({ type: 'retry' })} className="w-full sm:w-auto">
            {t('quiz.tryAgain')}
          </Button>
        )}
        {checked && isCorrect && (
          <Button variant="good" onClick={next} className="w-full sm:w-auto">
            {t('quiz.next')} <Icon name="arrow" size={16} className="rtl:-scale-x-100" />
          </Button>
        )}
      </div>
    </Card>
  );
}
