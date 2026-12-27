// gerechnet.mjs <alt.bin> <neu.bin>: Namen, bei denen "alle Teile haben eine dritte Liste" (hd.js) sich ändert
import { readFileSync } from 'fs'; const { lesen } = await import('/arbeit/rw_82/tools/assets/packen.mjs');
const G = f => { const b = lesen(f), n = b.readUInt32LE(0), M = {}; for (const e of JSON.parse(b.subarray(4, 4 + n))) { (M[e[0]] ||= []).push(e[3] < 100 || (e[9] || 0) > 0 ? null : e[1]); } return M; };
const [A, B] = process.argv.slice(2).map(G); for (const n in B) { const a = A[n]?.filter(x => x !== null), b = B[n].filter(x => x !== null); if (n.endsWith('_fern')) continue; if (!A[n] || !!a.length !== !!b.length) console.log(n, 'main', A[n] ? (a.length ? 'nein, fehlt Teil ' + a : 'ja') : 'ohne', '| neu', b.length ? 'nein, fehlt Teil ' + b : 'ja'); }
