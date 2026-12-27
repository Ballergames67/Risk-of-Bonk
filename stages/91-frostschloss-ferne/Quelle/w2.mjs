const S = '/arbeit/', K = S + 'rw_neu90/v2/assets/lebenswelt/w2_mobil.glb'; const hoch = (g) => { let a = 9, b = -9; for (const q of g.l) { a = Math.min(a, q.p[1]); b = Math.max(b, q.p[1]); } return b - a; };
const L = process.env.LAUT ? (g, n) => console.log(n, hoch(g).toFixed(2), g.f.toFixed(3), g.l[0].p.map(v => v.toFixed(2)).join(), g.l[0].c.map(v => v.toFixed(2)).join()) : () => {};
export default { ziel: S + 't91/ff/w2', stuecke: [{ name: 'RK_Schneegloeckchen', kit: K, fkit: K, teile: {
  RK_Atlas: { hell: true, mehrheit: true, schnee: 9, art: 'voll', achse: [0, 1, 0], spitze: 0.3, deckel: 0, fassungen: [[1, 6], [1, 5], [1, 4]] },
  RK_Grass: { zweiseitig: true, je: [{ filter: (g, a, n) => { L(g, n); return n === 24 && hoch(g) > 0.15; }, art: 'flach', fuell: 0.7, fassungen: [[1, 2], [1, 2], [1, 2]] }, { art: 'streu', blatt: 12, hoechstens: 2, fassungen: [[34, 2], [22, 1], [12, 1]] }] } } }] };
