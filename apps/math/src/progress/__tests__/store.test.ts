// @ts-expect-error node types are not part of this app's tsconfig; vitest runs in node
import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { CORE_035572 as COURSE } from '@/course/courses/035572/core';
import { markSelfCheck, useProgress } from '../store';

const opts = () => useProgress.persist.getOptions();

describe('Math progress store: selfCheck extension', () => {
  it('starts with an empty selfCheck and marks a question, changeably', () => {
    expect(useProgress.getState().selfCheck).toEqual({});
    markSelfCheck('01-vectors-intro', 2, 'knew');
    markSelfCheck('01-vectors-intro', 3, 'review');
    markSelfCheck('01-vectors-intro', 2, 'review');
    expect(useProgress.getState().selfCheck).toEqual({ '01-vectors-intro': { 2: 'review', 3: 'review' } });
  });

  it('saves selfCheck at the top level of the record, and never touches attempts', () => {
    const saved = opts().partialize!(useProgress.getState()) as Record<string, unknown>;
    expect(saved.selfCheck).toEqual({ '01-vectors-intro': { 2: 'review', 3: 'review' } });
    expect(useProgress.getState().attempts).toEqual([]);
  });

  it('a record written before this release has no selfCheck: that is {}, not an error', () => {
    const migrated = opts().migrate!({ lessonsCompleted: { 'area-under-curve': 1 } }, 1) as Record<string, unknown>;
    expect(migrated.selfCheck).toEqual({});
  });

  it('a corrupted selfCheck is cleaned on load', () => {
    const migrated = opts().migrate!({ selfCheck: { '01-a': { 1: 'knew', 2: 'bad' }, nope: { 1: 'knew' } } }, 1) as Record<string, unknown>;
    expect(migrated.selfCheck).toEqual({ '01-a': { 1: 'knew' } });
  });

  it('merge keeps an in-memory mark over the saved one and fills in the rest', () => {
    const current = { ...useProgress.getState(), selfCheck: { '01-a': { 1: 'review' as const } } };
    const merged = opts().merge!({ selfCheck: { '01-a': { 1: 'knew', 2: 'knew' }, '02-b': { 1: 'knew' } } }, current) as unknown as {
      selfCheck: unknown;
    };
    expect(merged.selfCheck).toEqual({ '01-a': { 1: 'review', 2: 'knew' }, '02-b': { 1: 'knew' } });
  });

  it('merge keeps a visit made before hydration finished (the "Your courses" gotcha)', () => {
    const current = { ...useProgress.getState(), lastVisited: '02-linear-combination' };
    const merged = opts().merge!({ lastVisited: '01-vectors-intro', lessonsCompleted: { '01-vectors-intro': 5 } }, current) as unknown as {
      lastVisited: string;
      lessonsCompleted: Record<string, number>;
    };
    expect(merged.lastVisited).toBe('02-linear-combination');
    expect(merged.lessonsCompleted).toEqual({ '01-vectors-intro': 5 });
  });

  it('completing a course lesson awards the track achievements through the store', () => {
    useProgress.getState().resetProgress();
    expect(useProgress.getState().selfCheck).toEqual({});
    useProgress.getState().completeLesson(COURSE.lessons[0]!.id);
    expect(Object.keys(useProgress.getState().achievements)).toContain('b572-first');
    // the six core lessons keep their own conditions
    expect(Object.keys(useProgress.getState().achievements)).not.toContain('first-lesson');
  });
});

describe('CourseLessonPage records its visit only after hydration', () => {
  const src = readFileSync(new URL('../../course/CourseLessonPage.tsx', import.meta.url), 'utf8');
  it('calls visitLesson only inside an effect guarded by `hydrated`', () => {
    const calls = [...src.matchAll(/visitLesson\(/g)];
    expect(calls).toHaveLength(1);
    expect(src).toMatch(/useEffect\(\(\) => \{\s*if \(hydrated && known\) visitLesson\(id\);\s*\}, \[hydrated, known, id, visitLesson\]\);/);
  });
});
