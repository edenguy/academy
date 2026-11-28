import { del, get, set } from 'idb-keyval';
import type { StateStorage } from 'zustand/middleware';

/**
 * IndexedDB-backed storage for zustand's persist middleware — identical approach to
 * apps/nitrox/src/progress/store.ts. Where IndexedDB does not exist (tests, some embedded
 * webviews) an in-memory map stands in so the app still runs; nothing is actually persisted.
 */
const memory = new Map<string, string>();
const hasIdb = typeof indexedDB !== 'undefined';
export const idbStorage: StateStorage = {
  getItem: async (name) => (hasIdb ? ((await get<string>(name)) ?? null) : (memory.get(name) ?? null)),
  setItem: async (name, value) => {
    if (hasIdb) await set(name, value);
    else memory.set(name, value);
  },
  removeItem: async (name) => {
    if (hasIdb) await del(name);
    else memory.delete(name);
  },
};
