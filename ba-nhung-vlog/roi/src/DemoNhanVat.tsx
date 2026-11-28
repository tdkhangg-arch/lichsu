// Demo ~29 giây: Đấu Trường Tranh Biện bằng con rối người que (không dùng clip AI).
// Nền sân làng vẽ bằng SVG; trên máy chủ kênh thay bằng ảnh nền MUSE `dt2/nen/san.png`.
import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { NguoiQue, Khung } from "./roi";

export const FPS = 30;
export const TOTAL = 880;
const FONT = "Inter, 'Be Vietnam Pro', Arial, sans-serif";
const SAN = 935; // chân nhân vật hàng trước
const SAU = 762; // chân khán giả hàng sau

// Lời thoại: [từ frame, tới frame, ai nói, câu]
const LOI: [number, number, string, string][] = [
  [15, 95, "Bà Nhung", "Chào cả xóm! Hôm nay bà làm trọng tài nhé!"],
  [108, 200, "Tèo", "Nhà em nuôi con gà to nhất xóm!"],
  [218, 318, "Tũn", "Xạo! Gà nhà anh chỉ to bằng con vịt thôi!"],
  [338, 378, "Tèo", "HẢ?!"],
  [412, 508, "Bà Nhung", "Hừm... thế bằng chứng đâu?"],
  [528, 628, "Tũn", "Ơ... con gà... nó chạy mất rồi bà ạ!"],
  [648, 700, "Tèo", "Ha ha ha!"],
  [728, 850, "Bà Nhung", "Hòa nhé! Hai đứa đi tìm gà về đây cho bà!"],
];
const MAU: Record<string, string> = { "Bà Nhung": "#e0457b", Tèo: "#2f7fe0", Tũn: "#e8343b" };
const noiCua = (ten: string) => LOI.filter(l => l[2] === ten).map(l => [l[0], l[1]] as [number, number]);

// Nhãn cho người duyệt: đang thử cảm xúc / hiệu ứng gì
const NHAN: [number, string][] = [
  [0, "Đi vào + vẫy tay + nhép miệng"],
  [100, "Tự hào: lấp lánh, chống nạnh"],
  [210, "Giận: mặt đỏ, dấu giận, chỉ tay"],
  [252, "Ngại: toát mồ hôi, má đỏ"],
  [330, "Sốc: trố mắt, giật mình, vạch sốc"],
  [400, "Suy nghĩ: dấu hỏi, tay chống cằm"],
  [520, "Lo: ôm đầu, mồ hôi, run"],
  [640, "Cười lớn / Khóc: nước mắt"],
  [720, "Bà Nhung cầm muôi, cả xóm vui"],
];

const KF: Record<string, Khung[]> = {
  banhung: [
    { f: 0, x: -160, mood: "vui", pose: "vay", huong: 1 },
    { f: 0, x: 960, di: 75 },
    { f: 100, pose: "buong", mood: "binh", huong: -1 },
    { f: 214, huong: 1 },
    { f: 330, mood: "ngacnhien", huong: -1 },
    { f: 400, mood: "nghi", pose: "chongcam", huong: 1 },
    { f: 520, mood: "binh", pose: "buong" },
    { f: 640, mood: "cuoi" },
    { f: 720, mood: "vui", pose: "camMuoi", huong: 1 },
  ],
  teo: [
    { f: 0, x: 520, mood: "binh", pose: "khoanhtay", huong: 1 },
    { f: 100, mood: "tuhao", pose: "chongnanh" },
    { f: 252, mood: "ngai", pose: "buong" },
    { f: 330, mood: "soc", pose: "giotay" },
    { f: 400, mood: "binh", pose: "khoanhtay" },
    { f: 640, mood: "cuoi", pose: "chongnanh" },
    { f: 790, mood: "vui", pose: "giotay" },
  ],
  tun: [
    { f: 0, x: 1400, mood: "binh", pose: "chongnanh", huong: -1 },
    { f: 210, mood: "gian", pose: "chi" },
    { f: 330, mood: "vui", pose: "chongnanh" },
    { f: 400, mood: "binh", pose: "buong" },
    { f: 520, mood: "lo", pose: "omdau" },
    { f: 660, mood: "khoc", pose: "buong" },
    { f: 790, mood: "vui", pose: "giotay" },
  ],
  mit: [
    { f: 0, x: 250, mood: "vui", pose: "buong", huong: 1 },
    { f: 336, mood: "ngacnhien", pose: "omdau" },
    { f: 420, mood: "binh", pose: "buong" },
    { f: 646, mood: "cuoi", pose: "chongnanh" },
    { f: 796, mood: "vui", pose: "giotay" },
  ],
  buoi: [
    { f: 0, x: 410, mood: "binh", pose: "khoanhtay", huong: 1 },
    { f: 340, mood: "soc", pose: "buong" },
    { f: 420, mood: "nghi", pose: "chongcam" },
    { f: 650, mood: "ngacnhien", pose: "buong" },
    { f: 794, mood: "vui", pose: "vay" },
  ],
  bana: [
    { f: 0, x: 1640, mood: "binh", pose: "buong", huong: -1 },
    { f: 230, mood: "nghi", pose: "chongcam" },
    { f: 340, mood: "ngacnhien", pose: "buong" },
    { f: 642, mood: "cuoi", pose: "buong" },
    { f: 800, mood: "vui", pose: "giotay" },
  ],
};

