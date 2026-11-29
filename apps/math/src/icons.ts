import { registerIcons } from '@bench/ui/Icon';

declare module '@bench/ui/Icon' {
  interface ExtraIcons { pause: true; calm: true }
}

registerIcons({
  pause: 'M8 5v14M16 5v14',
  calm: 'M3 12c3-4 6-4 9 0s6 4 9 0',
});
