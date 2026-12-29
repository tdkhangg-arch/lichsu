// Demo "Đại chiến trên không": gồng lực, bay lên, rượt đuổi xuyên mây, va chạm chớp nhoáng, đấm liên hoàn, dịch chuyển tức thời,
// đấu chưởng, nổ, rơi xuống sân. Nhân vật 2D đứng ở toạ độ 3D bất kỳ (x, cao, sâu), luôn quay mặt về máy quay.
import React, { useLayoutEffect, useRef } from "react";
import { AbsoluteFill, Easing, useCurrentFrame } from "remotion";
import { Fighter, Key, P, Pose, SUB, TEO, TUN, Track, joints, plantFeet, poseAt, sample, springTrack } from "./vo";
import { C, Charge, Energy, FONT, G, HI, Manga, SC, SpeedLines, Stars, rnd } from "./DemoVo";
import { bonesOf } from "./Demo3D";
import { Cam, Sky3D, V3, camera, proj } from "./sky3d";

export const BAY = 550;
const L1 = 48, L2 = 57, CH = 80, CL = 150, FL = 215, TP = 281, HAM = 293, CG = 314, BM = 345, BOOM = 405, FALL = 440, LAND = 472, TD = 514;   // mốc thời gian
const O: V3 = [1500, 2000, 0], HP = 167;
const CK: [number, number, number][] = [[158, 0, 0], [170, -720, 340], [181, 660, 470], [191, -380, -330], [200, 520, -230], [208, 0, 150]];   // các điểm va chạm
const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a: number, b: number, t: number) => a + (b - a) * t, io = Easing.inOut(Easing.cubic), oc = Easing.out(Easing.cubic);
const at = (f: number, a: number, b: number, e = io) => e(clamp((f - a) / (b - a)));

function zig(f: number, sg: 1 | -1): V3 {               // văng ra hai phía rồi lao vào điểm va chạm kế tiếp
  let i = -1; while (i < CK.length - 1 && CK[i + 1][0] <= f) i++;
  const a: V3 = i < 0 ? [CL, -sg * 900, 200 * sg] : CK[i], b: V3 = i < CK.length - 1 ? CK[i + 1] : [FL, 0, 150], t = clamp((f - a[0]) / (b[0] - a[0]));
  const dx = b[1] - a[1], dy = b[2] - a[2], l = Math.hypot(dx, dy) || 1, amp = (i < 0 ? 0 : i === CK.length - 1 ? 260 : 620) * Math.sin(Math.PI * t), nx = i === CK.length - 1 ? 1 : -dy / l, ny = i === CK.length - 1 ? 0 : dx / l, e = t * t * (3 - 2 * t);
  return [O[0] + lerp(a[1], b[1], e) + sg * (nx * amp) - sg * (i === CK.length - 1 ? lerp(95, 165, t) : 95) * (i < 0 ? t : 1), O[1] + lerp(a[2], b[2], e) + sg * ny * amp, O[2] + sg * 120 * Math.sin(Math.PI * t)];
}
const chase = (f: number, sg: 1 | -1): V3 => { const t = f - CH, x = -3000 + 64 * t - (sg < 0 ? 470 - 1.6 * t : 0), a = x * 0.0021 + (sg < 0 ? Math.PI : 0); return [x, 1500 + 6 * t + 210 * Math.sin(a) + (sg < 0 ? 0 : 60), 260 * Math.cos(a)]; };
export function posTeo(f: number): V3 {
  if (f < CH) { const t = Math.max(0, f - L1); return [-240 + 2 * t, 2.6 * t * t, 0]; }
  if (f < CL) return chase(f, 1);
  if (f < FL) return zig(f, 1);
  const w = 14 * Math.sin(f * 0.21);
  if (f < TP) return [O[0] - 165 + w, O[1] + 150 + 10 * Math.sin(f * 0.33), 0];
  if (f < CG) { const k = at(f, HAM + 4, CG); return [O[0] + lerp(70, -700, k), O[1] + lerp(430, 150, k), 0]; }
  if (f < FALL) { const k = at(f, BM, BM + 8, oc) * 40; return [O[0] - 700 - k - at(f, BOOM, FALL, oc) * 300, O[1] + 150 + 14 * Math.sin(f * 0.16), 0]; }
  if (f < LAND) return [-9000, 20000, -9000];
  return [-360, 1500 * (1 - at(f, LAND + 6, TD, Easing.out(Easing.quad))), 0];
}
export function posTun(f: number): V3 {
  if (f < CH) { const t = Math.max(0, f - L2); return [240 - 2 * t, 2.6 * t * t, 0]; }
  if (f < CL) return chase(f, -1);
  if (f < FL) return zig(f, -1);
  const w = 14 * Math.sin(f * 0.21 + 0.4);
  if (f < HAM) return [O[0] + 165 + w - at(f, 276, 283, oc) * 50, O[1] + 150 + 10 * Math.sin(f * 0.33 + 1), 0];
  if (f < FALL) { const k = at(f, HAM, HAM + 14, oc), q = at(f, HAM + 12, CG + 6); return [O[0] + lerp(115, 700, k) + at(f, BM, BM + 8, oc) * 40 + at(f, BOOM, FALL, Easing.out(Easing.quad)) * 1500, O[1] + 150 - 620 * k * (1 - q) + 14 * Math.sin(f * 0.16 + 2) * q - at(f, BOOM, FALL) * 300, 0]; }
  const t = clamp((f - FALL) / (LAND - FALL)); return [-10 + 500 * (1 - t), 3100 * (1 - t ** 1.25), 0];
}
const faceTeo = (f: number): 1 | -1 => { if (f < CL || f >= CK[5][0]) return 1; const n = CK.find(c => c[0] > f), v = zig(Math.min(f + 0.5, (n?.[0] ?? FL) - 0.01), 1)[0] - zig(f, 1)[0]; return v < 0 ? -1 : 1; };
const faceTun = (f: number): 1 | -1 => { if (f >= CH && f < CL) return 1; if (f < CL || f >= CK[5][0]) return -1; const n = CK.find(c => c[0] > f), v = zig(Math.min(f + 0.5, (n?.[0] ?? FL) - 0.01), -1)[0] - zig(f, -1)[0]; return v > 0 ? 1 : -1; };

