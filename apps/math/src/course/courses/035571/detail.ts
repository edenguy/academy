// CourseDetail for questionnaire 035571: one lazy chunk, loaded by the course page and the lesson
// page through loadCourseDetail('035571'). Titles and dependencies come from outline.ts.

import type { CourseDetail, Localized } from '../../types';
import type { CourseLesson } from '../../schema';
import { LESSONS, TOPICS } from './outline';

// Hebrew only (Guy, 29.11.2026): `en` carries the same Hebrew text; nothing is translated.
const H = (he: string) => ({ he, en: he });

type Loader = () => Promise<CourseLesson>;
const dir = '../../../../curriculum/035571/lessons/';

const topicTitle: Record<string, Localized> = {
  sequences: H("סדרה הנדסית"),
  probability: H("הסתברות"),
  geometry: H("גאומטריה במישור"),
  trig: H("טריגונומטריה במישור"),
  functions: H("חקירת פונקציות"),
  integrals: H("אינטגרל"),
  induction: H("אינדוקציה מתמטית"),
};

/**
 * The production build ships only the published lessons: one explicit lazy import each, so a
 * plan nobody approved is never in docs/. This list must equal CORE_035571.published (a test checks).
 * Each import is a literal so Vite can split it into its own chunk. Nothing is published yet.
 */
const publishedLoaders: Record<string, Loader> = {};

// The dev server opens every plan, for reading before publishing. `import.meta.env.DEV` is a
// build-time constant, so the glob below is dropped from the production bundle. No plan files
// exist yet, so the glob is empty.
const loaders: Record<string, Loader> = import.meta.env.DEV
  ? Object.fromEntries(
      Object.entries(
        import.meta.glob<CourseLesson>('../../../../curriculum/035571/lessons/*.md', { query: '?plan', import: 'default' }),
      ).map(([path, load]) => [path.slice(dir.length, -'.md'.length), load]),
    )
  : publishedLoaders;

const detail: CourseDetail = {
  topics: Object.fromEntries(
    TOPICS.map((t) => [t.id, { title: topicTitle[t.id]!, hours: t.hours, first: t.first, last: t.last }]),
  ),
  titles: Object.fromEntries(LESSONS.map((l) => [l.id, l.title])),
  requires: Object.fromEntries(LESSONS.map((l) => [l.id, l.requires])),
  strings: {
    lede: H("{{total}} שיעורים בשבעה נושאים, לפי תוכניות הלימודים של 5 יח\"ל לכיתות י' ו-י\"א. בכל שיעור הסבר מלא, דוגמאות פתורות, תרגול מדורג עם פתרונות, ומבדק הבנה."),
    whereToStartBody: H("שיעורים 01, 07, 14, 28 ו-36 נשענים רק על חומר מכיתות קודמות, ולכן אפשר להתחיל מכל אחד מחמשת הנושאים הראשונים. האינטגרל נשען על שיעורים בחקירת פונקציות, והאינדוקציה על שיעורים בסדרות."),
  },
  loaders,
  publishedLoaders,
};

export default detail;