function Nen() {
  const f = useCurrentFrame();
  const may = (x0: number, y: number, k: number, v: number) => {
    const x = ((x0 + f * v) % 2300) - 200;
    return <g transform={`translate(${x} ${y}) scale(${k})`} fill="#fff">
      <circle cx={0} cy={0} r={40} /><circle cx={45} cy={-18} r={52} /><circle cx={100} cy={0} r={42} /><rect x={0} y={0} width={100} height={40} />
    </g>;
  };
  return (
    <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{ position: "absolute" }}>
      <defs>
        <linearGradient id="troi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#63c6ff" /><stop offset="1" stopColor="#c9efff" /></linearGradient>
        <linearGradient id="san" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#f2c68a" /><stop offset="1" stopColor="#e7a964" /></linearGradient>
      </defs>
      <rect width={1920} height={720} fill="url(#troi)" />
      <circle cx={1700} cy={140} r={70} fill="#ffe45c" />
      <circle cx={1700} cy={140} r={95} fill="#ffe45c" opacity={0.25 + 0.08 * Math.sin(f * 0.1)} />
      {may(100, 150, 1, 0.5)}{may(900, 100, 0.8, 0.35)}{may(1500, 220, 0.7, 0.6)}
      {/* cây xa */}
      {[[60, 560, 120], [230, 520, 140], [1760, 540, 130], [1900, 580, 110], [1580, 590, 90]].map(([x, y, r], i) => (
        <g key={i}><rect x={x - 12} y={y} width={24} height={160} fill="#8a5a2b" /><circle cx={x} cy={y} r={r} fill={i % 2 ? "#4fbf4a" : "#3aa845"} /><circle cx={x - r * 0.4} cy={y - r * 0.3} r={r * 0.5} fill="#6fd86a" /></g>
      ))}
      {/* nhà tường vàng mái ngói */}
      <rect x={520} y={420} width={880} height={300} fill="#ffd970" stroke="#1d1a1f" strokeWidth={5} />
      <path d="M 470 430 L 640 300 L 1280 300 L 1450 430 Z" fill="#d1553a" stroke="#1d1a1f" strokeWidth={5} strokeLinejoin="round" />
      {Array.from({ length: 13 }, (_, i) => <line key={i} x1={560 + i * 66} y1={420} x2={650 + i * 50} y2={308} stroke="#a83b25" strokeWidth={4} />)}
      <rect x={880} y={530} width={160} height={190} rx={8} fill="#8a4f24" stroke="#1d1a1f" strokeWidth={5} />
      <circle cx={1016} cy={630} r={7} fill="#ffd23a" />
      {[620, 1150].map(x => <g key={x}><rect x={x} y={500} width={150} height={110} fill="#7fd0ff" stroke="#1d1a1f" strokeWidth={5} /><line x1={x + 75} y1={500} x2={x + 75} y2={610} stroke="#1d1a1f" strokeWidth={4} /><line x1={x} y1={555} x2={x + 150} y2={555} stroke="#1d1a1f" strokeWidth={4} /></g>)}
      {/* băng rôn */}
      <g transform={`rotate(${1.2 * Math.sin(f * 0.07)} 960 360)`}>
        <rect x={700} y={330} width={520} height={74} rx={14} fill="#e8343b" stroke="#1d1a1f" strokeWidth={5} />
        <text x={960} y={380} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={40} fill="#fff">ĐẤU TRƯỜNG TRANH BIỆN</text>
      </g>
      {/* hàng rào tre */}
      {Array.from({ length: 30 }, (_, i) => i * 68).filter(x => x < 500 || x > 1420).map(x => <rect key={x} x={x} y={600} width={22} height={124} rx={6} fill="#c9a24a" stroke="#1d1a1f" strokeWidth={3} />)}
      <rect x={0} y={630} width={500} height={14} fill="#b08a36" /><rect x={1420} y={630} width={500} height={14} fill="#b08a36" />
      {/* sân gạch */}
      <rect y={720} width={1920} height={360} fill="url(#san)" />
      {Array.from({ length: 8 }, (_, i) => <line key={"h" + i} x1={0} y1={720 + i * i * 7 + i * 12} x2={1920} y2={720 + i * i * 7 + i * 12} stroke="#d0904d" strokeWidth={3} />)}
      {Array.from({ length: 21 }, (_, i) => <line key={"v" + i} x1={960 + (i - 10) * 70} y1={720} x2={960 + (i - 10) * 210} y2={1080} stroke="#d0904d" strokeWidth={3} />)}
      {/* ghế nhựa đỏ của trọng tài */}
      <g transform="translate(1080 900)">
        <rect x={-50} y={-70} width={100} height={18} rx={6} fill="#ff4a4a" stroke="#1d1a1f" strokeWidth={4} />
        <path d="M -44 -52 L -54 0 M 44 -52 L 54 0 M -30 -52 L -36 0 M 30 -52 L 36 0" stroke="#ff4a4a" strokeWidth={10} strokeLinecap="round" />
      </g>
    </svg>
  );
}

