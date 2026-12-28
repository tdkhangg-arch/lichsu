// Demo 15 giây "Tèo đấu Tũn": thử góc máy, máy quay ảo, vệt mờ, impact frame, rung, sóng xung kích, whip pan, bụi, mảnh văng.
import React from "react";
import { AbsoluteFill, Easing, useCurrentFrame } from "remotion";
import { Fighter, Key, P, Pose, TEO, TUN, poseAt, fistWorld, springTrack, plantFeet } from "./vo";

export const FPS = 30, TOTAL = 450;
const G = 860;           // mặt đất trong toạ độ cảnh
const SC = 1.55;         // tỉ lệ võ sĩ
const HIT = 260;         // frame cú móc trúng
const FONT = "Inter, Arial, sans-serif";
const outB = Easing.out(Easing.back(1.7)), inQ = Easing.in(Easing.quad), outQ = Easing.out(Easing.quad), lin = (t: number) => t;

// ---------- vũ đạo ----------
const run = (from: number, to: number, x0: number, x1: number): Key[] => {
  const ks: Key[] = [];
  for (let f = from; f <= to; f += 5) ks.push({ f, p: (f - from) / 5 % 2 ? P.chay2 : P.chay1, x: x0 + (x1 - x0) * (f - from) / (to - from), e: lin });
  return ks;
};
const TEO_K: Key[] = [
  { f: 0, p: P.thu, x: 600 }, { f: 74, p: P.thuThap, x: 600 },
  ...run(78, 108, 600, 800),
  { f: 110, p: P.thu, x: 800 }, { f: 114, p: P.thuTay, x: 795, e: outQ }, { f: 124, p: P.thuTay, x: 790 },
  { f: 128, p: P.dam, x: 815, e: outB }, { f: 134, p: P.thu, x: 805 }, { f: 140, p: P.dam, x: 830, e: outB }, { f: 147, p: P.thu, x: 815 },
  { f: 162, p: P.thu, x: 790 }, { f: 168, p: { ...P.cuiNe, y: 52, lean: 48 }, x: 690, e: outQ }, { f: 194, p: { ...P.cuiNe, y: 52, lean: 48 }, x: 695 },
  { f: 204, p: P.laydo, x: 720, e: outQ }, { f: 252, p: { ...P.laydo, y: 36, lean: 34 }, x: 710, e: lin },
  { f: HIT, p: P.mocLen, x: 990, e: Easing.out(Easing.exp) }, { f: HIT + 18, p: { ...P.mocLen, y: -10 }, x: 995 },
  { f: 300, p: P.thu, x: 990 }, { f: 330, p: P.thang, x: 990, e: outB }, { f: 372, p: P.thang, x: 990 },
  { f: 382, p: P.dung, x: 990 }, { f: 400, p: P.dung, x: 1240, e: lin }, { f: 410, p: { ...P.dam, mood: "cuoi" }, x: 1250, e: outB }, { f: 450, p: { ...P.dam, mood: "cuoi" }, x: 1250 },
];
const TUN_K: Key[] = [
  { f: 0, p: P.thu, x: 1320 }, { f: 74, p: P.thuThap, x: 1320 },
  ...run(78, 108, 1320, 1120),
  { f: 110, p: P.thu, x: 1120 }, { f: 116, p: P.dam, x: 1095, e: outB }, { f: 124, p: P.thu, x: 1115 },
  { f: 130, p: P.nguaNe, x: 1135, e: outQ }, { f: 152, p: P.nguaNe, x: 1145 }, { f: 160, p: P.thu, x: 1125 },
  { f: 168, p: P.daLayDa, x: 1125, e: inQ }, { f: 176, p: P.daXoay, x: 1100, e: Easing.out(Easing.exp) }, { f: 186, p: P.daXoay, x: 1100 }, { f: 196, p: P.thu, x: 1115 },
  { f: 210, p: { ...P.thu, mood: "soc" }, x: 1115 }, { f: 252, p: { ...P.thu, mood: "soc" }, x: 1115 }, { f: HIT - 1, p: { ...P.thu, mood: "soc" }, x: 1115 },
  { f: HIT, p: { ...P.bay, rot: 0, y: -10 }, x: 1120, e: lin },
  { f: HIT + 40, p: { ...P.bay, rot: -720, y: -120 }, x: 1560, e: outQ },
  { f: 300, p: { ...P.bay, rot: -760, y: 0 }, x: 1720, e: inQ },
  { f: 304, p: { ...P.ngoi, mood: "dau" }, x: 1730 }, { f: 340, p: P.ngoi, x: 1730 },
  { f: 372, p: P.dungDay, x: 1730 }, { f: 382, p: { ...P.dung, mood: "cuoi" }, x: 1730 }, { f: 400, p: { ...P.dung, mood: "cuoi" }, x: 1450, e: lin },
  { f: 410, p: { ...P.dam, mood: "cuoi" }, x: 1440, e: outB }, { f: 450, p: { ...P.dam, mood: "cuoi" }, x: 1440 },
];

