// Demo 15 giây "Tèo đấu Tũn": thử góc máy, máy quay ảo, vệt mờ, impact frame, rung, sóng xung kích, whip pan, bụi, mảnh văng.
import React from "react";
import { AbsoluteFill, Easing, useCurrentFrame } from "remotion";
import { Fighter, Key, P, Pose, TEO, TUN, poseAt, fistWorld, springTrack, plantFeet, sample, joints, ik, SUB, Track } from "./vo";

export const HI = 2, FPS = 30, SCENE = 450, TOTAL = 466;   // SCENE = thời gian cảnh, TOTAL = sau khi kéo dài slow-motion
export const G = 860;           // mặt đất trong toạ độ cảnh
export const SC = 1.55;         // tỉ lệ võ sĩ
export const S0 = 250, S1 = 258, SLOW = 3;   // đoạn slow-motion (thời gian cảnh)
export const HIT = 260;         // frame cú móc trúng
export const FONT = "Inter, Arial, sans-serif";
const outB = Easing.out(Easing.back(1.7)), inQ = Easing.in(Easing.quad), outQ = Easing.out(Easing.quad), lin = (t: number) => t;

// ---------- vũ đạo ----------
const run = (from: number, to: number, x0: number, x1: number): Key[] => {
  const ks: Key[] = [];
  for (let f = from; f <= to; f += 5) ks.push({ f, p: (f - from) / 5 % 2 ? P.chay2 : P.chay1, x: x0 + (x1 - x0) * (f - from) / (to - from), e: lin });
  return ks;
};
const DA: Pose = { ...P.thu, lean: -4, aF: [-22, 108], aB: [48, 150], y: 12, mood: "gian" };       // lấy đà: thu tay, ngả sau, chùng gối
const TEO_K: Key[] = [
  { f: 0, p: P.thu, x: 600 }, { f: 74, p: P.thuThap, x: 600 }, { f: 75, p: P.thuThap, x: 380 },
  ...run(78, 108, 380, 770),
  { f: 110, p: P.thu, x: 800 }, { f: 114, p: P.thuTay, x: 795, e: outQ }, { f: 120, p: P.thuTay, x: 785 }, { f: 125, p: DA, x: 785 },
  { f: 129, p: P.dam, x: 815, e: outB }, { f: 132, p: P.dam, x: 818 }, { f: 137, p: DA, x: 802 }, { f: 141, p: P.dam, x: 830, e: outB }, { f: 145, p: P.dam, x: 832 }, { f: 152, p: P.thu, x: 815 },
  { f: 162, p: P.thu, x: 790 }, { f: 168, p: { ...P.cuiNe, y: 52, lean: 48 }, x: 640, e: outQ }, { f: 194, p: { ...P.cuiNe, y: 52, lean: 48 }, x: 640 },
  { f: 204, p: P.laydo, x: 690, e: outQ }, { f: 252, p: { ...P.laydo, y: 36, lean: 34 }, x: 678, e: lin },
  { f: 257, p: { ...P.laydo, y: 24, lean: 36 }, x: 755, e: inQ }, { f: HIT, p: P.mocLen, x: 920, e: outQ }, { f: HIT + 18, p: { ...P.mocLen, y: -10 }, x: 960 },
  { f: 300, p: P.thu, x: 990 }, { f: 330, p: P.thang, x: 990, e: outB }, { f: 372, p: P.thang, x: 990 },
  { f: 382, p: P.dung, x: 990 }, { f: 400, p: P.dung, x: 1150, e: lin }, { f: 410, p: { ...P.dam, mood: "cuoi" }, x: 1155, e: outB }, { f: 450, p: { ...P.dam, mood: "cuoi" }, x: 1155 },
];
const TUN_K: Key[] = [
  { f: 0, p: P.thu, x: 1320 }, { f: 74, p: P.thuThap, x: 1320 }, { f: 75, p: P.thuThap, x: 1540 },
  ...run(78, 108, 1540, 1150),
  { f: 109, p: P.thu, x: 1120 }, { f: 113, p: DA, x: 1128 }, { f: 117, p: P.dam, x: 1095, e: outB }, { f: 120, p: P.dam, x: 1096 }, { f: 127, p: P.thu, x: 1115 },
  { f: 131, p: P.nguaNe, x: 1135, e: outQ }, { f: 152, p: P.nguaNe, x: 1145 }, { f: 160, p: P.thu, x: 1125 },
  { f: 168, p: P.daLayDa, x: 1125, e: inQ }, { f: 176, p: P.daXoay, x: 1100, e: Easing.out(Easing.exp) }, { f: 186, p: P.daXoay, x: 1100 }, { f: 196, p: P.thu, x: 1115 },
  { f: 210, p: { ...P.thu, mood: "soc" }, x: 1115 }, { f: 252, p: { ...P.thu, mood: "soc" }, x: 1115 }, { f: HIT - 1, p: { ...P.thu, mood: "soc" }, x: 1115 },
  { f: HIT, p: { ...P.bay, rot: 0, y: -10 }, x: 1120, e: lin },
  { f: 280, p: { ...P.bay, rot: 170, y: -150 }, x: 1430, e: lin }, { f: 299, p: { ...P.bay, rot: 340, y: 10 }, x: 1715, e: lin },
  { f: 306, p: { ...P.ngoi, mood: "dau", rot: 360 }, x: 1730 }, { f: 340, p: { ...P.ngoi, rot: 360 }, x: 1730 },
  { f: 356, p: { ...P.dungDay, lean: 46, aF: [38, 30], aB: [30, 25], y: 48, rot: 360 }, x: 1728 }, { f: 372, p: { ...P.dungDay, rot: 360 }, x: 1730 }, { f: 382, p: { ...P.dung, mood: "cuoi", rot: 360 }, x: 1730 }, { f: 400, p: { ...P.dung, mood: "cuoi", rot: 360 }, x: 1530, e: lin },
  { f: 410, p: { ...P.dam, mood: "cuoi", rot: 360 }, x: 1525, e: outB }, { f: 450, p: { ...P.dam, mood: "cuoi", rot: 360 }, x: 1525 },
];

