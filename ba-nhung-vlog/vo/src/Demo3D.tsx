// Bản lai: võ sĩ, nét mặt, vệt đòn, chữ manga là 2D (SVG); sân, nhà, thùng, đá, bụi, bóng đổ, ánh sáng là 3D (three.js).
// Mỗi khung = canvas 3D phía sau -> SVG võ sĩ -> canvas 3D phía trước (vật bay ra trước mặt võ sĩ).
import React, { useLayoutEffect, useRef } from "react";
import { AbsoluteFill, Easing, useCurrentFrame } from "remotion";
import { Fighter, Pose, TEO, TUN, fistWorld, joints, sample } from "./vo";
import { Arc, C, Charge, Energy, FONT, G, HIT, HOLD, LAT, Manga, S0, S1, SC, SHAKE, Spark, SpeedLines, Stars, TEO_T, TUN_T, Title, camAt, rnd, sceneT } from "./DemoVo";
import { Bone, Cam3, makeCamera, project, world } from "./world3d";

// góc quay quanh võ sĩ: yaw (vòng ngang), pitch (cao thấp), nối với CAM 2D cũ (tâm, zoom, nghiêng)
type O = [f: number, yaw: number, pitch: number, cut?: boolean, e?: (t: number) => number];
const lin = (t: number) => t, out = Easing.out(Easing.cubic);
const ORB: O[] = [[0, -34, 17], [44, -4, 6], [75, 20, 7, true], [108, 4, 4], [118, -4, 4], [142, 12, 5], [160, 16, 4], [166, 22, -3], [196, 6, -3], [200, -30, 3, true], [249, -8, 2, false, lin], [257, 24, 3, false, lin],
  [HIT, 6, 2, false, out], [HIT + 6, -8, 5], [300, -26, 10], [330, 6, 11], [380, -4, 9], [410, -12, 5], [450, 12, 13]];
function orbAt(f: number) {
  let i = 0; while (i < ORB.length - 1 && ORB[i + 1][0] <= f) i++;
  const a = ORB[i], b = ORB[Math.min(i + 1, ORB.length - 1)]; if (a === b || b[3]) return { yaw: a[1], pitch: a[2] };
  const t = (b[4] ?? Easing.inOut(Easing.sin))((f - a[0]) / (b[0] - a[0])); return { yaw: a[1] + (b[1] - a[1]) * t, pitch: a[2] + (b[2] - a[2]) * t };
}

// khung xương -> khối ẩn để đổ bóng 3D thật
function bonesOf(p: Pose, x: number, face: 1 | -1): Bone[] {
  const J = joints(p), r = (p.rot ?? 0) * Math.PI / 180;
  const w = (q: { x: number; y: number }): [number, number] => { const dx = q.x - J.hip.x, dy = q.y - J.hip.y; return [x + face * (J.hip.x + dx * Math.cos(r) - dy * Math.sin(r)) * SC, G + (J.hip.y + dx * Math.sin(r) + dy * Math.cos(r)) * SC]; };
  const L = (l: { x: number; y: number }[], k: number): Bone[] => [{ a: w(l[0]), b: w(l[1]), r: k }, { a: w(l[1]), b: w(l[2]), r: k * 0.75 }];
  return [{ a: w(J.head), b: w(J.head), r: 64 }, { a: w(J.hip), b: w(J.sh), r: 38 }, ...L(J.aF, 14), ...L(J.aB, 14), ...L(J.lF, 16), ...L(J.lB, 16)];
}

