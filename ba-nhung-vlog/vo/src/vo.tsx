// Võ sĩ người que: khung xương cử động tự do (thân nghiêng, tay 2 khớp, chân 2 khớp, nhảy, xoay người),
// tư thế đặt bằng khung khoá theo frame, nội suy có easing. Có vệt mờ chuyển động (smear) cho tay/chân ra đòn.
import React from "react";
import { Easing } from "remotion";

// bộ nét mặt mở rộng: sợ, buồn, khóc, kinh hoàng, gào giận, cười ngạo nghễ, nghi ngờ, dịu dàng, ngán, cười trong nước mắt, hy vọng, đơ cười
export type MoodX = "so" | "buon" | "khoc" | "kinh" | "gao" | "haha" | "nghi" | "diu" | "ngan" | "lecuoi" | "mong" | "docuoi";
export type Mood = "lanhlung" | "hukh" | "thoi" | "nghienrang" | "lanh" | "quyet" | "gian" | "soc" | "dau" | "choang" | "cuoi" | "khinh" | MoodX;     // khinh = cười nhếch mép
export type Pose = {
  lean: number;            // thân nghiêng về phía trước (độ)
  aF: [number, number];    // tay trước: [cánh tay, cẳng tay] (độ, 0 = thẳng xuống, + = về phía trước)
  aB: [number, number];    // tay sau
  lF: [number, number];    // chân trước: [đùi, cẳng chân]
  lB: [number, number];
  y?: number;              // nâng hông (âm = cao lên)
  rot?: number;            // xoay cả người quanh hông
  mood?: Mood;
  // lớp cơ học cơ thể, do springTrack tính ra (không đặt tay):
  hx?: number;             // hông dồn trọng tâm trước/sau
  tw?: number;             // vai vặn (đi trễ sau hông)
  sp?: number;             // độ cong cột sống thêm vào
  hd?: number;             // góc đầu (đi trễ, tự giữ thăng bằng)
  wF?: number; wB?: number;   // cổ tay trễ
  st?: number;             // tay vươn dài khi đấm nhanh
  hem?: number;            // vạt áo đung đưa
  qy?: number;             // xoay thân sang ngang (0 nhìn chếch, 1 nhìn nghiêng)
  fF?: number; fB?: number;   // góc bàn chân trước, sau (độ, + = mũi chúc xuống)
};
export type Key = { f: number; p: Pose; x?: number; e?: (t: number) => number };

const DA = "#ffd9b8", DEN = "#1d1a1f";
const rad = (d: number) => (d * Math.PI) / 180;

export const P: Record<string, Pose> = {
  thu: { lean: 8, aF: [35, 150], aB: [25, 160], lF: [22, 2], lB: [-24, -8], mood: "quyet" },
  thuThap: { lean: 14, aF: [40, 155], aB: [30, 165], lF: [30, -10], lB: [-30, -20], y: 10, mood: "quyet" },
  chay1: { lean: 28, aF: [-50, 20], aB: [60, 140], lF: [45, -10], lB: [-40, -95], y: -6, mood: "quyet" },
  chay2: { lean: 28, aF: [60, 140], aB: [-50, 20], lF: [-40, -95], lB: [45, -10], y: -6, mood: "quyet" },
  dam: { lean: 18, aF: [90, 90], aB: [30, 160], lF: [35, 10], lB: [-35, -10], mood: "gian" },
  thuTay: { lean: 2, aF: [55, 172], aB: [45, 165], lF: [18, 0], lB: [-20, -10], mood: "quyet" },
  nguaNe: { lean: -38, aF: [-60, -20], aB: [-80, -30], lF: [30, 40], lB: [-10, 30], y: 12, mood: "soc" },
  daXoay: { lean: -24, aF: [40, 120], aB: [-60, -10], lF: [125, 118], lB: [-8, -5], y: -22, mood: "gian" },
  daLayDa: { lean: 10, aF: [30, 150], aB: [40, 160], lF: [-35, -60], lB: [10, 0], y: 4, mood: "gian" },
  cuiNe: { lean: 40, aF: [40, 160], aB: [30, 165], lF: [60, -30], lB: [-50, -70], y: 38, mood: "soc" },
  laydo: { lean: 30, aF: [-35, 40], aB: [40, 160], lF: [55, -20], lB: [-45, -60], y: 30, mood: "gian" },
  mocLen: { lean: -6, aF: [125, 155], aB: [20, 150], lF: [10, 5], lB: [-30, -40], y: -30, mood: "gian" },
  bay: { lean: -30, aF: [-120, -150], aB: [-100, -160], lF: [60, 90], lB: [20, 70], y: -40, mood: "dau" },
  ngoi: { lean: -10, aF: [-25, 5], aB: [35, 75], lF: [84, 82], lB: [70, 100], y: 88, mood: "choang" },
  thang: { lean: 0, aF: [125, 150], aB: [20, 10], lF: [12, 0], lB: [-12, 0], mood: "cuoi" },
  dung: { lean: 0, aF: [15, 10], aB: [12, 8], lF: [10, 0], lB: [-10, 0], mood: "cuoi" },
  dungDay: { lean: 4, aF: [20, 15], aB: [15, 10], lF: [12, 0], lB: [-12, 0], mood: "choang" },
};

const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
function mix(a: Pose, b: Pose, t: number): Pose {
  const m2 = (u: [number, number], v: [number, number]): [number, number] => [lerp(u[0], v[0], t), lerp(u[1], v[1], t)];
  return { lean: lerp(a.lean, b.lean, t), aF: m2(a.aF, b.aF), aB: m2(a.aB, b.aB), lF: m2(a.lF, b.lF), lB: m2(a.lB, b.lB),
    y: lerp(a.y ?? 0, b.y ?? 0, t), rot: lerp(a.rot ?? 0, b.rot ?? 0, t), mood: t < 0.5 ? a.mood : b.mood };
}
export function poseAt(keys: Key[], f: number): { p: Pose; x: number } {
  let i = 0;
  while (i < keys.length - 1 && keys[i + 1].f <= f) i++;
  const a = keys[i], b = keys[Math.min(i + 1, keys.length - 1)];
  const xa = xAt(keys, a.f), xb = xAt(keys, b.f);
  if (a === b || f <= a.f) return { p: a.p, x: xa };
  const raw = Math.min(1, (f - a.f) / (b.f - a.f));
  const t = (b.e ?? Easing.inOut(Easing.cubic))(raw);
  return { p: mix(a.p, b.p, t), x: lerp(xa, xb, t) };
}
function xAt(keys: Key[], f: number): number {
  let last = keys.find(k => k.x !== undefined)?.x ?? 0;
  for (const k of keys) { if (k.f > f) break; if (k.x !== undefined) last = k.x; }
  return last;
}

