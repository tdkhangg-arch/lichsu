// Võ sĩ người que: khung xương cử động tự do (thân nghiêng, tay 2 khớp, chân 2 khớp, nhảy, xoay người),
// tư thế đặt bằng khung khoá theo frame, nội suy có easing. Có vệt mờ chuyển động (smear) cho tay/chân ra đòn.
import React from "react";
import { Easing } from "remotion";

export type Mood = "lanh" | "quyet" | "gian" | "soc" | "dau" | "choang" | "cuoi";
export type Pose = {
  lean: number;            // thân nghiêng về phía trước (độ)
  aF: [number, number];    // tay trước: [cánh tay, cẳng tay] (độ, 0 = thẳng xuống, + = về phía trước)
  aB: [number, number];    // tay sau
  lF: [number, number];    // chân trước: [đùi, cẳng chân]
  lB: [number, number];
  y?: number;              // nâng hông (âm = cao lên)
  rot?: number;            // xoay cả người quanh hông
  mood?: Mood;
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
  ngoi: { lean: 0, aF: [30, 80], aB: [20, 70], lF: [80, 10], lB: [70, 0], y: 55, mood: "choang" },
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
export function joints(p: Pose) {
  const hip = { x: 0, y: -92 + (p.y ?? 0) };
  const L = 78;
  const sh = { x: hip.x + Math.sin(rad(p.lean)) * L, y: hip.y - Math.cos(rad(p.lean)) * L };
  const seg = (o: { x: number; y: number }, ang: number, len: number) => ({ x: o.x + Math.sin(rad(ang)) * len, y: o.y + Math.cos(rad(ang)) * len });
  const limb = (o: { x: number; y: number }, u: number, f: number, l1: number, l2: number) => { const m = seg(o, u, l1); return [o, m, seg(m, f, l2)]; };
  const reach = Math.max(-1, Math.min(1, Math.sin(rad(p.aF[0])) * 0.6 + Math.sin(rad(p.aF[1])) * 0.4 - Math.sin(rad(p.aB[0])) * 0.3));
  const tw = reach * 12;                                       // độ vặn mình
  const sF = { x: sh.x + 6 + tw, y: sh.y + 6 }, sB = { x: sh.x - 6 - tw * 0.6, y: sh.y + 4 };
  return {
    hip, sh,
    head: { x: sh.x + Math.sin(rad(p.lean)) * 58, y: sh.y - Math.cos(rad(p.lean)) * 58 },
    aF: limb(sF, p.aF[0], p.aF[1], 46, 44), aB: limb(sB, p.aB[0], p.aB[1], 46, 44),
    lF: limb({ x: hip.x + 6 - tw * 0.35, y: hip.y }, p.lF[0], p.lF[1], 48, 46), lB: limb({ x: hip.x - 6 + tw * 0.35, y: hip.y }, p.lB[0], p.lB[1], 48, 46),
    tw,
  };
}

type Look = { ten: "teo" | "tun"; ao: string; quan: string };
export const TEO: Look = { ten: "teo", ao: "#2f7fe0", quan: "#8b8f99" };
export const TUN: Look = { ten: "tun", ao: "#e8343b", quan: "#3b63b8" };

function Face({ look, mood, R, f }: { look: Look; mood: Mood; R: number; f: number }) {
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
    return <g key={sx}><ellipse cx={cx} cy={eyeY} rx={7.5} ry={ry} fill={DEN} /><circle cx={cx - 2} cy={eyeY - 3} r={2.6} fill="#fff" /></g>;
  };
  const brow = (sx: number) => {
    const cx = sx * ex + R * 0.12, y = eyeY - 20;
    const tilt = mood === "gian" || mood === "quyet" ? 8 : mood === "soc" ? -6 : mood === "dau" ? -4 : look.ten === "tun" ? 4 : 0;
    return <line key={"b" + sx} x1={cx - sx * 11} y1={y + (mood === "soc" ? -8 : 0) + tilt} x2={cx + sx * 11} y2={y + (mood === "soc" ? -8 : 0) - tilt} stroke={DEN} strokeWidth={6} strokeLinecap="round" />;
  };
  const my = R * 0.42, mx = R * 0.12;
  let mouth: React.ReactNode;
  if (mood === "gian") mouth = <g><rect x={mx - 16} y={my - 6} width={32} height={13} rx={4} fill="#fff" stroke={DEN} strokeWidth={4} /><line x1={mx - 14} y1={my} x2={mx + 14} y2={my} stroke={DEN} strokeWidth={2} /></g>;
  else if (mood === "soc" || mood === "dau") mouth = <ellipse cx={mx} cy={my + 2} rx={11} ry={13} fill="#5a1a22" stroke={DEN} strokeWidth={4} />;
  else if (mood === "cuoi") mouth = <path d={`M ${mx - 20} ${my - 4} Q ${mx} ${my - 2} ${mx + 20} ${my - 4} Q ${mx + 15} ${my + 18} ${mx} ${my + 18} Q ${mx - 15} ${my + 18} ${mx - 20} ${my - 4} Z`} fill="#5a1a22" stroke={DEN} strokeWidth={4} />;
  else if (mood === "choang") mouth = <path d={`M ${mx - 14} ${my + 4} Q ${mx - 7} ${my - 4} ${mx} ${my + 4} Q ${mx + 7} ${my + 12} ${mx + 14} ${my + 4}`} fill="none" stroke={DEN} strokeWidth={4.5} strokeLinecap="round" />;
  else if (mood === "quyet") mouth = <line x1={mx - 12} y1={my + 2} x2={mx + 12} y2={my + 2} stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
  else mouth = <path d={`M ${mx - 14} ${my} Q ${mx} ${my + 10} ${mx + 14} ${my}`} fill="none" stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
  return <g>{eye(-1)}{eye(1)}{brow(-1)}{brow(1)}{mouth}
    <ellipse cx={-R * 0.45} cy={R * 0.25} rx={11} ry={7} fill="#ff9aa8" opacity={mood === "gian" ? 0.95 : 0.6} />
    <ellipse cx={R * 0.68} cy={R * 0.25} rx={11} ry={7} fill="#ff9aa8" opacity={mood === "gian" ? 0.95 : 0.6} /></g>;
}

