// Con rối người que cho Bà Nhung Vlog: nhân vật cử động, nói (nhép miệng), biểu cảm theo tình huống.
// Vẽ hoàn toàn bằng SVG (không cần ảnh AI). Dùng trong Remotion:
//   <NguoiQue ai="banhung" kf={[{f: 0, mood: "vui", pose: "vay", x: 960}]} noi={[[15, 95]]} y={1000} />
//
// kf  = khung khoá theo frame. Mỗi khung chỉ cần ghi cái thay đổi (mood, pose, x, huong, di).
//       x + di: đi bộ tới vị trí x trong di frame (chân bước, người nhún).
// noi = các đoạn đang nói [từ frame, tới frame] → miệng nhép tự động.
// mieng = độ mở miệng 0..1 lấy từ giọng thật (xem useMiengTuGiong); có thì dùng thay cho noi.
import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { useAudioData, visualizeAudio } from "@remotion/media-utils";

export type Mood = "binh" | "vui" | "gian" | "ngacnhien" | "lo" | "khoc" | "cuoi" | "ngai" | "tuhao" | "soc" | "nghi";
export type Pose = "buong" | "chongnanh" | "khoanhtay" | "chi" | "giotay" | "omdau" | "vay" | "camMuoi" | "chongcam";
export type Ai = "teo" | "mit" | "banhung" | "bana" | "buoi" | "tun";
export type Khung = { f: number; mood?: Mood; pose?: Pose; x?: number; di?: number; huong?: 1 | -1 };

const DA = "#ffd9b8", MA = "#ff9aa8", DEN = "#1d1a1f", NET = 4.5;
const FONT = "Inter, 'Be Vietnam Pro', Arial, sans-serif";

// Dáng tay: [góc cánh tay trên, góc cẳng tay] (độ, 0 = thẳng xuống, dương = ra ngoài thân). T = tay bên trái màn hình, P = bên phải.
// Các dáng "một tay" (chi, vay, camMuoi, chongcam) dùng tay phía nhân vật đang quay mặt tới.
const DANG: Record<Pose, { T: [number, number]; P: [number, number]; truoc?: boolean }> = {
  buong: { T: [12, 6], P: [12, 6] },
  chongnanh: { T: [48, -62], P: [48, -62] },
  khoanhtay: { T: [14, -100], P: [14, -100], truoc: true },
  chi: { T: [12, 6], P: [96, 92] },
  giotay: { T: [158, 170], P: [158, 170], truoc: true },
  omdau: { T: [150, 176], P: [150, 176], truoc: true },
  vay: { T: [12, 6], P: [118, 162], truoc: true },
  camMuoi: { T: [12, 6], P: [108, 138], truoc: true },
  chongcam: { T: [14, -100], P: [22, -152], truoc: true },
};

type Trang = { mood: Mood; pose: Pose; x: number; huong: 1 | -1; fMood: number; fPose: number; posePrev: Pose; dangDi: boolean };

function trangThai(kf: Khung[], f: number): Trang {
  let s: Trang = { mood: "binh", pose: "buong", x: 0, huong: 1, fMood: -999, fPose: -999, posePrev: "buong", dangDi: false };
  let x0 = kf[0]?.x ?? 0;
  for (const k of kf) {
    if (k.f > f) break;
    if (k.mood && k.mood !== s.mood) { s.mood = k.mood; s.fMood = k.f; }
    if (k.pose && k.pose !== s.pose) { s.posePrev = s.pose; s.pose = k.pose; s.fPose = k.f; }
    if (k.huong) s.huong = k.huong;
    if (k.x !== undefined) {
      const from = s.x === 0 && k === kf[0] ? k.x : s.x;
      const di = k.di ?? 0;
      if (di > 0 && f < k.f + di) {
        const p = (f - k.f) / di;
        s.x = from + (k.x - from) * p;
        s.dangDi = true;
      } else { s.x = k.x; s.dangDi = false; }
      x0 = s.x;
    }
  }
  void x0;
  return s;
}

const eo = (t: number) => (t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t));
const rad = (d: number) => (d * Math.PI) / 180;

// Miệng nhép theo nhịp nói (khi chưa có giọng thật): âm tiết ~6 lần/giây, to nhỏ không đều.
function miengGia(f: number, noi: [number, number][]) {
  for (const [a, b] of noi) {
    if (f >= a && f <= b) {
      const t = f - a;
      const am = Math.abs(Math.sin(t * 0.62)) * (0.55 + 0.45 * Math.sin(t * 0.21 + 1.3));
      const vao = Math.min(1, (f - a) / 3, (b - f) / 3);
      return Math.max(0, am) * vao;
    }
  }
  return 0;
}