// tư thế đích = khung khoá + chu kỳ chạy liên tục + thở/lắc nhẹ khi đứng
const RUN = [78, 108], CYC = 13;
const runPhase = (f: number, ph: number) => (f - RUN[0]) / CYC + ph / 6;
function target(keys: Key[], f: number, ph: number) {
  const r = poseAt(keys, f);
  let p = { ...r.p };
  if (f >= RUN[0] && f < RUN[1]) {                // chạy: tay đánh ngược pha chân, người nảy theo bước (chân: runLegs)
    const a = runPhase(f, ph) * Math.PI * 2, s = Math.cos(a);
    p = { ...P.chay1, aF: [2 - 52 * s, 78 - 40 * s], aB: [2 + 52 * s, 78 + 40 * s], y: 2 - 9 * Math.sin(2 * a - 0.6), lean: 24 + 3 * Math.sin(2 * a), mood: "quyet" };
  } else if (f >= 382 && f < 402) {                 // đi bộ: tay đánh nhẹ, người nhún theo bước (chân do IK bước)
    const a = (f - 382) / 13 * Math.PI * 2 + ph, s = Math.sin(a);
    p = { ...p, aF: [8 + 24 * s, 20 + 20 * s], aB: [8 - 24 * s, 20 - 20 * s], y: 3 - 3 * Math.cos(2 * a), lean: 6 + 2 * Math.cos(2 * a), hx: 4 * Math.sin(2 * a) };
  } else if (f >= HIT && f < 299 && p.rot) {        // văng đi: tay chân quờ quạng
    p.aF = [p.aF[0] + 30 * Math.sin(f * 0.55), p.aF[1] + 38 * Math.sin(f * 0.55 - 0.9)]; p.aB = [p.aB[0] + 34 * Math.sin(f * 0.5 + 2), p.aB[1] + 40 * Math.sin(f * 0.5 + 1.1)];
    p.lF = [p.lF[0] + 24 * Math.sin(f * 0.45 + 1), p.lF[1] + 30 * Math.sin(f * 0.45)]; p.lB = [p.lB[0] - 24 * Math.sin(f * 0.45 + 1), p.lB[1] - 30 * Math.sin(f * 0.45)];
  } else {
    // thủ thế thì nhún nhảy đổi trọng tâm như võ sĩ thật; tư thế khác chỉ thở nhẹ
    const g = Math.exp(-(((p.aF[0] - 36) / 14) ** 2)) * (p.rot && p.rot !== 360 ? 0 : 1), w = f * 0.4 + ph * 1.7;
    p.y = (p.y ?? 0) + 2 * Math.sin(f * 0.15 + ph) + g * (8 + 5.5 * Math.sin(w));
    p.hx = g * 8 * Math.sin(w / 2);
    p.lean += 1.6 * Math.sin(f * 0.11 + ph) + g * 3 * Math.sin(w / 2 + 0.6);
    p.aF = [p.aF[0] + (2 + 6 * g) * Math.sin(w / 2 - 0.5), p.aF[1] + 7 * g * Math.sin(w - 0.9)];
    p.aB = [p.aB[0] + (2 + 5 * g) * Math.sin(w / 2 + 0.9), p.aB[1] + 6 * g * Math.sin(w + 0.4)];
    if (p.lean < -25) { p.aF = [p.aF[0] + 26 * Math.sin(f * 0.62), p.aF[1] + 30 * Math.sin(f * 0.62 - 0.8)]; p.aB = [p.aB[0] + 26 * Math.sin(f * 0.62 + 2.4), p.aB[1] + 30 * Math.sin(f * 0.62 + 1.6)]; p.lean += 4 * Math.sin(f * 0.31); }      // ngửa né: quạt tay giữ thăng bằng
    if (keys === TEO_K && f >= 326 && f < 376) { const h = Math.sin(f * 0.42); p.y = 7 + 8 * h; p.aF = [p.aF[0] + 10 * h, p.aF[1] + 12 * Math.sin(f * 0.42 - 0.7)]; }      // ăn mừng: nhún, lắc nắm tay
  }
  return { p, x: r.x };
}
export const HOLD = 4;                                   // hit-stop: khựng 4 frame đúng lúc trúng
const ft = (f: number) => (f >= HIT && f < HIT + HOLD ? HIT : f);
const TEO_S = springTrack(f => target(TEO_K, ft(f), 0), SCENE, [45, 75, 200]);
const TUN_S = springTrack(f => target(TUN_K, ft(f), 1.7), SCENE, [45, 75, 200]);
// chân bám đất khi đứng/đánh trên mặt đất; khi chạy, nhảy, bay, đá thì để chân theo động tác
const onGround = (T: typeof TEO_S, air: [number, number][]) => (f: number, foot: 0 | 1) => {
  const p = T[Math.round(f * SUB)].p;
  if (f >= RUN[0] - 2 && f < RUN[1] + 2) return false;
  if (air.some(([a, b]) => f >= a && f < b)) return false;
  if (foot === 0 && p.lF[0] > 70) return false;        // chân đang đá
  return (p.y ?? 0) > -14 && Math.min(Math.abs(p.rot ?? 0), Math.abs((p.rot ?? 0) - 360)) < 4;
};
// chân chạy: bàn chân chạm đất trước thân, đứng yên trên đất khi thân lướt qua, đạp ra sau rồi co gối đưa lên
const STANCE = 0.38;
function runLegs(T: Track, face: 1 | -1, ph: number): Track {
  return T.map((fr, i) => {
    const f = i / SUB, k = Math.max(0, Math.min(1, (f - RUN[0] + 2) / 4, (RUN[1] + 3 - f) / 5)); if (!k) return fr;
    const v = Math.abs(T[Math.min(T.length - 1, i + 2)].x - T[Math.max(0, i - 2)].x) / (4 / SUB) / SC, half = v * CYC * STANCE / 2, J = joints(fr.p);
    const path = (u0: number) => { const u = ((u0 % 1) + 1) % 1;
      if (u < STANCE) return { x: half - 2 * half * u / STANCE, y: 0 };
      const K = [[STANCE, -half, 0], [0.52, -half - 26, 30], [0.68, -18, 52], [0.86, half + 24, 26], [1, half, 0]]; let j = 0; while (u > K[j + 1][0]) j++;
      const [a, b] = [K[j], K[j + 1]], t = (u - a[0]) / (b[0] - a[0]), P0 = K[Math.max(0, j - 1)], P3 = K[Math.min(4, j + 2)];
      const cr = (q: number) => 0.5 * (2 * a[q] + (b[q] - P0[q]) * t + (2 * P0[q] - 5 * a[q] + 4 * b[q] - P3[q]) * t * t + (3 * a[q] - P0[q] - 3 * b[q] + P3[q]) * t ** 3); return { x: cr(1), y: -Math.max(0, cr(2)) }; };
    const u = runPhase(f, ph), hx = (J.lF[0].x + J.lB[0].x) / 2, q1 = path(u), q2 = path(u + 0.5), bl = (o: [number, number], n: [number, number]): [number, number] => [o[0] + (n[0] - o[0]) * k, o[1] + (n[1] - o[1]) * k];
    return { ...fr, p: { ...fr.p, lF: bl(fr.p.lF, ik(J.lF[0], { x: hx + q1.x, y: q1.y })), lB: bl(fr.p.lB, ik(J.lB[0], { x: hx + q2.x, y: q2.y })) } };
  });
}
export const TEO_T = plantFeet(runLegs(TEO_S, 1, 0), 1, SC, onGround(TEO_S, [[HIT - 3, HIT + 22]]));
export const TUN_T = plantFeet(runLegs(TUN_S, -1, 1.7), -1, SC, onGround(TUN_S, [[166, 190], [HIT, 306]]));

