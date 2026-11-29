import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';
import { fileURLToPath, URL } from 'node:url';
import { lessonPlan } from './vite-plugins/lessonPlan';

// The app is published under https://edenguy.github.io/academy/subjects/math/.
// ACADEMY_MATH_BASE overrides it for a preview host served from a different path.
const base = process.env.ACADEMY_MATH_BASE ?? '/academy/subjects/math/';

export default defineConfig({
  base,
  plugins: [lessonPlan(), react(), tailwindcss()],
  resolve: {
    // Files under packages/bench live outside this app, so a bare import in them
    // ("react", "clsx") has no node_modules above it. dedupe resolves these from this app.
    dedupe: ['react', 'react-dom', 'react-router-dom', 'react-i18next', 'i18next',
             'zustand', 'idb-keyval', 'clsx', 'motion', 'zod'],
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url)),
      '@bench': fileURLToPath(new URL('../../packages/bench/src', import.meta.url)),
    },
  },
  // The dev server refuses files outside the app root unless they are allowed.
  server: { fs: { allow: ['.', '../../packages/bench'] } },
  build: {
    target: 'es2022',
    sourcemap: false,
    // The built app is committed under docs/, which GitHub Pages is configured to serve
    // (Settings → Pages → Branch: main, folder: /docs) — apps/ (source) is never published.
    outDir: process.env.ACADEMY_MATH_OUT_DIR ?? '../../docs/subjects/math',
    emptyOutDir: true,
  },
});