// toạ độ khớp (đơn vị con rối, chân chạm đất ở y = 0, hướng mặt sang phải)
export const HIP = 121, L1 = 64, L2 = 61, HX = 9;          // hông cao, đùi, cẳng chân, nửa bề rộng hông
export function joints(p: Pose) {
  const hip = { x: p.hx ?? 0, y: -HIP + (p.y ?? 0) };
  const L = 78;
  const sh = { x: hip.x + Math.sin(rad(p.lean)) * L, y: hip.y - Math.cos(rad(p.lean)) * L };
  const seg = (o: { x: number; y: number }, ang: number, len: number) => ({ x: o.x + Math.sin(rad(ang)) * len, y: o.y + Math.cos(rad(ang)) * len });
  const limb = (o: { x: number; y: number }, u: number, f: number, l1: number, l2: number) => { const m = seg(o, u, l1); return [o, m, seg(m, f, l2)]; };
  const reach = Math.max(-1, Math.min(1, Math.sin(rad(p.aF[0])) * 0.6 + Math.sin(rad(p.aF[1])) * 0.4 - Math.sin(rad(p.aB[0])) * 0.3));
  const tw = p.tw ?? reach * 12, ks = p.st ?? 1;                                       // độ vặn mình
  const sF = { x: sh.x - 18 + tw, y: sh.y + 12 - Math.max(0, tw) * 0.45 }, sB = { x: sh.x + 19 - tw * 0.6, y: sh.y + 10 };   // nhìn chếch: vai gần bên trái, vai xa bên phải
  return {
    hip, sh,
    head: { x: sh.x + Math.sin(rad(p.lean)) * 57, y: sh.y - Math.cos(rad(p.lean)) * 57 },
    aF: limb(sF, p.aF[0], p.aF[1], 48 * ks, 47 * ks), aB: limb(sB, p.aB[0], p.aB[1], 48, 47),
    lF: limb({ x: hip.x + HX - tw * 0.35, y: hip.y }, p.lF[0], p.lF[1], L1, L2), lB: limb({ x: hip.x - HX + tw * 0.35, y: hip.y }, p.lB[0], p.lB[1], L1, L2),
    tw,
  };
}

type TorsoAt = (h: number, w: number) => string;
export type Look = { ten: string; ao: string; quan: string; vien: string; giay: string; ong: number;
  da?: string; tay?: number; gau?: string;                                   // màu da, tay áo dài tới đâu (0..1), màu gấu quần
  toc?: (R: number, bob: number) => React.ReactNode;                         // tóc / mũ / kính vẽ đè lên đầu
  sau?: (R: number, bob: number) => React.ReactNode;                         // phần vẽ sau đầu
  than?: (q: TorsoAt, tw: number) => React.ReactNode; lung?: (q: TorsoAt) => React.ReactNode;   // chi tiết áo, đồ đeo lưng
  tran?: boolean; vai?: number; co?: number; bang?: string;                                  // vai rộng (dáng chữ V), cơ bắp 0..1, màu băng quấn tay
  to?: number; net?: string; iris?: string; mi?: boolean; de?: string;      // vóc người, màu nét, màu mắt, lông mi, màu đế giày
  vat?: (q: TorsoAt) => React.ReactNode;                                     // vạt áo dài / váy, vẽ đè lên quần
  tat?: [string, string];                                                    // màu tất hai chân
  mat?: (mood: Mood, f: number) => React.ReactNode };                        // khuôn mặt riêng thay cho mặt mặc định
   // ong = ống quần dài tới đâu (0..1)
export const TEO: Look = { ten: "teo", ao: "#2f7fe0", quan: "#8b8f99", vien: "#ffffff", giay: "#ffffff", ong: 0.5 };
export const TUN: Look = { ten: "tun", ao: "#e8343b", quan: "#3b63b8", vien: "#ffd9d0", giay: "#2b2d3a", ong: 0.8 };

type FX = { e: "o" | "wide" | "tiny" | "half" | "arc" | "tight" | "soft" | "big"; b: [number, number]; m: string; x?: string };      // b = [nghiêng mày, nâng mày]
const FXS: Record<MoodX, FX> = {
  so: { e: "tiny", b: [-8, -7], m: "wave", x: "sweat" }, buon: { e: "soft", b: [-8, -2], m: "frown", x: "" }, khoc: { e: "tight", b: [-9, 0], m: "wail", x: "tears" }, kinh: { e: "tiny", b: [-10, -11], m: "gape", x: "gloom" },
  gao: { e: "o", b: [11, 5], m: "roar", x: "vein" }, haha: { e: "arc", b: [3, -6], m: "laugh", x: "" }, nghi: { e: "half", b: [5, 0], m: "side", x: "" }, diu: { e: "soft", b: [-3, -5], m: "smile", x: "" },
  ngan: { e: "half", b: [0, 2], m: "flat", x: "" }, lecuoi: { e: "arc", b: [-6, -4], m: "smileopen", x: "tears" }, mong: { e: "big", b: [-4, -8], m: "smileopen", x: "" }, docuoi: { e: "tiny", b: [-3, -4], m: "stiff", x: "sweat" } };