// tư thế đích = khung khoá + chu kỳ chạy liên tục + thở/lắc nhẹ khi đứng
const RUN = [78, 108];
function target(keys: Key[], f: number, ph: number) {
  const r = poseAt(keys, f);
  let p = { ...r.p };
  if (f >= RUN[0] && f < RUN[1]) {
    const a = (f - RUN[0]) / 10 * Math.PI * 2 + ph, s = Math.sin(a), c = Math.cos(a);
    p = { ...P.chay1, aF: [10 - 55 * s, 70 - 50 * s], aB: [10 + 55 * s, 70 + 50 * s], lF: [5 + 42 * s, -40 + 35 * c - 20 * s], lB: [5 - 42 * s, -40 - 35 * c + 20 * s], y: -6 - 6 * Math.abs(c), lean: 26 + 3 * c, mood: "quyet" };
  } else if (f >= 382 && f < 402) {                 // đi bộ: tay đánh nhẹ, người nhún theo bước (chân do IK bước)
    const a = (f - 382) / 12 * Math.PI * 2 + ph, s = Math.sin(a);
    p = { ...p, aF: [12 + 22 * s, 18 + 18 * s], aB: [12 - 22 * s, 18 - 18 * s], y: -3 * Math.abs(Math.cos(a)), lean: 6 + 2 * Math.cos(2 * a) };
  } else {
    p.y = (p.y ?? 0) + 2.2 * Math.sin(f * 0.17 + ph);
    p.lean += 1.6 * Math.sin(f * 0.11 + ph);
    p.aF = [p.aF[0] + 2 * Math.sin(f * 0.13 + ph), p.aF[1]];
  }
  return { p, x: r.x };
}
const HOLD = 4;                                   // hit-stop: khựng 4 frame đúng lúc trúng
const ft = (f: number) => (f >= HIT && f < HIT + HOLD ? HIT : f);
const TEO_S = springTrack(f => target(TEO_K, ft(f), 0), TOTAL, [45, 75, 200]);
const TUN_S = springTrack(f => target(TUN_K, ft(f), 1.7), TOTAL, [45, 75, 200]);
// chân bám đất khi đứng/đánh trên mặt đất; khi chạy, nhảy, bay, đá thì để chân theo động tác
const onGround = (T: typeof TEO_S, air: [number, number][]) => (f: number, foot: 0 | 1) => {
  const p = T[f].p;
  if (f >= RUN[0] - 2 && f < RUN[1] + 2) return false;
  if (air.some(([a, b]) => f >= a && f < b)) return false;
  if (foot === 0 && p.lF[0] > 70) return false;        // chân đang đá
  return (p.y ?? 0) > -14 && Math.abs(p.rot ?? 0) < 3;
};
const TEO_T = plantFeet(TEO_S, 1, SC, onGround(TEO_S, [[HIT - 3, HIT + 22]]));
const TUN_T = plantFeet(TUN_S, -1, SC, onGround(TUN_S, [[166, 190], [HIT, 304]]));

