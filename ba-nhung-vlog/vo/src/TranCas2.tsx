import { Canh, dungPhim, lerp } from "./NoiDong"; import { eye } from "./Hop";
export const DAIC2 = 80; const CS: Canh[] = [
  { a: -9, ten: "bien", bien: () => ({ may: 1 }), cam: q => eye([0, 3000, 2600], [900, 2500, -2000], lerp(-4, 4, q), 60), ve: () => {} },
  { a: 2, ten: "bien", bien: () => ({ may: 1, nui: [0, 2400, -1200, 1500] }), cam: () => eye([-1500, 2500, 2600], [200, 2500, -1200], 0, 56), ve: () => {} },
  { a: 4, ten: "bien", bien: () => ({ may: 1, nui: [0, 2400, -1200, 1500], lo: [[-3000, 2450, -1200], [3000, 2450, -1200], 420] }), cam: () => eye([-2500, 2600, 1300], [200, 2450, -1200], 0, 56), ve: () => {} },
  { a: 6, ten: "bien", bien: () => ({}), cam: () => eye([0, 320, 1800], [900, 420, -600], 0, 56), ve: () => {} },
  { a: 8, ten: "bien", bien: () => ({ ngo: 1, may: 1, sun: [0.05, 1, -0.1] }), cam: () => eye([0, 3000, 2600], [900, 2700, -2000], 0, 60), ve: () => {} },
  { a: 10, ten: "bien", bien: () => ({ may: 0.75 }), cam: () => eye([0, 200, 2600], [900, 1100, -2000], 0, 60), ve: () => {} } ];
export const TranCas2 = dungPhim(CS, DAIC2);