const cvs: React.CSSProperties = { position: "absolute", left: 0, top: 0, width: 1920, height: 1080 };
function View({ s, c, children }: { s: number; c: Cam3; children?: (at: (x: number, y: number) => { x: number; y: number }) => React.ReactNode }) {
  const back = useRef<HTMLCanvasElement>(null), front = useRef<HTMLCanvasElement>(null);
  const si = Math.floor(s + 1e-6), hold = s >= HIT && s < HIT + HOLD ? HIT : s, dark = s >= 200 && s < HIT;
  const teo = sample(TEO_T, hold), tun = sample(TUN_T, hold), cam = makeCamera(c);
  const glow = s >= 206 && s < HIT + 3 ? Math.min(1, (s - 206) / 40) * (0.8 + 0.2 * Math.sin(s * 1.3)) : 0;
  const fist = fistWorld(teo.p, teo.x, G, 1, SC), fistT = fistWorld(tun.p, tun.x, G, -1, SC);
  useLayoutEffect(() => {
    world().render(s, cam, [...bonesOf(teo.p, teo.x, 1), ...bonesOf(tun.p, tun.x, -1)], fist, glow, back.current!.getContext("2d")!, front.current!.getContext("2d")!);
  });
  // tấm bìa 2D luôn quay mặt về máy quay: neo ở chân, to nhỏ theo độ sâu
  const bb = (x: number) => { const q = project(cam, x, G); return `translate(${q.x} ${q.y}) rotate(${c.r}) scale(${q.k}) translate(${-x} ${-G})`; };
  const aura = s >= 212 && s < HIT + 6, night = dark ? "brightness(0.8) saturate(1.1) hue-rotate(-8deg)" : undefined;
  return <AbsoluteFill>
    <canvas ref={back} width={1920} height={1080} style={cvs} />
    <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={cvs}>
      <g transform={bb(teo.x)}>
        <Arc T={TEO_T} s={s} a={125} b={130} face={1} w={26} /><Arc T={TEO_T} s={s} a={137} b={142} face={1} w={26} />
        <Arc T={TEO_T} s={s} a={252} b={HIT} face={1} n={8} w={48} c1="#fffbe0" c2="#ffc21f" />
      </g>
      <g transform={bb(tun.x)}><Arc T={TUN_T} s={s} a={112} b={118} face={-1} c2="#ff8a5a" w={24} /><Arc T={TUN_T} s={s} a={169} b={177} face={-1} foot n={9} w={40} c2="#ff5a4a" /></g>
      <g transform={bb(teo.x)}><g filter={aura ? "url(#aura)" : undefined}><Fighter noShadow look={TEO} p={teo.p} x={teo.x} y={G} face={1} scale={SC} f={si} glow={glow} vy={teo.vy} headLag={teo.vLean} /></g></g>
      <g transform={bb(tun.x)}><g style={{ filter: night }}><Fighter noShadow look={TUN} p={tun.p} x={tun.x} y={G} face={-1} scale={SC} f={si} vy={tun.vy} headLag={tun.vLean}
        hitSquash={s >= HIT && s < HIT + HOLD ? 0.16 : s >= 300 && s < 305 ? 0.18 * (305 - s) / 5 : 0} /></g><Stars f={s} x={tun.x - joints(tun.p).head.x * SC} y={G + (joints(tun.p).head.y - 52) * SC} /></g>
      <g transform={bb(teo.x)}><Energy s={s} x={fist.x} y={fist.y} /><Charge f={s} x={fist.x} y={fist.y} />
        <Spark f={s} x={fist.x + 40} y={fist.y} start={129} /><Spark f={s} x={fist.x + 40} y={fist.y} start={141} /><Spark f={s} x={1340} y={G - 250} start={410} /></g>
      <g transform={bb(1060)}><Spark f={s} x={1060} y={G - 330} start={HIT} big /></g>
      <g transform={bb(tun.x)}><Spark f={s} x={fistT.x - 24} y={fistT.y} start={118} /><Spark f={s} x={1700} y={G - 120} start={300} big /></g>
    </svg>
    <canvas ref={front} width={1920} height={1080} style={cvs} />
    {children?.((x, y) => project(cam, x, y))}
  </AbsoluteFill>;
}

const line = LAT.map(p => p.join(",")).join(" ");
const poly = (edge: number) => `polygon(${edge}px -60px, ${LAT.map(p => `${p[0]}px ${p[1]}px`).join(", ")}, ${edge}px 1140px)`;
function Split({ s }: { s: number }) {
  const t = s - 45, slide = 1 - Easing.out(Easing.exp)(Math.min(1, t / 9)), z = 3.1 + t * 0.012;
  const side = (dx: number, edge: number, c: Cam3, tint: string) => <AbsoluteFill style={{ transform: `translateX(${dx * slide}px)` }}><AbsoluteFill style={{ clipPath: poly(edge) }}><View s={s} c={c} /><AbsoluteFill style={{ background: tint, opacity: 0.16 }} /></AbsoluteFill></AbsoluteFill>;
  return <AbsoluteFill style={{ background: "#1d1a1f" }}>
    {side(-1100, -60, { cx: 770, cy: 560, z, r: -4, yaw: 26 - t * 0.5, pitch: 1 }, "#1f5fd0")}
    {side(1100, 1980, { cx: 1160, cy: 560, z, r: 4, yaw: -26 + t * 0.5, pitch: 1 }, "#d0201f")}
    <svg width={1920} height={1080} style={cvs}><polyline points={line} fill="none" stroke="#1d1a1f" strokeWidth={34} /><polyline points={line} fill="none" stroke="#fff6a8" strokeWidth={16 + 6 * Math.sin(s * 2)} /></svg>
  </AbsoluteFill>;
}

function camera(s: number, fi: number): Cam3 {
  const c = camAt(s), o = orbAt(s); let sx = 1.6 * Math.sin(s * 0.09) + 1.1 * Math.sin(s * 0.23), sy = 1.2 * Math.sin(s * 0.07 + 1);
  for (const [a, n, amp] of SHAKE) if (s >= a && s < a + n) { const k = 1 - (s - a) / n; sx += (rnd(fi) - 0.5) * 2 * amp * k; sy += (rnd(fi + 99) - 0.5) * 2 * amp * k; }
  if (s >= 225 && s < HIT) { const k = (s - 225) / 35 * 7; sx += (rnd(fi) - 0.5) * k; sy += (rnd(fi + 50) - 0.5) * k; }
  return { cx: c.cx - sx / c.z, cy: c.cy - sy / c.z, z: c.z, r: c.r, ...o };
}