// ---------- máy quay: [frame, tâm x, tâm y, zoom, xoay, cắt cảnh?] ----------
type Cam = { f: number; cx: number; cy: number; z: number; r: number; cut?: boolean; e?: (t: number) => number };
const CAM: Cam[] = [
  { f: 0, cx: 960, cy: 600, z: 1.0, r: 0 }, { f: 44, cx: 960, cy: 620, z: 1.08, r: 0 },
  { f: 75, cx: 960, cy: 640, z: 1.05, r: 0, cut: true }, { f: 108, cx: 960, cy: 650, z: 1.35, r: 0 },
  { f: 112, cx: 960, cy: 620, z: 1.5, r: 0, e: outQ }, { f: 160, cx: 965, cy: 620, z: 1.45, r: -3 },
  { f: 166, cx: 975, cy: 700, z: 1.45, r: 12 }, { f: 196, cx: 975, cy: 700, z: 1.45, r: 12 },             // dutch angle, góc thấp
  { f: 200, cx: 900, cy: 700, z: 1.55, r: 0, cut: true }, { f: 252, cx: 880, cy: 690, z: 1.85, r: -4, e: lin }, // gồng lực
  { f: 257, cx: 965, cy: 620, z: 1.75, r: -7, e: lin }, { f: HIT, cx: 1030, cy: 570, z: 2.05, r: 3, e: Easing.out(Easing.exp) },                                     // crash zoom vào điểm trúng
  { f: HIT + 6, cx: 1100, cy: 600, z: 1.6, r: 0 }, { f: 300, cx: 1520, cy: 640, z: 1.35, r: 6, e: Easing.inOut(Easing.cubic) }, // whip pan theo cú văng
  { f: 330, cx: 1340, cy: 640, z: 1.05, r: 0 }, { f: 380, cx: 1340, cy: 640, z: 1.05, r: 0 },
  { f: 410, cx: 1345, cy: 620, z: 1.45, r: 0, e: outQ }, { f: 450, cx: 1345, cy: 620, z: 1.5, r: 0 },
];
export function camAt(f: number) {
  let i = 0; while (i < CAM.length - 1 && CAM[i + 1].f <= f) i++;
  const a = CAM[i], b = CAM[Math.min(i + 1, CAM.length - 1)];
  if (a === b || b.cut) return a;
  const t = (b.e ?? Easing.inOut(Easing.cubic))(Math.min(1, (f - a.f) / (b.f - a.f)));
  return { cx: a.cx + (b.cx - a.cx) * t, cy: a.cy + (b.cy - a.cy) * t, z: a.z + (b.z - a.z) * t, r: a.r + (b.r - a.r) * t };
}

// rung: [frame bắt đầu, số frame, biên độ]
export const SHAKE: [number, number, number][] = [[10, 5, 10], [118, 4, 8], [141, 3, 5], [HIT, 12, 34], [300, 9, 22], [332, 5, 12], [410, 3, 6]];
export const rnd = (s: number) => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

