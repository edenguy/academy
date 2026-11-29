import { useId, useState, type ReactNode } from 'react';
import { Inlines } from './Blocks';
import type { Inline } from './schema';

/** A disclosure that mounts its body (and so typesets its formulas) only once opened. */
export function Reveal({
  show,
  hide,
  onChange,
  children,
}: {
  show: string;
  hide: string;
  /** Told when the learner opens or closes it (the self-check shows its marks once opened). */
  onChange?: (open: boolean) => void;
  children: ReactNode;
}) {
  const [open, setOpen] = useState(false);
  const panel = useId();
  const toggle = () => {
    setOpen(!open);
    onChange?.(!open);
  };
  return (
    <div className="cl-reveal">
      <button type="button" className="cl-btn cl-btn-block" aria-expanded={open} aria-controls={panel} onClick={toggle}>
        {open ? hide : show}
      </button>
      {open && (
        <div id={panel} className="cl-panel">
          {children}
        </div>
      )}
    </div>
  );
}

/** The citation line of an example or exercise: the plan's own inline source, else the heading's citation. */
export function SourceLine({ source, citation }: { source?: Inline[]; citation?: string }) {
  if (source) return <p className="cl-source"><Inlines c={source} /></p>;
  if (citation) return <p className="cl-source">{citation}</p>;
  return null;
}