export function FaceX({ look, mood, ink = "#1d1a1f", white = "#fff", dark = "#5a1a22" }: { look: Look; mood: MoodX; ink?: string; white?: string; dark?: string }) {
  const F = FXS[mood], iris = look.iris ?? ink, lw = { stroke: ink, strokeLinecap: "round" as const, strokeLinejoin: "round" as const }, C = (sx: number) => sx * 16 + 6, Y = -2.5;
  const eye = (sx: number) => { const x = C(sx); switch (F.e) {
    case "tiny": return <g key={sx}><ellipse cx={x} cy={Y} rx={13} ry={16} fill={white} {...lw} strokeWidth={4} /><circle cx={x + 1} cy={Y} r={3.4} fill={ink} /></g>;
    case "arc": return <path key={sx} d={`M ${x - 10} ${Y + 4} Q ${x} ${Y - 11} ${x + 10} ${Y + 4}`} fill="none" {...lw} strokeWidth={5} />;
    case "tight": return <path key={sx} d={`M ${x - 10} ${Y - 3} Q ${x} ${Y + 8} ${x + 10} ${Y - 3}`} fill="none" {...lw} strokeWidth={5} />;
    case "half": return <g key={sx}><path d={`M ${x - 10} ${Y - 2} A 10 10 0 0 0 ${x + 10} ${Y - 2} Z`} fill={look.iris ? iris : ink} {...lw} strokeWidth={3} /><line x1={x - 12} y1={Y - 2} x2={x + 12} y2={Y - 2} {...lw} strokeWidth={5} /></g>;
    default: { const r = F.e === "big" ? [10.5, 14] : F.e === "o" ? [9, 9] : [8.5, 11]; return <g key={sx}><ellipse cx={x} cy={Y} rx={r[0]} ry={r[1]} fill={iris} {...lw} strokeWidth={look.iris ? 3 : 0} />{look.iris && <ellipse cx={x} cy={Y} rx={3.8} ry={r[1] * 0.5} fill={ink} />}<circle cx={x - 3} cy={Y - r[1] * 0.38} r={F.e === "big" ? 4 : 2.8} fill={white} />{F.e !== "o" && <circle cx={x + 3} cy={Y + r[1] * 0.4} r={2.2} fill={white} />}{F.e === "soft" && <path d={`M ${x - 11} ${Y - 8} Q ${x} ${Y - 14} ${x + 11} ${Y - 8}`} fill="none" {...lw} strokeWidth={4} />}</g>; } } };
  const brow = (sx: number) => { const x = C(sx), y = Y - 21 + F.b[1], t = F.b[0] * (mood === "nghi" ? (sx < 0 ? 1 : -0.6) : 1), k = mood === "nghi" ? (sx < 0 ? 5 : -5) : 0; return <line key={"b" + sx} x1={x - sx * 11} y1={y + t + k} x2={x + sx * 11} y2={y - t + k} {...lw} strokeWidth={6} />; };
  const M: Record<string, React.ReactNode> = {
    wave: <path d="M -11 25 q 4 -6 8 0 t 8 0 t 8 0 t 8 0" fill="none" {...lw} strokeWidth={4.5} />, frown: <path d="M -7 28 Q 6 17 19 28" fill="none" {...lw} strokeWidth={5} />,
    wail: <path d="M -11 31 Q -13 14 6 14 Q 25 14 23 31 Q 6 24 -11 31 Z" fill={dark} {...lw} strokeWidth={4} />, gape: <path d="M -5 15 Q 6 9 17 15 L 19 36 Q 6 43 -7 36 Z" fill={dark} {...lw} strokeWidth={4} />,
    roar: <g><path d="M -15 13 Q 6 8 27 13 Q 29 40 6 40 Q -17 40 -15 13 Z" fill={dark} {...lw} strokeWidth={4.5} /><path d="M -11 14 Q 6 10 23 14 L 21 20 Q 6 17 -9 20 Z" fill={white} /><path d="M -7 35 Q 6 40 19 35 L 15 31 Q 6 34 -3 31 Z" fill={white} /></g>,
    laugh: <g><path d="M -18 12 Q 6 17 30 12 Q 28 42 6 42 Q -16 42 -18 12 Z" fill={dark} {...lw} strokeWidth={4.5} /><path d="M -14 14 Q 6 18 26 14 L 24 20 Q 6 23 -12 20 Z" fill={white} /><path d="M -5 38 Q 6 28 17 38 Q 6 43 -5 38 Z" fill="#e8737c" /></g>,
    side: <path d="M -4 24 Q 8 21 20 25" fill="none" {...lw} strokeWidth={5} />, flat: <path d="M -5 24 L 17 24" {...lw} strokeWidth={5} />, smile: <path d="M -8 20 Q 6 32 20 20" fill="none" {...lw} strokeWidth={5} />,
    smileopen: <path d="M -11 17 Q 6 20 23 17 Q 20 36 6 36 Q -8 36 -11 17 Z" fill={dark} {...lw} strokeWidth={4.5} />, stiff: <g><path d="M -14 15 Q 6 25 26 13 Q 26 30 6 31 Q -12 31 -14 15 Z" fill={white} {...lw} strokeWidth={4} /><path d="M -12 22 Q 6 29 25 20 M -3 20 L -3 29 M 6 21 L 6 31 M 15 19 L 15 29" fill="none" stroke={ink} strokeWidth={2} /></g> };
  return <g>{F.x === "gloom" && <g stroke="#4a4f8a" strokeWidth={3} opacity={0.5}>{[-26, -17, -8, 1, 10, 19, 28].map(x => <line key={x} x1={x} y1={-44} x2={x} y2={-24 + (x % 2) * 5} />)}</g>}
    {eye(-1)}{eye(1)}{brow(-1)}{brow(1)}{M[F.m]}{!["so", "kinh"].includes(mood) && [-22, 34].map(x => <ellipse key={x} cx={x} cy={13} rx={10} ry={6.5} fill="#ff9aa8" opacity={ink === "#1d1a1f" ? 0.55 : 0} />)}
    {F.x === "tears" && [-1, 1].map(k => <path key={k} d={`M ${C(k) + k * 7} 6 Q ${C(k) + k * 15} 20 ${C(k) + k * 9} 32 Q ${C(k) + k * 2} 24 ${C(k) + k * 7} 6 Z`} fill="#8fd8ff" stroke="#3f8fe0" strokeWidth={2.4} />)}
    {F.x === "sweat" && <path d="M 40 -30 Q 50 -14 42 -9 Q 33 -12 40 -30 Z" fill="#8fd8ff" stroke="#3f8fe0" strokeWidth={2.6} />}
    {F.x === "vein" && <path d="M 29 -36 q 6 3 5 10 M 44 -34 q -6 3 -5 9 M 28 -21 q 6 -2 7 -8 M 45 -20 q -5 -2 -7 -8" fill="none" stroke="#d4213d" strokeWidth={4} strokeLinecap="round" />}</g>;
}
function Face({ look, mood, R, f }: { look: Look; mood: Mood; R: number; f: number }) {
  if (mood in FXS) return <FaceX look={look} mood={mood as MoodX} />;
  const eyeY = -R * 0.05, ex = R * 0.32;
  const blink = f % 87 < 3 && mood !== "soc";
  const eye = (sx: number) => {
    const cx = sx * ex + R * 0.12;
    if (mood === "choang") return <g key={sx} transform={`translate(${cx} ${eyeY}) rotate(${f * 12})`}><path d="M -8 0 A 8 8 0 1 1 0 8" fill="none" stroke={DEN} strokeWidth={4} /></g>;
    if (mood === "cuoi") return <path key={sx} d={`M ${cx - 9} ${eyeY + 3} Q ${cx} ${eyeY - 9} ${cx + 9} ${eyeY + 3}`} fill="none" stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
    if (mood === "dau") return <path key={sx} d={`M ${cx - 9} ${eyeY - 6} L ${cx + 9} ${eyeY + 4} M ${cx - 9} ${eyeY + 4} L ${cx + 9} ${eyeY - 6}`} stroke={DEN} strokeWidth={4.5} strokeLinecap="round" />;
    if (mood === "soc") return <g key={sx}><ellipse cx={cx} cy={eyeY} rx={13} ry={16} fill="#fff" stroke={DEN} strokeWidth={4} /><circle cx={cx + 2} cy={eyeY} r={4} fill={DEN} /></g>;
    if (blink) return <line key={sx} x1={cx - 8} y1={eyeY} x2={cx + 8} y2={eyeY} stroke={DEN} strokeWidth={4.5} strokeLinecap="round" />;
    const ry = mood === "quyet" || mood === "gian" ? 7 : 11;
    const lid = mood === "khinh";
    return <g key={sx}><ellipse cx={cx} cy={eyeY} rx={look.iris ? 8.5 : 7.5} ry={ry + (look.iris ? 1 : 0)} fill={look.iris ?? DEN} stroke={DEN} strokeWidth={look.iris ? 3 : 0} />{look.iris && <ellipse cx={cx + 0.5} cy={eyeY} rx={3.6} ry={ry * 0.55} fill={DEN} />}<circle cx={cx - 2} cy={eyeY - 3} r={2.6} fill="#fff" />
      {lid && <path d={`M ${cx - 12} ${eyeY - 14} L ${cx + 12} ${eyeY - 14} L ${cx + 11} ${eyeY - 3} L ${cx - 11} ${eyeY - 4} Z`} fill={look.da ?? DA} />}{lid && <line x1={cx - 11} y1={eyeY - 4} x2={cx + 11} y2={eyeY - 3} stroke={DEN} strokeWidth={4.5} strokeLinecap="round" />}
      {look.mi && <path d={`M ${cx + sx * 7} ${eyeY - 7} l ${sx * 8} -5 M ${cx + sx * 8} ${eyeY - 2} l ${sx * 8} -1`} stroke={DEN} strokeWidth={3.4} strokeLinecap="round" />}</g>;
  };
  const brow = (sx: number) => {
    const cx = sx * ex + R * 0.12, y = eyeY - 20;
    const tilt = mood === "gian" || mood === "quyet" ? 8 : mood === "soc" ? -6 : mood === "dau" ? -4 : mood === "khinh" ? (sx < 0 ? 5 : -4) : look.ten === "tun" ? 4 : 0;
    return <line key={"b" + sx} x1={cx - sx * 11} y1={y + (mood === "soc" ? -8 : 0) + tilt} x2={cx + sx * 11} y2={y + (mood === "soc" ? -8 : 0) - tilt} stroke={DEN} strokeWidth={6} strokeLinecap="round" />;
  };
  const my = R * 0.42, mx = R * 0.12;
  let mouth: React.ReactNode;
  if (mood === "gian") mouth = <g><rect x={mx - 16} y={my - 6} width={32} height={13} rx={4} fill="#fff" stroke={DEN} strokeWidth={4} /><line x1={mx - 14} y1={my} x2={mx + 14} y2={my} stroke={DEN} strokeWidth={2} /></g>;
  else if (mood === "soc" || mood === "dau") mouth = <ellipse cx={mx} cy={my + 2} rx={11} ry={13} fill="#5a1a22" stroke={DEN} strokeWidth={4} />;
  else if (mood === "cuoi") mouth = <path d={`M ${mx - 20} ${my - 4} Q ${mx} ${my - 2} ${mx + 20} ${my - 4} Q ${mx + 15} ${my + 18} ${mx} ${my + 18} Q ${mx - 15} ${my + 18} ${mx - 20} ${my - 4} Z`} fill="#5a1a22" stroke={DEN} strokeWidth={4} />;
  else if (mood === "choang") mouth = <path d={`M ${mx - 14} ${my + 4} Q ${mx - 7} ${my - 4} ${mx} ${my + 4} Q ${mx + 7} ${my + 12} ${mx + 14} ${my + 4}`} fill="none" stroke={DEN} strokeWidth={4.5} strokeLinecap="round" />;
  else if (mood === "khinh") mouth = <path d={`M ${mx - 13} ${my + 5} Q ${mx + 4} ${my + 8} ${mx + 17} ${my - 5} l 4 -3`} fill="none" stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
  else if (mood === "quyet") mouth = <line x1={mx - 12} y1={my + 2} x2={mx + 12} y2={my + 2} stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
  else mouth = <path d={`M ${mx - 14} ${my} Q ${mx} ${my + 10} ${mx + 14} ${my}`} fill="none" stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
  return <g>{eye(-1)}{eye(1)}{brow(-1)}{brow(1)}{mouth}
    <ellipse cx={-R * 0.45} cy={R * 0.25} rx={11} ry={7} fill="#ff9aa8" opacity={mood === "gian" ? 0.95 : 0.6} />
    <ellipse cx={R * 0.68} cy={R * 0.25} rx={11} ry={7} fill="#ff9aa8" opacity={mood === "gian" ? 0.95 : 0.6} /></g>;
}

