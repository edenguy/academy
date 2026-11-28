import { NavLink, Outlet, useLocation } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { useEffect } from 'react';
import { clsx } from 'clsx';
import { Icon } from '@/components/ui/Icon';
import { Logo } from '@/components/Logo';
import { FeedbackWidget } from '@/components/FeedbackWidget';
import { AchievementToast } from './AchievementToast';
import { PaperField, PaperToggle } from '@/paper/Paper';
import { useAmbient } from '@bench/audio/useAmbient';
import { useLocale, useThemeToggle } from './providers';

function QuickToggles() {
  const { t } = useTranslation();
  const { locale, setLocale } = useLocale();
  const { theme, toggleTheme } = useThemeToggle();
  const { enabled: musicOn, toggle: toggleMusic } = useAmbient();
  return (
    <div className="elev-0 flex shrink-0 items-center gap-0.5 rounded-pill p-1">
      <PaperToggle />
      <button
        type="button"
        onClick={toggleMusic}
        className={clsx(
          'inline-flex items-center justify-center w-9 h-9 rounded-pill transition-colors',
          musicOn ? 'bg-accent-soft text-accent' : 'text-ink-2 hover:text-ink',
        )}
        aria-label={t('settings.music')}
        aria-pressed={musicOn}
        title={t('settings.music')}
      >
        <Icon name={musicOn ? 'speaker' : 'speakerMute'} size={17} />
      </button>
      <button
        type="button"
        onClick={() => setLocale(locale === 'he' ? 'en' : 'he')}
        className="inline-flex items-center justify-center w-9 h-9 rounded-pill text-[13px] font-semibold text-ink-2 hover:text-ink transition-colors"
        aria-label={t('settings.language')}
      >
        {locale === 'he' ? 'EN' : 'עב'}
      </button>
      <button
        type="button"
        onClick={toggleTheme}
        className="inline-flex items-center justify-center w-9 h-9 rounded-pill text-ink-2 hover:text-ink transition-colors"
        aria-label={t('settings.theme')}
        title={t('settings.theme')}
      >
        <Icon name={theme === 'light' ? 'moon' : 'sun'} size={17} />
      </button>
    </div>
  );
}

export function Shell() {
  const { t } = useTranslation();
  const { pathname } = useLocation();

  useEffect(() => {
    window.scrollTo({ top: 0, behavior: 'instant' as ScrollBehavior });
  }, [pathname]);

  return (
    <div className="min-h-dvh flex flex-col">
      <PaperField />
      <a
        href="#content"
        onClick={(e) => {
          e.preventDefault();
          const el = document.getElementById('content');
          if (el) {
            el.setAttribute('tabindex', '-1');
            el.focus({ preventScroll: false });
          }
        }}
        className="sr-only focus:not-sr-only focus:fixed focus:top-2 focus:start-2 focus:z-50 bg-accent text-accent-ink px-3 py-2 rounded-lg"
      >
        {t('app.skipToContent')}
      </a>
      <header className="glass-bar sticky top-0 z-30">
        <div className="flex items-center justify-between px-4 md:px-8 h-[60px] max-w-5xl w-full mx-auto">
          <NavLink to="/" className="flex min-w-0 items-center gap-2.5">
            <Logo size={40} />
            <div className="min-w-0 truncate font-display font-bold text-[17px] text-ink leading-tight">{t('app.name')}</div>
          </NavLink>
          <QuickToggles />
        </div>
      </header>
      <main
        id="content"
        className="flex-1 min-w-0 px-4 md:px-8 pt-5 md:pt-8 max-w-5xl w-full mx-auto"
        style={{ paddingBottom: 'calc(var(--fab-clearance) + env(safe-area-inset-bottom))' }}
      >
        <Outlet />
      </main>
      <FeedbackWidget />
      <AchievementToast />
    </div>
  );
}