// ---------- máy quay: [frame, tâm x, tâm y, zoom, xoay, cắt cảnh?] ----------
type Cam = { f: number; cx: number; cy: number; z: number; r: number; cut?: boolean; e?: (t: number) => number };
const CAM: Cam[] = [
  { f: 0, cx: 960, cy: 600, z: 1.0, r: 0 }, { f: 44, cx: 960, cy: 620, z: 1.08, r: 0 },
  { f: 45, cx: 640, cy: 560, z: 3.4, r: 0, cut: true }, { f: 58, cx: 645, cy: 560, z: 3.6, r: 0 },      // cận mắt Tèo
  { f: 62, cx: 1290, cy: 560, z: 3.4, r: 0, e: Easing.inOut(Easing.exp) }, { f: 74, cx: 1290, cy: 560, z: 3.6, r: 0 },   // whip pan sang Tũn
  { f: 75, cx: 960, cy: 640, z: 1.05, r: 0, cut: true }, { f: 108, cx: 960, cy: 650, z: 1.35, r: 0 },
  { f: 112, cx: 960, cy: 620, z: 1.5, r: 0, e: outQ }, { f: 160, cx: 965, cy: 620, z: 1.45, r: -3 },
  { f: 166, cx: 975, cy: 700, z: 1.45, r: 12 }, { f: 196, cx: 975, cy: 700, z: 1.45, r: 12 },             // dutch angle, góc thấp
  { f: 200, cx: 900, cy: 700, z: 1.55, r: 0, cut: true }, { f: 252, cx: 880, cy: 690, z: 1.85, r: -4, e: lin }, // gồng lực
  { f: HIT, cx: 1070, cy: 560, z: 2.5, r: 0, e: Easing.out(Easing.exp) },                                     // crash zoom vào điểm trúng
  { f: HIT + 6, cx: 1100, cy: 600, z: 1.6, r: 0 }, { f: 300, cx: 1520, cy: 640, z: 1.35, r: 6, e: Easing.inOut(Easing.cubic) }, // whip pan theo cú văng
  { f: 330, cx: 1340, cy: 640, z: 1.05, r: 0 }, { f: 380, cx: 1340, cy: 640, z: 1.05, r: 0 },
  { f: 410, cx: 1345, cy: 620, z: 1.45, r: 0, e: outQ }, { f: 450, cx: 1345, cy: 620, z: 1.5, r: 0 },
];
function camAt(f: number) {
  let i = 0; while (i < CAM.length - 1 && CAM[i + 1].f <= f) i++;
  const a = CAM[i], b = CAM[Math.min(i + 1, CAM.length - 1)];
  if (a === b || b.cut) return a;
  const t = (b.e ?? Easing.inOut(Easing.cubic))(Math.min(1, (f - a.f) / (b.f - a.f)));
  return { cx: a.cx + (b.cx - a.cx) * t, cy: a.cy + (b.cy - a.cy) * t, z: a.z + (b.z - a.z) * t, r: a.r + (b.r - a.r) * t };
}

// rung: [frame bắt đầu, số frame, biên độ]
const SHAKE: [number, number, number][] = [[10, 5, 10], [118, 4, 8], [141, 3, 5], [HIT, 12, 34], [300, 9, 22], [332, 5, 12], [410, 3, 6]];
const rnd = (s: number) => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

// nhãn cho người duyệt
const NHAN: [number, string][] = [[0, "Tay chân cong mềm, chân bám đất, thở nhẹ"], [45, "Cận mắt (extreme close-up)"], [59, "Whip pan sang Tũn"], [75, "Lao vào nhau: speed lines + bụi"],
  [110, "Chặn đòn: tia lửa + rung 4 frame"], [126, "Ra đòn liên hoàn: vệt mờ thuôn, tay có quán tính / né ngửa"], [164, "Đá vòng cầu: dutch angle 12°, góc thấp, vệt mờ"], [200, "Gồng lực: nắm tay phát sáng, hạt hút vào"],
  [HIT, "IMPACT FRAME + HIT-STOP khựng 4 frame + sóng xung kích + rung mạnh"], [HIT + 6, "Whip pan theo cú văng"], [300, "Đâm vào đống thùng: bụi + mảnh văng"], [330, "K.O.!"], [382, "Kết: đập tay làm hoà"]];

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