function Hair({ look, R, lag = 0 }: { look: Look; R: number; lag?: number }) {
  const bob = Math.max(-25, Math.min(25, lag * 7));
  if (look.toc) return <>{look.toc(R, bob)}</>;
  if (look.ten === "teo")
    return <path transform={`rotate(${bob} 0 ${-R * 0.95})`} d={`M ${-R * 0.3} ${-R * 0.92} L ${-R * 0.22} ${-R * 1.34} L ${-R * 0.05} ${-R * 1.02} L ${R * 0.05} ${-R * 1.45} L ${R * 0.18} ${-R * 1.02} L ${R * 0.36} ${-R * 1.3} L ${R * 0.34} ${-R * 0.9} Z`} fill={DEN} stroke={DEN} strokeWidth={3} strokeLinejoin="round" />;
  return <g>
    <path d={`M ${-R * 0.98} ${-R * 0.3} Q ${-R} ${-R * 1.12} 0 ${-R * 1.12} Q ${R} ${-R * 1.12} ${R * 0.98} ${-R * 0.3} Z`} fill="#e8343b" stroke={DEN} strokeWidth={4.5} strokeLinejoin="round" />
    <path transform={`rotate(${bob} ${-R * 0.95} ${-R * 0.34})`} d={`M ${-R * 0.92} ${-R * 0.42} Q ${-R * 1.55} ${-R * 0.5} ${-R * 1.6} ${-R * 0.26} Q ${-R * 1.3} ${-R * 0.16} ${-R * 0.95} ${-R * 0.26} Z`} fill="#c21f27" stroke={DEN} strokeWidth={4.5} strokeLinejoin="round" />
  </g>;
}

