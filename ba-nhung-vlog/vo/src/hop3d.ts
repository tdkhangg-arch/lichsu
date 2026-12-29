// Phố phép thuật phá huỷ được cho phim "The Shadow". Mọi vật là hàm của thời gian cảnh s (không trạng thái) nên hư hại giữ nguyên đến hết trận.
// 5 toà nhà xếp theo trục x, mỗi toà bị phá theo kiểu một chiêu: lửa, băng, trọng lực, chỉ, tia nắng.
import * as THREE from "three";
import { Bone, H, W, inkM, hull, rnd, toon } from "./world3d";
import { V3 } from "./sky3d";
const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a: number, b: number, t: number) => a + (b - a) * t, sm = (t: number) => { t = clamp(t); return t * t * (3 - 2 * t); };
export const T = { fire: 34, roof: 104, iceGo: 154, iceHit: 180, iceBoom: 212, grav: 284, gravEnd: 322, cut1: 398, cut2: 408, slide: 412, slab: 442, sun: 520, sunEnd: 556, land: 592, slam: 616 };
export const XS = [-3800, -1900, 0, 1900, 3800], BZ = -760, U = 130, NX = 7, NY = 12, NZ = 3, BW = NX * U, BH = NY * U, BD = NZ * U;
export const SUNP = (t: number): [number, number] => [lerp(-330, 300, t), lerp(330, 1130, t)];                     // tâm lỗ thủng tia nắng chạy trên mặt nhà (x tương đối, cao)
export const CUTS: [number, number][] = [[620, 0.42], [1010, -0.34]];                                              // hai nhát chỉ: y = b + m*x (x tương đối)
// hố trên mặt đất: [x, z, bán kính, sâu, bắt đầu, số frame lún]
export const PITS: [number, number, number, number, number, number][] = [[-3420, -330, 260, 60, 100, 3], [-150, 0, 620, 170, T.grav, 34], [4180, 0, 340, 90, T.land, 3], [4020, 0, 560, 120, T.slam, 4]];
export function dent(x: number, z: number, s: number) { let y = 0; for (const [a, b, R, d, t0, n] of PITS) { const k = clamp((s - t0) / n); if (k <= 0) continue; const r = Math.hypot(x - a, z - b) / R; if (r < 1.6) y += k * d * (r < 1 ? -((1 - r * r) ** 1.4) : 0.32 * Math.sin((r - 1) / 0.6 * Math.PI)); } return y; }
const G = 1900;
/** vật rơi có nảy nhẹ: t giây kể từ lúc bắn, h0 độ cao đầu, trả độ cao, hệ số dịch ngang, tiến độ xoay */
function ball(t: number, h0: number, vy: number, rest: number) { const a = Math.max(1, h0 - rest), T1 = (vy + Math.sqrt(vy * vy + 2 * G * a)) / G, vb = Math.min(330, G * T1 * 0.22), T2 = 2 * vb / G; if (t <= 0) return { h: h0, q: 0, e: 0 };
  return { h: t < T1 ? h0 + vy * t - G * t * t / 2 : t < T1 + T2 ? rest + vb * (t - T1) - G * (t - T1) ** 2 / 2 : rest, q: Math.min(t, T1) + 0.4 * clamp(t - T1, 0, T2), e: 1 - (1 - clamp(t / (T1 + T2))) ** 1.6 }; }