function Spark({ f, x, y, start, big = false }: { f: number; x: number; y: number; start: number; big?: boolean }) {
  const t = f - start; if (t < 0 || t > (big ? 18 : 9)) return null;
  const n = big ? 18 : 9, L = (big ? 140 : 70) * Math.min(1, t / 3);
  return <g>
    {Array.from({ length: n }, (_, i) => { const a = (i / n) * Math.PI * 2 + rnd(i); const r0 = big ? 30 + t * 8 : 12 + t * 5;
      return <line key={i} x1={x + Math.cos(a) * r0} y1={y + Math.sin(a) * r0} x2={x + Math.cos(a) * (r0 + L * (0.6 + rnd(i + 5) * 0.6))} y2={y + Math.sin(a) * (r0 + L * (0.6 + rnd(i + 5) * 0.6))}
        stroke={i % 2 ? "#fff6a8" : "#ffb02e"} strokeWidth={big ? 10 : 6} strokeLinecap="round" opacity={1 - t / (big ? 18 : 9)} />; })}
    <circle cx={x} cy={y} r={(big ? 70 : 30) * (1 - t / (big ? 18 : 9))} fill="#fff" opacity={0.9} />
    {big && <circle cx={x} cy={y} r={40 + t * 30} fill="none" stroke="#fff" strokeWidth={14 * (1 - t / 18)} opacity={1 - t / 18} />}
  </g>;
}

