import { describe, expect, it } from 'vitest';
// `@` is whichever app is running the test: this is the one place the package reads from an app.
import en from '@/i18n/locales/en.json';
import he from '@/i18n/locales/he.json';
import { BENCH_REQUIRED_KEYS } from './requiredKeys';

type Tree = { [k: string]: string | Tree };
function flat(o: Tree, prefix = ''): Record<string, string> {
  const out: Record<string, string> = {};
  for (const [k, v] of Object.entries(o)) {
    if (typeof v === 'string') out[prefix + k] = v;
    else Object.assign(out, flat(v, `${prefix}${k}.`));
  }
  return out;
}
const E = flat(en as Tree);
const H = flat(he as Tree);

describe('shared Bench UI strings', () => {
  it('every key a shared component reads is a non-empty string in en and he', () => {
    for (const k of BENCH_REQUIRED_KEYS) {
      expect(E[k]?.trim().length, `en ${k}`).toBeGreaterThan(0);
      expect(H[k]?.trim().length, `he ${k}`).toBeGreaterThan(0);
    }
  });

  it('en and he have the same set of keys', () => {
    expect(Object.keys(H).sort()).toEqual(Object.keys(E).sort());
  });
});
