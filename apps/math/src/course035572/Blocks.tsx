import { Fragment, useLayoutEffect, useRef, useState, type ReactNode } from 'react';
import { useTranslation } from 'react-i18next';
import type { Block, Inline } from './schema';
import { inlineText, isFigureBlock } from './blocksUtil';
import { Tex } from './Tex';

function ExternalIcon() {
  return (
    <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" className="cl-ext">
      <path d="M14 4h6v6M20 4 10 14M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5" />
    </svg>
  );
}

export function Inlines({ c }: { c: Inline[] }): ReactNode {
  return (
    <>
      {c.map((n, i) => {
        switch (n.t) {
          case 'text':
            return <Fragment key={i}>{n.v}</Fragment>;
          case 'strong':
            return <strong key={i}><Inlines c={n.c} /></strong>;
          case 'em':
            return <em key={i}><Inlines c={n.c} /></em>;
          case 'math':
            return <Tex key={i} tex={n.v} />;
          case 'br':
            return <br key={i} />;
          case 'link':
            return <InlineLink key={i} href={n.href} c={n.c} />;
        }
      })}
    </>
  );
}

/** A link whose text is just its own URL (the plans' exam links) gets the readable label instead. */
function InlineLink({ href, c }: { href: string; c: Inline[] }) {
  const { t } = useTranslation();
  const bare = inlineText(c).trim() === href;
  return (
    <ExternalLink href={href}>
      {bare ? <span dir="auto">{t('clesson.examLink')}</span> : <Inlines c={c} />}
    </ExternalLink>
  );
}

export function ExternalLink({ href, children }: { href: string; children: ReactNode }) {
  const { t } = useTranslation();
  return (
    <a href={href} target="_blank" rel="noopener noreferrer" className="cl-link" title={href}>
      {children}
      <ExternalIcon />
      <span className="sr-only"> ({t('clesson.newTab')})</span>
    </a>
  );
}

/** A box that scrolls sideways on its own; it becomes a focusable labelled group only when it overflows. */
function Scroller({ label, className, children }: { label: string; className: string; children: ReactNode }) {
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
  }, []);
  const a11y = overflows ? { tabIndex: 0, role: 'group', 'aria-label': label } : {};
  return <div ref={ref} className={className} {...a11y}>{children}</div>;
}

function FigureChip() {
  const { t } = useTranslation();
  return <span className="cl-figure-chip" dir="auto">{t('clesson.figureChip')}</span>;
}

export function Blocks({ blocks }: { blocks: Block[] }): ReactNode {
  return (
    <>
      {blocks.map((b, i) => (
        <BlockView key={i} b={b} />
      ))}
    </>
  );
}

function BlockView({ b }: { b: Block }): ReactNode {
  const { t } = useTranslation();
  switch (b.t) {
    case 'p':
      return isFigureBlock(b) ? (
        <div className="cl-figure"><FigureChip /><p><Inlines c={b.c} /></p></div>
      ) : (
        <p><Inlines c={b.c} /></p>
      );
    case 'ul':
      return <ul>{b.items.map((li, i) => <li key={i}><Blocks blocks={li} /></li>)}</ul>;
    case 'ol':
      return <ol start={b.start}>{b.items.map((li, i) => <li key={i}><Blocks blocks={li} /></li>)}</ol>;
    case 'math':
      return <Tex tex={b.v} display />;
    case 'h': {
      const H = b.level === 3 ? 'h4' : 'h5';
      return <H className="cl-subhead"><Inlines c={b.c} /></H>;
    }
    case 'quote':
      return isFigureBlock(b) ? (
        <div className="cl-figure"><FigureChip /><div><Blocks blocks={b.c} /></div></div>
      ) : (
        <blockquote><Blocks blocks={b.c} /></blockquote>
      );
    case 'table':
      return (
        <Scroller label={t('clesson.tableScroll')} className="cl-table-wrap">
          <table>
            <thead>
              <tr>{b.head.map((c, i) => <th key={i} scope="col"><Inlines c={c} /></th>)}</tr>
            </thead>
            <tbody>
              {b.rows.map((r, i) => (
                <tr key={i}>{r.map((c, j) => <td key={j}><Inlines c={c} /></td>)}</tr>
              ))}
            </tbody>
          </table>
        </Scroller>
      );
  }
}
