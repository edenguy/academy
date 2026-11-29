import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import en from './locales/en.json';
import he from './locales/he.json';
import { CORE_035572 } from '@/course/courses/035572/core';
import { CORE_035571 } from '@/course/courses/035571/core';
import type { Locale } from '@bench/content/localize';
import {
  applyLocaleToDocument as applyLocale,
  DEFAULT_LOCALE,
  LOCALES,
  localeDir,
  readStoredLocale as readLocale,
} from '@bench/i18n/locale';

/** The key the pre-paint script in index.html also reads. */
const LOCALE_KEY = 'academy-math:locale';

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
  // `required` feeds the track-complete achievement text, which the shared toast renders without
  // parameters; the number comes from the outline, never retyped.
  interpolation: { escapeValue: false, defaultVariables: {
      required: CORE_035572.lessons.filter((l) => !l.optional).length,
      required571: CORE_035571.lessons.filter((l) => !l.optional).length,
    },
  },
  returnEmptyString: false,
});

export default i18n;
