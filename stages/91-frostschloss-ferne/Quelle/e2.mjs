const S = '/arbeit/', H = S + 'rw_n91/v2/assets/reifkrone_mobil.glb';
const hellg = (g) => g.l.reduce((s, q) => s + Math.min(...q.c) * q.f, 0) / g.f, hoch = (g) => { let a = 9, b = -9; for (const q of g.l) { a = Math.min(a, q.p[1]); b = Math.max(b, q.p[1]); } return b - a; };
const M = S + 'rw_n91/v2/assets/reifkrone_mobil_plus.glb';
export default { ziel: S + 't91/ff/e2', stuecke: [
  { name: 'RK_Busch', kit: H, fkit: H, teile: {
  RK_Atlas: { quelle: 'RK_Leaves_Laub', hell: true, mehrheit: true, art: 'voll', achse: [0, 1, 0], deckel: 0, je: [
    { filter: (g, a, n) => { if (n > 12) globalThis.SAG?.(g, n); return n > 12 && hellg(g) > 0.3; }, schnee: 9, spitze: 2, fuss: 0, breiter: 1.12, ueber: 0.22, fassungen: [[1, 6], [1, 5], [1, 4]] },
    { filter: (g, a, n) => n > 12 && hellg(g) <= 0.3, schnee: 0.4, spitze: 0.5, fassungen: [[2, 3, 0, 6], [2, 3, 0, 5], [1, 4, 0, 5]] }] },
  RK_Leaves_Laub: { zweiseitig: true, art: 'streu', blatt: 12, hoechstens: 1.8, fassungen: [[98, 1], [64, 1], [36, 1]] } } },
  { name: 'RK_Frostfarn', kit: M, fkit: H, teile: { RK_Grass: { zweiseitig: true, hell: true, gruppe: { wedel: 11, wurzel: [0, 0, 0], ab: 0.1 }, art: 'flach', zacken: 0.85, fassungen: [[6, 2], [4, 2], [3, 2]] } } },
  { name: 'RK_Gelaender', kit: H, fkit: H, teile: { RK_Atlas: { je: [{ filter: (g, a) => Math.abs(a[1][1]) > 0.7, art: 'voll', achse: [0, 1, 0], deckel: 0, fassungen: [[1, 3], [1, 3], [1, 3]] }, { filter: (g, a) => Math.abs(a[1][1]) < 0.7, art: 'voll', achse: [1, 0, 0], kanten: true, deckel: 0, fassungen: [[1, 4], [1, 4], [1, 4]] }] } } },
  { name: 'RK_Schneegras', kit: H, fkit: H, teile: { RK_Grass: { zweiseitig: true, art: 'flach', fuell: 0.9, fassungen: [[1, 2], [1, 2], [1, 2, 0.1]] } } },
  { name: 'RK_Frostbeeren', kit: H, fkit: H, teile: {
    RK_Rinde: { art: 'voll', spitze: 0, deckel: 0, fassungen: [[1, 3], [1, 3], [1, 3, 0, 5]] },
    RK_Atlas: { hell: true, je: [{ filter: (g) => g.l[0].p[1] > 0.2, gruppe: { nah: 0.16 }, art: 'voll', achse: [0, 1, 0], spitze: 2, fuss: 2, lagen: [0, 0.5, 1], fassungen: [[2, 4], [2, 3], [2, 3]] }, { filter: (g) => g.l[0].p[1] < 0.12, gruppe: { nah: 0.16 }, art: 'voll', achse: [0, 1, 0], spitze: 2, fuss: 0, fassungen: [[1, 5], [1, 4], [1, 4]] }] },
    RK_Leaves_Laub: { zweiseitig: true, art: 'streu', blatt: 12, hoechstens: 2, fassungen: [[27, 1], [18, 1], [10, 1]] } } },
] };
