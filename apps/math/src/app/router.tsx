import { HashRouter, Navigate, Route, Routes } from 'react-router-dom';
import { Suspense, lazy } from 'react';
import { AppProviders } from './providers';
import { Shell } from './Shell';
import { HomePage } from '@/features/home/HomePage';
import { LessonPage } from '@/features/lesson/LessonPage';

const CourseHomePage = lazy(() => import('@/course035572/CourseHomePage'));

export function AppRouter() {
  return (
    <HashRouter>
      <AppProviders>
        <Routes>
          <Route element={<Shell />}>
            <Route index element={<HomePage />} />
            <Route path="lesson/:lessonId" element={<LessonPage />} />
            <Route
              path="course/035572"
              element={
                <Suspense fallback={null}>
                  <CourseHomePage />
                </Suspense>
              }
            />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Route>
        </Routes>
      </AppProviders>
    </HashRouter>
  );
}
