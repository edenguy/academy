import { useTranslation } from 'react-i18next';
import { useLocale } from '@/app/providers';
import { Icon } from '@/components/ui/Icon';

/** Shown on course pages in English mode only: the course itself is written in Hebrew. */
export function HebrewOnlyNote() {
  const { t } = useTranslation();
  const { locale, setLocale } = useLocale();
  if (locale !== 'en') return null;
  return (
    <div role="note" className="plate read cl-note">
      <Icon name="globe" size={20} className="text-accent shrink-0" />
      <p className="text-[15px] text-ink-2 flex-1">{t('course.enNote')}</p>
      <button type="button" className="cl-btn" onClick={() => setLocale('he')}>
        {t('course.enNoteCta')}
      </button>
    </div>
  );
}
