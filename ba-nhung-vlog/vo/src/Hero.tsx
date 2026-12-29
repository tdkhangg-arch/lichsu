// Nhân vật chính kênh "What If" quốc tế (đã chốt 29/12/2026): đầu của mẫu B (Oddie) + quần áo của mẫu A (Juno).
// Dấu ấn: tròng kính tròn phát sáng khi sức mạnh bật lên, mỗi loại sức mạnh một màu. Quần xắn cao để lộ hai chiếc tất khác màu.
import React from "react";
import { AbsoluteFill } from "remotion";
import { Fighter, Look, Mood, P, Pose } from "./vo";
import { JUNO, ODDIE } from "./Chinh";
export const hero = (lens?: string): Look => ({ ...JUNO, ten: "hero", da: ODDIE.da, ong: 0.72, tat: ["#e63946", "#ffd23f"], sau: ODDIE.sau,
  toc: (R, b) => <>{ODDIE.toc!(R, b)}{lens && [-0.2, 0.44].map(x => <g key={x}><circle cx={R * x} cy={-R * 0.05} r={R * 0.5} fill={lens} opacity={0.35} /><circle cx={R * x} cy={-R * 0.05} r={R * 0.28} fill={lens} /><circle cx={R * x} cy={-R * 0.05} r={R * 0.14} fill="#fff" /><path d={`M ${R * (x - 0.16)} ${-R * 0.12} L ${R * (x - 0.04)} ${-R * 0.24}`} stroke="#fff" strokeWidth={4} strokeLinecap="round" /></g>)}</> });
export const HERO = hero();
const FLY: Pose = { lean: 4, aF: [-18, -8], aB: [168, 176], lF: [10, -10], lB: [-6, -30], mood: "quyet", rot: 62, hd: -46 };
const T = (p: { x: number; y: number; s: number; c?: string; w?: number; children: React.ReactNode }) => <text x={p.x} y={p.y} textAnchor="middle" fontFamily="Inter, Arial" fontWeight={p.w ?? 800} fontSize={p.s} fill={p.c ?? "#1d1a1f"}>{p.children}</text>;
export const HeroSheet: React.FC = () => <AbsoluteFill style={{ background: "#fdf6e6" }}><svg width={1920} height={1080}>
  <defs>{Array.from({ length: 10 }, (_, i) => <clipPath key={i} id={"h" + i}><circle r={92} /></clipPath>)}</defs>
  <rect width={560} height={1080} fill="#bfe9e4" /><ellipse cx={262} cy={980} rx={150} ry={22} fill="#0002" />
  <Fighter noShadow look={HERO} p={{ ...P.dung, aF: [-10, 14], aB: [16, 24], mood: "lanh" }} x={250} y={975} face={1} scale={2.65} f={10} />
  {([["lanh", "calm"], ["cuoi", "happy"], ["quyet", "focused"], ["gian", "angry"], ["soc", "shocked"], ["dau", "hurt"]] as [Mood, string][]).map(([m, n], i) => <g key={m}><g transform={`translate(${690 + i * 218} 150)`}><circle r={92} fill={["#ffe3a8", "#ffd0c2", "#cfe0ff", "#ffb9b0", "#d9ccff", "#d5efc9"][i]} /><g clipPath={`url(#h${i})`}><Fighter noShadow look={HERO} p={{ ...P.dung, mood: m, hd: 0 }} x={-4} y={425} face={1} scale={1.72} f={10} /></g><circle r={92} fill="none" stroke="#1d1a1f" strokeWidth={5} /></g><T x={690 + i * 218} y={282} s={28}>{n}</T></g>)}
  {([[{ ...P.chay1 }, "run"], [P.dam, "punch"], [P.daXoay, "kick"], [{ ...P.nguaNe }, "dodge"], [{ ...P.ngoi, mood: "dau" }, "down"]] as [Pose, string][]).map(([p, n], i) => <g key={n}><ellipse cx={690 + i * 262} cy={642} rx={84} ry={11} fill="#0002" /><Fighter noShadow look={HERO} p={p} x={(i ? 672 : 690) + i * 262} y={640} face={1} scale={1} f={10} /><T x={690 + i * 262} y={696} s={28}>{n}</T></g>)}
  <rect x={600} y={728} width={1284} height={320} rx={28} fill="#241a45" />
  {([["#4cc9ff", "FLIGHT", FLY], ["#ffc21f", "STRENGTH", P.dam], ["#c77dff", "TIME", { ...P.thuTay, mood: "quyet" }], ["#5dffa0", "SHADOW", { ...P.thuThap, mood: "gian" }]] as [string, string, Pose][]).map(([c, n, p], i) => <g key={n}><circle cx={770 + i * 318} cy={866} r={118} fill={c} opacity={0.16} /><Fighter noShadow look={hero(c)} p={p} x={(i ? 750 : 742) + i * 318} y={i ? 986 : 950} face={1} scale={0.78} f={10} /><T x={770 + i * 318} y={1030} s={28} c={c} w={900}>{n}</T></g>)}
</svg></AbsoluteFill>;
