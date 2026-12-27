// Kern des Säulenkapitells zurücknehmen: Der goldene Kelch stieß durch die groben Blätter, seine verdeckte Oberfläche ist schwarz gebacken
import { lies, netzteil } from '../rw_af/tools/assets/glb_lesen.mjs';
const G = lies(process.env.KIT), n = G.J.nodes.find(n => n.name === 'HB_Saeule'), T = netzteil(G, G.J.meshes[n.mesh].primitives[0]), U = [...Array(T.n).keys()], f = i => { while (U[i] !== i) i = U[i] = U[U[i]]; return i; }, M = new Map(), k = v => [0, 1, 2].map(i => T.Q[v * 3 + i].toFixed(3)).join();
for (const v of new Set(T.I)) { const o = k(v); if (M.has(o)) U[f(v)] = f(M.get(o)); else M.set(o, v); } for (let t = 0; t < T.I.length; t += 3) { U[f(T.I[t + 1])] = f(T.I[t]); U[f(T.I[t + 2])] = f(T.I[t]); }
const B = new Map(); for (const v of new Set(T.I)) { const i = f(v), b = B.get(i) || [1e9, -1e9, -1e9]; const y = T.Q[v * 3 + 1]; b[0] = Math.min(b[0], y); b[1] = Math.max(b[1], y); b[2] = Math.max(b[2], Math.abs(T.Q[v * 3])); B.set(i, b); }
const kern = new Set([...new Set(T.I)].filter(v => { const b = B.get(f(v)); return Math.abs(b[0] - 3.62) < .004 && Math.abs(b[1] - 3.96) < .004; })), gl = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); }; console.log('Kern', kern.size, 'Ecken, Höhen', [...new Set([...kern].map(v => T.Q[v * 3 + 1].toFixed(2)))].sort().join(' '));
const TIEF = +(process.env.TIEF || .16);
export default { HB_Saeule: (x, y, z, i) => { if (!kern.has(i)) return null; const s = 1 - TIEF * gl(3.621, 3.68, y) * (1 - gl(3.89, 3.955, y)); return [x * s, y, .16 + (z - .16) * s]; } };