// một võ sĩ; ghosts = tư thế các frame trước để vẽ vệt mờ
export function Fighter({ look, p, x, y, face, scale = 1, f, ghosts = [] as Pose[], glow = 0, vy = 0, hitSquash = 0, headLag = 0, noShadow = false, flurry = 0 }:
  { look: Look; p: Pose; x: number; y: number; face: 1 | -1; scale?: number; f: number; ghosts?: Pose[]; glow?: number; vy?: number; hitSquash?: number; headLag?: number; noShadow?: boolean; flurry?: number }) {
  const J = joints(p);
  const DEN = look.net ?? "#1d1a1f", bk = look.to ?? 1, vai = look.vai ?? 1, co = look.co ?? 0, dv = (bk - 1) * 26 + (vai - 1) * 24, wide = (l: { x: number; y: number }[], k: number) => dv === 0 ? l : l.map(v => ({ x: v.x + k * dv, y: v.y }));
  const R = 43, DA = look.da ?? "#ffd9b8", tay = look.tay ?? 0.36;
  type Pt = { x: number; y: number };
  const stick = (pts: Pt[], w = 9, color = DEN, op = 1) =>
    <polyline points={pts.map(q => `${q.x},${q.y}`).join(" ")} fill="none" stroke={color} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" opacity={op} />;
  const mixP = (u: Pt, v: Pt, t: number): Pt => ({ x: lerp(u.x, v.x, t), y: lerp(u.y, v.y, t) });
  // đường tâm của chi: hai đoạn thẳng, khuỷu/gối bo tròn (có xương mà vẫn mềm)
  const spine = (l: Pt[]) => { const A = mixP(l[0], l[1], 0.62), B = mixP(l[1], l[2], 0.38), out: Pt[] = [];
    for (let i = 0; i < 6; i++) out.push(mixP(l[0], A, i / 6)); for (let i = 0; i <= 8; i++) { const t = i / 8; out.push(mixP(mixP(A, l[1], t), mixP(l[1], B, t), t)); } for (let i = 1; i <= 6; i++) out.push(mixP(B, l[2], i / 6)); return out; };
  // khối thuôn quanh đường tâm, từ t0 tới t1, nửa bề rộng w(t); side: chỉ lấy nửa sau để tô bóng
  const tube = (c: Pt[], t0: number, t1: number, w: (t: number) => number, side = false, cap = true, flat = false) => {
    const n = c.length - 1, at = (t: number) => { const k = Math.max(0, Math.min(n - 1e-6, t * n)), i = Math.floor(k); return mixP(c[i], c[i + 1], k - i); };
    const L: string[] = [], Q: string[] = [], N = 16; let d0 = { x: 0, y: 1 }, d1 = d0;
    for (let i = 0; i <= N; i++) { const t = lerp(t0, t1, i / N), q = at(t), u = at(Math.max(0, t - 0.03)), v = at(Math.min(1, t + 0.03)), l = Math.hypot(v.x - u.x, v.y - u.y) || 1, d = { x: (v.x - u.x) / l, y: (v.y - u.y) / l }, r = w(t);
      if (!i) d0 = d; d1 = d; const k = side ? -0.25 : -1; L.push(`${q.x - d.y * r},${q.y + d.x * r}`); Q.unshift(`${q.x - d.y * r * k},${q.y + d.x * r * k}`); }
    const capAt = (t: number, d: Pt, sg: number) => { const q = at(t), r = w(t), o: string[] = []; for (let i = 1; i < 6; i++) { const g = Math.PI * i / 6, x = Math.cos(g), y = Math.sin(g) * sg; o.push(`${q.x + (-d.y * x + d.x * y) * r},${q.y + (d.x * x + d.y * y) * r}`); } return o; };
    return [...L, ...(cap && !side && !flat ? capAt(t1, d1, 1) : []), ...Q, ...(cap && !side ? capAt(t0, d0, -1).reverse() : [])].join(" ");
  };
  const part = (pts: string, fill: string, key?: string) => <polygon key={key} points={pts} fill={fill} stroke={DEN} strokeWidth={4.5} strokeLinejoin="round" />;
  const shade = (pts: string, o = 0.15) => <polygon points={pts} fill="#1a1030" opacity={o} />;
  const short = look.ong < 0.7;
  const wThigh = (t: number) => (short ? 15.5 + t * 6 : 15.5 - t * 3.4) * (1 + (bk - 1) * 0.7 + co * 0.12), wCalf = (t: number) => 9.5 + 2.2 * Math.sin(Math.PI * Math.max(0, Math.min(1, (t - 0.45) / 0.5))) - 2.5 * t;
  const shoe = (l: Pt[], back = false) => { const e = l[2], k = l[1], ang = Math.atan2(e.y - k.y, e.x - k.x) * 180 / Math.PI, lift = Math.max(0, Math.min(1, (-e.y - 1) / 26)), r = (ang - 90) * 0.75 * lift * lift * (3 - 2 * lift);   // chạm đất thì bàn chân nằm phẳng
    return <g transform={`translate(${e.x} ${e.y}) rotate(${r})`}>
      {!look.tat && <rect x={-8} y={-19} width={16} height={12} rx={3} fill="#fff" stroke={DEN} strokeWidth={3.5} />}
      <path d="M -12 2 L -11 -9 Q -10 -14 -3 -13 L 7 -13 Q 11 -7 20 -5 Q 27 -3 26 3 Z" fill={look.giay} stroke={DEN} strokeWidth={4.5} strokeLinejoin="round" />
      <path d="M -13 2 L 27 2 Q 28 8 23 8 L -10 8 Q -14 8 -13 2 Z" fill={look.de ?? (short ? "#2f7fe0" : "#fff")} stroke={DEN} strokeWidth={3.5} strokeLinejoin="round" />
      <path d="M 3 -10 L 8 -5 M 8 -10 L 12 -4" stroke={look.de ?? (short ? "#2f7fe0" : "#fff")} strokeWidth={2.6} strokeLinecap="round" />
    </g>; };
  const leg = (l: Pt[], back = false) => { const c = spine(l), o = look.ong;
    return <g>
      {part(tube(c, 0.3, 0.97, wCalf), DA)}{shade(tube(c, 0.3, 0.97, wCalf, true), 0.1)}{look.tat && part(tube(c, 0.76, 0.97, () => 10.5, false, false), look.tat[back ? 1 : 0])}{shoe(l, back)}
      {part(tube(c, 0, o, wThigh, false, true, true), look.quan)}{shade(tube(c, 0.04, o, wThigh, true))}
      {!short && part(tube(c, o - 0.02, o + 0.07, () => 14.5, false, false), look.gau ?? "#8fb0ea")}
      {short && <polyline points={tube(c, o - 0.05, o - 0.05, wThigh, false, false)} fill="none" stroke={DEN} strokeWidth={2} opacity={0.45} />}
      {back && shade(tube(c, 0, o, wThigh, false, true, true), 0.16)}
    </g>; };
  const wArm = (t: number) => (9.2 - t * 2.4) * bk + co * (2.2 + 4.6 * Math.exp(-(((t - 0.24) / 0.15) ** 2)) + 4 * Math.exp(-(((t - 0.62) / 0.14) ** 2))), wSleeve = (t: number) => (bk + co * 0.28) * (tay > 0.6 ? 14.5 - t * 1.5 : 13.5 + t * 5);
  const arm = (a: Pt[], back = false) => { const c = spine(a), ang = Math.atan2(a[2].y - a[1].y, a[2].x - a[1].x) * 180 / Math.PI + ((back ? p.wB : p.wF) ?? 0);
    return <g>
      {look.tran && part(tube(c, 0, 0.34, t => 17.5 - 22 * (t - 0.13) ** 2 * 9), DA)}{part(tube(c, look.tran ? 0.04 : 0.1, 1, wArm), DA)}{look.tran && <polygon points={tube(c, 0.02, 0.24, () => 13)} fill={DA} />}{shade(tube(c, 0.1, 0.95, wArm, true), 0.1)}{look.tran && <polygon points={tube(c, 0.06, 0.16, () => 3.4)} fill="#fff" opacity={0.3} />}
      {look.bang && [0.7, 0.76, 0.82, 0.88].map(t => <g key={t}><polygon points={tube(c, t, t + 0.066, u => wArm(u) + 1.8, false, false)} fill={look.bang} stroke={DEN} strokeWidth={2.4} strokeLinejoin="round" /></g>)}
      {co > 0.3 && (() => { const at = (t: number, k: number) => { const i = Math.min(c.length - 2, Math.floor(t * (c.length - 1))), u = c[i], v = c[i + 1], l = Math.hypot(v.x - u.x, v.y - u.y) || 1; return `${u.x - (v.y - u.y) / l * k * wArm(t)} ${u.y + (v.x - u.x) / l * k * wArm(t)}`; };      // nét cơ: vai, bắp tay, cẳng tay
        return <path d={`M ${at(0.14, 0.75)} Q ${at(0.24, 0.1)} ${at(0.36, 0.55)} M ${at(0.4, -0.8)} Q ${at(0.46, -0.2)} ${at(0.52, 0.2)} M ${at(0.54, 0.6)} Q ${at(0.6, 0.15)} ${at(0.68, 0.3)}`} fill="none" stroke={DEN} strokeWidth={2.8} strokeLinecap="round" opacity={0.35 + co * 0.35} />; })()}
      <g transform={`translate(${a[2].x} ${a[2].y}) rotate(${ang})`}>
        <rect x={-10} y={-11.5} width={24} height={23} rx={9.5} fill={DA} stroke={DEN} strokeWidth={4.5} />
        <path d="M 9 -6 L 13 -6 M 9 0 L 13.5 0 M 9 6 L 13 6 M -3 -4 Q 3 -7 5 -1" stroke={DEN} strokeWidth={2.4} strokeLinecap="round" fill="none" />
      </g>
      {!look.tran && <>{part(tube(c, 0, tay, wSleeve, false, true, true), look.ao)}{shade(tube(c, 0.02, tay, wSleeve, true))}</>}
      {tay > 0.2 && part(tube(c, tay - 0.015, tay + 0.07, () => (tay > 0.6 ? 12.5 : 16) * (bk + co * 0.28), false, false), look.vien)}
      {back && shade(tube(c, 0, tay + 0.04, wSleeve, false, true, true), 0.16)}
      {!back && glow > 0 && <circle cx={a[2].x} cy={a[2].y} r={22 + 10 * glow} fill="#ffe14a" opacity={0.45 * glow} />}
    </g>; };
  // thân áo: vai rộng, eo thon, gấu áo phủ cạp quần; uốn chữ C theo độ nghiêng
  const bend = p.lean * 0.32 + (p.sp ?? 0), hem = p.hem ?? 0, tx = J.sh.x - J.hip.x, ty = J.sh.y - J.hip.y, tl = Math.hypot(tx, ty) || 1, ux = { x: tx / tl, y: ty / tl }, rt = { x: -ux.y, y: ux.x };   // ux: dọc lên, rt: sang phải
  const B = (h: number, w0: number): Pt => { const w = w0 * bk * (1 + (vai - 1) * Math.max(0, Math.min(1.1, h * 1.15))); const k = 4 * h * (1 - h); return { x: J.hip.x + ux.x * tl * h + rt.x * (w - bend * 0.5 * k + hem * Math.max(0, 0.45 - h) * 1.6), y: J.hip.y + ux.y * tl * h + rt.y * (w - bend * 0.5 * k + hem * Math.max(0, 0.45 - h) * 1.6) }; };
  const q = (v: Pt) => `${v.x} ${v.y}`, tw = J.tw * 0.35;
  const shirt = `M ${q(B(-0.1, -23))} Q ${q(B(0.35, -20))} ${q(B(0.72, -30 + tw))} Q ${q(B(0.98, -33 + tw))} ${q(B(1.06, -11 + tw))} L ${q(B(1.06, 12 + tw))} Q ${q(B(1.0, 32 + tw))} ${q(B(0.72, 29 + tw))} Q ${q(B(0.35, 20))} ${q(B(-0.1, 23))} Q ${q(B(-0.17, 0))} ${q(B(-0.1, -23))} Z`;
  const shirtShade = `M ${q(B(-0.1, -23))} Q ${q(B(0.35, -20))} ${q(B(0.72, -30 + tw))} Q ${q(B(0.98, -33 + tw))} ${q(B(1.06, -11 + tw))} Q ${q(B(0.6, -14 + tw))} ${q(B(0.3, -8))} Q ${q(B(0.1, -4))} ${q(B(-0.13, -5))} Z`;
  const pelvis = `M ${q(B(0.12, -20))} L ${q(B(0.12, 20))} Q ${q(B(-0.1, 20))} ${q(B(-0.2, 7))} L ${q(B(-0.2, -7))} Q ${q(B(-0.1, -20))} ${q(B(0.12, -20))} Z`;
  const neck = tube([mixP(J.sh, J.hip, 0.06), mixP(J.sh, J.head, 0.35), mixP(J.sh, J.head, 0.6)], 0, 1, () => 10 * (1 + co * 0.5), false, false);
  // vệt mờ: tay trước và chân trước ở các frame trước
  // vệt mờ: dải thuôn nối vị trí nắm tay / bàn chân qua các frame trước, cộng một bóng tay mờ
  const trail = (pick: (q: ReturnType<typeof joints>) => { x: number; y: number }, w0: number) => {
    const pts = [J, ...ghosts.map(joints)].map(pick);
    if (pts.length < 2) return null;
    const left: string[] = [], right: string[] = [];
    pts.forEach((q, i) => {
      const n = pts[Math.min(i + 1, pts.length - 1)], m = pts[Math.max(i - 1, 0)];
      const dx = n.x - m.x, dy = n.y - m.y, L = Math.hypot(dx, dy) || 1, w = w0 * (1 - i / pts.length);
      left.push(`${q.x - dy / L * w},${q.y + dx / L * w}`); right.unshift(`${q.x + dy / L * w},${q.y - dx / L * w}`);
    });
    const len = Math.hypot(pts[0].x - pts[pts.length - 1].x, pts[0].y - pts[pts.length - 1].y);
    return len > 25 ? <polygon points={[...left, ...right].join(" ")} fill="#ffffff" opacity={0.55} /> : null;
  };
  const smear = ghosts.length ? <g>{trail(q => q.aF[2], 16)}{trail(q => q.lF[2], 16)}{stick(joints(ghosts[0]).aF, 14, "#ffffff", 0.3)}</g> : null;
  const rot = p.rot ?? 0;
  return (
    <g transform={`translate(${x} ${y}) scale(${face * scale} ${scale})`}>
      {!noShadow && <ellipse cx={0} cy={6} rx={60 * Math.max(0.4, 1 + (p.y ?? 0) / 120)} ry={11} fill="#000" opacity={0.18} transform={`scale(${1 / face} 1)`} />}
      {/* co giãn: kéo dài khi bật lên / rơi nhanh, ép bẹt khi bị đánh trúng; giữ chân trên mặt đất */}
      <g transform={`scale(${1 / Math.max(0.8, Math.min(1.25, 1 + Math.min(0.18, Math.abs(vy) * 0.012) - hitSquash))} ${Math.max(0.8, Math.min(1.25, 1 + Math.min(0.18, Math.abs(vy) * 0.012) - hitSquash))})`}>
      <g transform={`rotate(${rot} ${J.hip.x} ${J.hip.y})`}>
        {smear}
        {look.lung?.((h, w) => q(B(h, w)))}{arm(wide(J.aB, 1), true)}{leg(J.lB, true)}
        <path d={pelvis} fill={look.quan} stroke={DEN} strokeWidth={4.5} strokeLinejoin="round" />
        {leg(J.lF)}
        {look.vat?.((h, w) => q(B(h, w)))}
        {part(neck, DA)}{shade(neck, 0.16)}
        <path d={shirt} fill={look.ao} stroke={DEN} strokeWidth={5} strokeLinejoin="round" />
        <path d={shirtShade} fill="#1a1030" opacity={0.15} />
        {!look.tran && <><path d={`M ${q(B(-0.03, -22))} Q ${q(B(-0.1, 0))} ${q(B(-0.03, 22))}`} fill="none" stroke={DEN} strokeWidth={2} opacity={0.45} />
        <path d={`M ${q(B(0.22, 19))} Q ${q(B(0.27, 10))} ${q(B(0.2, 5))} M ${q(B(0.12, 20))} Q ${q(B(0.15, 13))} ${q(B(0.1, 9))}`} fill="none" stroke={DEN} strokeWidth={2.4} strokeLinecap="round" opacity={0.6} /></>}
        {look.than ? look.than((h, w) => q(B(h, w)), tw) : look.ten === "teo"
          ? <path d={`M ${q(B(0.62, -24 + tw))} Q ${q(B(0.55, 2))} ${q(B(0.62, 24 + tw))} L ${q(B(0.5, 22))} Q ${q(B(0.43, 2))} ${q(B(0.5, -22))} Z`} fill={look.vien} stroke={DEN} strokeWidth={2.4} strokeLinejoin="round" />
          : <path d={`M ${q(B(0.72, 5))} L ${q(B(0.72, 20))} L ${q(B(0.54, 19))} L ${q(B(0.5, 12))} L ${q(B(0.54, 5))} Z M ${q(B(0.67, 5))} L ${q(B(0.67, 20))}`} fill="#c9252c" stroke={DEN} strokeWidth={2.6} strokeLinejoin="round" />}
        {!look.tran && <><path d={`M ${q(B(1.07, -13 + tw))} Q ${q(B(0.93, 1 + tw))} ${q(B(1.07, 14 + tw))}`} fill="none" stroke={DEN} strokeWidth={9.5} strokeLinecap="round" />
        <path d={`M ${q(B(1.07, -13 + tw))} Q ${q(B(0.93, 1 + tw))} ${q(B(1.07, 14 + tw))}`} fill="none" stroke={look.vien} strokeWidth={5.5} strokeLinecap="round" /></>}
        <g transform={`translate(${J.head.x} ${J.head.y}) rotate(${p.hd ?? p.lean * 0.35 - Math.max(-14, Math.min(14, headLag * 4))})`}>
          {look.sau?.(R, Math.max(-25, Math.min(25, headLag * 7)))}
          {!look.mat && <><ellipse cx={-R * 0.93} cy={R * 0.14} rx={9} ry={11} fill={DA} stroke={DEN} strokeWidth={4.5} /><path d={`M ${-R * 0.98} ${R * 0.04} Q ${-R * 1.08} ${R * 0.16} ${-R * 0.95} ${R * 0.26}`} fill="none" stroke={DEN} strokeWidth={2.4} strokeLinecap="round" /></>}
          <path d={`M 0 ${-R} C ${R * 0.62} ${-R} ${R} ${-R * 0.6} ${R * 0.98} 0 C ${R * 0.96} ${R * 0.6} ${R * 0.55} ${R * 1.02} ${R * 0.1} ${R * 1.02} C ${-R * 0.5} ${R * 1.02} ${-R} ${R * 0.62} ${-R} 0 C ${-R} ${-R * 0.6} ${-R * 0.62} ${-R} 0 ${-R} Z`} fill={DA} stroke={DEN} strokeWidth={5} />
          <path d={`M ${-R * 0.5} ${-R * 0.82} C ${-R} ${-R * 0.5} ${-R * 1.05} ${R * 0.5} ${-R * 0.35} ${R * 0.9} C ${-R * 0.78} ${R * 0.45} ${-R * 0.82} ${-R * 0.3} ${-R * 0.5} ${-R * 0.82} Z`} fill="#1a1030" opacity={0.12} />
          <Hair look={look} R={R} lag={headLag} />
          <g transform={`scale(${R / 50})`}>{look.mat ? look.mat(p.mood ?? "lanh", f) : <Face look={look} mood={p.mood ?? "lanh"} R={50} f={f} />}</g>
          {!look.mat && <path d={`M ${R * 0.2} ${R * 0.08} Q ${R * 0.34} ${R * 0.17} ${R * 0.19} ${R * 0.2}`} fill="none" stroke={DEN} strokeWidth={3} strokeLinecap="round" />}
        </g>
        {/* đấm liên hoàn: nhiều cánh tay mờ toả ra phía trước */}
        {flurry > 0 && Array.from({ length: 5 }, (_, i) => { const h = Math.sin((Math.floor(flurry / 1.5) * 7 + i * 13) * 12.9898) * 43758.5453, r = h - Math.floor(h), g = 62 + r * 58, v = joints({ ...p, aF: [g, g + 8], st: 0.9 + r * 0.25 });
          return <g key={i} opacity={0.5}>{arm(v.aF)}</g>; })}
        {arm(wide(J.aF, -1))}
      </g>
      </g>
    </g>
  );
}

