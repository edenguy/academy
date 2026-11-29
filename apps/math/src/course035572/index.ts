import type { CourseLesson } from './schema';
export * from './schema';
export * from './outline';
export { collectMath, collectLinks } from './walk';

type Loader = () => Promise<CourseLesson>;
const dir = '../../curriculum/035572/lessons/';

/**
 * The production build ships only the published lessons: one explicit lazy import each, so a
 * plan nobody approved is never in docs/. This list must equal COURSE.published (a test checks).
 * Each import is a literal so Vite can split it into its own chunk.
 */
export const PUBLISHED_LOADERS: Record<string, Loader> = {
  '01-vectors-intro': () => import('../../curriculum/035572/lessons/01-vectors-intro.md?plan').then((m) => m.default),
  '02-linear-combination': () => import('../../curriculum/035572/lessons/02-linear-combination.md?plan').then((m) => m.default),
  '03-linear-dependence': () => import('../../curriculum/035572/lessons/03-linear-dependence.md?plan').then((m) => m.default),
};

// The dev server opens every plan, for reading before publishing. `import.meta.env.DEV` is a
// build-time constant, so the glob below is dropped from the production bundle.
const loaders: Record<string, Loader> = import.meta.env.DEV
  ? Object.fromEntries(
      Object.entries(
        import.meta.glob<CourseLesson>('../../curriculum/035572/lessons/*.md', { query: '?plan', import: 'default' }),
      ).map(([path, load]) => [path.slice(dir.length, -'.md'.length), load]),
    )
  : PUBLISHED_LOADERS;

export const isCourseLessonId = (id: string): boolean => id in loaders;

export function loadCourseLesson(id: string): Promise<CourseLesson> {
  const load = loaders[id];
  return load ? load() : Promise.reject(new Error(`no course lesson ${id}`));
}
