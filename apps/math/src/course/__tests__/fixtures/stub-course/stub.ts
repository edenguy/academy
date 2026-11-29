import type { CourseCode, CourseCore, CourseDetail } from '../../../types';

// A small made-up course that drives the generic tests before a second real map exists
// (MATH_035572_LLD.md 19.8). Never imported outside `__tests__`; a test checks that.

const TITLES: Record<string, string> = {
  '999-01-first': 'פתיחה',
  '999-02-second': 'המשך',
  '999-03-extra': 'העשרה',
  '999-04-fourth': 'ארבע',
  '999-05-last': 'סיום',
};

export const STUB_CORE: CourseCore = {
  code: '999999' as unknown as CourseCode,
  tag: 'b999',
  topics: ['alpha', 'beta'],
  orders: { curriculum: ['alpha', 'beta'] },
  lessons: [
    { id: '999-01-first', number: 1, topic: 'alpha', optional: false },
    { id: '999-02-second', number: 2, topic: 'alpha', optional: false },
    { id: '999-03-extra', number: 3, topic: 'alpha', optional: true },
    { id: '999-04-fourth', number: 4, topic: 'beta', optional: false },
    { id: '999-05-last', number: 5, topic: 'beta', optional: false },
  ],
  published: ['999-01-first'],
  publishedTitles: { '999-01-first': 'פתיחה' },
  card: {
    title: { he: 'קורס דוגמה', en: 'Stub course' },
    eyebrow: { he: 'דוגמה', en: 'Example' },
    body: { he: 'דוגמה', en: 'Example' },
  },
};

const never = () => Promise.reject(new Error('the stub course has no lesson text'));

export const STUB_DETAIL: CourseDetail = {
  topics: {
    alpha: { title: { he: 'אלפא', en: 'Alpha' }, hours: 3, first: 1, last: 3 },
    beta: { title: { he: 'בטא', en: 'Beta' }, hours: 4, first: 4, last: 5 },
  },
  titles: TITLES,
  requires: {
    '999-01-first': [],
    '999-02-second': ['999-01-first'],
    '999-03-extra': ['999-02-second'],
    '999-04-fourth': ['999-02-second'],
    '999-05-last': ['999-04-fourth', '999-03-extra'],
  },
  strings: { lede: { he: '{{total}} שיעורים', en: '{{total}} lessons' } },
  loaders: { '999-01-first': never },
  publishedLoaders: { '999-01-first': never },
};

export const STUB_PLAN_FILES = Object.keys(TITLES);
