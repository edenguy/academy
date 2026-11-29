import i18n from '@/i18n';
import en from './locales/en.json';
import he from './locales/he.json';

// The strings only the two lazy course pages read (spec 19.9 item 2), added to the main bundle's
// resources when this module loads. Both pages import it first, so the keys exist before the first
// render. Keys the home card reads stay in `src/i18n/locales`.
i18n.addResourceBundle('en', 'translation', en, true, false);
i18n.addResourceBundle('he', 'translation', he, true, false);