// vị trí nắm tay trước trong toạ độ cảnh (để đặt tia lửa va chạm)
export function fistWorld(p: Pose, x: number, y: number, face: 1 | -1, scale = 1) {
  const J = joints(p); const h = J.aF[2]; const r = rad(p.rot ?? 0);
  const dx = h.x - J.hip.x, dy = h.y - J.hip.y;
  const rx = J.hip.x + dx * Math.cos(r) - dy * Math.sin(r), ry = J.hip.y + dx * Math.sin(r) + dy * Math.cos(r);
  return { x: x + face * rx * scale, y: y + ry * scale };
}

// ---------- chuyển động mềm: mỗi khớp là một lò xo đuổi theo tư thế đích ----------
// (tay chân đi trễ sau thân, ra đòn có quán tính rồi rung nhẹ khi dừng; vy dùng cho co giãn khi nhảy/tiếp đất)
type Vec = number[];
const pack = (p: Pose): Vec => [p.lean, p.aF[0], p.aF[1], p.aB[0], p.aB[1], p.lF[0], p.lF[1], p.lB[0], p.lB[1], p.y ?? 0, p.rot ?? 0];
const unpack = (v: Vec, mood?: Mood): Pose => ({ lean: v[0], aF: [v[1], v[2]], aB: [v[3], v[4]], lF: [v[5], v[6]], lB: [v[7], v[8]], y: v[9], rot: v[10], mood });
//            thân  tayT1 tayT2 tayS1 tayS2 chânT1 chânT2 chânS1 chânS2  hông  xoay
const W =    [0.55, 0.95, 0.85, 0.7,  0.65, 0.8,   0.75,  0.8,   0.75,   0.6,  0.9];   // tần số riêng (rad/frame)
const ZETA = [0.85, 0.55, 0.5,  0.6,  0.55, 0.75,  0.7,   0.75,  0.7,    0.7,  0.8];   // hệ số tắt dần (< 1 thì vọt quá rồi rung)
export const SUB = 4;                                   // mỗi frame cảnh chia 4 bước: xuất 60 hình/giây vẫn mượt
export type Track = { p: Pose; vy: number; vLean: number; x: number }[];
const clampA = (x: number, m: number) => Math.max(-m, Math.min(m, x));
export function springTrack(target: (f: number) => { p: Pose; x: number }, total: number, snap: number[] = []): Track {
  const out: Track = [], dt = 1 / SUB;
  let s = pack(target(0).p), v = s.map(() => 0);
  // trạng thái phụ: [x thế giới, hông, vặn vai, cột sống, đầu, cổ tay trước, cổ tay sau, vạt áo]
  const w2 = [0.95, 0.42, 0.62, 0.36, 0.42, 0.75, 0.75, 0.38], z2 = [0.95, 0.75, 0.55, 0.5, 0.5, 0.5, 0.5, 0.3];
  let e: number[] = [], ve: number[] = [];
  const reachOf = (p: Vec) => Math.max(-1, Math.min(1, Math.sin(rad(p[1])) * 0.6 + Math.sin(rad(p[2])) * 0.4 - Math.sin(rad(p[3])) * 0.3));
  for (let i = 0; i < total * SUB; i++) {
    const f = i / SUB, tg = target(f), T = pack(tg.p), ahead = target(Math.min(total - 1, f + 2)).x, cut = !i || snap.includes(f);
    if (cut) { s = T.slice(); v = v.map(() => 0); }
    for (let k = 0; k < s.length; k++) { v[k] += (W[k] * W[k] * (T[k] - s[k]) - 2 * ZETA[k] * W[k] * v[k]) * dt; s[k] += v[k] * dt; }
    const vx = cut ? 0 : ve[0];
    const E = [ahead, clampA(s[0] * 0.55, 26) + (tg.p.hx ?? 0), reachOf(T) * 15, clampA(-v[0] * 2.2, 16), s[0] * 0.18 - clampA(v[0] * 2.5, 16), clampA(-v[2] * 1.6, 42), clampA(-v[4] * 1.6, 42), clampA(-(vx * 0.7 + v[0] * 1.8), 20)];
    if (cut) { e = E.slice(); e[0] = tg.x; ve = E.map(() => 0); }
    for (let k = 0; k < E.length; k++) { ve[k] += (w2[k] * w2[k] * (E[k] - e[k]) - 2 * z2[k] * w2[k] * ve[k]) * dt; e[k] += ve[k] * dt; }
    const p = unpack(s, tg.p.mood);
    // cẳng tay, cẳng chân bị kéo trễ theo bắp tay, đùi: vung như roi
    p.aF[1] -= clampA(v[1] * 1.5, 34); p.aB[1] -= clampA(v[3] * 1.3, 30); p.lF[1] -= clampA(v[5] * 0.9, 26); p.lB[1] -= clampA(v[7] * 0.9, 26);
    Object.assign(p, { hx: e[1], tw: e[2], sp: e[3], hd: e[4], wF: e[5], wB: e[6], hem: e[7], st: 1 + Math.min(0.14, Math.max(0, Math.abs(v[2]) + Math.abs(v[1]) - 8) * 0.006) });
    out.push({ p, vy: v[9], vLean: v[0], x: e[0] });
  }
  return out;
}