// ---------- tư thế trên không ----------
const BAYP: Pose = { lean: 4, aF: [-18, -8], aB: [170, 176], lF: [10, -10], lB: [-6, -30], mood: "quyet" };
const LO: Pose = { lean: 6, aF: [28, 130], aB: [-34, 40], lF: [42, -34], lB: [-14, -62], mood: "quyet" };                     // lơ lửng
const NEN: Pose = { lean: 30, aF: [-30, 20], aB: [-45, 0], lF: [62, -40], lB: [-20, -80], y: 46, mood: "gian" };              // nén người trước khi bật
const TU: Pose = { lean: 16, aF: [-28, 62], aB: [-6, 74], lF: [46, -30], lB: [-26, -72], mood: "gian" };                      // tụ chưởng bên hông
const DAY: Pose = { lean: 16, aF: [86, 91], aB: [95, 90], lF: [34, -20], lB: [-40, -66], mood: "gian" };                      // đẩy chưởng
const GONG: Pose = { lean: -4, aF: [38, 118], aB: [-46, 6], lF: [30, -6], lB: [-34, -14], y: 18, mood: "gian" };
const TEO_K: Key[] = [{ f: 0, p: P.thu }, { f: 10, p: GONG }, { f: 36, p: GONG }, { f: 45, p: NEN }, { f: 50, p: BAYP }, { f: FL, p: LO }, { f: TP - 4, p: LO }, { f: TP + 5, p: { ...P.thang, aF: [178, 188], aB: [172, 184], lF: [30, -40], lB: [-20, -70], mood: "gian" } }, { f: HAM - 1, p: { ...P.thang, aF: [190, 204], aB: [184, 200], lean: -16, lF: [30, -40], lB: [-20, -70], mood: "gian" } },
  { f: HAM + 2, p: { ...LO, lean: 34, aF: [40, 34], aB: [48, 40], mood: "gian" } }, { f: CG - 6, p: LO }, { f: CG + 4, p: TU }, { f: BM - 3, p: { ...TU, lean: 8 } }, { f: BM + 2, p: DAY }, { f: 385, p: { ...DAY, lean: 22 } }, { f: 392, p: { ...DAY, lean: 34, mood: "gian" } }, { f: BOOM, p: { ...DAY, lean: 34 } }, { f: BOOM + 10, p: { ...LO, lean: -20, mood: "soc" } }, { f: FALL, p: LO },
  { f: LAND + 6, p: { ...P.dung, lF: [16, -14], lB: [-6, -34], aF: [40, 30], aB: [-40, -30], mood: "quyet" } }, { f: TD - 3, p: { ...P.dung, lF: [16, -14], lB: [-6, -34], aF: [44, 36], aB: [-44, -36], mood: "quyet" } }, { f: TD + 4, p: { ...P.thuThap, y: 34, lean: 24, aF: [20, 40], aB: [-20, 10] } }, { f: TD + 15, p: P.thang }, { f: BAY, p: P.thang }];
const TUN_K: Key[] = [{ f: 0, p: P.thu }, { f: 16, p: GONG }, { f: 46, p: GONG }, { f: 54, p: NEN }, { f: 59, p: BAYP }, { f: FL, p: LO }, { f: 274, p: LO }, { f: 278, p: P.daLayDa }, { f: 283, p: P.daXoay }, { f: 287, p: P.daXoay }, { f: 291, p: { ...LO, mood: "soc" } }, { f: HAM, p: { ...P.bay, y: 0 } }, { f: HAM + 12, p: { ...P.bay, y: 0 } }, { f: CG, p: { ...LO, mood: "gian" } },
  { f: CG + 6, p: TU }, { f: BM - 3, p: { ...TU, lean: 8 } }, { f: BM + 2, p: DAY }, { f: 380, p: DAY }, { f: 390, p: { ...DAY, lean: -8, mood: "soc" } }, { f: BOOM, p: { ...DAY, lean: -20, mood: "soc" } }, { f: BOOM + 3, p: { ...P.bay, y: 0 } }, { f: LAND - 1, p: { ...P.bay, y: 0 } }, { f: LAND, p: { ...P.ngoi, mood: "dau" } }, { f: BAY, p: P.ngoi }];