// nhãn cho người duyệt
const NHAN: [number, string][] = [[0, "Toàn cảnh, chữ đập vào"], [45, "Chia đôi màn hình kiểu manga"], [75, "Lao vào nhau: speed lines + bụi"],
  [110, "Chặn đòn: CHÁT! + tia lửa"], [126, "Đấm liên hoàn: vệt sáng quỹ đạo + BỐP!"], [164, "Đá vòng cầu: vệt lửa theo chân"], [200, "Gồng lực: hào quang, xoáy năng lượng, sỏi bay lên"],
  [S0, "SLOW-MOTION 1/3 tốc độ"], [HIT, "BÙM!! impact frame + đất nứt + đá bay"], [HIT + 6, "Whip pan theo cú văng"], [300, "RẦM! đổ thùng"], [330, "K.O.!"], [382, "Kết: đập tay làm hoà"]];

function Ground({ cx }: { cx: number }) {
  const par = (k: number) => (cx - 960) * k;   // lớp xa trôi chậm hơn
  return <g>
    <g transform={`translate(${par(0.85)} 0)`}>
      <circle cx={1500} cy={330} r={110} fill="#ffd27a" /><circle cx={1500} cy={330} r={170} fill="#ffd27a" opacity={0.25} />
    </g>
    <g transform={`translate(${par(0.6)} 0)`}>
      {Array.from({ length: 16 }, (_, i) => { const h = 120 + rnd(i) * 160, w = 120 + rnd(i + 9) * 80; return <rect key={i} x={-600 + i * 230} y={700 - h} width={w} height={h + 40} fill="#c46a5a" opacity={0.55} />; })}
    </g>
    <g transform={`translate(${par(0.3)} 0)`}>
      {Array.from({ length: 40 }, (_, i) => <rect key={i} x={-400 + i * 90} y={640} width={22} height={150} rx={6} fill="#b98a4a" stroke="#1d1a1f" strokeWidth={4} />)}
      <rect x={-400} y={672} width={3800} height={14} fill="#9a6f36" />
    </g>
    <rect x={-1000} y={780} width={5000} height={900} fill="#e9b877" />
    {Array.from({ length: 30 }, (_, i) => <line key={i} x1={-1000 + i * 180} y1={G + 40 + (i % 3) * 30} x2={-940 + i * 180} y2={G + 40 + (i % 3) * 30} stroke="#c9924f" strokeWidth={5} strokeLinecap="round" />)}
  </g>;
}

function Boxes({ f }: { f: number }) {
  const base = [[1780, 0], [1880, 0], [1830, -95], [1980, 0], [1930, -95]];
  return <g>{base.map(([bx, by], i) => {
    let x = bx, y = G - 90 + by, r = 0;
    if (f >= 300) {
      const t = (f - 300) / 30, vx = 260 + rnd(i) * 420, vy = -(500 + rnd(i + 3) * 500);
      x += vx * t; y = Math.min(G - 90 + 30 * i % 40, y + vy * t + 0.5 * 1800 * t * t); r = (rnd(i + 7) - 0.5) * 720 * Math.min(t, 1);
    }
    return <g key={i} transform={`rotate(${r} ${x + 45} ${y + 45})`}>
      <rect x={x} y={y} width={92} height={92} rx={6} fill="#d39a55" stroke="#1d1a1f" strokeWidth={5} />
      <path d={`M ${x} ${y + 46} L ${x + 92} ${y + 46} M ${x + 46} ${y} L ${x + 46} ${y + 92}`} stroke="#8a5a2a" strokeWidth={4} />
    </g>;
  })}</g>;
}

function Dust({ f, x, start, n = 10, spread = 1 }: { f: number; x: number; start: number; n?: number; spread?: number }) {
  const t = f - start; if (t < 0 || t > 30) return null;
  return <g>{Array.from({ length: n }, (_, i) => {
    const a = (rnd(i + start) - 0.5) * Math.PI * spread, sp = 6 + rnd(i * 3 + start) * 10;
    const px = x + Math.sin(a) * sp * t * 1.6, py = G - 10 - Math.abs(Math.cos(a)) * sp * t * 0.6 + 0.04 * t * t;
    return <circle key={i} cx={px} cy={py} r={14 + t * 1.6} fill="#f4dcb0" opacity={Math.max(0, 0.7 - t / 30)} />;
  })}</g>;
}

export function Spark({ f, x, y, start, big = false }: { f: number; x: number; y: number; start: number; big?: boolean }) {
  const t = f - start; if (t < 0 || t > (big ? 18 : 9)) return null;
  const n = big ? 18 : 9, L = (big ? 140 : 70) * Math.min(1, t / 3);
  return <g>
    {Array.from({ length: n }, (_, i) => { const a = (i / n) * Math.PI * 2 + rnd(i); const r0 = big ? 30 + t * 8 : 12 + t * 5;
      return <line key={i} x1={x + Math.cos(a) * r0} y1={y + Math.sin(a) * r0} x2={x + Math.cos(a) * (r0 + L * (0.6 + rnd(i + 5) * 0.6))} y2={y + Math.sin(a) * (r0 + L * (0.6 + rnd(i + 5) * 0.6))}
        stroke={i % 2 ? "#fff6a8" : "#ffb02e"} strokeWidth={big ? 10 : 6} strokeLinecap="round" opacity={1 - t / (big ? 18 : 9)} />; })}
    <circle cx={x} cy={y} r={(big ? 48 : 24) * (1 - t / (big ? 18 : 9))} fill="#fff" opacity={0.9} />
    {big && <circle cx={x} cy={y} r={40 + t * 30} fill="none" stroke="#fff" strokeWidth={14 * (1 - t / 18)} opacity={1 - t / 18} />}
  </g>;
}

