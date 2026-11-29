/// <reference types="vite/client" />

declare module '*.md?plan' {
  import type { CourseLesson } from '@/course/schema';
  const lesson: CourseLesson;
  export default lesson;
}
