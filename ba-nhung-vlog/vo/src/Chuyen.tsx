// Dải soát chuyển động: võ sĩ trên nền trơn, xuất nhanh để xem dáng đi, đấm, chạy trước khi dựng cảnh 3D
import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { Fighter, TEO, TUN, sample } from "./vo";
import { G, HI, SC, TEO_T, TUN_T, sceneT } from "./DemoVo";
export const Chuyen: React.FC = () => { const f = useCurrentFrame() / HI, s = sceneT(f), a = sample(TEO_T, s), b = sample(TUN_T, s);
  return <AbsoluteFill style={{ background: "#fbe7c6" }}><svg width={1920} height={1080}><line x1={0} x2={1920} y1={G + 10} y2={G + 10} stroke="#a98" strokeWidth={4} />{Array.from({ length: 20 }, (_, i) => <line key={i} x1={i * 100} x2={i * 100} y1={G + 10} y2={G + 34} stroke="#a98" strokeWidth={4} />)}
    <Fighter look={TEO} p={a.p} x={a.x} y={G} face={1} scale={SC} f={Math.floor(s)} vy={a.vy} /><Fighter look={TUN} p={b.p} x={b.x} y={G} face={-1} scale={SC} f={Math.floor(s)} vy={b.vy} />
    <text x={30} y={60} fontSize={44}>{s.toFixed(1)}</text></svg></AbsoluteFill>; };