const wob = (f: number, ph: number) => Math.sin(f * 0.17 + ph);
function tgt(K: Key[], pos: (f: number) => V3, face: (f: number) => 1 | -1, f: number, ph: number) {
  const teo = K === TEO_K; let p: Pose = { ...poseAt(K, f).p }; const x = pos(f)[0];
  const fly = (f >= (teo ? L1 : L2) + 1 && f < CH) || (f >= CH && f < CK[5][0]);
  if (fly) { const a = pos(f), b = pos(f + 0.5), fc = face(f), dx = (b[0] - a[0]) * fc, dy = b[1] - a[1]; const nx = CK.find(c => c[0] > f)?.[0] ?? 0, hit = f > CL && nx - f < 3.2;
    p = { ...BAYP, mood: f >= CL ? "gian" : "quyet", rot: Math.max(0, Math.atan2(dx, dy) * 180 / Math.PI), aB: hit ? [168, 174] : f > CL ? [120, 60] : [168 + 5 * wob(f, ph), 176], aF: hit ? [-50, -30] : [-18 + 5 * wob(f * 1.7, ph), -6], lF: [10 + 7 * wob(f * 2.4, ph), -10], lB: [-6 - 7 * wob(f * 2.4, ph), -30 + 8 * wob(f * 2.4, ph + 1)] };
    if (f < CH) p.rot = 4; if (!teo && f >= CH && f < CL) p = { ...p, aF: [-30, -18], aB: [160, 178] }; }
  else if (f >= FL && f < TP - 5) { const q = Math.sin(f * 1.55 + ph * 2); p = { ...LO, lean: 14 + 4 * q, mood: "gian", aF: [88 + 16 * wob(f * 5, ph), q > 0 ? 90 : 150], aB: [70 + 16 * wob(f * 5, ph + 2), q > 0 ? 152 : 88] }; }
  else if (!teo && f >= HAM && f < CG) p.rot = -300 * at(f, HAM, CG - 2, oc) - 60 * at(f, CG - 6, CG);
  else if (!teo && f >= BOOM + 1 && f < LAND) { p.rot = f < FALL ? -(f - BOOM) * 17 : 168 + 10 * Math.sin(f * 0.7); p.aF = [p.aF[0] + 30 * Math.sin(f * 0.6), p.aF[1] + 40 * Math.sin(f * 0.6 - 1)]; p.aB = [p.aB[0] + 30 * Math.sin(f * 0.55 + 2), p.aB[1] + 40 * Math.sin(f * 0.55 + 1)]; p.lF = [p.lF[0] + 24 * Math.sin(f * 0.5), p.lF[1]]; }
  else if ((teo && f < FALL) || (!teo && f < BOOM)) { const g = f < 50 ? 0.4 : 1; p.lean += 3 * wob(f, ph) * g; p.lF = [p.lF[0] + 7 * wob(f, ph + 1) * g, p.lF[1] + 9 * wob(f, ph) * g]; p.lB = [p.lB[0] + 7 * wob(f, ph + 2) * g, p.lB[1] + 9 * wob(f, ph + 1) * g];
    const tr = (f > 12 && f < 46) || (f >= CG + 6 && f < BOOM) ? 1 : 0; p.aF = [p.aF[0] + tr * 2.5 * Math.sin(f * 2.6), p.aF[1] + tr * 3 * Math.sin(f * 2.9)]; }
  else { p.y = (p.y ?? 0) + 2 * wob(f, ph); if (teo && f > TD + 12) { const h = Math.sin(f * 0.42); p.y = 7 + 7 * h; p.aF = [p.aF[0] + 9 * h, p.aF[1]]; } }
  return { p, x };
}
const SNAP = [CH, CL, ...CK.map(c => c[0]), TP, HAM, BOOM + 1, FALL, LAND].map(v => Math.round(v * SUB) / SUB);
const mk = (K: Key[], pos: (f: number) => V3, face: (f: number) => 1 | -1, ph: number, gr: (f: number) => boolean, fc: 1 | -1): Track => {
  const T = springTrack(f => tgt(K, pos, face, f, ph), BAY + 2, SNAP).map((t, i) => { const f = i / SUB, r = t.p.rot ?? 0, up = f > L1 && f < CK[5][0] ? Math.sin(Math.max(0, Math.min(180, r)) * Math.PI / 180) * -58 : 0; return { ...t, x: pos(f)[0], p: { ...t.p, hd: (t.p.hd ?? 0) + up } }; }); return plantFeet(T, fc, SC, gr); };
const TT = mk(TEO_K, posTeo, faceTeo, 0, f => f < L1 - 1 || f >= TD, 1), UT = mk(TUN_K, posTun, faceTun, 1.7, f => f < L2 - 1 || f >= LAND + 1, -1);

