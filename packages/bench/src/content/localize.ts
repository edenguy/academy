import type { Locale, LocalizedText } from './types';

export type { Locale };

export function pick(text: LocalizedText | undefined, locale: Locale): string {
  if (!text) return '';
  return (locale === 'he' ? text.he : undefined) ?? text.en;
}