export function SpeedLines({ f, on, radial = false }: { f: number; on: boolean; radial?: boolean }) {
  if (!on) return null;
  return <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
    {Array.from({ length: 34 }, (_, i) => {
      const s = rnd(i + Math.floor(f / 2) * 31);
      if (radial) { const a = s * Math.PI * 2, r1 = 380 + rnd(i + 3) * 120, r2 = 1200;
        return <line key={i} x1={960 + Math.cos(a) * r1} y1={540 + Math.sin(a) * r1} x2={960 + Math.cos(a) * r2} y2={540 + Math.sin(a) * r2} stroke="#fff" strokeWidth={4 + rnd(i) * 6} opacity={0.55} />; }
      const y = s * 1080, x = rnd(i + 11 + f) * 1920;
      return <line key={i} x1={x} y1={y} x2={x + 260 + rnd(i) * 300} y2={y} stroke="#fff" strokeWidth={3 + rnd(i + 2) * 5} opacity={0.5} strokeLinecap="round" />;
    })}
  </svg>;
}

export function Charge({ f, x, y }: { f: number; x: number; y: number }) {
  if (f < 206 || f >= HIT) return null;
  return <g>{Array.from({ length: 14 }, (_, i) => {
    const ph = ((f * 0.08 + rnd(i)) % 1), a = rnd(i + 20) * Math.PI * 2, r = 220 * (1 - ph);
    return <circle key={i} cx={x + Math.cos(a) * r} cy={y + Math.sin(a) * r} r={7 * (1 - ph) + 3} fill="#ffe14a" opacity={0.85 * ph} />;
  })}</g>;
}

export function Stars({ f, x, y }: { f: number; x: number; y: number }) {
  if (f < 304 || f > 375) return null;
  return <g>{[0, 1, 2].map(i => { const a = f * 0.18 + i * 2.1;
    return <path key={i} transform={`translate(${x + Math.cos(a) * 80} ${y + Math.sin(a) * 22})`} d="M 0 -16 L 4 -4 L 16 -4 L 6 4 L 10 16 L 0 8 L -10 16 L -6 4 L -16 -4 L -4 -4 Z" fill="#ffe14a" stroke="#1d1a1f" strokeWidth={3} />; })}</g>;
}

export function Title({ f }: { f: number }) {
  const slam = (start: number, end: number, text: string, color: string, size: number, y = 300) => {
    if (f < start || f > end) return null;
    const t = f - start, s = t < 6 ? 2.4 - 1.4 * Easing.out(Easing.back(2))(t / 6) : 1, op = Math.min(1, (end - f) / 6);
    return <div style={{ position: "absolute", left: 0, right: 0, top: y, textAlign: "center", fontFamily: FONT, fontWeight: 900, fontSize: size, color,
      WebkitTextStroke: "10px #1d1a1f", paintOrder: "stroke fill", transform: `scale(${s}) rotate(-4deg)`, opacity: op, letterSpacing: 4 }}>{text}</div>;
  };
  return <>{slam(8, 44, "TÈO vs TŨN", "#ffe14a", 150)}{slam(332, 392, "K.O.!", "#ff3b3b", 220, 260)}
    {f >= 418 && <div style={{ position: "absolute", left: 0, right: 0, bottom: 70, textAlign: "center", fontFamily: FONT, fontWeight: 900, fontSize: 54, color: "#fff",
      WebkitTextStroke: "7px #1d1a1f", paintOrder: "stroke fill", opacity: Math.min(1, (f - 418) / 10) }}>BẢN THỬ HIỆU ỨNG ĐÁNH ĐẤM · BÀ NHUNG VLOG</div>}</>;
}

// ---------- thời gian cảnh: slow-motion 1/3 tốc độ ngay trước cú móc ----------
const SHIFT = (S1 - S0) * (SLOW - 1);
export const sceneT = (f: number) => (f < S0 ? f : f < S0 + (S1 - S0) * SLOW ? S0 + (f - S0) / SLOW : f - SHIFT);

export type C = { cx: number; cy: number; z: number; r: number; proj?: (x: number, y: number) => { x: number; y: number } };
// toạ độ cảnh -> toạ độ màn hình (để đặt chữ manga đúng chỗ va chạm)
function toScreen(c: C, x: number, y: number) {
  if (c.proj) return c.proj(x, y);                      // cảnh 3D: chiếu qua máy quay thật
  const a = (c.r * Math.PI) / 180, dx = (x - c.cx) * c.z, dy = (y - c.cy) * c.z;
  return { x: 960 + dx * Math.cos(a) - dy * Math.sin(a), y: 540 + dx * Math.sin(a) + dy * Math.cos(a) };
}

// chữ tượng thanh kiểu manga, nền gai nổ
export function Manga({ s, c, at, dur = 16, x, y, text, size = 120, color = "#ffe14a", rot = -10, burst = "#fff" }:
  { s: number; c: C; at: number; dur?: number; x: number; y: number; text: string; size?: number; color?: string; rot?: number; burst?: string }) {
  const t = s - at; if (t < 0 || t > dur) return null;
  const q = toScreen(c, x, y);
  const mx = size * Math.max(1.6, text.length * 0.56), px = Math.max(mx, Math.min(1920 - mx, q.x)), py = Math.max(size * 1.25, Math.min(1080 - size, q.y));
  const k = t < 4 ? 0.3 + 0.95 * Easing.out(Easing.back(2.5))(t / 4) : 1.25 - 0.25 * Math.min(1, (t - 4) / 3);
  const op = Math.min(1, (dur - t) / 4), W = size * text.length * 0.36 + size * 0.35, H = size * 0.66;
  const pts = Array.from({ length: 26 }, (_, i) => { const a = i / 26 * Math.PI * 2, r = i % 2 ? 1 : 1.22 + rnd(i + at) * 0.22; return `${Math.cos(a) * W * r},${Math.sin(a) * H * r}`; }).join(" ");
  return <g transform={`translate(${px} ${py}) rotate(${rot}) scale(${k})`} opacity={op}>
    <polygon points={pts} fill={burst} stroke="#1d1a1f" strokeWidth={8} strokeLinejoin="round" />
    <text textAnchor="middle" y={size * 0.36} fontFamily={FONT} fontWeight={900} fontSize={size} fill={color} stroke="#1d1a1f" strokeWidth={size * 0.14} strokeLinejoin="round" paintOrder="stroke">{text}</text>
  </g>;
}

