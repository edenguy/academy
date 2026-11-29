import type { Plugin } from 'vite';
import { readFileSync } from 'node:fs';
import { parseLessonPlan, PlanError } from '../src/course035572/parse';

// `import lesson from '.../NN-slug.md?plan'` yields the parsed, Zod-validated lesson tree as a
// JSON module. A malformed plan fails the build with `file:line: message`.
export function lessonPlan(): Plugin {
  return {
    name: 'academy-lesson-plan',
    enforce: 'pre',
    async load(id) {
      if (!/\.md\?plan$/.test(id)) return null;
      const file = id.replace(/\?plan$/, '');
      this.addWatchFile(file);
      try {
        const lesson = parseLessonPlan(readFileSync(file, 'utf8'), file);
        return `export default ${JSON.stringify(lesson)};`;
      } catch (e) {
        if (e instanceof PlanError) this.error(e.message);
        throw e;
      }
    },
  };
}
