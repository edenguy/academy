// The courses the app knows (spec 19.3). Append only. This file is in the main bundle, so it
// reaches only each course's core; a course's detail is loaded on demand by `loadCourseDetail`.

import type { CourseCode, CourseCore, CourseDetail } from './types';
import { CORE_035572 } from './courses/035572/core';
import { CORE_035571 } from './courses/035571/core';

export const COURSES: readonly CourseCore[] = [CORE_035572, CORE_035571];

export function courseByCode(code: string | undefined): CourseCore | undefined {
  return code ? COURSES.find((c) => c.code === code) : undefined;
}

const OWNER: ReadonlyMap<string, CourseCore> = new Map(
  COURSES.flatMap((c) => c.lessons.map((l) => [l.id, c] as const)),
);

/** The course a lesson id belongs to: an exact lookup, never a guess from the id's prefix. */
export function courseOfLesson(id: string | undefined): CourseCore | undefined {
  return id ? OWNER.get(id) : undefined;
}

/** Courses with at least one published lesson, in the order the home page lists them. */
export function visibleCourses(): CourseCore[] {
  return COURSES.filter((c) => c.published.length > 0).sort((a, b) => a.code.localeCompare(b.code));
}

const cache = new Map<CourseCode, Promise<CourseDetail>>();

/** The lazy chunk of one course. One literal `import()` per code, so Vite splits each. */
export function loadCourseDetail(code: CourseCode): Promise<CourseDetail> {
  let p = cache.get(code);
  if (!p) {
    switch (code) {
      case '035572':
        p = import('./courses/035572/detail').then((m) => m.default);
        break;
      case '035571':
        p = import('./courses/035571/detail').then((m) => m.default);
        break;
      default:
        p = Promise.reject(new Error(`no course ${code}`));
    }
    p = p.catch((e) => {
      cache.delete(code);
      throw e;
    });
    cache.set(code, p);
  }
  return p;
}