// Nhép miệng theo giọng thật (giọng nhân bản Bà Nhung). Dùng trong Sequence chứa đúng file giọng đó.
export function useMiengTuGiong(src: string) {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const audio = useAudioData(src);
  if (!audio) return 0;
  const v = visualizeAudio({ fps, frame, audioData: audio, numberOfSamples: 32 });
  const giong = v.slice(1, 12).reduce((a, b) => a + b, 0) / 11; // dải tần tiếng nói
  return Math.min(1, Math.max(0, (giong - 0.01) * 9));
}

// ---------- Trang phục từng nhân vật ----------
type Ve = { R: number; ao: string; tayAo: string; tayPhong?: boolean };
const NV: Record<Ai, Ve & { ten: string }> = {
  teo: { ten: "Tèo", R: 66, ao: "#2f7fe0", tayAo: "#2f7fe0" },
  mit: { ten: "Mít", R: 64, ao: "#ffd23a", tayAo: "#ffd23a", tayPhong: true },
  banhung: { ten: "Bà Nhung", R: 76, ao: DEN, tayAo: DEN },
  bana: { ten: "Bà Na", R: 64, ao: "#8a4fc4", tayAo: "#8a4fc4" },
  buoi: { ten: "Bưởi", R: 64, ao: "#ff7cb8", tayAo: "#ff7cb8" },
  tun: { ten: "Tũn", R: 66, ao: "#e8343b", tayAo: "#e8343b" },
};

