// The course's table of contents: the one place where course-map facts are typed into code.
// `outline.test.ts` reads curriculum/035572/00-course-map.md and fails if anything here drifts
// from section ג (lessons, titles, dependencies, optional flags), section ד (the graph) and
// the section ב headings (hours). Every count the UI shows is computed from this file.

export type TopicId = 'vectors' | 'analytic' | 'calculus' | 'complex';

export interface TopicDef {
  id: TopicId;
  title: string;
  hours: number;
  /** Lesson numbers of the first and last lesson of the topic (inclusive). */
  first: number;
  last: number;
}

export interface OutlineLesson {
  /** File name without `.md`, e.g. '02-linear-combination'. */
  id: string;
  number: number;
  topic: TopicId;
  title: string;
  optional: boolean;
  /** Lesson ids this lesson depends on (the map's "תלוי ב" column). */
  requires: string[];
}

export interface CourseOutline {
  id: '035572';
  topics: TopicDef[];
  lessons: OutlineLesson[];
  /** Lessons a learner may open. Empty until a person adds an id after review. */
  published: string[];
}

export const TOPICS: TopicDef[] = [
  { id: 'vectors', title: 'וקטורים', hours: 50, first: 1, last: 15 },
  { id: 'analytic', title: 'גאומטריה אנליטית', hours: 40, first: 16, last: 28 },
  { id: 'calculus', title: 'חדו"א של פונקציות מעריכיות ולוגריתמיות', hours: 40, first: 29, last: 44 },
  { id: 'complex', title: 'מספרים מרוכבים', hours: 20, first: 45, last: 53 },
];

