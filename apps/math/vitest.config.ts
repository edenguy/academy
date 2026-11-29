import { defineConfig } from 'vitest/config';
import { fileURLToPath, URL } from 'node:url';
import { lessonPlan } from './vite-plugins/lessonPlan';

export default defineConfig({
  plugins: [lessonPlan()],
  resolve: { alias: { '@': fileURLToPath(new URL('./src', import.meta.url)) } },
  test: {
    environment: 'node',
    include: ['src/**/*.test.ts'],
  },
});