function Hair({ look, R, lag = 0 }: { look: Look; R: number; lag?: number }) {
  const bob = Math.max(-25, Math.min(25, lag * 7));
  if (look.ten === "teo")
    return <path transform={`rotate(${bob} 0 ${-R * 0.95})`} d={`M ${-R * 0.3} ${-R * 0.92} L ${-R * 0.22} ${-R * 1.34} L ${-R * 0.05} ${-R * 1.02} L ${R * 0.05} ${-R * 1.45} L ${R * 0.18} ${-R * 1.02} L ${R * 0.36} ${-R * 1.3} L ${R * 0.34} ${-R * 0.9} Z`} fill={DEN} stroke={DEN} strokeWidth={3} strokeLinejoin="round" />;
  return <g>
    <path d={`M ${-R * 0.98} ${-R * 0.3} Q ${-R} ${-R * 1.12} 0 ${-R * 1.12} Q ${R} ${-R * 1.12} ${R * 0.98} ${-R * 0.3} Z`} fill="#e8343b" stroke={DEN} strokeWidth={4.5} strokeLinejoin="round" />
    <path transform={`rotate(${bob} ${-R * 0.95} ${-R * 0.34})`} d={`M ${-R * 0.92} ${-R * 0.42} Q ${-R * 1.55} ${-R * 0.5} ${-R * 1.6} ${-R * 0.26} Q ${-R * 1.3} ${-R * 0.16} ${-R * 0.95} ${-R * 0.26} Z`} fill="#c21f27" stroke={DEN} strokeWidth={4.5} strokeLinejoin="round" />
  </g>;
}