// vệt sáng thuôn nối vị trí nắm tay / bàn chân trong n frame vừa qua (quỹ đạo đòn đánh)
export function Arc({ T, s, a, b, face, foot = false, n = 9, w = 34, c1 = "#ffffff", c2 = "#5fd8ff" }:
  { T: typeof TEO_T; s: number; a: number; b: number; face: 1 | -1; foot?: boolean; n?: number; w?: number; c1?: string; c2?: string }) {
  if (s < a || s > b + 5) return null;
  const pts = Array.from({ length: n * 2 }, (_, i) => { const t = Math.max(a, Math.min(b, s) - i / 2 + 0); const q = sample(T, t); const J = joints(q.p); const h = foot ? J.lF[2] : J.aF[2];
    return { x: q.x + face * h.x * SC, y: G + h.y * SC }; });
  const op = s > b ? 1 - (s - b) / 5 : 1;
  const poly = (k: number) => { const L: string[] = [], R: string[] = [];
    pts.forEach((p, i) => { const m = pts[Math.max(0, i - 1)], q = pts[Math.min(pts.length - 1, i + 1)], dx = q.x - m.x, dy = q.y - m.y, l = Math.hypot(dx, dy) || 1, ww = w * k * (1 - i / pts.length);
      L.push(`${p.x - dy / l * ww},${p.y + dx / l * ww}`); R.unshift(`${p.x + dy / l * ww},${p.y - dx / l * ww}`); });
    return [...L, ...R].join(" "); };
  return <g opacity={op}><polygon points={poly(1.5)} fill={c2} opacity={0.35} /><polygon points={poly(1)} fill={c2} opacity={0.75} /><polygon points={poly(0.5)} fill={c1} /></g>;
}

// vòng xoáy năng lượng + tia điện quanh nắm tay
export function Energy({ s, x, y }: { s: number; x: number; y: number }) {
  if (s < 206 || s >= HIT + 2) return null;
  const k = Math.min(1, (s - 206) / 40);
  return <g transform={`translate(${x} ${y})`}>
    <circle r={78 * k} fill="#ffb02e" opacity={0.28} /><circle r={48 * k} fill="#ffe14a" opacity={0.4} />
    {[0, 1, 2].map(i => <ellipse key={i} rx={(66 + i * 22) * k} ry={(20 + i * 7) * k} fill="none" stroke={i % 2 ? "#fff" : "#ffd21f"} strokeWidth={7 - i} strokeDasharray={`${70 + i * 30} ${46 + i * 14}`} strokeDashoffset={-s * (16 + i * 5)} strokeLinecap="round" transform={`rotate(${i * 60 + s * 3})`} />)}
    {[0, 1, 2, 3].map(i => { const sd = Math.floor(s / 2) * 7 + i, a = rnd(sd) * Math.PI * 2, r1 = 30 * k; let d = `M ${Math.cos(a) * r1} ${Math.sin(a) * r1}`;
      for (let j = 1; j < 5; j++) { const r = r1 + j * 26 * k, aa = a + (rnd(sd + j * 13) - 0.5) * 0.7; d += ` L ${Math.cos(aa) * r} ${Math.sin(aa) * r}`; }
      return <path key={"l" + i} d={d} fill="none" stroke="#fff" strokeWidth={5} strokeLinejoin="round" opacity={0.9} />; })}
  </g>;
}

// mặt đất nứt + đá bay khi cú móc trúng; trước đó sỏi nhỏ rung và lơ lửng khi gồng lực
function Crack({ s, x }: { s: number; x: number }) {
  const t = s - HIT;
  if (s >= 215 && t < 0) { const k = (s - 215) / 45;
    return <g>{Array.from({ length: 12 }, (_, i) => <rect key={i} x={x - 260 + i * 46} y={G + 12 - k * (30 + rnd(i) * 130) + 6 * Math.sin(s * 0.6 + i)} width={12 + rnd(i + 4) * 14} height={10 + rnd(i + 8) * 10} rx={3} fill="#a8743a" stroke="#1d1a1f" strokeWidth={3} transform={`rotate(${s * 4 + i * 40} ${x - 254 + i * 46} ${G - k * 60})`} />)}</g>; }
  if (t < 0) return null;
  const g = Math.min(1, t / 5);
  return <g>
    {Array.from({ length: 9 }, (_, i) => { const a = Math.PI * (0.04 + 0.92 * i / 8), L = (170 + rnd(i) * 200) * g; let d = `M ${x} ${G + 14}`;
      for (let j = 1; j <= 5; j++) d += ` L ${x + Math.cos(a) * L * j / 5 + (rnd(i * 9 + j) - 0.5) * 34} ${G + 14 + Math.sin(a) * L * 0.34 * j / 5 + (rnd(i * 5 + j) - 0.5) * 14}`;
      return <path key={i} d={d} fill="none" stroke="#5a3a1c" strokeWidth={9 - i % 3 * 2} strokeLinejoin="round" strokeLinecap="round" />; })}
    {t < 45 && Array.from({ length: 16 }, (_, i) => { const u = t / 30, vx = (rnd(i) - 0.5) * 1300, vy = -(700 + rnd(i + 30) * 900), sz = 16 + rnd(i + 60) * 34;
      const px = x + vx * u, py = Math.min(G + 10, G + vy * u + 1300 * u * u);
      return <polygon key={"r" + i} points={`0,${-sz} ${sz * 0.9},${-sz * 0.2} ${sz * 0.5},${sz * 0.8} ${-sz * 0.7},${sz * 0.6} ${-sz},${-sz * 0.3}`} transform={`translate(${px} ${py}) rotate(${t * (rnd(i + 9) - 0.5) * 50})`} fill="#c08a4c" stroke="#1d1a1f" strokeWidth={4} />; })}
  </g>;
}