function SpeedLines({ f, on, radial = false }: { f: number; on: boolean; radial?: boolean }) {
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

function Charge({ f, x, y }: { f: number; x: number; y: number }) {
  if (f < 206 || f >= HIT) return null;
  return <g>{Array.from({ length: 14 }, (_, i) => {
    const ph = ((f * 0.08 + rnd(i)) % 1), a = rnd(i + 20) * Math.PI * 2, r = 220 * (1 - ph);
    return <circle key={i} cx={x + Math.cos(a) * r} cy={y + Math.sin(a) * r} r={7 * (1 - ph) + 3} fill="#ffe14a" opacity={0.85 * ph} />;
  })}</g>;
}

function Stars({ f, x, y }: { f: number; x: number; y: number }) {
  if (f < 304 || f > 375) return null;
  return <g>{[0, 1, 2].map(i => { const a = f * 0.18 + i * 2.1;
    return <path key={i} transform={`translate(${x + Math.cos(a) * 80} ${y + Math.sin(a) * 22})`} d="M 0 -16 L 4 -4 L 16 -4 L 6 4 L 10 16 L 0 8 L -10 16 L -6 4 L -16 -4 L -4 -4 Z" fill="#ffe14a" stroke="#1d1a1f" strokeWidth={3} />; })}</g>;
}

function Title({ f }: { f: number }) {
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

export const DemoVo: React.FC = () => {
  const f = useCurrentFrame();
  const c = camAt(f);
  let sx = 1.6 * Math.sin(f * 0.09) + 1.1 * Math.sin(f * 0.23), sy = 1.2 * Math.sin(f * 0.07 + 1);
  for (const [s, n, amp] of SHAKE) if (f >= s && f < s + n) { const k = 1 - (f - s) / n; sx += (rnd(f) - 0.5) * 2 * amp * k; sy += (rnd(f + 99) - 0.5) * 2 * amp * k; }
  const smearOn = (a: number, b: number) => f >= a && f <= b;
  const ghosts = (T: typeof TEO_T, on: boolean): Pose[] => on ? [1, 2, 3, 4].map(d => T[Math.max(0, f - d)].p) : [];
  const teo = TEO_T[ft(f)], tun = TUN_T[ft(f)];
  const teoSmear = smearOn(126, 146) || smearOn(HIT - 6, HIT + 2);
  const tunSmear = smearOn(112, 120) || smearOn(166, 188);
  const glow = f >= 206 && f < HIT + 3 ? Math.min(1, (f - 206) / 40) * (0.8 + 0.2 * Math.sin(f * 1.3)) : 0;
  const fist = fistWorld(teo.p, teo.x, G, 1, SC);
  const fistTun = fistWorld(tun.p, tun.x, G, -1, SC);
  const impact = f === HIT || f === HIT + 1;
  const flash = f >= HIT + 2 && f <= HIT + 3;
  const filter = f === HIT ? "invert(1) grayscale(1) contrast(4)" : f === HIT + 1 ? "grayscale(1) contrast(5)" : f === 10 ? "brightness(1.6)" : "none";
  const label = [...NHAN].reverse().find(n => f >= n[0])!;
  const sky = f >= 200 && f < HIT ? "linear-gradient(#5a2a6a, #c0506a)" : "linear-gradient(#ff9a5a, #ffd18a)";
  return (
    <AbsoluteFill style={{ background: "#1d1a1f" }}>
      <AbsoluteFill style={{ filter, background: sky }}>
        <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{ position: "absolute" }}>
          <g transform={`translate(${960 + sx} ${540 + sy}) rotate(${c.r}) scale(${c.z}) translate(${-c.cx} ${-c.cy})`}>
            <Ground cx={c.cx} />
            <Boxes f={f} />
            <Dust f={f} x={600} start={80} n={8} /><Dust f={f} x={1320} start={80} n={8} />
            <Dust f={f} x={800} start={108} n={6} /><Dust f={f} x={1120} start={108} n={6} />
            <Dust f={f} x={1730} start={300} n={18} spread={1.6} /><Dust f={f} x={990} start={HIT} n={10} spread={1.4} />
            <Fighter look={TEO} p={teo.p} x={teo.x} y={G} face={1} scale={SC} f={f} ghosts={ghosts(TEO_T, teoSmear)} glow={glow} vy={teo.vy} headLag={teo.vLean} />
            <Fighter look={TUN} p={tun.p} x={tun.x} y={G} face={-1} scale={SC} f={f} ghosts={ghosts(TUN_T, tunSmear)} vy={tun.vy} headLag={tun.vLean} hitSquash={f >= HIT && f < HIT + HOLD ? 0.16 : f >= 300 && f < 305 ? 0.18 * (305 - f) / 5 : 0} />
            <Charge f={f} x={fist.x} y={fist.y} />
            <Spark f={f} x={fistTun.x - 30} y={fistTun.y} start={118} />
            <Spark f={f} x={fist.x + 60} y={fist.y} start={129} /><Spark f={f} x={fist.x + 60} y={fist.y} start={141} />
            <Spark f={f} x={1085} y={G - 330} start={HIT} big />
            <Spark f={f} x={1700} y={G - 120} start={300} big />
            <Spark f={f} x={1345} y={G - 250} start={410} />
            <Stars f={f} x={1730} y={G - 340} />
          </g>
        </svg>
        <SpeedLines f={f} on={(f >= 78 && f < 110) || (f >= HIT + 4 && f < 300)} />
        <SpeedLines f={f} on={(f >= 230 && f < HIT) || impact} radial />
        {f >= 200 && f < HIT && <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 55%, transparent 35%, rgba(20,0,30,0.55) 100%)" }} />}
        {flash && <AbsoluteFill style={{ background: "#fff", opacity: f === HIT + 2 ? 0.8 : 0.35 }} />}
        <Title f={f} />
      </AbsoluteFill>
      <div style={{ position: "absolute", left: 28, top: 24, fontFamily: FONT, fontWeight: 800, fontSize: 30, color: "#fff", background: "rgba(29,26,31,0.75)", borderRadius: 14, padding: "8px 18px" }}>
        Thử hiệu ứng · {label[1]}
      </div>
    </AbsoluteFill>
  );
};
