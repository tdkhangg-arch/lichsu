// Bảng mẫu nhân vật: soát tỉ lệ cơ thể, quần áo ở nhiều tư thế
import React from "react";
import { AbsoluteFill } from "remotion";
import { Fighter, P, TEO, TUN } from "./vo";
const POSES = ["dung", "thu", "dam", "daXoay", "chay1", "ngoi"];
export const Mau: React.FC = () => <AbsoluteFill style={{ background: "#fbe7c6" }}><svg width={1920} height={1080}>
  {[TEO, TUN].map((l, r) => POSES.map((k, i) => <Fighter key={k + r} look={l} p={P[k]} x={170 + i * 315} y={490 + r * 540} face={1} scale={1.45} f={10} />))}
</svg></AbsoluteFill>;
