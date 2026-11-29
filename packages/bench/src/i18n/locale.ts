import type { Locale } from '../content/types';

export const LOCALES: { code: Locale; label: string; dir: 'ltr' | 'rtl' }[] = [
  { code: 'en', label: 'English', dir: 'ltr' },
  { code: 'he', label: 'עברית', dir: 'rtl' },
];

export function localeDir(locale: Locale): 'ltr' | 'rtl' {
  return locale === 'he' ? 'rtl' : 'ltr';
}

/** Hebrew is the product's default language; English is an explicit opt-in. */
export const DEFAULT_LOCALE: Locale = 'he';

/** The locale saved under `storageKey` (the key the pre-paint script in index.html reads too). */
export function readStoredLocale(storageKey: string): Locale {
  try {
    const l = localStorage.getItem(storageKey);
    if (l === 'he' || l === 'en') return l;
  } catch {
    /* ignore */
  }
  return DEFAULT_LOCALE;
}

/** Sets <html lang/dir> and mirrors the locale to `storageKey`. */
export function applyLocaleToDocument(locale: Locale, storageKey: string): void {
  document.documentElement.lang = locale;
  document.documentElement.dir = localeDir(locale);
  try {
    localStorage.setItem(storageKey, locale);
  } catch {
    /* ignore */
  }
}
