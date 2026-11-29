import { describe, expect, it } from 'vitest';
import { lessonPosition } from '@bench/content/position';
import { COURSE_LESSONS, LESSONS } from './index';
import { TOPIC_ORDER } from './topics';

describe('COURSE_LESSONS', () => {
  it('holds every lesson once, topic by topic in TOPIC_ORDER', () => {
    expect(COURSE_LESSONS).toHaveLength(LESSONS.length);
    expect(new Set(COURSE_LESSONS.map((l) => l.id)).size).toBe(LESSONS.length);
    const topics = COURSE_LESSONS.map((l) => l.topic);
    expect([...new Set(topics)]).toEqual(TOPIC_ORDER);
    expect(topics.join()).toBe(TOPIC_ORDER.flatMap((t) => topics.filter((x) => x === t)).join());
  });
  it('numbers the first derivatives lesson 1, not 2', () => {
    expect(lessonPosition(COURSE_LESSONS, 'rate-of-change', {})!.n).toBe(1);
    expect(lessonPosition(COURSE_LESSONS, 'area-under-curve', {})!.n).toBe(4);
  });
});