const WALL = ["#e9b98a", "#b9c6e6", "#cfa9cf", "#eec0a0", "#f2dfb2"], ROOF = ["#5a4a8a", "#3f6aa8", "#6a3f86", "#a8404a", "#c98a2a"];
const box1 = new THREE.BoxGeometry(1, 1, 1), M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), Vp = new THREE.Vector3(), Vs = new THREE.Vector3(), Cc = new THREE.Color(), Cd = new THREE.Color();
type St = { x: number; y: number; z: number; rx: number; ry: number; rz: number; sx: number; sy: number; sz: number; c: THREE.Color; win: number; g: number };
export class Hop {
  r: THREE.WebGLRenderer; scene = new THREE.Scene(); sun = new THREE.DirectionalLight(0xfff0d0, 2.4); hemi = new THREE.HemisphereLight(0xffe2c4, 0x9a86a8, 1.5); glow = new THREE.PointLight(0xffffff, 0, 2600, 0);
  upd: ((s: number) => void)[] = []; bones: THREE.Mesh[] = []; gm = (toon("#fff") as THREE.MeshToonMaterial).gradientMap;
  constructor() {
    this.r = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); this.r.setPixelRatio(1); this.r.setSize(W, H, false); this.r.setClearColor(0, 0);
    this.r.shadowMap.enabled = true; this.r.shadowMap.type = THREE.PCFShadowMap; this.r.shadowMap.autoUpdate = false;
    this.sun.castShadow = true; this.sun.shadow.mapSize.set(2048, 2048); this.sun.shadow.bias = -0.0006; this.sun.shadow.normalBias = 4;
    const c = this.sun.shadow.camera; c.left = -2100; c.right = 2100; c.top = 2100; c.bottom = -1300; c.near = 100; c.far = 7000;
    for (const l of [this.sun, this.hemi, this.glow]) l.layers.enableAll(); this.scene.add(this.sun, this.sun.target, this.hemi, this.glow); this.scene.fog = new THREE.Fog(0xffc890, 2600, 12000);
    this.ground(); this.city(); this.blocks(); this.solid(); this.crystals(); this.props(); this.cracks();
    const cap = new THREE.CapsuleGeometry(1, 1, 3, 8), gh = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false }); for (let i = 0; i < 24; i++) { const m = new THREE.Mesh(cap, gh); m.castShadow = true; this.bones.push(m); this.scene.add(m); }
  }
  inst(g: THREE.BufferGeometry, n: number, mat: THREE.Material, front = true, shadow = true) { const m = new THREE.InstancedMesh(g, mat, n); m.frustumCulled = false; m.castShadow = m.receiveShadow = shadow; if (front) m.layers.enable(1); this.scene.add(m); return m; }
  solidMesh(g: THREE.BufferGeometry, color: string, ink = 5, front = false) { const m = new THREE.Mesh(g, toon(color)); m.castShadow = m.receiveShadow = true; if (ink) { const o = new THREE.Mesh(hull(g, ink), inkM); m.add(o); if (front) o.layers.enable(1); } if (front) m.layers.enable(1); return m; }
  ground() {
    const cv = document.createElement("canvas"); cv.width = cv.height = 512; const g = cv.getContext("2d")!; g.fillStyle = "#a58fae"; g.fillRect(0, 0, 512, 512);
    for (let j = 0; j < 8; j++) for (let i = -1; i < 6; i++) { const x = i * 102 + (j % 2) * 51, y = j * 64; g.fillStyle = ["#d9c7cf", "#cfbccb", "#e2d1d3", "#c7b3c6"][Math.floor(rnd(((i + 6) % 5) * 8 + j) * 4)]; g.beginPath(); (g as any).roundRect(x + 4, y + 4, 94, 56, 14); g.fill(); }
    const tx = new THREE.CanvasTexture(cv); tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(26, 7); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
    const geo = new THREE.PlaneGeometry(13000, 3400, 230, 60); geo.rotateX(-Math.PI / 2); geo.translate(0, 0, 0); const p = geo.attributes.position, N = p.count, col = new Float32Array(N * 3); geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
    const m = new THREE.Mesh(geo, new THREE.MeshToonMaterial({ map: tx, gradientMap: this.gm, vertexColors: true })); m.receiveShadow = true; this.scene.add(m);
    const far = new THREE.Mesh(new THREE.PlaneGeometry(60000, 40000), toon("#9a88a6")); far.rotation.x = -Math.PI / 2; far.position.set(0, -240, -8000); this.scene.add(far);
    const xs = Float32Array.from({ length: N }, (_, i) => p.getX(i)), zs = Float32Array.from({ length: N }, (_, i) => p.getZ(i)); let last = NaN;
    this.upd.push(s => { if (s === last) return; last = s; for (let i = 0; i < N; i++) { const x = xs[i], z = zs[i]; p.setY(i, dent(x, z, s)); let r = 1, gg = 1, b = 1; const jit = 90 * rnd(i);
        const f = clamp((s - T.fire - 4) / 40) * sm((1150 - Math.hypot(x - XS[0], (z + 200) * 1.2) - jit) / 260) * 0.72; r *= 1 - f * 0.82; gg *= 1 - f * 0.9; b *= 1 - f * 0.86;          // sém đen
        const fr = clamp((s - T.iceGo) / 26), ic = sm((lerp(-200, 1500, fr) - Math.hypot(x - (XS[1] + 560), z * 1.1) - jit * 1.6) / 120); r = lerp(r, 0.80, ic); gg = lerp(gg, 1.12, ic); b = lerp(b, 1.3, ic);   // phủ băng
        const su = clamp((s - T.sun) / 36) * sm((420 - Math.hypot(x - XS[4] - 100, (z + 420) * 1.6) - jit) / 200) * 0.7; r *= 1 - su * 0.5; gg *= 1 - su * 0.75; b *= 1 - su * 0.9;
        const pit = clamp(-dent(x, z, s) / 120) * 0.45; r *= 1 - pit; gg *= 1 - pit; b *= 1 - pit * 0.8; col[i * 3] = r; col[i * 3 + 1] = gg; col[i * 3 + 2] = b; } p.needsUpdate = true; geo.attributes.color.needsUpdate = true; geo.computeVertexNormals(); });
  }
  city() {
    const cells: [number, number, number, number, number][] = []; for (let row = 0; row < 5; row++) for (let i = -18; i <= 18; i++) { const k = i * 17 + row * 131 + 900; cells.push([i * 620 + (row % 2) * 310 + (rnd(k) - 0.5) * 120, -1850 - row * 820, 330 + rnd(k + 1) * 190, 700 + rnd(k + 2) * 900 + row * 190, k]); }
    const n = cells.length, wall = this.inst(box1, n, new THREE.MeshToonMaterial({ gradientMap: this.gm }), false), ink = this.inst(box1, n, inkM, false, false), cone = new THREE.ConeGeometry(0.78, 1, 4); cone.rotateY(Math.PI / 4);
    const roof = this.inst(cone, n, new THREE.MeshToonMaterial({ gradientMap: this.gm }), false), rink = this.inst(cone, n, inkM, false, false), win = this.inst(box1, n * 8, new THREE.MeshBasicMaterial({ color: "#ffe9a8" }), false, false);
    cells.forEach(([x, z, w, h, k], i) => { M4.makeScale(w, h, w); M4.setPosition(x, h / 2 - 40, z); wall.setMatrixAt(i, M4); wall.setColorAt(i, Cc.set(["#c9a9c9", "#d9b6b0", "#b6b4dc", "#e0c4a8", "#c2c6d8"][Math.floor(rnd(k + 3) * 5)])); M4.makeScale(w + 22, h + 22, w + 22); M4.setPosition(x, h / 2 - 40, z); ink.setMatrixAt(i, M4);
      const rh = 260 + rnd(k + 5) * 330; M4.makeScale(w * 1.04, rh, w * 1.04); M4.setPosition(x, h - 40 + rh / 2, z); roof.setMatrixAt(i, M4); roof.setColorAt(i, Cc.set(["#5a4a8a", "#4a5f9a", "#7a4a86", "#a8566a"][Math.floor(rnd(k + 4) * 4)])); M4.makeScale(w * 1.04 + 36, rh + 40, w * 1.04 + 36); M4.setPosition(x, h - 40 + rh / 2, z); rink.setMatrixAt(i, M4);
      for (let q = 0; q < 8; q++) { const on = rnd(k * 3 + q) > 0.35; M4.makeScale(on ? 44 : 0.01, 74, 6); M4.setPosition(x + (q % 2 ? 1 : -1) * w * 0.22, h - 160 - Math.floor(q / 2) * 190, z + w / 2 + 3); win.setMatrixAt(i * 8 + q, M4); } });
  }
  /** gạch của 5 toà nhà: mỗi viên biết mình bị phá thế nào */
  state(b: number, i: number, j: number, k: number, s: number): St | null {
    const id = b * 1000 + i * 97 + j * 13 + k * 5, r = (n: number) => rnd(id + n * 31.7), x0 = XS[b] + (i - (NX - 1) / 2) * U, y0 = (j + 0.5) * U, z0 = BZ + (k - (NZ - 1) / 2) * U, o: St = { x: x0, y: y0, z: z0, rx: 0, ry: 0, rz: 0, sx: U, sy: U, sz: U, c: new THREE.Color(WALL[b]), win: k === NZ - 1 && i % 2 === 1 && j % 2 === 1 ? 1 : 0, g: 0 };
    if ((j % 4 === 0) || i === 0 || i === NX - 1) o.c.multiplyScalar(0.9);
    const fly = (t: number, vx: number, vy: number, vz: number, rest: number, spin = 5) => { const q = ball(t, o.y, vy, rest); o.x += vx * q.q; o.z += vz * q.q; const d = dent(o.x, o.z, s); o.y = q.h + (q.e > 0.98 ? d : 0); o.rx = (r(41) - 0.5) * spin * q.e; o.ry = (r(42) - 0.5) * spin * q.e; o.rz = (r(43) - 0.5) * spin * q.e; if (t > 0) o.win = 0; };
    if (b === 0) {                                                                                  // LỬA: cháy sém rồi mái và tầng trên đổ sập xuống lòng nhà
      const heat = clamp((s - T.fire - 3 - Math.hypot(i - 3, (j - 4) * 0.6) * 5 - r(1) * 8) / 26); Cd.set("#2e2228"); o.c.lerp(Cd, heat * (0.78 + 0.2 * r(2))); o.g = heat > 0.05 && heat < 0.9 ? 0.5 : 0; if (heat > 0.4) o.win *= 2;
      const keep = 3 + Math.floor(r(i * 0 + 3) * 2) + (i === 0 || i === NX - 1 ? 3 : i === 1 ? 1 : 0); if (j >= keep) { const t = (s - T.roof - (NY - j) * 0.7 - r(4) * 5) / 30, out = r(5) > 0.6; fly(t, (r(6) - 0.5) * (out ? 700 : 260), 30, out ? 260 + r(7) * 520 : (r(8) - 0.5) * 120, U * (out ? 0.4 : 0.5 + r(9) * 3.0)); } }
    if (b === 1) {                                                                                  // BĂNG: phủ trắng từ chân lên, tới lúc nổ thì vỡ vụn
      const f = clamp((s - T.iceGo - 10 - j * 1.7 - r(1) * 4) / 9); Cd.set(r(2) > 0.5 ? "#cbecff" : "#ddf4ff"); o.c.lerp(Cd, f * 0.92); if (f > 0.6) o.win = 0;
      if (j >= 4 + Math.floor(3 * Math.abs(Math.sin(i * 1.7 + k)) + r(3) * 1.5)) { const t = (s - T.iceBoom - r(4) * 4 - (NY - j) * 0.25) / 30; fly(t, (x0 - XS[1]) * 1.9 * r(5) + (r(6) - 0.5) * 500, 260 + r(7) * 900, -160 + r(8) * 640, U * (0.35 + 0.2 * r(9)), 8); if (t > 0) { const q = 0.35 + 0.5 * r(10); o.sx *= q; o.sy *= 0.6 + 0.5 * r(11); o.sz *= q; } } }
    if (b === 2) {                                                                                  // TRỌNG LỰC: từng tầng bị ép dẹp, gạch rìa rơi thẳng xuống như chì
      const q = sm((s - T.grav - 4 - (NY - j) * 0.8) / 26), sq = lerp(1, 0.3 + 0.1 * r(1), q); let y = 0; for (let n = 0; n < j; n++) y += U * lerp(1, 0.35, sm((s - T.grav - 4 - (NY - n) * 0.8) / 26));
      o.sy = U * sq; o.y = y + o.sy / 2; o.x = XS[2] + (x0 - XS[2]) * (1 + 0.24 * q) + (r(2) - 0.5) * 46 * q; o.z += (r(3) - 0.3) * 60 * q; o.rz = (r(4) - 0.5) * 0.32 * q; o.rx = (r(5) - 0.5) * 0.2 * q; if (q > 0.25) o.win = 0; o.c.multiplyScalar(1 - 0.22 * q * r(6));
      if ((i === 0 || i === NX - 1 || k === NZ - 1) && r(7) > 0.62 && j > 1) { const t = (s - T.grav - 6 - r(8) * 16) / 13; fly(t, (r(9) - 0.5) * 120 + (i === 0 ? -90 : i === NX - 1 ? 90 : 0), -200, k === NZ - 1 ? 150 + 160 * r(10) : 0, U * 0.3); } }
    if (b === 3) {                                                                                  // CHỈ: hai nhát chém gọn, phần trên trượt theo vết cắt rồi bị đấm vỡ
      const rx = x0 - XS[3], up = y0 > CUTS[1][0] + CUTS[1][1] * rx, mid = !up && y0 > CUTS[0][0] + CUTS[0][1] * rx; const R = up ? slabAt(Math.min(s, T.slab)) : mid ? midAt(s) : null;
      if (R) { const p = R(rx, y0); o.x = XS[3] + p[0]; o.y = p[1]; o.rz = p[2]; o.z += up ? slabZ(Math.min(s, T.slab)) : 0; } o.win = o.win && Math.abs(y0 - CUTS[1][0] - CUTS[1][1] * rx) > 90 && Math.abs(y0 - CUTS[0][0] - CUTS[0][1] * rx) > 90 ? 1 : 0;
      if (!up || s < T.slab) return o.win ? { ...o, sx: 0.01 } : null;                                // còn nguyên khối thì vẽ bằng khối đặc, ở đây chỉ giữ cửa sổ
      const t = (s - T.slab - r(1) * 2) / 30, rz = o.rz; fly(t, (o.x - XS[3] - 320) * 1.5 + (r(2) - 0.55) * 620, 200 + r(3) * 900, (r(4) - 0.55) * 760, U * 0.36, 8); o.rz += rz; o.sx *= 0.5 + 0.5 * r(12); o.sy *= 0.5 + 0.5 * r(13); o.sz *= 0.5 + 0.5 * r(14); }
    if (b === 4) {                                                                                  // TIA NẮNG: khoét thủng, mép lỗ cháy đỏ rồi nguội thành than
      let at = 1e9, d0 = 1e9; for (let n = 0; n <= 14; n++) { const c = SUNP(n / 14), d = Math.hypot(x0 - XS[4] - c[0], y0 - c[1]); if (d < 185 + 30 * r(1)) at = Math.min(at, T.sun + n / 14 * (T.sunEnd - T.sun)); if (d < d0) d0 = d; }
      if (at < 1e8 && s > at) { const t = (s - at) / 30; o.x += (r(2) - 0.3) * 500 * t; o.y += (r(3) - 0.3) * 300 * t - 400 * t * t; o.z -= (900 + 900 * r(4)) * t; const q = Math.max(0.01, 1 - t * 1.3); o.sx *= q; o.sy *= q; o.sz *= q; o.rx = t * 6; o.c.set("#ffb02e"); o.g = 1; o.win = 0; if (t > 0.78) return null; }
      else if (at > 1e8 && d0 < 330) { const n = clamp((x0 - XS[4] + 330) / 630), h = s - (T.sun + n * (T.sunEnd - T.sun)); if (h > 0) { const c = Math.exp(-h / 46); Cd.set("#3a2620"); o.c.lerp(Cd, 0.8); Cd.set("#ff6a1e"); o.c.lerp(Cd, c); o.g = c; if (d0 < 260) o.win = 0; } } }
    return o;
  }
  blocks() {
    const n = 5 * NX * NY * NZ, m = this.inst(box1, n, new THREE.MeshToonMaterial({ gradientMap: this.gm })), hot = this.inst(box1, n, new THREE.MeshBasicMaterial({ transparent: true, opacity: 0.6, depthWrite: false, color: "#ffffff" }), true, false), ink = this.inst(box1, n, inkM, true, false), win = this.inst(box1, n, new THREE.MeshBasicMaterial(), true, false);
    const zero = new THREE.Matrix4().makeScale(0, 0, 0), off = new THREE.Matrix4(), set = (im: THREE.InstancedMesh, i: number, o: St, k: number) => { E.set(o.rx, o.ry, o.rz); Q.setFromEuler(E); M4.compose(Vp.set(o.x, o.y, o.z), Q, Vs.set(o.sx + k, o.sy + k, o.sz + k)); im.setMatrixAt(i, M4); };
    this.upd.push(s => { let q = 0; for (let b = 0; b < 5; b++) for (let i = 0; i < NX; i++) for (let j = 0; j < NY; j++) for (let k = 0; k < NZ; k++, q++) { const o = this.state(b, i, j, k, s); if (!o) { for (const v of [m, hot, ink, win]) v.setMatrixAt(q, zero); continue; }
        const body = o.sx > 1; if (body) { set(m, q, o, 0); m.setColorAt(q, o.c); set(ink, q, o, 10); } else { m.setMatrixAt(q, zero); ink.setMatrixAt(q, zero); }
        if (o.g > 0.04) { set(hot, q, o, 5); hot.setColorAt(q, Cd.set(b === 4 ? "#ffcf4a" : "#ff7a1e")); if (o.g < 0.35) hot.setMatrixAt(q, zero); } else hot.setMatrixAt(q, zero);
        if (o.win) { E.set(o.rx, o.ry, o.rz); Q.setFromEuler(E); off.makeScale(70, Math.min(96, o.sy * 0.74), 8); off.setPosition(0, 0, U / 2 + 3); M4.compose(Vp.set(o.x, o.y, o.z), Q, Vs.set(1, 1, 1)).multiply(off); win.setMatrixAt(q, M4); win.setColorAt(q, Cd.set(o.win > 1 ? (rnd(q + Math.floor(s / 3)) > 0.3 ? "#ff8a1e" : "#ffd23f") : rnd(q) > 0.3 ? "#ffe9a8" : "#5a6a9a")); } else win.setMatrixAt(q, zero); }
      for (const v of [m, hot, ink, win]) { v.instanceMatrix.needsUpdate = true; if (v.instanceColor) v.instanceColor.needsUpdate = true; } });
  }
  /** mái của 5 toà + nhà chỉ là khối đặc cắt gọn */
  solid() {
    const mk = (b: number) => { const g = new THREE.ConeGeometry(BW * 0.78, 460, 4, 1); g.rotateY(Math.PI / 4); g.scale(1, 1, 0.52); const m = this.solidMesh(g, ROOF[b], 8, true); this.scene.add(m); return m; };
    const y0 = BH + 230, R = [0, 1, 2, 3, 4].map(mk);
    this.upd.push(s => { R.forEach((m, b) => { m.position.set(XS[b], y0, BZ); m.rotation.set(0, 0, 0); m.scale.set(1, 1, 1); m.visible = true; });
      { const t = Math.max(0, s - T.roof) / 30, q = ball(t, y0, 20, 330); R[0].position.y = q.h; R[0].rotation.set(0.22 * q.e, 0.1 * q.e, 0.34 * q.e); R[0].position.x += 60 * q.e; }
      if (s >= T.iceBoom + 1) R[1].visible = false;
      { let y = 0; for (let n = 0; n < NY; n++) y += U * lerp(1, 0.35, sm((s - T.grav - 4 - (NY - n) * 0.8) / 26)); const q = sm((s - T.grav) / 34); R[2].position.y = y + 230 * (1 - 0.45 * q); R[2].scale.set(1 + 0.25 * q, 1 - 0.45 * q, 1 + 0.2 * q); R[2].rotation.z = 0.08 * q; }
      { const p = slabAt(Math.min(s, T.slab))(0, y0); R[3].position.set(XS[3] + p[0], p[1], BZ + slabZ(Math.min(s, T.slab))); R[3].rotation.z = p[2]; if (s >= T.slab) { const t = (s - T.slab) / 30, q = ball(t, p[1], 500, 190); R[3].position.set(XS[3] + p[0] - 900 * q.q, q.h, BZ + slabZ(T.slab) - 260 * q.q); R[3].rotation.set(0.4 * q.e, 0.6 * q.e, p[2] + 2.2 * q.e); } }
      { const q = sm((s - T.sunEnd) / 20); R[4].rotation.z = -0.07 * q; R[4].position.y -= 24 * q; } });
    const hw = BW / 2, at = (c: number, x: number) => CUTS[c][0] + CUTS[c][1] * x, poly = (p: [number, number][]) => { const S = new THREE.Shape(); p.forEach(([x, y], i) => i ? S.lineTo(x, y) : S.moveTo(x, y)); S.closePath(); const g = new THREE.ExtrudeGeometry(S, { depth: BD, bevelEnabled: false }); g.translate(0, 0, -BD / 2); return this.solidMesh(g, WALL[3], 6, true); };
    const lo = poly([[-hw, 0], [hw, 0], [hw, at(0, hw)], [-hw, at(0, -hw)]]), mi = poly([[-hw, at(0, -hw)], [hw, at(0, hw)], [hw, at(1, hw)], [-hw, at(1, -hw)]]), up = poly([[-hw, at(1, -hw)], [hw, at(1, hw)], [hw, BH], [-hw, BH]]); this.scene.add(lo, mi, up); lo.position.set(XS[3], 0, BZ);
    this.upd.push(s => { const a = midAt(s)(0, 0), b = slabAt(Math.min(s, T.slab))(0, 0); mi.position.set(XS[3] + a[0], a[1], BZ); mi.rotation.z = a[2]; up.visible = s < T.slab; up.position.set(XS[3] + b[0], b[1], BZ + slabZ(Math.min(s, T.slab))); up.rotation.z = b[2]; });
  }
  crystals() {                                                                                     // băng nhọn mọc thành luồng về phía Zero, rồi vỡ tung
    const geo = new THREE.ConeGeometry(0.5, 1, 5); geo.translate(0, 0.5, 0); const n = 150, mt = new THREE.MeshToonMaterial({ color: "#bdeaff", gradientMap: this.gm, emissive: "#4aa8e0", emissiveIntensity: 0.35 }), m = this.inst(geo, n, mt), ink = this.inst(geo, n, inkM, true, false), sh = new THREE.OctahedronGeometry(1, 0), S = this.inst(sh, 190, mt), Si = this.inst(sh, 190, inkM, true, false);
    const C = Array.from({ length: n }, (_, i) => { const u = i / n, big = i % 3 === 0; const x = XS[1] + 470 - u * 1330 + (rnd(i) - 0.5) * 90, z = i < 118 ? (rnd(i + 7) - 0.5) * (170 + 560 * u) - (i % 4 === 0 ? 240 : 0) : BZ + BD / 2 + 30 + rnd(i) * 110; return { x: i < 118 ? x : XS[1] + (rnd(i + 3) - 0.5) * BW * 1.1, z: Math.abs(z) < 60 && x < XS[1] - 420 ? 110 : z, at: i < 118 ? T.iceGo + 1 + u * 22 : T.iceGo + 14 + rnd(i) * 8, h: (big ? 330 : 170) * (0.6 + rnd(i + 9) * 0.8) * (0.7 + 0.6 * u), w: (big ? 120 : 76) * (0.7 + rnd(i + 5) * 0.5), rz: (rnd(i + 11) - 0.35) * 0.9, rx: (rnd(i + 12) - 0.5) * 0.7, keep: i % 5 === 0 || i >= 130 }; });
    this.upd.push(s => { C.forEach((c, i) => { const t = (s - c.at) / 5, b = clamp(t), g = t <= 0 ? 0 : 1 + 2.4 * (b - 1) ** 3 + 1.4 * (b - 1) ** 2, broke = s >= T.iceBoom, k = Math.max(0, g) * (broke ? (c.keep ? 0.42 : 0) : 1); E.set(c.rx, i, c.rz); Q.setFromEuler(E); Vp.set(c.x, -8, c.z); M4.compose(Vp, Q, Vs.set(c.w * Math.min(1, k * 1.5), c.h * k, c.w * Math.min(1, k * 1.5))); m.setMatrixAt(i, M4); const e = k > 0 ? 9 : 0; M4.compose(Vp.setY(-14), Q, Vs.set((c.w + e * 2) * Math.min(1, k * 1.5), (c.h + e * 3) * k, (c.w + e * 2) * Math.min(1, k * 1.5))); ink.setMatrixAt(i, M4); });
      for (let i = 0; i < 190; i++) { const c = C[i % 118], t = (s - T.iceBoom - rnd(i) * 1.5) / 30; if (t <= 0) { M4.makeScale(0, 0, 0); S.setMatrixAt(i, M4); Si.setMatrixAt(i, M4); continue; } const q = ball(t, 60 + rnd(i + 2) * 220, 300 + rnd(i + 4) * 1000, 10), r = 16 + rnd(i + 6) * 34, a = Math.atan2(c.z, c.x - XS[1] + 620) + (rnd(i + 8) - 0.5); E.set(q.e * 9 * rnd(i), i, q.e * 7); Q.setFromEuler(E); const v = 260 + rnd(i + 3) * 1000; Vp.set(c.x + Math.cos(a) * v * q.q, q.h, c.z + Math.sin(a) * v * q.q); M4.compose(Vp, Q, Vs.set(r * 0.55, r * 1.5, r * 0.4)); S.setMatrixAt(i, M4); M4.compose(Vp, Q, Vs.set(r * 0.55 + 5, r * 1.5 + 8, r * 0.4 + 5)); Si.setMatrixAt(i, M4); }
      for (const v of [m, ink, S, Si]) v.instanceMatrix.needsUpdate = true; });
  }
  props() {                                                                                        // đèn phố: đổ, chảy, bị chém tuỳ chỗ; cờ phướn giữa phố
    const lamp = (x: number, z: number, at: number, dir: number, cutH?: number) => { const g = new THREE.Group(), lo = new THREE.Group(), up = new THREE.Group(), H1 = cutH ?? 0, p1 = this.solidMesh(new THREE.CylinderGeometry(9, 14, 400, 8), "#4a4468", 4, true), hd = this.solidMesh(new THREE.OctahedronGeometry(38, 0), "#ffe9a8", 5, true), cap = this.solidMesh(new THREE.ConeGeometry(48, 46, 6), "#4a4468", 4, true), bs = this.solidMesh(new THREE.CylinderGeometry(26, 34, 40, 8), "#4a4468", 4, true);
      bs.position.y = 20; p1.position.y = 200; hd.position.y = 430; cap.position.y = 478; if (H1) { const low = this.solidMesh(new THREE.CylinderGeometry(12, 14, H1, 8), "#4a4468", 4, true); low.position.y = H1 / 2; p1.scale.y = (400 - H1) / 400; p1.position.y = H1 + (400 - H1) / 2; lo.add(bs, low); up.add(p1, hd, cap); g.add(lo, up); } else { up.add(bs, p1, hd, cap); g.add(up); } this.scene.add(g);
      this.upd.push(s => { const t = Math.max(0, s - at) / 30, k = clamp(t / 0.55), a = 1.5 * k * k + (k >= 1 ? 0.12 * Math.exp(-(t - 0.55) * 6) * Math.sin((t - 0.55) * 22) : 0); g.position.set(x, dent(x, z, s), z); up.rotation.z = -dir * a; if (H1) { up.position.y = -H1 * k * k * 0.86; up.position.x = dir * 60 * k; } (hd.material as any) = toon(t > 0.3 ? "#6a6480" : "#ffe9a8"); }); };
    XS.forEach((x, b) => { const at = [T.roof + 8, T.iceBoom + 1, T.grav + 5, T.cut1 + 4, T.slam + 2][b]; [-820, -330, 330, 820].forEach((d, i) => lamp(x + d, i % 2 ? -330 : -300, at + i * 1.5, b === 4 ? (d > 200 ? 1 : -1) : i % 2 ? 1 : -1, b === 3 ? 150 + 60 * i : undefined)); });
  }
  cracks() {
    const cm = new THREE.MeshBasicMaterial({ color: "#3a2a44", side: THREE.DoubleSide });
    PITS.forEach(([px, pz, R, , at], c) => { for (let i = 0; i < 13; i++) { const a0 = i / 13 * Math.PI * 2 + rnd(i + c * 50) * 0.4, L = R * (1 + rnd(i + c * 60) * 0.9), pts: number[] = [], idx: number[] = [], N = 12, base: [number, number][] = []; let x = px, z = pz, a = a0; for (let j = 0; j <= N; j++) { const w = 15 * (1 - j / N) + 0.8, nx = -Math.sin(a), nz = Math.cos(a); base.push([x + nx * w, z + nz * w], [x - nx * w, z - nz * w]); if (j) { const b = j * 2; idx.push(b - 2, b - 1, b, b - 1, b + 1, b); } a = a0 + (rnd(i * 13 + j + c) - 0.5) * 1.3; x += Math.cos(a) * L / N; z += Math.sin(a) * L / N; }
        base.forEach(b => pts.push(b[0], 0, b[1])); const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pts, 3)); g.setIndex(idx); const m = new THREE.Mesh(g, cm); m.frustumCulled = false; this.scene.add(m); this.upd.push(s => { const t = s - at; m.visible = t > 0; if (!m.visible) return; const p = g.attributes.position; base.forEach((b, j) => p.setY(j, dent(b[0], b[1], s) + 5)); p.needsUpdate = true; g.setDrawRange(0, Math.ceil(clamp(t / 7) * N) * 6); }); }
      for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2 + rnd(i) * 0.3, m = this.solidMesh(new THREE.BoxGeometry(90 + rnd(i) * 70, 30, 100 + rnd(i + 3) * 60), i % 2 ? "#cbb8c6" : "#b7a2b6", 5, true); this.scene.add(m); this.upd.push(s => { const t = s - at, k = t < 0 ? 0 : 1 - (1 - clamp(t / 6)) ** 2; m.visible = t > 0; const q = R * (0.72 + 0.26 * k); const x = px + Math.cos(a) * q, z = pz + Math.sin(a) * q; m.position.set(x, dent(x, z, s) + 8 + 22 * k + (t < 14 ? R * 0.16 * Math.sin(Math.PI * clamp(t / 14)) : 0), z); m.rotation.set(0, 0, 0); m.rotateY(-a); m.rotateZ((0.4 + rnd(i + 6) * 0.35) * k); }); } });
  }
  draw(s: number, cam: THREE.PerspectiveCamera, bones: Bone[], glow: { p: V3; c: string; i: number }, tone: { top: string; mid: string; low: string; sun: string; amb: string; k: number }, near: V3, cx: number, back: CanvasRenderingContext2D, front: CanvasRenderingContext2D) {
    this.upd.forEach(f => f(s)); this.sun.target.position.set(cx, 0, -300); this.sun.position.set(cx + 1300, 2300, 1900); this.sun.color.set(tone.sun); this.sun.intensity = 2.5 * tone.k; this.hemi.color.set(tone.amb); this.hemi.intensity = 1.5 * tone.k; const fog = this.scene.fog as THREE.Fog; fog.color.set(tone.low);
    this.glow.position.set(...glow.p); this.glow.color.set(glow.c); this.glow.intensity = glow.i;
    this.bones.forEach((m, i) => { const b = bones[i]; m.visible = !!b; if (!b) return; const ax = b.a[0] - 960, ay = 860 - b.a[1], bx = b.b[0] - 960, by = 860 - b.b[1], L = Math.hypot(bx - ax, by - ay); m.position.set((ax + bx) / 2, (ay + by) / 2, b.z ?? 0); m.rotation.set(0, 0, Math.atan2(by - ay, bx - ax) - Math.PI / 2); m.scale.set(b.r, Math.max(b.r, L / 2), b.r); });
    const f = new THREE.Vector3(0, 0, -1).applyQuaternion(cam.quaternion), hz = H / 2 + Math.tan(Math.asin(clamp(f.y, -0.98, 0.98))) * H / 2 / Math.tan(cam.fov / 2 * Math.PI / 180), gr = back.createLinearGradient(0, hz - 1500, 0, hz + 60); gr.addColorStop(0, tone.top); gr.addColorStop(0.55, tone.mid); gr.addColorStop(1, tone.low); back.fillStyle = gr; back.fillRect(0, 0, W, H);
    cam.layers.set(0); this.r.clippingPlanes = []; this.r.shadowMap.needsUpdate = true; this.r.render(this.scene, cam); back.drawImage(this.r.domElement, 0, 0);
    const nrm = f.clone().negate(), pt = new THREE.Vector3(...near).addScaledVector(nrm, 45); cam.layers.set(1); this.r.clippingPlanes = [new THREE.Plane().setFromNormalAndCoplanarPoint(nrm, pt)]; this.r.shadowMap.needsUpdate = false; this.r.render(this.scene, cam); front.clearRect(0, 0, W, H); front.drawImage(this.r.domElement, 0, 0);
  }
}
type RT = (x: number, y: number) => [number, number, number];
const rot = (px: number, py: number, dx: number, dy: number, a: number): RT => (x, y) => { const u = x - px, v = y - py, c = Math.cos(a), n = Math.sin(a); return [px + dx + u * c - v * n, py + dy + u * n + v * c, a]; };
/** khối trên: trượt dọc vết cắt (dốc xuống bên phải) rồi lật đổ về phía trước */
export function slabAt(s: number): RT { const t = Math.max(0, s - T.slide) / 30, d = 330 * t * t + 60 * t, m = CUTS[1][1], l = Math.hypot(1, m), over = Math.max(0, d - 230); return rot(200, 1100, d / l, d * m / l - over * over * 0.0042, -0.0011 * over); }
export const slabZ = (s: number) => { const t = Math.max(0, s - T.slide - 8) / 30; return 620 * t * t + 200 * t; };
const midAt = (s: number): RT => { const k = 1 - Math.exp(-Math.max(0, s - T.cut1) / 9), m = CUTS[0][1], l = Math.hypot(1, m); return rot(0, 0, -70 * k / l, -70 * k * m / l, 0); };
