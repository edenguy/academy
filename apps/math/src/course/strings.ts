// Helpers for the strings a course carries in its own definition (spec 19.1 item 5).

import type { Localized } from './types';

/** The string for a locale; anything but `he` is English. */
export function pickLocalized(value: Localized, locale: string): string {
  return locale === 'he' ? value.he : value.en;
}

/** Replace `{{name}}` with the value of `vars.name`. A name with no value stays as written. */
export function fill(template: string, vars: Record<string, string | number>): string {
  return template.replace(/\{\{\s*(\w+)\s*\}\}/g, (whole, name: string) =>
    name in vars ? String(vars[name]) : whole,
  );
}