function PhuDe() {
  const f = useCurrentFrame();
  const l = LOI.find(x => f >= x[0] - 4 && f <= x[1] + 10);
  if (!l) return null;
  const vao = interpolate(f, [l[0] - 4, l[0] + 2], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: 0, right: 0, bottom: 22, display: "flex", justifyContent: "center", opacity: vao, transform: `translateY(${(1 - vao) * 20}px)` }}>
      <div style={{ background: "#fff", border: "5px solid #1d1a1f", borderRadius: 26, padding: "12px 30px", fontFamily: FONT, fontSize: 40, fontWeight: 800, color: "#1d1a1f", boxShadow: "0 6px 0 #1d1a1f" }}>
        <span style={{ color: MAU[l[2]], fontWeight: 900 }}>{l[2]}: </span>{l[3]}
      </div>
    </div>
  );
}

function Nhan() {
  const f = useCurrentFrame();
  const cur = [...NHAN].reverse().find(n => f >= n[0])!;
  const vao = interpolate(f - cur[0], [0, 8], [0, 1], { extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: 30, top: 28, fontFamily: FONT, fontSize: 30, fontWeight: 800, color: "#fff", background: "#1d1a1fcc", borderRadius: 16, padding: "10px 20px", opacity: vao }}>
      Thử con rối · {cur[1]}
    </div>
  );
}

export const DemoNhanVat: React.FC = () => {
  const f = useCurrentFrame();
  // camera: trôi chậm + đẩy vào khi Tèo sốc
  const zoom = 1.02 + 0.03 * (f / TOTAL) + 0.1 * Math.max(0, Math.sin(Math.min(1, Math.max(0, (f - 330) / 60)) * Math.PI));
  const tx = interpolate(f, [330, 360, 390], [0, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) * 140;
  const rung = f >= 330 && f < 345 ? 6 * Math.sin(f * 3) : 0;
  return (
    <AbsoluteFill style={{ background: "#c9efff" }}>
      <AbsoluteFill style={{ transform: `scale(${zoom}) translate(${tx + rung}px, ${rung * 0.5}px)`, transformOrigin: "50% 75%" }}>
        <Nen />
        <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{ position: "absolute" }}>
          {/* khán giả hàng sau (nhỏ hơn = xa hơn) */}
          <NguoiQue ai="mit" kf={KF.mit} y={SAU} scale={0.72} />
          <NguoiQue ai="buoi" kf={KF.buoi} y={SAU + 6} scale={0.72} />
          <NguoiQue ai="bana" kf={KF.bana} y={SAU} scale={0.72} />
          {/* hàng trước */}
          <NguoiQue ai="teo" kf={KF.teo} noi={noiCua("Tèo")} y={SAN} scale={1.08} />
          <NguoiQue ai="tun" kf={KF.tun} noi={noiCua("Tũn")} y={SAN} scale={1.08} />
          <NguoiQue ai="banhung" kf={KF.banhung} noi={noiCua("Bà Nhung")} y={SAN - 10} scale={1.12} />
        </svg>
      </AbsoluteFill>
      <Nhan />
      <PhuDe />
    </AbsoluteFill>
  );
};
