import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import en from './locales/en.json';
import he from './locales/he.json';
import type { Locale } from '@bench/content/localize';
import {
  applyLocaleToDocument as applyLocale,
  DEFAULT_LOCALE,
  LOCALES,
  localeDir,
  readStoredLocale as readLocale,
} from '@bench/i18n/locale';

/** The key the pre-paint script in index.html also reads. */
const LOCALE_KEY = 'academy-codegraph:locale';

export { DEFAULT_LOCALE, LOCALES, localeDir };

export function readStoredLocale(): Locale {
  return readLocale(LOCALE_KEY);
}

export function applyLocaleToDocument(locale: Locale): void {
  applyLocale(locale, LOCALE_KEY);
}

void i18n.use(initReactI18next).init({
  resources: { en: { translation: en }, he: { translation: he } },
  lng: readStoredLocale(),
  // English carries the full string set, so it is the fallback for any missing key.
  fallbackLng: 'en',
  interpolation: { escapeValue: false },
  returnEmptyString: false,
});

export default i18n;