function Frame({ f }: { f: number }) {
  const s = sceneT(f), si = Math.floor(s + 1e-6), fi = Math.floor(f + 1e-6), c = camera(s, fi), dark = s >= 200 && s < HIT;
  const cam = makeCamera(c), M: C = { ...c, proj: (x, y) => project(cam, x, y) };
  return <AbsoluteFill>
    {s >= 45 && s < 75 ? <Split s={s} /> : <View s={s} c={c} />}
    <SpeedLines f={fi} on={(s >= 78 && s < 110) || (s >= HIT + 5 && s < 300)} />
    <SpeedLines f={fi} on={(s >= 230 && s < HIT) || si === HIT || si === HIT + 1} radial />
    {dark && <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 55%, transparent ${s >= S0 ? 32 : 46}%, rgba(20,0,30,${s >= S0 ? 0.7 : 0.5}) 100%)` }} />}
    <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={cvs}>
      <Manga s={s} c={M} at={118} dur={9} x={960} y={G - 560} text="CHÁT!" size={92} color="#fff" burst="#5fb8ff" />
      <Manga s={s} c={M} at={129} dur={9} x={1010} y={G - 575} text="BỐP!" size={96} rot={-14} />
      <Manga s={s} c={M} at={141} dur={13} x={1000} y={G - 585} text="BỐP!" size={116} rot={9} color="#ff8a2e" />
      <Manga s={s} c={M} at={173} dur={17} x={690} y={G - 520} text="VÚT!" size={112} rot={-8} color="#fff" burst="#ff5a4a" />
      <Manga s={s} c={M} at={HIT + 3} dur={24} x={1520} y={G - 610} text="BÙM!!" size={170} rot={-9} color="#ff3b3b" burst="#ffe14a" />
      <Manga s={s} c={M} at={301} dur={24} x={1500} y={G - 600} text="RẦM!" size={140} rot={8} color="#ff8a2e" />
      <Manga s={s} c={M} at={411} dur={22} x={1345} y={G - 560} text="BỘP!" size={84} rot={-6} />
    </svg>
    {(si === HIT + 2 || si === HIT + 3) && <AbsoluteFill style={{ background: "#fff", opacity: si === HIT + 2 ? 0.7 : 0.3 }} />}
    <Title f={s} />
  </AbsoluteFill>;
}

export const Demo3D: React.FC = () => {
  const f = useCurrentFrame(), s = sceneT(f), si = Math.floor(s + 1e-6);
  // số mẫu nhoè theo tốc độ: đoạn êm 1–2 mẫu cho nhanh, đoạn mạnh nhiều mẫu
  const N = si >= HIT && si < HIT + HOLD ? 1 : s >= HIT && s < 308 ? 6 : (s >= 75 && s < 200) || s >= 400 && s < 414 ? 4 : s < 45 || (s >= S0 && s < HIT) ? 3 : 2;
  const filter = si === HIT ? "invert(1) grayscale(1) contrast(4)" : si === HIT + 1 ? "grayscale(1) contrast(5)" : "none";
  return <AbsoluteFill style={{ background: "#1d1a1f" }}>
    <svg width={0} height={0} style={{ position: "absolute" }}><defs><filter id="aura" x="-60%" y="-40%" width="220%" height="180%">
      <feMorphology in="SourceAlpha" operator="dilate" radius={9 + 3 * Math.sin(s * 0.9)} result="d" /><feGaussianBlur in="d" stdDeviation={10} result="b" />
      <feFlood floodColor="#ffd21f" /><feComposite in2="b" operator="in" result="g" /><feMerge><feMergeNode in="g" /><feMergeNode in="g" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter></defs></svg>
    <AbsoluteFill style={{ filter }}>{Array.from({ length: N }, (_, i) => <AbsoluteFill key={i} style={{ opacity: 1 / (i + 1) }}><Frame f={f + (i / N) * 0.55} /></AbsoluteFill>)}</AbsoluteFill>
    {f >= S0 && s < S1 && <><div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 96, background: "#000" }} /><div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 96, background: "#000" }} /></>}
    {s < 408 && <div style={{ position: "absolute", left: 28, bottom: 24, fontFamily: FONT, fontWeight: 800, fontSize: 30, color: "#fff", background: "rgba(29,26,31,0.75)", borderRadius: 14, padding: "8px 18px" }}>Nhân vật 2D · Cảnh 3D</div>}
  </AbsoluteFill>;
};