// ---------- chân bám đất: bàn chân đứng yên trên mặt đất, đầu gối tự gập (IK 2 khớp), di chuyển thì bước từng chân ----------
export function ik(h: { x: number; y: number }, t: { x: number; y: number }, l1 = L1, l2 = L2): [number, number] {
  const dx = t.x - h.x, dy = t.y - h.y;
  const d = Math.max(5, Math.min(l1 + l2 - 0.01, Math.hypot(dx, dy)));
  const th = Math.atan2(dx, dy) * 180 / Math.PI;
  const al = Math.acos(Math.max(-1, Math.min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))) * 180 / Math.PI;
  const thigh = th + al;                                   // đầu gối hướng về phía trước
  const kx = h.x + Math.sin(rad(thigh)) * l1, ky = h.y + Math.cos(rad(thigh)) * l1;
  return [thigh, Math.atan2(t.x - kx, t.y - ky) * 180 / Math.PI];
}
export function plantFeet(T: Track, face: 1 | -1, scale: number, grounded: (f: number, foot: 0 | 1) => boolean, stepFrames = 6.5, thresh = 38): Track {
  const st = [0, 1].map(() => ({ planted: NaN, from: 0, to: 0, start: -99, active: false }));
  return T.map((fr, i) => {
    const f = i / SUB, J = joints(fr.p), J0 = joints({ ...fr.p, hx: 0 });      // chỗ đặt chân không phụ thuộc hông đang lắc
    const fk = [J0.lF[2], J0.lB[2]];
    const hips = [J.lF[0], J.lB[0]];
    const res: [number, number][] = [fr.p.lF, fr.p.lB];
    for (const k of [0, 1] as const) {
      const S = st[k], desired = fr.x + face * fk[k].x * scale;
      if (!grounded(f, k) || !Number.isFinite(S.planted)) { S.planted = desired; S.active = false; continue; }
      if (S.active && f - S.start >= stepFrames) { S.planted = S.to; S.active = false; }
      const other = st[1 - k];
      if (!S.active && !other.active && Math.abs(desired - S.planted) > thresh) {
        S.active = true; S.start = f; S.from = S.planted; 
        // đoán chỗ thân sẽ tới để đặt chân đón trước, nhờ vậy đi nhanh chân vẫn không bị kéo lê
        const ahead = T[Math.min(T.length - 1, Math.round(i + stepFrames * SUB))].x - fr.x;
        S.to = desired + ahead * 1.5;
      }
      let wx = S.planted, lift = 0;
      if (S.active) { const t = (f - S.start) / stepFrames, e = t * t * (3 - 2 * t); wx = S.from + (S.to - S.from) * e; lift = Math.sin(Math.PI * t) ** 1.2 * 20 * scale; }
      const target = { x: (wx - fr.x) / (face * scale), y: -lift / scale };
      res[k] = ik(hips[k], target);
    }
    return { ...fr, p: { ...fr.p, lF: res[0], lB: res[1] } };
  });
}


