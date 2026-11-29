import { createContext, useContext, useEffect, useLayoutEffect, useRef, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { isLongInlineTex } from './blocksUtil';

// KaTeX is a dynamic import so it is its own chunk, fetched once and cached for all lessons.
type Katex = { renderToString: typeof import('katex').renderToString };
let katex: Katex | null = null;
let katexLoad: Promise<Katex> | null = null;
const waiting = new Set<() => void>();

export function loadKatex(): Promise<Katex> {
  katexLoad ??= import('katex').then((m) => {
    // The ESM build has a default export; the @types fallback only names the functions.
    const k: Katex = (m as { default?: Katex }).default ?? m;
    katex = k;
    waiting.forEach((f) => f());
    waiting.clear();
    return k;
  });
  return katexLoad;
}

const memo = new Map<string, string>();
const logged = new Set<string>();

/** KaTeX HTML for a formula, memoised by (tex, display). Null until KaTeX has loaded. */
export function typeset(tex: string, display: boolean): string | null {
  if (!katex) return null;
  const key = (display ? 'D' : 'I') + tex;
  let html = memo.get(key);
  if (html === undefined) {
    html = katex.renderToString(tex, {
      displayMode: display,
      output: 'htmlAndMathml',
      throwOnError: false,
      trust: false,
      // KaTeX has no Hebrew metrics: a Hebrew unit inside \text{} is allowed and drawn in the
      // inherited font (course.css). The same two codes are ignored by the content test.
      strict: (code: string) => (code === 'unicodeTextInMathMode' || code === 'unknownSymbol' ? 'ignore' : 'warn'),
    });
    if (html.includes('katex-error') && !logged.has(tex)) {
      logged.add(tex);
      console.warn('KaTeX could not typeset:', tex);
    }
    memo.set(key, html);
  }
  return html;
}

/** A section turns this on when it nears the screen; formulas show their TeX in <code> until then. */
export const TexActive = createContext(true);

function useTypeset(tex: string, display: boolean): string | null {
  const active = useContext(TexActive);
  const [, bump] = useState(0);
  useEffect(() => {
    if (!active || katex) return;
    const f = () => bump((n) => n + 1);
    waiting.add(f);
    void loadKatex().catch(() => undefined);
    return () => {
      waiting.delete(f);
    };
  }, [active]);
  return active ? typeset(tex, display) : null;
}

export function Tex({ tex, display = false }: { tex: string; display?: boolean }) {
  return display ? <TexBlock tex={tex} /> : <TexInline tex={tex} />;
}

function TexInline({ tex }: { tex: string }) {
  const html = useTypeset(tex, false);
  const cls = isLongInlineTex(tex) ? 'tex tex-long' : 'tex';
  if (html === null) return <code className={cls} dir="ltr">{tex}</code>;
  return <span className={cls} dir="ltr" dangerouslySetInnerHTML={{ __html: html }} />;
}

function TexBlock({ tex }: { tex: string }) {
  const { t } = useTranslation();
  const html = useTypeset(tex, true);
  const ref = useRef<HTMLDivElement>(null);
  const [overflows, setOverflows] = useState(false);

  useLayoutEffect(() => {
    const el = ref.current;
    if (!el) return;
    const measure = () => setOverflows(el.scrollWidth > el.clientWidth + 1);
    measure();
    if (typeof ResizeObserver === 'undefined') return;
    const ro = new ResizeObserver(measure);
    ro.observe(el);
    return () => ro.disconnect();
  }, [html, tex]);

  const a11y = overflows ? { tabIndex: 0, role: 'group', 'aria-label': t('clesson.formulaScroll') } : {};
  return html === null ? (
    <div ref={ref} className="tex-block" dir="ltr" {...a11y}>
      <code>{tex}</code>
    </div>
  ) : (
    <div ref={ref} className="tex-block" dir="ltr" {...a11y} dangerouslySetInnerHTML={{ __html: html }} />
  );
}