// ---------- máy quay ----------
const mid = (f: number, k = 0.5): V3 => { const a = posTeo(f), b = posTun(f); return [lerp(a[0], b[0], k), lerp(a[1], b[1], k) + HP, lerp(a[2], b[2], k)]; };
function cam(f: number): Cam {
  const A = posTeo(f), B = posTun(f);
  if (f < L1 - 2) { const k = at(f, 0, L1 - 2, Easing.inOut(Easing.sin)); return { t: [0, 250, 0], d: lerp(1750, 1180, k), yaw: lerp(-38, 10, k), pitch: lerp(12, 1, k), r: lerp(0, -4, k) }; }
  if (f < CH) { const y = lerp(A[1], B[1], 0.35) + HP + 120; return { t: [0, y, 0], d: 1, yaw: 0, pitch: 0, r: -8 * at(f, 56, CH), eye: [340, 70 + 0.42 * Math.max(0, y - 400), 1500], fov: 50 }; }
  if (f < CL) { const k = (f - CH) / (CL - CH), m = mid(f, 0.42); return { t: [m[0] + 90, m[1], m[2]], d: lerp(1500, 1250, Math.sin(k * Math.PI)), yaw: lerp(58, -42, io(k)), pitch: lerp(16, -6, k), r: 9 * Math.sin(k * 7), fov: 46 }; }
  if (f < FL) { const k = (f - CL) / (FL - CL); const m = mid(f); return { t: [lerp(O[0], m[0], 0.5), lerp(O[1] + 260, m[1], 0.5), 0], d: lerp(1900, 1500, k), yaw: lerp(-26, 22, k), pitch: lerp(8, -5, k), r: 5 * Math.sin(k * 9), fov: 44 }; }
  if (f < TP + 3) { const k = (f - FL) / (TP - FL); return { t: [O[0], O[1] + 330, 0], d: lerp(1150, 860, k), yaw: lerp(20, -20, k), pitch: lerp(-6, 5, k), r: lerp(-6, 5, k) }; }
  if (f < CG + 2) { const k = at(f, HAM - 1, HAM + 8, oc), m = mid(f, 0.55); return { t: [lerp(O[0] + 50, m[0], k), lerp(O[1] + 480, m[1], k), 0], d: lerp(1200, 1900, k), yaw: lerp(-14, 10, k), pitch: lerp(-6, 3, k), r: lerp(9, 0, k) }; }
  if (f < BM) { const k = (f - CG) / (BM - CG); return { t: [O[0], O[1] + 300, 0], d: lerp(1950, 1700, k), yaw: lerp(12, -14, k), pitch: 2, r: 0 }; }
  if (f >= 368 && f < 380) { const k = (f - 368) / 12; return { t: [A[0] + 130, A[1] + 330, 0], d: lerp(760, 680, k), yaw: 24, pitch: -4, r: -9 }; }        // cận Tèo gồng sức
  if (f < BOOM) { const k = (f - BM) / (BOOM - BM); return { t: [O[0] + 40, O[1] + 300, 0], d: lerp(1800, 1600, k), yaw: lerp(-16, 20, k), pitch: lerp(3, -5, k), r: 4 * Math.sin(k * 8) }; }
  if (f < FALL) { const k = at(f, BOOM, BOOM + 14, oc); return { t: [O[0] + 500, O[1] + 100, 0], d: lerp(2600, 5600, k), yaw: 12, pitch: lerp(0, 9, k), r: 0 }; }
  if (f < LAND) { return { t: [B[0] * 0.8, B[1] * 0.86 + 160, 0], d: 1, yaw: 0, pitch: 0, r: 7, eye: [-520, 90, 1500], fov: 38 }; }
  const k = at(f, LAND, TD + 6); return { t: [lerp(0, -190, k), lerp(330, 250, k), 0], d: lerp(1500, 1250, k), yaw: lerp(-18, 14, k), pitch: lerp(4, 8, k), r: lerp(6, 0, k) };
}
const SHK: [number, number, number][] = [[L1, 12, 26], [L2, 10, 16], ...CK.map(c => [c[0], 6, 20] as [number, number, number]), [HAM, 10, 34], [BM, 8, 22], [BOOM, 26, 46], [LAND, 18, 44], [TD, 7, 9]];

const cvs: React.CSSProperties = { position: "absolute", left: 0, top: 0, width: 1920, height: 1080 };
let sky: Sky3D | null = null;
const BP: V3 = [O[0] + 640, O[1] + 300, 0];
const getSky = () => (sky ??= new Sky3D([{ at: L1, x: -240 }, { at: L2, x: 240 }, { at: TD, x: -360, k: 0.42 }], { at: BOOM, p: BP }));
type Pj = (v: V3) => { x: number; y: number; k: number };

