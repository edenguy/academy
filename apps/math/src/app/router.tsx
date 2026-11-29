import { HashRouter, Navigate, Route, Routes, useParams } from 'react-router-dom';
import { Suspense, lazy } from 'react';
import { AppProviders } from './providers';
import { Shell } from './Shell';
import { HomePage } from '@/features/home/HomePage';
import { LessonPage } from '@/features/lesson/LessonPage';
import { courseByCode, loadCourseDetail, visibleCourses } from '@/course/registry';

const CourseHomePage = lazy(() => import('@/course/CourseHomePage'));

/** `#/course/:code`: a known course with something published, else home. */
function CourseRoute() {
  const { code } = useParams<{ code: string }>();
  const course = courseByCode(code);
  if (!course || !visibleCourses().includes(course)) return <Navigate to="/" replace />;
  // Ask for the detail chunk now, in parallel with the page chunk; the page reuses the cached promise.
  void loadCourseDetail(course.code).catch(() => undefined);
  return (
    <Suspense fallback={null}>
      <CourseHomePage key={course.code} course={course} />
    </Suspense>
  );
}

export function AppRouter() {
  return (
    <HashRouter>
      <AppProviders>
        <Routes>
          <Route element={<Shell />}>
            <Route index element={<HomePage />} />
            <Route path="lesson/:lessonId" element={<LessonPage />} />
            <Route path="course/:code" element={<CourseRoute />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Route>
        </Routes>
      </AppProviders>
    </HashRouter>
  );
}