// một võ sĩ; ghosts = tư thế các frame trước để vẽ vệt mờ
export function Fighter({ look, p, x, y, face, scale = 1, f, ghosts = [] as Pose[], glow = 0, vy = 0, hitSquash = 0, headLag = 0, noShadow = false }:
  { look: Look; p: Pose; x: number; y: number; face: 1 | -1; scale?: number; f: number; ghosts?: Pose[]; glow?: number; vy?: number; hitSquash?: number; headLag?: number; noShadow?: boolean }) {
  const J = joints(p);
  const R = 50;
  const stick = (pts: { x: number; y: number }[], w = 9, color = DEN, op = 1) =>
    <polyline points={pts.map(q => `${q.x},${q.y}`).join(" ")} fill="none" stroke={color} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" opacity={op} />;
  // chi vẽ thành MỘT đường cong mềm đi qua khớp (kiểu hoạt hình vẽ tay), không phải hai đoạn thẳng gập góc
  const curve = (a: { x: number; y: number }[]) => {
    const [o, m, e] = a; const c = { x: 2 * m.x - (o.x + e.x) / 2, y: 2 * m.y - (o.y + e.y) / 2 };
    return `M ${o.x} ${o.y} Q ${c.x} ${c.y} ${e.x} ${e.y}`;
  };
  const hose = (a: { x: number; y: number }[], w: number, color: string, frac = 1) =>
    <path d={curve(a)} fill="none" stroke={color} strokeWidth={w} strokeLinecap="round" pathLength={1} strokeDasharray={frac < 1 ? `${frac} 2` : undefined} />;
  const leg = (l: { x: number; y: number }[], pant: string) => {
    const e = l[2], k = l[1];
    const ang = Math.atan2(e.y - k.y, e.x - k.x) * 180 / Math.PI;     // bàn chân xoay theo cẳng chân, chạm đất thì nằm phẳng
    const footRot = e.y > -6 ? 0 : (ang - 90) * 0.5;
    return <g>
      {hose(l, 9, DEN)}{hose(l, 26, DEN, 0.42)}{hose(l, 18, pant, 0.42)}
      <ellipse cx={e.x + 8} cy={e.y} rx={16} ry={9} fill={DEN} transform={`rotate(${footRot} ${e.x} ${e.y})`} />
    </g>;
  };
  const arm = (a: { x: number; y: number }[], back = false) => <g>
    {hose(a, 9, DEN)}{hose(a, 26, DEN, 0.24)}{hose(a, 18, look.ao, 0.24)}
    {(() => { const ang = Math.atan2(a[2].y - a[1].y, a[2].x - a[1].x) * 180 / Math.PI;
      return <g transform={`translate(${a[2].x} ${a[2].y}) rotate(${ang})`}>
        <rect x={-11} y={-11.5} width={24} height={23} rx={10} fill={DA} stroke={DEN} strokeWidth={4.5} />
        <path d="M 8 -6 L 12 -6 M 8 0 L 12.5 0 M 8 6 L 12 6" stroke={DEN} strokeWidth={2.4} strokeLinecap="round" />
      </g>; })()}
    {!back && glow > 0 && <circle cx={a[2].x} cy={a[2].y} r={22 + 10 * glow} fill="#ffe14a" opacity={0.45 * glow} />}
  </g>;
  // thân uốn chữ C theo độ nghiêng (lưng cong ra sau khi cúi tới)
  const bend = p.lean * 0.32;
  const tx = J.sh.x - J.hip.x, ty = J.sh.y - J.hip.y, tl = Math.hypot(tx, ty) || 1;
  const ctrl = { x: (J.hip.x + J.sh.x) / 2 + (ty / tl) * bend, y: (J.hip.y + J.sh.y) / 2 - (tx / tl) * bend };
  const torso = `M ${J.hip.x} ${J.hip.y} Q ${ctrl.x} ${ctrl.y} ${J.sh.x} ${J.sh.y}`;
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
        {arm(J.aB, true)}{leg(J.lB, look.quan)}
        <path d={torso} fill="none" stroke={DEN} strokeWidth={52} strokeLinecap="round" />
        <path d={torso} fill="none" stroke={look.ao} strokeWidth={42} strokeLinecap="round" />
        {leg(J.lF, look.quan)}
        <g transform={`translate(${J.head.x} ${J.head.y}) rotate(${p.lean * 0.35 - Math.max(-14, Math.min(14, headLag * 4))})`}>
          <circle r={R} fill={DA} stroke={DEN} strokeWidth={5} />
          <Hair look={look} R={R} lag={headLag} />
          <Face look={look} mood={p.mood ?? "lanh"} R={R} f={f} />
        </g>
        {arm(J.aF)}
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
export type Track = { p: Pose; vy: number; vLean: number; x: number }[];
export function springTrack(target: (f: number) => { p: Pose; x: number }, total: number, snap: number[] = []): Track {
  const out: Track = [];
  let s = pack(target(0).p), v = s.map(() => 0);
  for (let f = 0; f < total; f++) {
    const tg = target(f);
    const T = pack(tg.p);
    if (snap.includes(f)) { s = T.slice(); v = v.map(() => 0); }       // cắt cảnh / dịch chuyển tức thời
    for (let k = 0; k < 4; k++) {                                         // 4 bước con mỗi frame cho ổn định
      const dt = 0.25;
      for (let i = 0; i < s.length; i++) {
        const a = W[i] * W[i] * (T[i] - s[i]) - 2 * ZETA[i] * W[i] * v[i];
        v[i] += a * dt; s[i] += v[i] * dt;
      }
    }
    out.push({ p: unpack(s, tg.p.mood), vy: v[9], vLean: v[0], x: tg.x });
  }
  return out;
}


// ---------- chân bám đất: bàn chân đứng yên trên mặt đất, đầu gối tự gập (IK 2 khớp), di chuyển thì bước từng chân ----------
function ik(h: { x: number; y: number }, t: { x: number; y: number }, l1 = 48, l2 = 46): [number, number] {
  const dx = t.x - h.x, dy = t.y - h.y;
  const d = Math.max(5, Math.min(l1 + l2 - 0.01, Math.hypot(dx, dy)));
  const th = Math.atan2(dx, dy) * 180 / Math.PI;
  const al = Math.acos(Math.max(-1, Math.min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))) * 180 / Math.PI;
  const thigh = th + al;                                   // đầu gối hướng về phía trước
  const kx = h.x + Math.sin(rad(thigh)) * l1, ky = h.y + Math.cos(rad(thigh)) * l1;
  return [thigh, Math.atan2(t.x - kx, t.y - ky) * 180 / Math.PI];
}
export function plantFeet(T: Track, face: 1 | -1, scale: number, grounded: (f: number, foot: 0 | 1) => boolean, stepFrames = 5, thresh = 30): Track {
  const st = [0, 1].map(() => ({ planted: NaN, from: 0, to: 0, start: -99, active: false }));
  return T.map((fr, f) => {
    const J = joints(fr.p);
    const fk = [J.lF[2], J.lB[2]];
    const hips = [{ x: J.hip.x + 6, y: J.hip.y }, { x: J.hip.x - 6, y: J.hip.y }];
    const res: [number, number][] = [fr.p.lF, fr.p.lB];
    for (const k of [0, 1] as const) {
      const S = st[k], desired = fr.x + face * fk[k].x * scale;
      if (!grounded(f, k) || !Number.isFinite(S.planted)) { S.planted = desired; S.active = false; continue; }
      if (S.active && f - S.start >= stepFrames) { S.planted = S.to; S.active = false; }
      const other = st[1 - k];
      if (!S.active && !other.active && Math.abs(desired - S.planted) > thresh) {
        S.active = true; S.start = f; S.from = S.planted; 
        // đoán chỗ thân sẽ tới để đặt chân đón trước, nhờ vậy đi nhanh chân vẫn không bị kéo lê
        const ahead = T[Math.min(T.length - 1, f + stepFrames)].x - fr.x;
        S.to = desired + ahead * 1.5;
      }
      let wx = S.planted, lift = 0;
      if (S.active) { const t = (f - S.start) / stepFrames, e = t * t * (3 - 2 * t); wx = S.from + (S.to - S.from) * e; lift = Math.sin(Math.PI * t) * 24 * scale; }
      const target = { x: (wx - fr.x) / (face * scale), y: -lift / scale };
      res[k] = ik(hips[k], target);
    }
    return { ...fr, p: { ...fr.p, lF: res[0], lB: res[1] } };
  });
}


// tư thế ở thời điểm lẻ: nội suy giữa hai frame của track
export function sample(T: Track, t: number) {
  const n = T.length - 1, i = Math.max(0, Math.min(n, Math.floor(t))), j = Math.min(n, i + 1), u = Math.max(0, Math.min(1, t - i));
  const a = T[i], b = T[j];
  if (u === 0 || i === j) return a;
  const m = (x: number, y: number) => x + (y - x) * u;
  const m2 = (x: [number, number], y: [number, number]): [number, number] => [m(x[0], y[0]), m(x[1], y[1])];
  return { x: m(a.x, b.x), vy: m(a.vy, b.vy), vLean: m(a.vLean, b.vLean),
    p: { lean: m(a.p.lean, b.p.lean), aF: m2(a.p.aF, b.p.aF), aB: m2(a.p.aB, b.p.aB), lF: m2(a.p.lF, b.p.lF), lB: m2(a.p.lB, b.p.lB),
         y: m(a.p.y ?? 0, b.p.y ?? 0), rot: m(a.p.rot ?? 0, b.p.rot ?? 0), mood: u < 0.5 ? a.p.mood : b.p.mood } };
}