// vòng sóng xung kích trong không gian 3D: chiếu từng điểm của hình tròn
function Ring({ pj, c, n, r, w, col = "#fff", op = 1 }: { pj: Pj; c: V3; n: V3; r: number; w: number; col?: string; op?: number }) {
  const l = Math.hypot(...n), [a, b, d] = n.map(v => v / l), u: V3 = Math.abs(b) < 0.9 ? [d, 0, -a] : [1, 0, 0], ul = Math.hypot(...u) || 1, U = u.map(v => v / ul), Vv = [b * U[2] - d * U[1], d * U[0] - a * U[2], a * U[1] - b * U[0]];
  const pts = Array.from({ length: 49 }, (_, i) => { const g = i / 48 * Math.PI * 2; return pj([c[0] + r * (U[0] * Math.cos(g) + Vv[0] * Math.sin(g)), c[1] + r * (U[1] * Math.cos(g) + Vv[1] * Math.sin(g)), c[2] + r * (U[2] * Math.cos(g) + Vv[2] * Math.sin(g))]); });
  if (pts.some(p => !p.k)) return null; const k = pj(c).k, d2 = pts.map(p => `${p.x},${p.y}`).join(" ");
  return <g opacity={op}><polyline points={d2} fill="none" stroke={col} strokeWidth={w * k * 2.2} opacity={0.35} /><polyline points={d2} fill="none" stroke="#fff" strokeWidth={w * k} /></g>;
}
// vệt sáng sau lưng khi bay nhanh
function Trail({ pj, pos, s, from, col, n = 20, w = 62 }: { pj: Pj; pos: (f: number) => V3; s: number; from: number; col: string; n?: number; w?: number }) {
  const pts = Array.from({ length: n * 2 }, (_, i) => pj((v => [v[0], v[1] + HP, v[2]] as V3)(pos(Math.max(from, s - i / 2))))); if (Math.hypot(pts[0].x - pts[6].x, pts[0].y - pts[6].y) < 26 || pts.some(p => !p.k)) return null;
  const poly = (q: number) => { const A: string[] = [], B: string[] = []; pts.forEach((p, i) => { const a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)], dx = b.x - a.x, dy = b.y - a.y, l = Math.hypot(dx, dy) || 1, t = i / pts.length, ww = w * q * p.k * (1 - t) * Math.min(1, 0.5 + i / 5) * (1 + 0.16 * Math.sin(i * 1.3 - s * 1.6)); A.push(`${p.x - dy / l * ww},${p.y + dx / l * ww}`); B.unshift(`${p.x + dy / l * ww},${p.y - dx / l * ww}`); }); return [...A, ...B].join(" "); };
  return <g><polygon points={poly(1.7)} fill={col} opacity={0.28} /><polygon points={poly(1)} fill={col} opacity={0.7} /><polygon points={poly(0.42)} fill="#fff" opacity={0.95} /></g>;
}
function Burst({ q, t, dur, size, col = "#ffb02e", seed = 1 }: { q: { x: number; y: number; k: number }; t: number; dur: number; size: number; col?: string; seed?: number }) {
  if (t < 0 || t > dur) return null; const u = t / dur, S = size * q.k;
  return <g transform={`translate(${q.x} ${q.y})`} opacity={1 - u * u}>{Array.from({ length: 16 }, (_, i) => { const a = i / 16 * Math.PI * 2 + rnd(i + seed), r0 = S * (0.25 + u), r1 = r0 + S * (0.5 + rnd(i + seed + 5)) * (1 - u); return <line key={i} x1={Math.cos(a) * r0} y1={Math.sin(a) * r0} x2={Math.cos(a) * r1} y2={Math.sin(a) * r1} stroke={i % 2 ? "#fff" : col} strokeWidth={S * 0.07} strokeLinecap="round" />; })}
    <circle r={S * 0.3 * (1 - u)} fill="#fff" /></g>;
}
// luồng chưởng: thân sáng gợn sóng, viền màu, vòng chạy dọc
function Beam({ a, b, s, col, k }: { a: { x: number; y: number }; b: { x: number; y: number }; s: number; col: string; k: number }) {
  const dx = b.x - a.x, dy = b.y - a.y, l = Math.hypot(dx, dy) || 1, N = 64; const edge = (q: number, ph: number) => { const A: string[] = [], B: string[] = []; for (let i = 0; i <= N; i++) { const t = i / N, w = q * k * (0.55 + 0.45 * Math.min(1, t * 5)) * (1 + 0.13 * Math.sin(i * 0.62 - s * 2.6 + ph) + 0.06 * Math.sin(i * 1.3 - s * 3.7 + ph)); A.push(`${a.x + dx * t - dy / l * w},${a.y + dy * t + dx / l * w}`); B.unshift(`${a.x + dx * t + dy / l * w},${a.y + dy * t - dx / l * w}`); } return [...A, ...B].join(" "); };
  const ang = Math.atan2(dy, dx) * 180 / Math.PI;
  return <g><polygon points={edge(120, 0)} fill={col} opacity={0.25} /><polygon points={edge(80, 1)} fill={col} opacity={0.85} /><polygon points={edge(46, 2)} fill="#fff" />
    {[0, 1, 2, 3].map(i => { const t = (i / 4 + s * 0.07) % 1; return <ellipse key={i} cx={a.x + dx * t} cy={a.y + dy * t} rx={26 * k} ry={(105 + 20 * Math.sin(s + i)) * k} fill="none" stroke={col} strokeWidth={9 * k} opacity={0.8 * Math.sin(Math.PI * t)} transform={`rotate(${ang} ${a.x + dx * t} ${a.y + dy * t})`} />; })}
    <circle cx={a.x} cy={a.y} r={(78 + 10 * Math.sin(s * 2.2)) * k} fill={col} opacity={0.6} /><circle cx={a.x} cy={a.y} r={52 * k} fill="#fff" /></g>;
}

