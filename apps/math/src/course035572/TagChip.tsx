import { useTranslation } from 'react-i18next';
import type { Tag } from './schema';

/** The provenance chip of an example or exercise (spec section 5). Always text, never colour alone. */
export function TagChip({ tag }: { tag: Tag }) {
  const { t } = useTranslation();
  return <span className={`cl-chip cl-tag cl-tag-${tag}`} dir="auto">{t(`clesson.tag.${tag}`)}</span>;
}

export function TagLegend() {
  const { t } = useTranslation();
  return <p className="cl-legend" dir="auto">{t('clesson.tagLegend')}</p>;
}