// toàn bộ thế giới nhìn qua một máy quay
function World({ s, c, sx = 0, sy = 0 }: { s: number; c: C; sx?: number; sy?: number }) {
  const si = Math.floor(s + 1e-6);
  const hold = s >= HIT && s < HIT + HOLD ? HIT : s;
  const teo = sample(TEO_T, hold), tun = sample(TUN_T, hold);
  const glow = s >= 206 && s < HIT + 3 ? Math.min(1, (s - 206) / 40) * (0.8 + 0.2 * Math.sin(s * 1.3)) : 0;
  const fist = fistWorld(teo.p, teo.x, G, 1, SC), fistT = fistWorld(tun.p, tun.x, G, -1, SC);
  const aura = s >= 212 && s < HIT + 6;
  return <g transform={`translate(${960 + sx} ${540 + sy}) rotate(${c.r}) scale(${c.z}) translate(${-c.cx} ${-c.cy})`}>
    <Ground cx={c.cx} />
    <Crack s={s} x={s < HIT ? 720 : 945} />
    <Boxes f={s} />
    <Dust f={s} x={600} start={80} n={8} /><Dust f={s} x={1320} start={80} n={8} /><Dust f={s} x={800} start={108} n={6} /><Dust f={s} x={1120} start={108} n={6} />
    <Dust f={s} x={1730} start={300} n={18} spread={1.6} /><Dust f={s} x={990} start={HIT} n={14} spread={1.6} />
    <Arc T={TUN_T} s={s} a={112} b={118} face={-1} c2="#ff8a5a" w={24} />
    <Arc T={TEO_T} s={s} a={125} b={130} face={1} w={26} /><Arc T={TEO_T} s={s} a={137} b={142} face={1} w={26} />
    <Arc T={TUN_T} s={s} a={169} b={177} face={-1} foot n={9} w={40} c2="#ff5a4a" />
    <Arc T={TEO_T} s={s} a={252} b={HIT} face={1} n={8} w={48} c1="#fffbe0" c2="#ffc21f" />
    <g filter={aura ? "url(#aura)" : undefined}>
      <Fighter look={TEO} p={teo.p} x={teo.x} y={G} face={1} scale={SC} f={si} glow={glow} vy={teo.vy} headLag={teo.vLean} />
    </g>
    <Fighter look={TUN} p={tun.p} x={tun.x} y={G} face={-1} scale={SC} f={si} vy={tun.vy} headLag={tun.vLean}
      hitSquash={s >= HIT && s < HIT + HOLD ? 0.16 : s >= 300 && s < 305 ? 0.18 * (305 - s) / 5 : 0} />
    <Energy s={s} x={fist.x} y={fist.y} /><Charge f={s} x={fist.x} y={fist.y} />
    <Spark f={s} x={fistT.x - 24} y={fistT.y} start={118} /><Spark f={s} x={fist.x + 40} y={fist.y} start={129} /><Spark f={s} x={fist.x + 40} y={fist.y} start={141} />
    <Spark f={s} x={1060} y={G - 330} start={HIT} big /><Spark f={s} x={1700} y={G - 120} start={300} big /><Spark f={s} x={1345} y={G - 250} start={410} />
    <Stars f={s} x={1712} y={G - 300} />
  </g>;
}

export const LAT = [[1070, -40], [985, 210], [1040, 330], [905, 610], [965, 730], [850, 1120]];   // đường tia chớp chia đôi màn hình
function Split({ s }: { s: number }) {
  const t = s - 45, slide = 1 - Easing.out(Easing.exp)(Math.min(1, t / 9)), push = 3.3 + t * 0.012;
  const line = LAT.map(p => p.join(",")).join(" ");
  return <g>
    <defs>
      <clipPath id="pl"><polygon points={`-60,-60 ${line} -60,1140`} /></clipPath>
      <clipPath id="pr"><polygon points={`1980,-60 ${line} 1980,1140`} /></clipPath>
    </defs>
    <g transform={`translate(${-1100 * slide} 0)`}><g clipPath="url(#pl)"><rect x={-60} y={-60} width={2100} height={1200} fill="#2f6fc0" /><World s={s} c={{ cx: 785, cy: 560, z: push, r: -4 }} /><rect x={-60} y={-60} width={2100} height={1200} fill="#1f5fd0" opacity={0.1} /></g></g>
    <g transform={`translate(${1100 * slide} 0)`}><g clipPath="url(#pr)"><rect x={-60} y={-60} width={2100} height={1200} fill="#c0402f" /><World s={s} c={{ cx: 1145, cy: 560, z: push, r: 4 }} /><rect x={-60} y={-60} width={2100} height={1200} fill="#d0201f" opacity={0.1} /></g></g>
    <polyline points={line} fill="none" stroke="#1d1a1f" strokeWidth={34} strokeLinejoin="miter" /><polyline points={line} fill="none" stroke="#fff6a8" strokeWidth={16 + 6 * Math.sin(s * 2)} strokeLinejoin="miter" />
  </g>;
}

