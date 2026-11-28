import { useEffect, useReducer } from 'react';
import { useTranslation } from 'react-i18next';
import { motion, AnimatePresence, useReducedMotion } from 'motion/react';
import { useProgress } from '@/progress/store';
import { Icon } from '@/components/ui/Icon';
import { currentToast, initialToastState, toastReducer } from '@bench/app/toastMachine';

/**
 * Watches the achievements map and celebrates each newly unlocked one once — same
 * watch-the-map-and-diff pattern as apps/nitrox/src/app/AchievementToast.tsx. Achievements
 * already unlocked when the app loaded (returning visitor, persisted state) are not
 * re-announced.
 */
export function AchievementToast() {
  const { t } = useTranslation();
  const achievements = useProgress((s) => s.achievements);
  const hydrated = useProgress((s) => s.hydrated);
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
            className="pointer-events-auto elev-1 solid px-4 py-3 flex items-center gap-3 max-w-sm shadow-[0_12px_40px_-12px_var(--glow)]"
            role="status"
          >
            <span className="grid place-items-center w-10 h-10 rounded-pill bg-accent-2-soft text-accent-2 shrink-0">
              <Icon name="trophy" size={22} />
            </span>
            <div className="min-w-0">
              <div className="text-[11px] font-semibold uppercase tracking-[0.12em] text-accent-2">{t('dashboard.achievementUnlocked')}</div>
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