export const LESSONS: OutlineLesson[] = [
  { id: '01-vectors-intro', number: 1, topic: 'vectors', title: "מהו וקטור: גודל, כיוון ופעולות", optional: false, requires: [] },
  { id: '02-linear-combination', number: 2, topic: 'vectors', title: "צירוף לינארי: ישר ומישור", optional: false, requires: ['01-vectors-intro'] },
  { id: '03-linear-dependence', number: 3, topic: 'vectors', title: "תלות לינארית ויחידות ההצגה", optional: false, requires: ['02-linear-combination'] },
  { id: '04-vector-ratios-proofs', number: 4, topic: 'vectors', title: "יחסי קטעים והוכחות בווקטורים", optional: false, requires: ['03-linear-dependence'] },
  { id: '05-dot-product', number: 5, topic: 'vectors', title: "מכפלה סקלרית: זוויות ואורכים", optional: false, requires: ['01-vectors-intro', '02-linear-combination'] },
  { id: '06-dot-product-proofs', number: 6, topic: 'vectors', title: "ניצבות במרחב: הוכחות במכפלה סקלרית", optional: false, requires: ['05-dot-product', '02-linear-combination'] },
  { id: '07-vectors-coordinates', number: 7, topic: 'vectors', title: "וקטורים במערכת צירים במרחב", optional: false, requires: ['05-dot-product'] },
  { id: '08-line-parametric', number: 8, topic: 'vectors', title: "הצגה פרמטרית של ישר ומצב הדדי של ישרים", optional: false, requires: ['07-vectors-coordinates', '02-linear-combination'] },
  { id: '09-plane-representations', number: 9, topic: 'vectors', title: "מישור במרחב: הצגה פרמטרית ומשוואה", optional: false, requires: ['08-line-parametric', '03-linear-dependence', '05-dot-product'] },
  { id: '10-mutual-positions', number: 10, topic: 'vectors', title: "מצב הדדי: מישורים, ישר ומישור", optional: false, requires: ['09-plane-representations'] },
  { id: '11-space-angles', number: 11, topic: 'vectors', title: "זוויות במרחב", optional: false, requires: ['10-mutual-positions', '05-dot-product'] },
  { id: '12-space-distances', number: 12, topic: 'vectors', title: "מרחקים במרחב", optional: false, requires: ['10-mutual-positions', '05-dot-product'] },
  { id: '13-solids', number: 13, topic: 'vectors', title: "גופים במרחב: מנסרה ופירמידה", optional: false, requires: ['07-vectors-coordinates', '06-dot-product-proofs'] },
  { id: '14-space-calculations', number: 14, topic: 'vectors', title: "חישובים בגופים: זוויות, אורכים, שטחים ונפחים", optional: false, requires: ['13-solids', '11-space-angles', '12-space-distances'] },
  { id: '15-vectors-enrichment', number: 15, topic: 'vectors', title: "העשרה (רשות): מחלקות שקילות ו-n-יות", optional: true, requires: ['01-vectors-intro', '07-vectors-coordinates'] },
  { id: '16-points-lines', number: 16, topic: 'analytic', title: "נקודות וישרים: חלוקת קטע, מרחקים, מצבים הדדיים", optional: false, requires: [] },
  { id: '17-locus-line', number: 17, topic: 'analytic', title: "מקום גאומטרי: הרעיון, ומקומות שהם ישר", optional: false, requires: ['16-points-lines'] },
  { id: '18-circle-equation', number: 18, topic: 'analytic', title: "משוואת המעגל והשלמה לריבוע", optional: false, requires: ['16-points-lines'] },
  { id: '19-circle-tangent-positions', number: 19, topic: 'analytic', title: "משיק למעגל ומצבים הדדיים", optional: false, requires: ['18-circle-equation'] },
  { id: '20-circle-loci', number: 20, topic: 'analytic', title: "מקומות גאומטריים שהם מעגל", optional: false, requires: ['18-circle-equation', '17-locus-line'] },
  { id: '21-parabola-definition', number: 21, topic: 'analytic', title: "פרבולה: מוקד, מדריך ומשוואה קנונית", optional: false, requires: ['17-locus-line'] },
  { id: '22-parabola-tangent-loci', number: 22, topic: 'analytic', title: "פרבולה: משיק, מצבים הדדיים ומקומות גאומטריים", optional: false, requires: ['21-parabola-definition', '19-circle-tangent-positions'] },
  { id: '23-ellipse-definition', number: 23, topic: 'analytic', title: "אליפסה: שתי הגדרות ומשוואה קנונית", optional: false, requires: ['17-locus-line', '18-circle-equation'] },
  { id: '24-ellipse-positions-loci', number: 24, topic: 'analytic', title: "אליפסה: מצבים הדדיים ומקומות גאומטריים", optional: false, requires: ['23-ellipse-definition', '19-circle-tangent-positions'] },
  { id: '25-hyperbola-definition', number: 25, topic: 'analytic', title: "היפרבולה: הגדרה, משוואה קנונית ואסימפטוטות", optional: false, requires: ['17-locus-line', '23-ellipse-definition'] },
  { id: '26-hyperbola-positions-loci', number: 26, topic: 'analytic', title: "היפרבולה: מצבים הדדיים ומקומות גאומטריים", optional: false, requires: ['25-hyperbola-definition', '19-circle-tangent-positions'] },
  { id: '27-conics-unified', number: 27, topic: 'analytic', title: "מבט מאחד: Ax²+By²+Cx+Dy+E=0", optional: false, requires: ['18-circle-equation', '21-parabola-definition', '23-ellipse-definition', '25-hyperbola-definition'] },
  { id: '28-conics-enrichment', number: 28, topic: 'analytic', title: "העשרה (רשות): התכונה האופטית, y=c/x וחתכי החרוט", optional: true, requires: ['22-parabola-tangent-loci', '26-hyperbola-positions-loci', '27-conics-unified'] },
  { id: '29-rational-exponents', number: 29, topic: 'calculus', title: "חוקי חזקות ושורשים, מעריך רציונלי", optional: false, requires: [] },
  { id: '30-logarithms', number: 30, topic: 'calculus', title: "לוגריתם וחוקי הלוגריתמים", optional: false, requires: ['29-rational-exponents'] },
  { id: '31-exp-log-equations', number: 31, topic: 'calculus', title: "משוואות ואי-שוויונות מעריכיים ולוגריתמיים", optional: false, requires: ['30-logarithms'] },
  { id: '32-growth-decay', number: 32, topic: 'calculus', title: "גדילה ודעיכה, זמן מחצית חיים וסדרה הנדסית", optional: false, requires: ['29-rational-exponents', '31-exp-log-equations'] },
  { id: '33-exponential-functions', number: 33, topic: 'calculus', title: "הפונקציות y=a^x: תכונות וגרף", optional: false, requires: ['32-growth-decay'] },
  { id: '34-log-functions', number: 34, topic: 'calculus', title: "פונקציות לוגריתמיות כפונקציות הפוכות", optional: false, requires: ['33-exponential-functions', '30-logarithms'] },
  { id: '35-number-e-ln', number: 35, topic: 'calculus', title: "המספר e והלוגריתם הטבעי", optional: false, requires: ['33-exponential-functions', '34-log-functions'] },
  { id: '36-exp-derivatives', number: 36, topic: 'calculus', title: "נגזרות של פונקציות מעריכיות", optional: false, requires: ['35-number-e-ln'] },
  { id: '37-log-derivatives', number: 37, topic: 'calculus', title: "נגזרות של פונקציות לוגריתמיות", optional: false, requires: ['36-exp-derivatives'] },
  { id: '38-exp-investigation', number: 38, topic: 'calculus', title: "חקירת פונקציות מעריכיות", optional: false, requires: ['36-exp-derivatives', '31-exp-log-equations'] },
  { id: '39-log-investigation', number: 39, topic: 'calculus', title: "חקירת פונקציות לוגריתמיות", optional: false, requires: ['37-log-derivatives', '31-exp-log-equations'] },
  { id: '40-exp-log-applications', number: 40, topic: 'calculus', title: "בעיות יישומיות: תרופות, רדיואקטיביות, פחמן 14, ריכטר", optional: false, requires: ['38-exp-investigation', '39-log-investigation', '32-growth-decay'] },
  { id: '41-exp-log-integrals', number: 41, topic: 'calculus', title: "אינטגרלים של פונקציות מעריכיות ושל 1/x", optional: false, requires: ['36-exp-derivatives', '37-log-derivatives'] },
  { id: '42-antiderivative-accumulation', number: 42, topic: 'calculus', title: "פונקציה קדומה ובעיות הצטברות", optional: false, requires: ['41-exp-log-integrals'] },
  { id: '43-exp-log-areas', number: 43, topic: 'calculus', title: "חישוב שטחים", optional: false, requires: ['41-exp-log-integrals', '38-exp-investigation', '39-log-investigation'] },
  { id: '44-calculus-enrichment', number: 44, topic: 'calculus', title: "העשרה (רשות): מעריך אי-רציונלי ופונקציות חזקה עם מעריך רציונלי", optional: true, requires: ['33-exponential-functions', '38-exp-investigation', '41-exp-log-integrals'] },
  { id: '45-complex-definition', number: 45, topic: 'complex', title: "מהו מספר מרוכב: i, a+bi וארבע הפעולות", optional: false, requires: [] },
  { id: '46-gauss-plane', number: 46, topic: 'complex', title: "מישור גאוס, ערך מוחלט וצמוד", optional: false, requires: ['45-complex-definition', '01-vectors-intro'] },
  { id: '47-complex-quadratic', number: 47, topic: 'complex', title: "שורש של מספר מרוכב ומשוואה ריבועית", optional: false, requires: ['45-complex-definition'] },
  { id: '48-polar-form', number: 48, topic: 'complex', title: "הצגה קוטבית וכפל כסיבוב ומתיחה", optional: false, requires: ['46-gauss-plane'] },
  { id: '49-de-moivre', number: 49, topic: 'complex', title: "משפט דה-מואבר", optional: false, requires: ['48-polar-form'] },
  { id: '50-complex-roots', number: 50, topic: 'complex', title: "שורשי היחידה והמשוואה z^n = w", optional: false, requires: ['49-de-moivre'] },
  { id: '51-complex-loci', number: 51, topic: 'complex', title: "מרוכבים וגאומטריה: מעגל ואנך אמצעי", optional: false, requires: ['46-gauss-plane', '18-circle-equation', '17-locus-line'] },
  { id: '52-complex-transformations', number: 52, topic: 'complex', title: "טרנספורמציות במישור בעזרת מרוכבים", optional: false, requires: ['48-polar-form'] },
  { id: '53-complex-enrichment', number: 53, topic: 'complex', title: "העשרה (רשות): מעגל אפולוניוס, r·e^(iθ) והמשפט היסודי של האלגברה", optional: true, requires: ['51-complex-loci', '50-complex-roots'] },
];

export const COURSE: CourseOutline = {
  id: '035572',
  topics: TOPICS,
  lessons: LESSONS,
  // Approved by the owner after reading. Keep PUBLISHED_LOADERS in index.ts equal to this.
  published: ['01-vectors-intro', '02-linear-combination', '03-linear-dependence'],
};

export const ORDERS = {
  curriculum: ['vectors', 'analytic', 'calculus', 'complex'],
  layout: ['analytic', 'calculus', 'vectors', 'complex'],
} as const satisfies Record<string, readonly TopicId[]>;

export type OrderId = keyof typeof ORDERS;

export const lessonById = (id: string): OutlineLesson | undefined =>
  LESSONS.find((l) => l.id === id);

export const lessonsOfTopic = (topic: TopicId): OutlineLesson[] =>
  LESSONS.filter((l) => l.topic === topic);

export const isPublished = (id: string): boolean => COURSE.published.includes(id);