function Frame({ f }: { f: number }) {
  const s = sceneT(f), c = camAt(s), si = Math.floor(s + 1e-6), fi = Math.floor(f + 1e-6);
  let sx = 1.6 * Math.sin(s * 0.09) + 1.1 * Math.sin(s * 0.23), sy = 1.2 * Math.sin(s * 0.07 + 1);
  for (const [a, n, amp] of SHAKE) if (s >= a && s < a + n) { const k = 1 - (s - a) / n; sx += (rnd(fi) - 0.5) * 2 * amp * k; sy += (rnd(fi + 99) - 0.5) * 2 * amp * k; }
  if (s >= 225 && s < HIT) { const k = (s - 225) / 35 * 7; sx += (rnd(fi) - 0.5) * k; sy += (rnd(fi + 50) - 0.5) * k; }    // mặt đất rung dần khi gồng
  const dark = s >= 200 && s < HIT, split = s >= 45 && s < 75;
  return <AbsoluteFill style={{ background: dark ? "linear-gradient(#4a2060, #b0406a)" : "linear-gradient(#ff9a5a, #ffd18a)" }}>
    <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{ position: "absolute" }}>
      <defs><filter id="aura" x="-60%" y="-40%" width="220%" height="180%">
        <feMorphology in="SourceAlpha" operator="dilate" radius={9 + 3 * Math.sin(s * 0.9)} result="d" /><feGaussianBlur in="d" stdDeviation={10} result="b" />
        <feFlood floodColor="#ffd21f" /><feComposite in2="b" operator="in" result="g" /><feMerge><feMergeNode in="g" /><feMergeNode in="g" /><feMergeNode in="SourceGraphic" /></feMerge>
      </filter></defs>
      {split ? <Split s={s} /> : <World s={s} c={c} sx={sx} sy={sy} />}
    </svg>
    <SpeedLines f={fi} on={(s >= 78 && s < 110) || (s >= HIT + 5 && s < 300)} />
    <SpeedLines f={fi} on={(s >= 230 && s < HIT) || si === HIT || si === HIT + 1} radial />
    {dark && <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 55%, transparent ${s >= S0 ? 25 : 38}%, rgba(20,0,30,${s >= S0 ? 0.78 : 0.55}) 100%)` }} />}
    <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{ position: "absolute" }}>
      <Manga s={s} c={c} at={118} dur={9} x={960} y={G - 560} text="CHÁT!" size={92} color="#fff" burst="#5fb8ff" />
      <Manga s={s} c={c} at={129} dur={9} x={1010} y={G - 575} text="BỐP!" size={96} rot={-14} />
      <Manga s={s} c={c} at={141} dur={13} x={1000} y={G - 585} text="BỐP!" size={116} rot={9} color="#ff8a2e" />
      <Manga s={s} c={c} at={173} dur={17} x={690} y={G - 520} text="VÚT!" size={112} rot={-8} color="#fff" burst="#ff5a4a" />
      <Manga s={s} c={c} at={HIT + 3} dur={24} x={1520} y={G - 610} text="BÙM!!" size={170} rot={-9} color="#ff3b3b" burst="#ffe14a" />
      <Manga s={s} c={c} at={301} dur={24} x={1500} y={G - 600} text="RẦM!" size={140} rot={8} color="#ff8a2e" />
      <Manga s={s} c={c} at={411} dur={22} x={1345} y={G - 560} text="BỘP!" size={84} rot={-6} />
    </svg>
    {(si === HIT + 2 || si === HIT + 3) && <AbsoluteFill style={{ background: "#fff", opacity: si === HIT + 2 ? 0.7 : 0.3 }} />}
    <Title f={s} />
  </AbsoluteFill>;
}

export const DemoVo: React.FC = () => {
  const f = useCurrentFrame();
  const s = sceneT(f), si = Math.floor(s + 1e-6);
  // nhoè chuyển động: trộn N thời điểm trong nửa đầu khung hình (không bao giờ vắt qua chỗ cắt cảnh)
  const still = si >= HIT && si < HIT + HOLD;
  const N = still ? 1 : s >= HIT && s < 308 ? 12 : s >= S0 && s < S1 ? 3 : 6;
  const filter = si === HIT ? "invert(1) grayscale(1) contrast(4)" : si === HIT + 1 ? "grayscale(1) contrast(5)" : "none";
  const label = [...NHAN].reverse().find(n => s >= n[0])!;
  const slow = f >= S0 && s < S1;
  return <AbsoluteFill style={{ background: "#1d1a1f" }}>
    <AbsoluteFill style={{ filter }}>
      {Array.from({ length: N }, (_, i) => <AbsoluteFill key={i} style={{ opacity: 1 / (i + 1) }}><Frame f={f + (i / N) * 0.55} /></AbsoluteFill>)}
    </AbsoluteFill>
    {slow && <><div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 96, background: "#000" }} /><div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 96, background: "#000" }} /></>}
    {s < 408 && <div style={{ position: "absolute", left: 28, bottom: 24, fontFamily: FONT, fontWeight: 800, fontSize: 30, color: "#fff", background: "rgba(29,26,31,0.75)", borderRadius: 14, padding: "8px 18px" }}>Thử hiệu ứng · {label[1]}</div>}
  </AbsoluteFill>;
};