function Than({ ai, leg }: { ai: Ai; leg: [number, number] }) {
  // leg = góc 2 chân (độ) khi đi bộ
  const chan = (sx: number, g: number) => {
    const hx = sx * 15, hy = -84;
    const fx = hx + Math.sin(rad(g)) * 80 + sx * 4, fy = hy + Math.cos(rad(g)) * 80;
    return { hx, hy, fx, fy };
  };
  const L = chan(-1, leg[0]), P = chan(1, leg[1]);
  const que = (c: { hx: number; hy: number; fx: number; fy: number }) => (
    <line x1={c.hx} y1={c.hy} x2={c.fx} y2={c.fy} stroke={DEN} strokeWidth={9} strokeLinecap="round" />
  );
  const ban = (c: { fx: number; fy: number }, sx: number) => (
    <ellipse cx={c.fx + sx * 9} cy={c.fy - 3} rx={19} ry={10} fill={DEN} />
  );
  const quan = () => {
    if (ai === "teo") return <>{[L, P].map((c, i) => <path key={i} d={`M ${c.hx - 13} ${c.hy - 4} L ${c.hx + 13} ${c.hy - 4} L ${c.hx + (c.fx - c.hx) * 0.42 + 13} ${c.hy + (c.fy - c.hy) * 0.42} L ${c.hx + (c.fx - c.hx) * 0.42 - 13} ${c.hy + (c.fy - c.hy) * 0.42} Z`} fill="#8b8f99" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />)}</>;
    if (ai === "tun") return <>{[L, P].map((c, i) => <g key={i}><path d={`M ${c.hx - 13} ${c.hy - 4} L ${c.hx + 13} ${c.hy - 4} L ${c.hx + (c.fx - c.hx) * 0.8 + 12} ${c.hy + (c.fy - c.hy) * 0.8} L ${c.hx + (c.fx - c.hx) * 0.8 - 12} ${c.hy + (c.fy - c.hy) * 0.8} Z`} fill="#3b63b8" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" /><rect x={c.hx + (c.fx - c.hx) * 0.8 - 14} y={c.hy + (c.fy - c.hy) * 0.8 - 4} width={28} height={10} rx={4} fill="#7fa3e6" stroke={DEN} strokeWidth={3.5} /></g>)}</>;
    if (ai === "bana") return <>{[L, P].map((c, i) => <path key={i} d={`M ${c.hx - 12} ${c.hy - 4} L ${c.hx + 12} ${c.hy - 4} L ${c.hx + (c.fx - c.hx) * 0.85 + 11} ${c.hy + (c.fy - c.hy) * 0.85} L ${c.hx + (c.fx - c.hx) * 0.85 - 11} ${c.hy + (c.fy - c.hy) * 0.85} Z`} fill="#2a2730" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />)}</>;
    return null;
  };
  const sunflower = (x: number, y: number, k = 1) => (
    <g transform={`translate(${x} ${y}) scale(${k})`}>
      {Array.from({ length: 8 }, (_, i) => <ellipse key={i} cx={0} cy={-8} rx={4} ry={7} fill="#ffcf2e" transform={`rotate(${i * 45})`} />)}
      <circle r={5} fill="#7a4a1c" />
    </g>
  );
  const ao = () => {
    switch (ai) {
      case "teo": case "tun":
        return <path d="M -34 -160 Q 0 -170 34 -160 L 30 -82 Q 0 -76 -30 -82 Z" fill={NV[ai].ao} stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />;
      case "mit":
        return <><path d="M -30 -160 Q 0 -168 30 -160 L 28 -112 L -28 -112 Z" fill="#ffd23a" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />
          <path d="M -28 -114 L 28 -114 L 46 -64 Q 0 -56 -46 -64 Z" fill="#3cb85a" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" /></>;
      case "buoi":
        return <path d="M -30 -160 Q 0 -168 30 -160 L 50 -62 Q 0 -54 -50 -62 Z" fill="#ff7cb8" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />;
      case "bana":
        return <><path d="M -32 -160 Q 0 -168 32 -160 L 38 -56 Q 0 -50 -38 -56 Z" fill="#8a4fc4" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />
          {[-130, -110, -90].map(y => <circle key={y} cx={8} cy={y} r={3} fill="#f3e6ff" />)}</>;
      case "banhung":
        return <><path d="M -36 -160 Q 0 -170 36 -160 L 56 -54 Q 0 -44 -56 -54 Z" fill={DEN} stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />
          {sunflower(-18, -132)}{sunflower(20, -112, 1.1)}{sunflower(-28, -78, 0.9)}{sunflower(30, -70)}{sunflower(2, -88, 0.8)}</>;
    }
  };
  return (
    <g>
      {que(L)}{que(P)}{ban(L, -1)}{ban(P, 1)}{quan()}{ao()}
    </g>
  );
}

function Tay({ ai, ang, ben, f, cam }: { ai: Ai; ang: [number, number]; ben: -1 | 1; f: number; cam?: "muoi" | "dia" }) {
  const sx = ben * 32, sy = -150;
  const d = (a: number) => [ben * Math.sin(rad(a)), Math.cos(rad(a))];
  const [ux, uy] = d(ang[0]);
  const ex = sx + ux * 50, ey = sy + uy * 50;
  const [fx_, fy_] = d(ang[1]);
  const hx = ex + fx_ * 46, hy = ey + fy_ * 46;
  const ve = NV[ai];
  const tayAoX = sx + ux * (ve.tayPhong ? 18 : 22), tayAoY = sy + uy * (ve.tayPhong ? 18 : 22);
  const gocCang = Math.atan2(hy - ey, hx - ex) * 180 / Math.PI;
  void f;
  return (
    <g>
      <polyline points={`${sx},${sy} ${ex},${ey} ${hx},${hy}`} fill="none" stroke={DEN} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
      {ve.tayPhong ? <circle cx={tayAoX} cy={tayAoY} r={19} fill={ve.tayAo} stroke={DEN} strokeWidth={NET} />
        : <line x1={sx} y1={sy} x2={tayAoX} y2={tayAoY} stroke={DEN} strokeWidth={30} strokeLinecap="round" />}
      {!ve.tayPhong && <line x1={sx} y1={sy} x2={tayAoX} y2={tayAoY} stroke={ve.tayAo} strokeWidth={21} strokeLinecap="round" />}
      {cam === "muoi" && (
        <g transform={`translate(${hx} ${hy}) rotate(${gocCang + 90})`}>
          <rect x={-5} y={-70} width={10} height={100} rx={5} fill="#c58a4a" stroke={DEN} strokeWidth={3.5} />
          <ellipse cx={0} cy={-84} rx={22} ry={17} fill="#d99a58" stroke={DEN} strokeWidth={NET} />
          <ellipse cx={0} cy={-88} rx={13} ry={8} fill="#a86b30" />
        </g>
      )}
      {cam === "dia" && <ellipse cx={hx + ben * 6} cy={hy - 6} rx={30} ry={8} fill="#ffffff" stroke={DEN} strokeWidth={NET} />}
      <circle cx={hx} cy={hy} r={11} fill={DA} stroke={DEN} strokeWidth={NET} />
    </g>
  );
}

// ---------- Đầu, tóc, mặt ----------
function TocSau({ ai, R }: { ai: Ai; R: number }) {
  if (ai === "mit") return (
    <g>
      <path d={`M ${R * 0.55} ${-R * 0.95} Q ${R * 1.6} ${-R * 1.25} ${R * 1.35} ${-R * 0.1} Q ${R * 1.15} ${-R * 0.75} ${R * 0.6} ${-R * 0.6} Z`} fill="#8a4b22" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />
      <circle cx={R * 0.72} cy={-R * 0.9} r={9} fill="#ffd23a" stroke={DEN} strokeWidth={3.5} />
    </g>
  );
  if (ai === "banhung") return (
    <g>{[[-1.0, -0.3], [-1.05, 0.2], [-0.95, 0.65], [1.0, -0.3], [1.05, 0.2], [0.95, 0.65]].map(([x, y], i) =>
      <circle key={i} cx={x * R} cy={y * R} r={R * 0.33} fill="#a8432a" stroke={DEN} strokeWidth={NET} />)}</g>
  );
  if (ai === "bana") return <circle cx={0} cy={-R * 1.05} r={R * 0.38} fill="#b5b2ad" stroke={DEN} strokeWidth={NET} />;
  if (ai === "buoi") return <path d={`M ${-R * 1.12} ${R * 0.35} Q ${-R * 1.25} ${-R * 1.05} 0 ${-R * 1.1} Q ${R * 1.25} ${-R * 1.05} ${R * 1.12} ${R * 0.35} Q ${R * 0.95} ${R * 0.5} ${R * 0.8} ${R * 0.3} L ${-R * 0.8} ${R * 0.3} Q ${-R * 0.95} ${R * 0.5} ${-R * 1.12} ${R * 0.35} Z`} fill="#1f1b24" stroke={DEN} strokeWidth={NET} />;
  return null;
}

function TocTruoc({ ai, R, f }: { ai: Ai; R: number; f: number }) {
  switch (ai) {
    case "teo":
      return <path d={`M ${-R * 0.3} ${-R * 0.92} L ${-R * 0.22} ${-R * 1.32} L ${-R * 0.05} ${-R * 1.02} L ${R * 0.05} ${-R * 1.42} L ${R * 0.18} ${-R * 1.02} L ${R * 0.36} ${-R * 1.28} L ${R * 0.34} ${-R * 0.9} Z`} fill={DEN} stroke={DEN} strokeWidth={3} strokeLinejoin="round" />;
    case "mit":
      return <path d={`M ${-R * 0.98} ${-R * 0.1} Q ${-R} ${-R * 1.05} 0 ${-R * 1.04} Q ${R} ${-R * 1.05} ${R * 0.98} ${-R * 0.1} Q ${R * 0.6} ${-R * 0.75} ${-R * 0.1} ${-R * 0.55} Q ${-R * 0.6} ${-R * 0.6} ${-R * 0.98} ${-R * 0.1} Z`} fill="#8a4b22" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />;
    case "banhung":
      return <g>{[-0.75, -0.38, 0, 0.38, 0.75].map((x, i) => <circle key={i} cx={x * R} cy={-R * (0.86 + 0.1 * Math.cos(x * 2))} r={R * 0.3} fill="#a8432a" stroke={DEN} strokeWidth={NET} />)}</g>;
    case "bana":
      return <path d={`M ${-R * 0.97} ${-R * 0.15} Q ${-R * 0.95} ${-R * 1.02} 0 ${-R * 1.02} Q ${R * 0.95} ${-R * 1.02} ${R * 0.97} ${-R * 0.15} Q ${R * 0.5} ${-R * 0.72} 0 ${-R * 0.7} Q ${-R * 0.5} ${-R * 0.72} ${-R * 0.97} ${-R * 0.15} Z`} fill="#b5b2ad" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />;
    case "buoi":
      return <path d={`M ${-R * 0.98} ${-R * 0.05} Q ${-R} ${-R * 1.05} 0 ${-R * 1.05} Q ${R} ${-R * 1.05} ${R * 0.98} ${-R * 0.05} Q ${R * 0.75} ${-R * 0.5} ${R * 0.3} ${-R * 0.52} Q 0 ${-R * 0.42} ${-R * 0.3} ${-R * 0.52} Q ${-R * 0.75} ${-R * 0.5} ${-R * 0.98} ${-R * 0.05} Z`} fill="#1f1b24" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />;
    case "tun":
      // mũ lưỡi trai đỏ đội ngược (lưỡi trai quay ra sau, lệch bên trái)
      return <g>
        <path d={`M ${-R * 0.98} ${-R * 0.3} Q ${-R} ${-R * 1.12} 0 ${-R * 1.12} Q ${R} ${-R * 1.12} ${R * 0.98} ${-R * 0.3} Z`} fill="#e8343b" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />
        <path d={`M ${-R * 0.92} ${-R * 0.42} Q ${-R * 1.55} ${-R * 0.5} ${-R * 1.6} ${-R * 0.26} Q ${-R * 1.3} ${-R * 0.16} ${-R * 0.95} ${-R * 0.26} Z`} fill="#c21f27" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />
        <circle cx={0} cy={-R * 1.1} r={6} fill="#c21f27" stroke={DEN} strokeWidth={3} />
      </g>;
  }
  void f;
}

function Mat({ ai, R, mood, f, fMood, mo, nhay }: { ai: Ai; R: number; mood: Mood; f: number; fMood: number; mo: number; nhay: boolean }) {
  const ex = R * 0.34, ey = -R * 0.06;
  const k = f - fMood;
  const pop = mood === "soc" || mood === "ngacnhien";
  const popK = pop ? 1 + 0.25 * Math.exp(-k / 6) * Math.cos(k * 0.9) : 1;
  const nham = mood === "cuoi" || mood === "khoc";
  const nu = ai === "mit" || ai === "buoi" || ai === "banhung" || ai === "bana";
  const mat = (sx: number) => {
    const cx = sx * ex;
    if (nham) {
      // cười: ^ ^ ; khóc: mắt nhắm cong xuống
      const d = mood === "cuoi" ? `M ${cx - 11} ${ey + 4} Q ${cx} ${ey - 12} ${cx + 11} ${ey + 4}` : `M ${cx - 11} ${ey - 2} Q ${cx} ${ey + 9} ${cx + 11} ${ey - 2}`;
      return <path d={d} fill="none" stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
    }
    if (ai === "banhung" && sx < 0 && (mood === "vui" || mood === "tuhao")) // Bà Nhung nháy mắt
      return <path d={`M ${cx - 11} ${ey + 3} Q ${cx} ${ey - 10} ${cx + 11} ${ey + 3}`} fill="none" stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
    if (nhay && !pop) return <line x1={cx - 9} y1={ey} x2={cx + 9} y2={ey} stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
    if (pop) return (
      <g transform={`translate(${cx} ${ey}) scale(${popK})`}>
        <ellipse rx={17} ry={21} fill="#fff" stroke={DEN} strokeWidth={NET} />
        <circle cx={0} cy={2} r={mood === "soc" ? 5 : 8} fill={DEN} />
      </g>
    );
    return (
      <g>
        <ellipse cx={cx} cy={ey} rx={8.5} ry={12.5} fill={DEN} />
        <circle cx={cx - 2.5} cy={ey - 5} r={3.2} fill="#fff" />
        {nu && <path d={`M ${cx + sx * 6} ${ey - 9} l ${sx * 7} -6 M ${cx + sx * 8} ${ey - 4} l ${sx * 8} -3`} stroke={DEN} strokeWidth={3} strokeLinecap="round" />}
      </g>
    );
  };
  // lông mày
  const may = (sx: number) => {
    const cx = sx * ex, y = ey - 22 - (pop ? 10 : 0);
    let tilt = 0; // dương = đầu trong thấp (giận)
    if (mood === "gian") tilt = 9; else if (mood === "lo" || mood === "khoc" || mood === "ngai") tilt = -7; else if (mood === "nghi") tilt = sx > 0 ? -6 : 3;
    if (ai === "tun" && (mood === "binh" || mood === "vui")) tilt = 5;
    return <line x1={cx - sx * 12} y1={y + tilt} x2={cx + sx * 12} y2={y - tilt} stroke={DEN} strokeWidth={6} strokeLinecap="round" />;
  };
  // miệng
  const my = R * 0.4;
  const vuiMat = ["vui", "cuoi", "tuhao"].includes(mood);
  const buonMat = ["lo", "khoc", "gian", "ngai"].includes(mood);
  let mieng: React.ReactNode;
  const moC = mood === "cuoi" ? Math.max(mo, 0.65 + 0.25 * Math.abs(Math.sin(f * 0.8))) : mood === "soc" ? Math.max(mo, 0.7) : mood === "ngacnhien" ? Math.max(mo, 0.45) : mo;
  if (moC > 0.06) {
    const w = (pop ? 16 : 22) + 6 * moC, h = 6 + 26 * moC;
    if (pop) mieng = <ellipse cx={0} cy={my + 4} rx={w * 0.7} ry={h * 0.6} fill="#5a1a22" stroke={DEN} strokeWidth={NET} />;
    else {
      const d = buonMat && !moC ? "" : vuiMat || mood === "binh" || mood === "nghi"
        ? `M ${-w} ${my - 4} Q 0 ${my} ${w} ${my - 4} Q ${w * 0.8} ${my + h} 0 ${my + h} Q ${-w * 0.8} ${my + h} ${-w} ${my - 4} Z`
        : `M ${-w} ${my + h * 0.6} Q 0 ${my - h * 0.5} ${w} ${my + h * 0.6} Q ${w * 0.6} ${my + h} 0 ${my + h} Q ${-w * 0.6} ${my + h} ${-w} ${my + h * 0.6} Z`;
      mieng = <g><path d={d} fill="#5a1a22" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />
        {h > 14 && <ellipse cx={0} cy={my + h * 0.72} rx={w * 0.45} ry={h * 0.2} fill="#ff6f86" />}
        {(ai === "teo" || ai === "banhung") && vuiMat && <rect x={-w * 0.6} y={my - 3} width={w * 1.2} height={Math.min(8, h * 0.4)} fill="#fff" />}</g>;
    }
  } else if (ai === "teo" && (mood === "binh" || mood === "vui" || mood === "tuhao")) {
    // Tèo: cười nhe răng
    mieng = <g><path d={`M -24 ${my - 4} Q 0 ${my + 4} 24 ${my - 4} Q 18 ${my + 18} 0 ${my + 18} Q -18 ${my + 18} -24 ${my - 4} Z`} fill="#fff" stroke={DEN} strokeWidth={NET} strokeLinejoin="round" />
      <line x1={-20} y1={my + 6} x2={20} y2={my + 6} stroke={DEN} strokeWidth={2.5} /></g>;
  } else if (buonMat) {
    mieng = <path d={`M -16 ${my + 10} Q 0 ${my - 4} 16 ${my + 10}`} fill="none" stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
  } else if (mood === "nghi") {
    mieng = <path d={`M -12 ${my + 4} L 14 ${my}`} fill="none" stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
  } else {
    mieng = <path d={`M -18 ${my - 2} Q 0 ${my + 14} 18 ${my - 2}`} fill="none" stroke={DEN} strokeWidth={5} strokeLinecap="round" />;
  }
  const doMa = mood === "ngai" ? 0.95 : 0.6;
  return (
    <g>
      {mood === "gian" && <ellipse cx={0} cy={R * 0.35} rx={R * 0.85} ry={R * 0.55} fill="#ff2a2a" opacity={0.22 + 0.08 * Math.sin(f * 0.5)} />}
      <ellipse cx={-R * 0.58} cy={R * 0.24} rx={14} ry={9} fill={MA} opacity={doMa} />
      <ellipse cx={R * 0.58} cy={R * 0.24} rx={14} ry={9} fill={MA} opacity={doMa} />
      {ai === "banhung" && [[-0.42, 0.12], [-0.3, 0.2], [0.32, 0.14], [0.44, 0.22], [-0.36, 0.3], [0.38, 0.3]].map(([x, y], i) => <circle key={i} cx={x * R} cy={y * R} r={2.4} fill="#c0703a" />)}
      {mat(-1)}{mat(1)}{may(-1)}{may(1)}
      {ai === "banhung" && <ellipse cx={0} cy={R * 0.17} rx={13} ry={10} fill="#ff8a9a" stroke={DEN} strokeWidth={3.5} />}
      {ai === "banhung" && <g fill="none" stroke={DEN} strokeWidth={3}>
        <circle cx={-ex} cy={ey} r={21} /><circle cx={ex} cy={ey} r={21} /><path d={`M ${-ex + 21} ${ey} Q 0 ${ey - 8} ${ex - 21} ${ey}`} />
        <line x1={-ex - 21} y1={ey - 2} x2={-R * 0.98} y2={ey - 8} /><line x1={ex + 21} y1={ey - 2} x2={R * 0.98} y2={ey - 8} />
      </g>}
      {mieng}
    </g>
  );
}

// ---------- Hiệu ứng cảm xúc ----------
function HieuUng({ mood, R, f, fMood }: { mood: Mood; R: number; f: number; fMood: number }) {
  const k = f - fMood;
  const xh = Math.min(1, k / 6); // hiện dần
  const out: React.ReactNode[] = [];
  if (mood === "lo" || mood === "ngai") {
    // giọt mồ hôi trượt xuống thái dương
    [0, 1, 2].forEach(i => {
      const p = ((f * 0.025 + i * 0.37) % 1);
      const x = R * (0.9 + 0.08 * i), y = -R * 0.55 + p * R * 0.9;
      if (mood === "ngai" && i > 0) return;
      out.push(<path key={"s" + i} d={`M ${x} ${y - 16} Q ${x + 11} ${y + 2} ${x} ${y + 6} Q ${x - 11} ${y + 2} ${x} ${y - 16} Z`} fill="#7cc8ff" stroke="#1d5fa8" strokeWidth={3} opacity={xh * (1 - p * 0.6)} />);
    });
  }
  if (mood === "gian") {
    const s = 1 + 0.18 * Math.abs(Math.sin(f * 0.35));
    out.push(<g key="g" transform={`translate(${R * 0.72} ${-R * 0.82}) scale(${s * xh})`} stroke="#e0202a" strokeWidth={7} strokeLinecap="round" fill="none">
      <path d="M -16 -6 Q -6 -6 -6 -16 M 6 -16 Q 6 -6 16 -6 M 16 6 Q 6 6 6 16 M -6 16 Q -6 6 -16 6" /></g>);
    // hơi nóng bốc lên
    [-1, 1].forEach(sx => { const p = (f * 0.05) % 1; out.push(<path key={"h" + sx} d={`M ${sx * R * 0.5} ${-R * 1.2 - p * 40} q ${sx * 8} -10 0 -20 q ${-sx * 8} -10 0 -20`} stroke="#9aa0aa" strokeWidth={5} fill="none" strokeLinecap="round" opacity={(1 - p) * 0.8} />); });
  }
  if (mood === "soc" || mood === "ngacnhien") {
    const n = mood === "soc" ? 12 : 6;
    const nhay = mood === "soc" ? (Math.floor(f / 3) % 2 ? 1 : 0.6) : 1;
    for (let i = 0; i < n; i++) {
      const a = -Math.PI / 2 + (i - (n - 1) / 2) * (mood === "soc" ? 0.3 : 0.35);
      const r1 = R * 1.25, r2 = R * (1.25 + 0.35 * Math.min(1, k / 4));
      out.push(<line key={"x" + i} x1={Math.cos(a) * r1} y1={Math.sin(a) * r1} x2={Math.cos(a) * r2} y2={Math.sin(a) * r2} stroke={mood === "soc" ? "#ff3b3b" : DEN} strokeWidth={6} strokeLinecap="round" opacity={nhay} />);
    }
    if (mood === "ngacnhien") out.push(<text key="t" x={R * 1.05} y={-R * 1.05} fontSize={64} fontFamily={FONT} fontWeight={900} fill="#ff8a00" stroke={DEN} strokeWidth={3} opacity={xh}>!</text>);
  }
  if (mood === "khoc") {
    [-1, 1].forEach(sx => {
      out.push(<path key={"k" + sx} d={`M ${sx * R * 0.34} ${-R * 0.0} Q ${sx * R * 0.4} ${R * 0.5} ${sx * R * 0.36} ${R * 1.0}`} stroke="#5fb8ff" strokeWidth={9} fill="none" strokeLinecap="round" opacity={0.9 * xh} />);
      [0, 1].forEach(i => { const p = (f * 0.04 + i * 0.5 + (sx > 0 ? 0.25 : 0)) % 1; out.push(<circle key={`d${sx}${i}`} cx={sx * (R * 0.5 + p * 40)} cy={R * 0.1 + p * p * 160} r={6} fill="#5fb8ff" opacity={1 - p} />); });
    });
  }
  if (mood === "nghi") {
    const bob = 6 * Math.sin(f * 0.15);
    out.push(<text key="q" x={R * 0.9} y={-R * 1.05 + bob} fontSize={80} fontFamily={FONT} fontWeight={900} fill="#ffd23a" stroke={DEN} strokeWidth={4} opacity={xh} transform={`rotate(12 ${R * 0.9} ${-R * 1.05})`}>?</text>);
  }
  if (mood === "tuhao") {
    [[-1.3, -0.9, 0], [1.35, -0.7, 7], [1.1, -1.35, 13], [-1.0, -1.45, 19]].forEach(([x, y, ph], i) => {
      const s = Math.max(0, Math.sin((f + ph) * 0.22));
      out.push(<path key={"t" + i} transform={`translate(${x * R} ${y * R}) scale(${s * xh})`} d="M 0 -18 Q 3 -3 18 0 Q 3 3 0 18 Q -3 3 -18 0 Q -3 -3 0 -18 Z" fill="#ffe14a" stroke="#c99400" strokeWidth={2.5} />);
    });
  }
  if (mood === "cuoi") {
    [0, 1].forEach(i => { const p = ((f * 0.03) + i * 0.5) % 1; out.push(<text key={"h" + i} x={(i ? 1 : -1) * R * (1.0 + p * 0.3)} y={-R * 0.6 - p * 90} fontSize={34} fontFamily={FONT} fontWeight={900} fill="#ff8a00" stroke={DEN} strokeWidth={2} opacity={1 - p} textAnchor="middle">ha ha</text>); });
  }
  return <g>{out}</g>;
}

// ---------- Nhân vật hoàn chỉnh ----------
export function NguoiQue({ ai, kf, noi = [], mieng, y, scale = 1, cam }: {
  ai: Ai; kf: Khung[]; noi?: [number, number][]; mieng?: number; y: number; scale?: number; cam?: "muoi" | "dia";
}) {
  const f = useCurrentFrame();
  const s = trangThai(kf, f);
  const ve = NV[ai];
  const R = ve.R;
  const mo = mieng ?? miengGia(f, noi);
  const dangNoi = mo > 0.02;
  const k = f - s.fMood;
  const seed = ai.length * 7 + ai.charCodeAt(0);

  // dáng tay: chuyển mượt trong 8 frame
  const tPose = eo((f - s.fPose) / 8);
  const lay = (p: Pose) => {
    const d = DANG[p];
    return s.huong === 1 ? { T: d.T, P: d.P } : { T: d.P, P: d.T };
  };
  const a = lay(s.posePrev), b = lay(s.pose);
  const tron = (u: [number, number], v: [number, number]): [number, number] => [u[0] + (v[0] - u[0]) * tPose, u[1] + (v[1] - u[1]) * tPose];
  let T = tron(a.T, b.T), P = tron(a.P, b.P);
  if (s.pose === "vay") { const w = 22 * Math.sin(f * 0.45); if (s.huong === 1) P = [P[0], P[1] + w]; else T = [T[0], T[1] + w]; }
  if (s.pose === "chi" && dangNoi) { const w = 6 * Math.sin(f * 0.7); if (s.huong === 1) P = [P[0] + w, P[1] + w]; else T = [T[0] + w, T[1] + w]; }
  if (s.pose === "camMuoi") { const w = 10 * Math.sin(f * 0.3); if (s.huong === 1) P = [P[0], P[1] + w]; else T = [T[0], T[1] + w]; }
  if (s.pose === "giotay") { const w = 10 * Math.sin(f * 0.5 + seed); T = [T[0] + w, T[1]]; P = [P[0] - w, P[1]]; }
  // khi nói, tay buông đung đưa nhẹ theo lời
  if (dangNoi && s.pose === "buong") { T = [T[0] + 10 * mo, T[1] + 8 * mo]; }

  // chuyển động toàn thân
  let dy = 2.2 * Math.sin((f / 30) * Math.PI * 1.1 + seed); // thở
  let dx = 0, rot = 0, sxK = 1, syK = 1;
  let leg: [number, number] = [-6, 6];
  if (s.dangDi) {
    const w = Math.sin(f * 0.5);
    leg = [-6 + 24 * w, 6 - 24 * w];
    dy -= Math.abs(Math.cos(f * 0.5)) * 8;
  }
  if (dangNoi) { dy -= 3 * mo; rot += 1.5 * Math.sin(f * 0.23 + seed); }
  if (s.mood === "vui") dy -= 4 * Math.abs(Math.sin(f * 0.2));
  if (s.mood === "cuoi") { dy -= 10 * Math.abs(Math.sin(f * 0.6)); rot += 4 * Math.sin(f * 0.3); }
  if (s.mood === "gian") dx += 2.5 * Math.sin(f * 2.1);
  if (s.mood === "khoc") { dy += 2 * Math.sin(f * 1.3); rot += 1.5 * Math.sin(f * 0.9); }
  if (s.mood === "lo") dx += 1.5 * Math.sin(f * 1.7);
  if (s.mood === "soc" && k < 30) {
    // giật mình: co lại → bật lên → rơi xuống, rung người
    const t = k / 30;
    const nhay = Math.sin(Math.min(1, t * 1.4) * Math.PI);
    dy -= 70 * nhay;
    syK = k < 4 ? 1 - 0.12 * (k / 4) : 1 + 0.12 * nhay;
    sxK = 2 - syK;
    dx += 5 * Math.sin(k * 2.5) * (1 - t);
    leg = [-14 - 10 * nhay, 14 + 10 * nhay];
  }
  if (s.mood === "ngacnhien" && k < 12) { syK = 1 + 0.1 * Math.sin((k / 12) * Math.PI); sxK = 2 - syK; }

  const truoc = DANG[s.pose].truoc;
  // muôi của Bà Nhung ở tay phía đang quay mặt tới; khi tay đó chống cằm/chỉ thì chuyển sang tay kia
  const benMuoi = s.pose === "chongcam" || s.pose === "chi" ? -s.huong : s.huong;
  const tayT = <Tay ai={ai} ang={T} ben={-1} f={f} cam={benMuoi === -1 && ai === "banhung" ? "muoi" : ai === "bana" ? "dia" : undefined} />;
  const tayP = <Tay ai={ai} ang={P} ben={1} f={f} cam={benMuoi === 1 && ai === "banhung" ? "muoi" : undefined} />;
  const headY = -162 - R * 0.92;
  const loc = `vien-${ai}`;
  return (
    <g transform={`translate(${s.x + dx} ${y}) scale(${scale})`}>
      <defs>
        {/* viền sticker trắng dày quanh cả nhân vật */}
        <filter id={loc} x="-50%" y="-50%" width="200%" height="200%">
          <feMorphology in="SourceAlpha" operator="dilate" radius={6} result="d" />
          <feFlood floodColor="#ffffff" />
          <feComposite in2="d" operator="in" result="w" />
          <feMerge><feMergeNode in="w" /><feMergeNode in="SourceGraphic" /></feMerge>
        </filter>
      </defs>
      <ellipse cx={0} cy={4} rx={70 * (s.mood === "soc" && k < 30 ? 0.7 : 1)} ry={13} fill="#000" opacity={0.18} />
      <g transform={`translate(0 ${dy}) rotate(${rot} 0 -60) scale(${sxK} ${syK})`} filter={`url(#${loc})`}>
        {!truoc && tayT}{!truoc && tayP}
        <Than ai={ai} leg={leg} />
        <g transform={`translate(0 ${headY})`}>
          <g transform={`scale(${s.huong} 1)`}><TocSau ai={ai} R={R} /></g>
          <circle r={R} fill={DA} stroke={DEN} strokeWidth={NET + 0.5} />
          {ai === "banhung" && <circle cx={-s.huong * R * 0.98} cy={R * 0.28} r={10} fill="none" stroke="#e6b422" strokeWidth={5} />}
          <g transform={`scale(${s.huong} 1)`}><TocTruoc ai={ai} R={R} f={f} /></g>
          <g transform={`translate(${s.huong * R * 0.1} 0)`}>
            <Mat ai={ai} R={R} mood={s.mood} f={f} fMood={s.fMood} mo={mo} nhay={(f + seed * 5) % 96 < 4} />
          </g>
        </g>
        {truoc && tayT}{truoc && tayP}
      </g>
      {/* hiệu ứng nằm ngoài viền trắng, theo đầu nhân vật */}
      <g transform={`translate(0 ${dy + headY * syK})`}>
        <HieuUng mood={s.mood} R={R} f={f} fMood={s.fMood} />
      </g>
    </g>
  );
}
