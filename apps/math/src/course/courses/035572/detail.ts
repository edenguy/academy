// CourseDetail for questionnaire 035572: one lazy chunk, loaded by the course page and the lesson
// page through loadCourseDetail('035572'). Titles and dependencies come from outline.ts.

import type { CourseDetail, Localized } from '../../types';
import type { CourseLesson } from '../../schema';
import { LESSONS, TOPICS } from './outline';

type Loader = () => Promise<CourseLesson>;
const dir = '../../../../curriculum/035572/lessons/';

const topicTitle: Record<string, Localized> = {
  vectors: { he: "וקטורים", en: "Vectors" },
  analytic: { he: "גאומטריה אנליטית", en: "Analytic geometry" },
  calculus: { he: "חדו\"א של פונקציות מעריכיות ולוגריתמיות", en: "Calculus of exponential and logarithmic functions" },
  complex: { he: "מספרים מרוכבים", en: "Complex numbers" },
};

/**
 * The production build ships only the published lessons: one explicit lazy import each, so a
 * plan nobody approved is never in docs/. This list must equal CORE_035572.published (a test checks).
 * Each import is a literal so Vite can split it into its own chunk.
 */
const publishedLoaders: Record<string, Loader> = {
  '01-vectors-intro': () => import('../../../../curriculum/035572/lessons/01-vectors-intro.md?plan').then((m) => m.default),
  '02-linear-combination': () => import('../../../../curriculum/035572/lessons/02-linear-combination.md?plan').then((m) => m.default),
  '03-linear-dependence': () => import('../../../../curriculum/035572/lessons/03-linear-dependence.md?plan').then((m) => m.default),
};

// The dev server opens every plan, for reading before publishing. `import.meta.env.DEV` is a
// build-time constant, so the glob below is dropped from the production bundle.
const loaders: Record<string, Loader> = import.meta.env.DEV
  ? Object.fromEntries(
      Object.entries(
        import.meta.glob<CourseLesson>('../../../../curriculum/035572/lessons/*.md', { query: '?plan', import: 'default' }),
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
    lede: {
      he: "{{total}} שיעורים בארבעה נושאים, לפי תוכנית הלימודים של 5 יח\"ל לכיתה י\"ב. בכל שיעור הסבר מלא, דוגמאות פתורות, תרגול מדורג עם פתרונות, ומבדק הבנה.",
      en: "{{total}} lessons in four topics, following the 5-unit curriculum for grade 12. Each lesson has a full explanation, worked examples, graded practice with solutions, and a self-check.",
    },
    whereToStartBody: {
      he: "אפשר להתחיל מכל אחד מארבעת הנושאים. כל אחד מהם נשען רק על חומר של כיתות קודמות.",
      en: "You can start from any of the four topics. Each one rests only on material from earlier grades.",
    },
    orderNote: {
      he: "פריסת ההוראה של משרד החינוך לשנת תשפ\"ז ממליצה על סדר אחר מזה של התוכנית. זו המלצה בלבד, ושני הסדרים אפשריים. מספרי השיעורים לא משתנים.",
      en: "The Ministry's teaching layout for 2026-27 recommends a different order from the curriculum's. It is only a recommendation, and both orders work. Lesson numbers do not change.",
    },
  },
  loaders,
  publishedLoaders,
};

export default detail;