// tư thế ở thời điểm lẻ: nội suy giữa hai frame của track
export function sample(T: Track, t: number) {
  const n = T.length - 1, k = Math.max(0, Math.min(n, t * SUB)), i = Math.floor(k), a = T[i], b = T[Math.min(n, i + 1)], u = k - i;
  const m = (x = 0, y = 0) => x + (y - x) * u, m2 = (x: [number, number], y: [number, number]): [number, number] => [m(x[0], y[0]), m(x[1], y[1])], q = a.p, r = b.p;
  return { x: m(a.x, b.x), vy: m(a.vy, b.vy), vLean: m(a.vLean, b.vLean), p: { lean: m(q.lean, r.lean), aF: m2(q.aF, r.aF), aB: m2(q.aB, r.aB), lF: m2(q.lF, r.lF), lB: m2(q.lB, r.lB), y: m(q.y, r.y), rot: m(q.rot, r.rot),
    hx: m(q.hx, r.hx), tw: m(q.tw, r.tw), sp: m(q.sp, r.sp), hd: m(q.hd, r.hd), wF: m(q.wF, r.wF), wB: m(q.wB, r.wB), st: m(q.st, r.st), hem: m(q.hem, r.hem), mood: u < 0.5 ? q.mood : r.mood } as Pose };
}
