import { useEffect, useReducer } from 'react';
import { useTranslation } from 'react-i18next';
import { clsx } from 'clsx';
import { motion, AnimatePresence, useReducedMotion } from 'motion/react';
import { Icon } from '../ui/Icon';
import { currentToast, initialToastState, toastReducer } from './toastMachine';

/**
 * Watches the achievements map and celebrates each newly unlocked one once — same
 * watch-the-map-and-diff pattern as apps/nitrox/src/app/AchievementToast.tsx. Achievements
 * already unlocked when the app loaded (returning visitor, persisted state) are not
 * re-announced.
 */
export function AchievementToast({
  achievements,
  hydrated,
  look,
}: {
  /** The store's achievements map (id -> unlock time). */
  achievements: Readonly<Record<string, number | undefined>>;
  hydrated: boolean;
  /**
   * The app's own look. `surface` is a literal class string written in the app's source (so
   * Tailwind sees it), `tone` picks the badge colour, `caps` uppercases the small label.
   */
  look: { surface: string; tone: 'accent' | 'accent-2'; caps: boolean };
}) {
  const { t } = useTranslation();
  const reduced = useReducedMotion();
  // Waiting for storage, then watching for new ids: see toastMachine.ts.
  const [state, dispatch] = useReducer(toastReducer, initialToastState);

  useEffect(() => {
    dispatch({ type: 'sync', hydrated, ids: Object.keys(achievements) });
  }, [achievements, hydrated]);

  const current = currentToast(state);
  useEffect(() => {
    if (!current) return;
    const id = window.setTimeout(() => dispatch({ type: 'dismiss' }), 4200);
    return () => window.clearTimeout(id);
  }, [current]);

  return (
    <div className="fixed top-3 inset-x-3 md:top-6 md:inset-x-auto md:end-6 z-50 pointer-events-none flex justify-center md:justify-end" aria-live="polite">
      <AnimatePresence>
        {current && (
          <motion.div
            key={current}
            initial={reduced ? false : { opacity: 0, y: -16, scale: 0.96 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={reduced ? undefined : { opacity: 0, y: -10, scale: 0.98 }}
            transition={{ type: 'spring', stiffness: 420, damping: 30 }}
            className={clsx('pointer-events-auto px-4 py-3 flex items-center gap-3 max-w-sm', look.surface)}
            role="status"
          >
            <span className={clsx(
                'grid place-items-center w-10 h-10 rounded-pill shrink-0',
                look.tone === 'accent-2' ? 'bg-accent-2-soft text-accent-2' : 'bg-accent-soft text-accent',
              )}>
              <Icon name="trophy" size={22} />
            </span>
            <div className="min-w-0">
              <div
                className={clsx(
                  'text-[11px] font-semibold',
                  look.caps && 'uppercase tracking-[0.12em]',
                  look.tone === 'accent-2' ? 'text-accent-2' : 'text-accent',
                )}
              >{t('dashboard.achievementUnlocked')}</div>
              <div className="font-semibold text-ink leading-tight">{t(`achievements.${current}.title`)}</div>
              <div className="text-sm text-ink-2">{t(`achievements.${current}.body`)}</div>
            </div>
            <button type="button" onClick={() => dispatch({ type: 'dismiss' })} className="ms-auto text-muted hover:text-ink" aria-label={t('common.close')}>
              <Icon name="x" size={16} />
            </button>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