function Scene({ f }: { f: number }) {
  const back = useRef<HTMLCanvasElement>(null), front = useRef<HTMLCanvasElement>(null), s = f, fi = Math.floor(f + 1e-6);
  let c = cam(s), sx = 0, sy = 0; for (const [a, n, m] of SHK) if (s >= a && s < a + n) { const k = 1 - (s - a) / n; sx += (rnd(fi) - 0.5) * 2 * m * k; sy += (rnd(fi + 99) - 0.5) * 2 * m * k; }
  const hum = (s > 14 && s < L1 ? (s - 14) / 34 * 7 : 0) + (s >= FL && s < TP - 4 ? 5 : 0) + (s >= BM && s < BOOM ? 6 + 10 * at(s, 385, BOOM) : 0); sx += (rnd(fi + 3) - 0.5) * 2 * hum; sy += (rnd(fi + 53) - 0.5) * 2 * hum;
  const scl = c.eye ? 1 : c.d / 1500; c = { ...c, t: [c.t[0] + sx * scl, c.t[1] + sy * scl, c.t[2]] };
  const cm = camera(c), pj: Pj = v => proj(cm, v), teo = sample(TT, s), tun = sample(UT, s), A = posTeo(s), B = posTun(s), fa = faceTeo(s), fb = faceTun(s);
  const dark = clamp(s < L1 + 6 ? Math.min((s - 8) / 14, (L1 + 6 - s) / 8) * 0.75 : s < BOOM ? (s - CG) / 14 : s < BOOM + 3 ? 0 : 0);
  const hand = (p: Pose, X: V3, fc: 1 | -1): V3 => { const J = joints(p), h = J.aF[2]; return [X[0] + fc * (h.x + 22) * SC, X[1] - h.y * SC, X[2]]; };
  const ha = hand(teo.p, A, fa), hb = hand(tun.p, B, fb), push = s < BM ? 0 : -300 * at(s, 352, 368) + 420 * at(s, 380, 390) + (hb[0] - O[0] - 120) * at(s, 390, BOOM, Easing.in(Easing.quad)) + 26 * Math.sin(s * 0.9), CP: V3 = [O[0] + push, (ha[1] + hb[1]) / 2, 0];
  const u = s < L1 ? 208 + s : s < LAND ? 150 : 260 + (s - LAND), beams = s >= BM && s < BOOM;
  const glow = s < L1 + 4 ? { p: [-240, 200, 120] as V3, c: 0xffc93a, i: clamp((s - 10) / 25) * 2.4 } : beams ? { p: CP, c: 0xfff0c0, i: 3.4 } : s >= BOOM && s < BOOM + 30 ? { p: BP, c: 0xffc060, i: 6 * (1 - (s - BOOM) / 30) } : s >= CG && s < BM ? { p: ha, c: 0xffc93a, i: 2 * (s - CG) / 30 } : s >= LAND && s < LAND + 10 ? { p: [0, 80, 60] as V3, c: 0xffd080, i: 5 * (1 - (s - LAND) / 10) } : { p: [0, 0, 0] as V3, c: 0xffffff, i: 0 };
  const dep = (v: V3) => pj([v[0], v[1] + HP, v[2]]).k, near = dep(A) > dep(B) ? A : B;
  useLayoutEffect(() => { const sh = (p: Pose, X: V3, fc: 1 | -1) => bonesOf(p, X[0] + 960, fc).map(b => ({ ...b, a: [b.a[0], b.a[1] - X[1]] as [number, number], b: [b.b[0], b.b[1] - X[1]] as [number, number], z: X[2] }));
    getSky().draw(s, u, cm, [...sh(teo.p, A, fa), ...sh(tun.p, B, fb)], glow, dark, [near[0], near[1] + HP, near[2]], back.current!.getContext("2d")!, front.current!.getContext("2d")!); });
  const bb = (X: V3) => { const h = pj([X[0], X[1] + HP, X[2]]); return `translate(${h.x} ${h.y}) rotate(${c.r}) scale(${h.k}) translate(0 ${HP})`; };
  const actor = (who: "a" | "b", t = s, op = 1, key?: string | number) => { const a = who === "a", T = a ? TT : UT, q = sample(T, t), X = (a ? posTeo : posTun)(t), fc = (a ? faceTeo : faceTun)(t);
    const pw = a ? (s > 12 && s < CK[5][0]) || (s >= CG && s < BOOM + 6) : (s > 18 && s < CK[5][0]) || (s >= CG && s < BOOM);
    return <g key={key} transform={bb(X)} opacity={op}><g filter={op === 1 && pw ? `url(#au${a ? "a" : "b"})` : undefined}><Fighter noShadow look={a ? TEO : TUN} p={q.p} x={0} y={0} face={fc} scale={SC} f={Math.floor(t)} vy={0} flurry={op === 1 && s >= FL && s < TP - 6 ? s + (a ? 0 : 40) : 0} hitSquash={!a && ((s >= HAM && s < HAM + 3) || (s >= LAND && s < LAND + 5)) ? 0.16 : 0} /></g></g>; };
  const teleport = s >= TP && s < TP + 5, fast = (s > L1 && s < CH) || (s >= CH && s < CK[5][0]);
  const lastHit = [...CK].reverse().find(k => k[0] <= s), hp: V3 = lastHit ? [O[0] + lastHit[1], O[1] + lastHit[2] + HP, 0] : O;
  const M: C = { cx: 0, cy: 0, z: 1, r: 0, proj: (x, y) => pj([x, y, 0]) }, manga = (at0: number, x: number, y: number, text: string, size: number, color: string, burst: string, rot = -9, dur = 14) => <Manga s={s} c={M} at={at0} dur={dur} x={x} y={y} text={text} size={size} color={color} burst={burst} rot={rot} />;
  const cp = pj(CP);
  return <AbsoluteFill>
    <canvas ref={back} width={1920} height={1080} style={cvs} />
    <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={cvs}>
      {fast && <><Trail pj={pj} pos={posTeo} s={s} from={s < CH ? L1 : s < CL ? CH - 12 : CL} col="#ffc21f" /><Trail pj={pj} pos={posTun} s={s} from={s < CH ? L2 : s < CL ? CH - 12 : CL} col="#4cc9ff" /></>}
      {s >= HAM && s < CG && <Trail pj={pj} pos={posTun} s={s} from={HAM} col="#ffffff" n={9} w={44} />}
      {s >= FALL && s < LAND && <Trail pj={pj} pos={posTun} s={s} from={FALL} col="#ff7a2e" n={16} w={90} />}
      {[[L1, -240], [L2, 240]].map(([a, x]) => s >= a && s < a + 24 && [0, 1, 2].map(i => { const t = (s - a - i * 3) / 18; return t > 0 && t < 1 && <Ring key={x + "r" + i} pj={pj} c={[x, 30 + i * 330, 0]} n={[0, 1, 0]} r={90 + (560 - i * 130) * oc(t)} w={26 * (1 - t)} op={1 - t} col={x < 0 ? "#ffc21f" : "#4cc9ff"} />; }))}
      {lastHit && s < lastHit[0] + 11 && [0, 1].map(i => { const t = (s - lastHit[0] - i * 2) / 10; return t > 0 && t < 1 && <Ring key={i} pj={pj} c={hp} n={[i ? 0.5 : 1, 0.45, i ? 1 : 0.5]} r={60 + 640 * oc(t)} w={30 * (1 - t)} op={1 - t} />; })}
      {fast && [6, 4, 2].map(d => s - d > (s < CH ? L1 : s < CL ? CH : (lastHit?.[0] ?? CL)) && <g key={d}>{actor("a", s - d, 0.09 * (7 - d) / 2, "ga" + d)}{s - d > (s < CH ? L2 : 0) && actor("b", s - d, 0.09 * (7 - d) / 2, "gb" + d)}</g>)}
      {beams && <><Beam a={pj(hb)} b={cp} s={s} col="#38a8ff" k={cp.k} /><Beam a={pj(ha)} b={cp} s={s + 5} col="#ffb01f" k={cp.k} /></>}
      {actor("b")}{!teleport && actor("a")}
      {teleport && [posTeo(TP - 0.1), posTeo(TP + 5)].map((v, j) => { const q = pj([v[0], v[1] + HP, 0]), t = clamp((s - TP) / 5), k = j ? t : 1 - t; return <g key={j} opacity={k}>{Array.from({ length: 9 }, (_, i) => <rect key={i} x={q.x - 80 * q.k * 1.5} y={q.y + (i - 4.5) * 44 * q.k + rnd(i + fi) * 14} width={250 * q.k * (0.5 + rnd(i * 3 + fi))} height={7 * q.k + 2} fill={i % 2 ? "#ffd21f" : "#fff"} />)}</g>; })}
      {s >= CG + 4 && s < BM && [[ha, "a"], [hb, "b"]].map(([h, n]) => { const q = pj(h as V3), e = 215 + (s - CG); return <g key={n as string} transform={`translate(${q.x} ${q.y}) scale(${q.k * 1.5})`} style={n === "b" ? { filter: "hue-rotate(155deg)" } : undefined}><Energy s={e} x={0} y={0} /><Charge f={e} x={0} y={0} /><circle r={14 + (s - CG) * 1.5} fill="#ffc21f" opacity={0.85} /><circle r={8 + (s - CG) * 0.95} fill="#fff" /></g>; })}
      {beams && <g transform={`translate(${cp.x} ${cp.y}) scale(${cp.k * (1 + 0.6 * at(s, 385, BOOM))})`}><circle r={190 + 16 * Math.sin(s * 2)} fill="#fff" opacity={0.3} /><circle r={130 + 12 * Math.sin(s * 2.7)} fill="#ffe9a0" /><circle r={92} fill="#fff" />
        {Array.from({ length: 14 }, (_, i) => { const sd = Math.floor(s * 0.6) * 17 + i, a = rnd(sd) * 6.28; let d = `M ${Math.cos(a) * 100} ${Math.sin(a) * 100}`; for (let j = 1; j < 5; j++) { const r = 100 + j * (40 + rnd(sd + 2) * 50), g = a + (rnd(sd + j * 5) - 0.5) * 0.6; d += ` L ${Math.cos(g) * r} ${Math.sin(g) * r}`; } return <path key={i} d={d} fill="none" stroke={i % 2 ? "#fff" : i % 4 ? "#ffd21f" : "#7fd4ff"} strokeWidth={9} strokeLinejoin="round" />; })}</g>}
      {CK.map((k, i) => <Burst key={i} q={pj([O[0] + k[1], O[1] + k[2] + HP, 0])} t={s - k[0]} dur={9} size={330} col={i % 2 ? "#4cc9ff" : "#ffc21f"} seed={i * 9} />)}
      {s >= FL && s < TP - 5 && <Burst q={pj([O[0] + (rnd(Math.floor(s / 3)) - 0.5) * 110, O[1] + 445 + (rnd(Math.floor(s / 3) + 4) - 0.5) * 190, 0])} t={s % 3} dur={3} size={120} seed={Math.floor(s / 3)} />}
      <Burst q={pj([O[0] + 115, O[1] + 440, 0])} t={s - HAM} dur={12} size={420} /><Burst q={pj([0, 90, 0])} t={s - LAND} dur={14} size={520} col="#ff7a2e" />
      {s >= HAM && s < HAM + 12 && <Ring pj={pj} c={[O[0] + 115, O[1] + 400, 0]} n={[0.6, -1, 0.2]} r={40 + 520 * oc((s - HAM) / 12)} w={30 * (1 - (s - HAM) / 12)} op={1 - (s - HAM) / 12} />}
      {s >= LAND && [0, 1].map(i => { const t = (s - LAND - i * 4) / 18; return t > 0 && t < 1 && <Ring key={i} pj={pj} c={[-10, 16, 0]} n={[0, 1, 0]} r={80 + 1100 * oc(t)} w={34 * (1 - t)} op={1 - t} col="#ffb06a" />; })}
      {s >= BOOM && s < FALL && (() => { const t = s - BOOM, q = pj(BP), R = (300 + 1500 * oc(clamp(t / 12))) * q.k, o = clamp(1 - (t - 10) / 20); return <g><g opacity={o}><circle cx={q.x} cy={q.y} r={R * 1.35} fill="#ff8a2e" opacity={0.35} /><circle cx={q.x} cy={q.y} r={R} fill="#ffc23a" /><circle cx={q.x} cy={q.y} r={R * 0.78} fill="#fff3b0" /><circle cx={q.x} cy={q.y} r={R * 0.55} fill="#fff" /></g>
        {[0, 1, 2].map(i => { const v = (t - 2 - i * 4) / 24; return v > 0 && v < 1 && <Ring key={i} pj={pj} c={BP} n={[0.25 * (i - 1), 1, 0.35]} r={400 + 4200 * oc(v)} w={110 * (1 - v)} op={1 - v} col="#ffc23a" />; })}</g>; })()}
      {s > LAND + 12 && <g transform={bb(B)}><Stars f={340 + (s - LAND) * 0.6 % 34} x={joints(tun.p).head.x * SC * -1} y={(joints(tun.p).head.y - 52) * SC} /></g>}
    </svg>
    <canvas ref={front} width={1920} height={1080} style={cvs} />
    <SpeedLines f={fi} on={(s >= CH && s < CL)} />
    <AbsoluteFill style={{ transform: "rotate(90deg) scale(1.8)" }}><SpeedLines f={fi} on={(s >= L1 + 3 && s < CH) || (s >= FALL && s < LAND)} /></AbsoluteFill>
    <SpeedLines f={fi} radial on={(s >= 26 && s < L1) || (s >= FL && s < TP - 4) || (s >= CG + 10 && s < BOOM)} />
    {dark > 0.05 && <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 55%, transparent 45%, rgba(20,0,30,0.6) 100%)", opacity: dark }} />}
    <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={cvs}>
      {manga(L1 + 1, -560, 420, "VÙ!", 130, "#fff", "#ffb02e")}
      {CK.map((k, i) => <React.Fragment key={i}>{manga(k[0], O[0] + k[1], O[1] + k[2] + 560, ["CHÁT!", "BỐP!", "BINH!", "CHÁT!", "BỐP!", "BÙM!"][i], i === 5 ? 130 : 96, i % 2 ? "#ffe14a" : "#fff", i % 2 ? "#ff5a4a" : "#3f8fe0", i % 2 ? 9 : -9, 10)}</React.Fragment>)}
      {[222, 236, 250, 263].map((a, i) => <React.Fragment key={a}>{manga(a, O[0] + (i % 2 ? 330 : -330), O[1] + 610 - (i % 3) * 60, ["BỐP!", "BINH!", "HỰ!", "BỐP!"][i], 84, "#ffe14a", i % 2 ? "#ff5a4a" : "#fff", i % 2 ? 10 : -10, 11)}</React.Fragment>)}
      {manga(TP, O[0] - 240, O[1] + 380, "VỤT!", 96, "#fff", "#8a5be0", -8, 11)}{manga(HAM + 1, O[0] + 760, O[1] + 560, "BỐP!!", 150, "#ff3b3b", "#ffe14a", 8, 16)}
      {manga(BM + 1, O[0], O[1] + 820, "ẦM!", 150, "#fff", "#ff8a2e", -7, 14)}{manga(BOOM + 5, O[0] - 1500, O[1] + 1500, "BÙMMM!!", 190, "#ff3b3b", "#ffe14a", -8, 26)}{manga(LAND + 2, 420, 640, "RẦM!!", 170, "#ff8a2e", "#fff", 8, 22)}
    </svg>
  </AbsoluteFill>;
}
function Slam({ s, a, b, text, color, size, top }: { s: number; a: number; b: number; text: string; color: string; size: number; top: number }) {
  if (s < a || s > b) return null; const t = s - a, k = t < 6 ? 2.4 - 1.4 * Easing.out(Easing.back(2))(t / 6) : 1;
  return <div style={{ position: "absolute", left: 0, right: 0, top, textAlign: "center", fontFamily: FONT, fontWeight: 900, fontSize: size, color, WebkitTextStroke: "10px #1d1a1f", paintOrder: "stroke fill", transform: `scale(${k}) rotate(-4deg)`, opacity: Math.min(1, (b - s) / 6), letterSpacing: 4 }}>{text}</div>;
}
export const Bay: React.FC = () => {
  const s = useCurrentFrame() / HI, si = Math.floor(s + 1e-6), hits = [...CK.map(k => k[0]), HAM, LAND], imp = hits.includes(si), N = imp ? 1 : (s > L1 && s < CK[5][0]) || (s >= FALL && s < LAND + 6) || (s >= TP && s < HAM + 8) ? 2 : 1;
  const fl = si === BOOM ? 1 : s >= BOOM && s < BOOM + 9 ? 1 - (s - BOOM) / 9 : 0, big = si === HAM || si === LAND;
  return <AbsoluteFill style={{ background: "#1d1a1f" }}>
    <svg width={0} height={0} style={{ position: "absolute" }}><defs>{[["aua", "#ffd21f"], ["aub", "#4cc9ff"]].map(([id, c]) => <filter key={id} id={id} x="-60%" y="-40%" width="220%" height="180%"><feMorphology in="SourceAlpha" operator="dilate" radius={9 + 3 * Math.sin(s * 0.9)} result="d" /><feGaussianBlur in="d" stdDeviation={10} result="b" /><feFlood floodColor={c} /><feComposite in2="b" operator="in" result="g" /><feMerge><feMergeNode in="g" /><feMergeNode in="g" /><feMergeNode in="SourceGraphic" /></feMerge></filter>)}</defs></svg>
    <AbsoluteFill style={{ filter: big ? "invert(1) grayscale(1) contrast(4)" : "none" }}>{Array.from({ length: N }, (_, i) => <AbsoluteFill key={i} style={{ opacity: 1 / (i + 1) }}><Scene f={s + i / N * 0.3} /></AbsoluteFill>)}</AbsoluteFill>
    {fl > 0 && <AbsoluteFill style={{ background: "#fff", opacity: fl }} />}
    <Slam s={s} a={4} b={36} text="ĐẠI CHIẾN TRÊN KHÔNG" color="#ffe14a" size={120} top={110} /><Slam s={s} a={TD + 9} b={BAY - 4} text="K.O.!" color="#ff3b3b" size={200} top={90} />
  </AbsoluteFill>;
};
