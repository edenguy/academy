import { useEffect, useState } from 'react';
import { loadCourseDetail } from './registry';
import type { CourseCode, CourseDetail } from './types';

/** The lazy detail chunk of a course (spec 19.3). `null` while it loads or if it fails. */
export function useCourseDetail(code: CourseCode): CourseDetail | null {
  const [state, setState] = useState<{ code: CourseCode; detail: CourseDetail } | null>(null);
  useEffect(() => {
    let live = true;
    loadCourseDetail(code).then(
      (detail) => live && setState({ code, detail }),
      () => undefined,
    );
    return () => {
      live = false;
    };
  }, [code]);
  return state && state.code === code ? state.detail : null;
}
