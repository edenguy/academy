import { COURSE_LESSON_ID } from '../course/schema';

// The course's self-check marks (spec 4.4, 9.1): per lesson, per question number, 'knew' or
// 'review'. Pure functions only; the store wires them in as its extension.

export type SelfCheckMark = 'knew' | 'review';
export type SelfCheckMarks = Record<number, SelfCheckMark>;
export type SelfCheckState = Record<string, SelfCheckMarks>;

/** Same pattern as a course lesson id (schema.ts): `NN-slug` or `CCC-NN-slug`. */
export const LESSON_ID_PATTERN = COURSE_LESSON_ID;
const MAX_QUESTION = 20;

const isRecord = (v: unknown): v is Record<string, unknown> => !!v && typeof v === 'object' && !Array.isArray(v);

/**
 * Cleans whatever came out of storage into `selfCheck`. Not an object, or missing (a record
 * written before this field existed): `{}`. Keeps only entries whose lesson id matches the id
 * pattern, whose key is an integer from 1 to 20 and whose value is one of the two strings.
 * Lessons left with no valid mark are dropped.
 */
export function sanitiseSelfCheck(raw: unknown): SelfCheckState {
  if (!isRecord(raw)) return {};
  const out: SelfCheckState = {};
  for (const [id, marks] of Object.entries(raw)) {
    if (!LESSON_ID_PATTERN.test(id) || !isRecord(marks)) continue;
    const clean: SelfCheckMarks = {};
    for (const [key, value] of Object.entries(marks)) {
      if (!/^[0-9]+$/.test(key)) continue;
      const n = Number(key);
      if (!Number.isInteger(n) || n < 1 || n > MAX_QUESTION) continue;
      if (value === 'knew' || value === 'review') clean[n] = value;
    }
    if (Object.keys(clean).length > 0) out[id] = clean;
  }
  return out;
}

/** The union of two `selfCheck` maps; per question, the in-memory mark wins over the saved one. */
export function mergeSelfCheck(saved: SelfCheckState, current: SelfCheckState): SelfCheckState {
  const out: SelfCheckState = {};
  for (const id of new Set([...Object.keys(saved), ...Object.keys(current)])) {
    out[id] = { ...saved[id], ...current[id] };
  }
  return out;
}

/** A new `selfCheck` map with one question marked; the input is not changed. */
export function withMark(state: SelfCheckState, lessonId: string, n: number, value: SelfCheckMark): SelfCheckState {
  return { ...state, [lessonId]: { ...state[lessonId], [n]: value } };
}
