// Sân khấu 3D (three.js) cho võ sĩ 2D: xóm nhỏ Việt Nam lúc hoàng hôn. Mọi vật là hàm của thời gian cảnh s, không có trạng thái.
// Đơn vị = pixel cảnh 2D: X = x - 960, Y = 860 - y (đất ở 0), Z dương = về phía máy quay; võ sĩ đứng trên mặt phẳng z = 0.
import * as THREE from "three";
import { mergeVertices } from "three/examples/jsm/utils/BufferGeometryUtils.js";

export type Cam3 = { cx: number; cy: number; z: number; r: number; yaw: number; pitch: number };
export type Bone = { a: [number, number]; b: [number, number]; r: number; z?: number };
export const W = 1920, H = 1080, G = 860;
const FOV = 35, F = H / 2 / Math.tan((FOV / 2) * Math.PI / 180), INK = 0x1d1a1f, HIT = 260, CRASH = 300;
export const rnd = (s: number) => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x)), rad = (d: number) => d * Math.PI / 180;

export function makeCamera(c: Cam3) {
  const cam = new THREE.PerspectiveCamera(FOV, W / H, 20, 9000), D = F / c.z, y = rad(c.yaw), p = rad(c.pitch);
  const t = new THREE.Vector3(c.cx - 960, G - c.cy, 0);
  cam.position.set(t.x + D * Math.sin(y) * Math.cos(p), Math.max(26, t.y + D * Math.sin(p)), D * Math.cos(y) * Math.cos(p));
  cam.lookAt(t); cam.rotateZ(rad(c.r)); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
  return cam;
}
/** điểm trên mặt phẳng võ sĩ (toạ độ cảnh 2D) -> màn hình, kèm tỉ lệ theo độ sâu */
export function project(cam: THREE.PerspectiveCamera, x: number, y: number) {
  const v = new THREE.Vector3(x - 960, G - y, 0), depth = -v.clone().applyMatrix4(cam.matrixWorldInverse).z;
  v.project(cam); return { x: (v.x + 1) / 2 * W, y: (1 - v.y) / 2 * H, k: F / depth };
}

const grad = (() => { const t = new THREE.DataTexture(new Uint8Array([120, 190, 255]), 3, 1, THREE.RedFormat); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();
const mats = new Map<string, THREE.MeshToonMaterial>();
export const toon = (color: number | string) => { const k = String(color); if (!mats.has(k)) mats.set(k, new THREE.MeshToonMaterial({ color, gradientMap: grad })); return mats.get(k)!; };
export const inkM = new THREE.MeshBasicMaterial({ color: INK, side: THREE.BackSide });
const hulls = new Map<string, THREE.BufferGeometry>();
export function hull(g: THREE.BufferGeometry, w: number) {                    // vỏ đen phình ra w: thành nét viền
  const key = g.uuid + w; if (hulls.has(key)) return hulls.get(key)!;
  let h = g.clone(); h.deleteAttribute("uv"); h.deleteAttribute("normal"); h = mergeVertices(h, 0.01); h.computeVertexNormals();
  const p = h.attributes.position, n = h.attributes.normal;
  for (let i = 0; i < p.count; i++) p.setXYZ(i, p.getX(i) + n.getX(i) * w, p.getY(i) + n.getY(i) * w, p.getZ(i) + n.getZ(i) * w);
  hulls.set(key, h); return h;
}
function mesh(g: THREE.BufferGeometry, color: number | string, ink = 4, both = false) {
  const m = new THREE.Mesh(g, toon(color)); m.castShadow = m.receiveShadow = true;
  if (ink) { const o = new THREE.Mesh(hull(g, ink), inkM); m.add(o); if (both) o.layers.enable(1); }
  if (both) m.layers.enable(1);                                         // lớp 1 = được phép che trước mặt võ sĩ
  return m;
}
const box = (w: number, h: number, d: number) => new THREE.BoxGeometry(w, h, d);

export class World3D {
  r: THREE.WebGLRenderer; scene = new THREE.Scene(); sun = new THREE.DirectionalLight(0xfff0d0, 2.4); hemi = new THREE.HemisphereLight(0xffe2c4, 0xb98a78, 1.5);
  fist = new THREE.PointLight(0xffc93a, 0, 1100, 0); upd: ((s: number) => void)[] = []; bones: THREE.Mesh[] = []; crash = CRASH;
  front = [new THREE.Plane(new THREE.Vector3(0, 0, 1), -14)];
  constructor(crash = CRASH) {
    this.crash = crash;
    this.r = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
    this.r.setPixelRatio(1); this.r.setSize(W, H, false); this.r.setClearColor(0, 0);
    this.r.shadowMap.enabled = true; this.r.shadowMap.type = THREE.PCFShadowMap; this.r.shadowMap.autoUpdate = false;
    this.sun.castShadow = true; this.sun.shadow.mapSize.set(2048, 2048); this.sun.shadow.bias = -0.0006; this.sun.shadow.normalBias = 3;
    const sc = this.sun.shadow.camera; sc.left = -1500; sc.right = 1500; sc.top = 1300; sc.bottom = -900; sc.near = 100; sc.far = 5000;
    for (const l of [this.sun, this.hemi, this.fist]) l.layers.enableAll();
    this.scene.add(this.sun, this.sun.target, this.hemi, this.fist); this.scene.fog = new THREE.Fog(0xffc890, 1500, 5000);
    this.set(); this.props(); this.fx();
    const cap = new THREE.CapsuleGeometry(1, 1, 3, 8), ghost = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false });
    for (let i = 0; i < 24; i++) { const m = new THREE.Mesh(cap, ghost); m.castShadow = true; this.bones.push(m); this.scene.add(m); }
  }
  add(o: THREE.Object3D, x = 0, y = 0, z = 0) { o.position.set(x, y, z); this.scene.add(o); return o; }

  set() {
    // sân gạch
    const cv = document.createElement("canvas"); cv.width = cv.height = 512; const g = cv.getContext("2d")!;
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { g.fillStyle = ["#dc9463", "#d68b5a", "#e09c6c", "#d99060"][Math.floor(rnd(i * 4 + j) * 4)]; g.fillRect(i * 128, j * 128, 128, 128); g.strokeStyle = "#b06c43"; g.lineWidth = 5; g.strokeRect(i * 128, j * 128, 128, 128); }
    const tx = new THREE.CanvasTexture(cv); tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(14, 4); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
    const yard = new THREE.Mesh(new THREE.PlaneGeometry(6720, 1920), new THREE.MeshToonMaterial({ map: tx, gradientMap: grad })); yard.rotation.x = -Math.PI / 2; yard.receiveShadow = true; this.add(yard, 300, 0, 520);
    const land = new THREE.Mesh(new THREE.PlaneGeometry(16000, 9000), toon("#c99a5e")); land.rotation.x = -Math.PI / 2; land.receiveShadow = true; this.add(land, 0, -3, -2000);
    // tường rào thấp + song sắt
    this.add(mesh(box(6400, 80, 26), "#f0d9a0"), 300, 40, -445); this.add(mesh(box(6400, 12, 36), "#d8674a", 3), 300, 86, -445);
    const bar = box(7, 92, 7), post = box(40, 200, 40);
    for (let i = 0; i < 132; i++) { const b = mesh(bar, "#3f7d6b", 0); this.add(b, -2880 + i * 48, 136, -445); }
    this.add(mesh(box(6400, 9, 10), "#3f7d6b", 2), 300, 176, -445);
    for (let i = 0; i < 14; i++) this.add(mesh(post, "#f6e4b4"), -2820 + i * 480, 100, -445);
    // nhà ống
    const wall = ["#ffd166", "#8ecae6", "#f4978e", "#b7e4c7", "#fbc4ab", "#cdb4db", "#f6e7cb"], roof = ["#c8553d", "#a63d40", "#5b7b7a"];
    for (let row = 0; row < 2; row++) for (let i = 0; i < 17; i++) {
      const k = i + row * 40, w = 250 + rnd(k) * 90, fl = 2 + Math.floor(rnd(k + 5) * 3) + row, h = fl * 165 + 30, x = -2700 + i * 350 + row * 160, z = -860 - row * 720 - rnd(k + 9) * 90, d = 360;
      const g = new THREE.Group(); g.add(mesh(box(w, h, d), wall[Math.floor(rnd(k + 2) * 7)], 5)); g.children[0].position.y = h / 2;
      const put = (m: THREE.Mesh, px: number, py: number, pz: number) => { m.position.set(px, py, pz); g.add(m); return m; };
      for (let f = 0; f < fl; f++) {
        const y = f * 165;
        if (f === 0) { put(mesh(box(w * 0.62, 118, 8), "#5c6f82", 3), 0, 60, d / 2); const a = put(mesh(box(w * 0.92, 8, 90), ["#e63946", "#2a9d8f", "#457b9d"][k % 3], 3), 0, 150, d / 2 + 40); a.rotation.x = 0.28; }
        else { for (const sx of [-1, 1]) { put(mesh(box(w * 0.26, 80, 8), (rnd(k * 7 + f * 3 + sx) > 0.45) ? "#ffe9a0" : "#4a6a86", 3), sx * w * 0.23, y + 92, d / 2); }
          put(mesh(box(w * 0.94, 9, 56), "#f7efe0", 3), 0, y + 14, d / 2 + 26); put(mesh(box(w * 0.94, 6, 6), "#f7efe0", 2), 0, y + 52, d / 2 + 50);
          for (let b = 0; b < 7; b++) put(mesh(box(5, 36, 5), "#f7efe0", 0), -w * 0.44 + b * w * 0.147, y + 34, d / 2 + 50); }
      }
      if (rnd(k + 3) > 0.5) { const r = mesh(new THREE.CylinderGeometry(w * 0.1, w * 0.78, 90, 4, 1), roof[k % 3], 5); r.rotation.y = Math.PI / 4; put(r, 0, h + 45, 0); r.scale.z = 1.25; }
      else { put(mesh(box(w + 14, 22, d + 14), "#f7efe0", 4), 0, h + 10, 0); const t = put(mesh(new THREE.CylinderGeometry(34, 34, 100, 14), "#c9d3da", 4), w * 0.18, h + 86, 40); t.rotation.z = Math.PI / 2; put(mesh(box(8, 34, 60), "#555", 0), w * 0.1, h + 36, 40); put(mesh(box(8, 34, 60), "#555", 0), w * 0.28, h + 36, 40); }
      this.add(g, x, 0, z);
    }
    // cây
    const leaf = new THREE.IcosahedronGeometry(1, 2);
    const tree = (x: number, z: number, s: number, c: string) => { const g = new THREE.Group(), t = mesh(new THREE.CylinderGeometry(16 * s, 28 * s, 260 * s, 9), "#7a4a2a", 4); t.position.y = 130 * s; g.add(t);
      const L: THREE.Mesh[] = []; [[0, 330, 0, 130], [-110, 280, 20, 95], [115, 290, -10, 100], [30, 410, -20, 90], [-50, 380, 40, 80]].forEach(([a, b, e, q]) => { const m = mesh(leaf, c, 0); m.scale.setScalar(q * s); m.position.set(a * s, b * s, e * s); const o = new THREE.Mesh(leaf, inkM); o.scale.setScalar(1 + 5 / (q * s)); m.add(o); L.push(m); g.add(m); });
      this.upd.push(u => L.forEach((m, i) => { m.position.x += 0; m.rotation.z = 0.05 * Math.sin(u * 0.05 + i); m.position.y = [330, 280, 290, 410, 380][i] * s + 4 * Math.sin(u * 0.06 + i * 1.3 + x); })); this.add(g, x, 0, z); };
    tree(-930, -560, 1.15, "#5fa052"); tree(520, -600, 0.95, "#74b05a"); tree(1500, -560, 1.25, "#4f9150"); tree(-1900, -560, 1, "#74b05a"); tree(2450, -600, 1.1, "#5fa052");
    // cột điện, dây điện chùng, cờ dây
    const px = [-1500, -330, 900, 2100];
    px.forEach(x => { this.add(mesh(new THREE.CylinderGeometry(11, 17, 780, 10), "#8d8a90", 4), x, 390, -500); this.add(mesh(box(190, 14, 14), "#6b4a34", 3), x, 720, -500); this.add(mesh(box(46, 66, 34), "#5d6b78", 3), x + 28, 560, -480); });
    const sag = (a: THREE.Vector3, b: THREE.Vector3, d: number) => new THREE.QuadraticBezierCurve3(a, a.clone().add(b).multiplyScalar(0.5).add(new THREE.Vector3(0, -d, 0)), b);
    for (let i = 0; i < 3; i++) for (let j = 0; j < 5; j++) { const c = sag(new THREE.Vector3(px[i] - 80 + j * 40, 728 - (j % 2) * 30, -500), new THREE.Vector3(px[i + 1] - 80 + j * 40, 728 - (j % 2) * 30, -500), 90 + j * 22); this.add(new THREE.Mesh(new THREE.TubeGeometry(c, 24, 2.4, 4), inkM.clone())); (this.scene.children.at(-1) as any).material.side = THREE.DoubleSide; }
    const tri = new THREE.Shape(); tri.moveTo(-22, 0); tri.lineTo(22, 0); tri.lineTo(0, -52); tri.closePath(); const tg = new THREE.ExtrudeGeometry(tri, { depth: 2, bevelEnabled: false });
    for (let i = 0; i < 3; i++) { const c = sag(new THREE.Vector3(px[i], 500, -478), new THREE.Vector3(px[i + 1], 500, -478), 190); this.add(new THREE.Mesh(new THREE.TubeGeometry(c, 24, 2, 4), inkM.clone())); (this.scene.children.at(-1) as any).material.side = THREE.DoubleSide;
      for (let j = 1; j < 18; j++) { const p = c.getPoint(j / 18), m = mesh(tg, ["#e63946", "#ffd23f", "#2a9d8f", "#4c8dff"][j % 4], 2); this.add(m, p.x, p.y, p.z); this.upd.push(u => { m.rotation.x = 0.35 * Math.sin(u * 0.12 + j * 0.7 + i); }); } }
    // mặt trời, mây
    const sunD = new THREE.Mesh(new THREE.CircleGeometry(330, 48), new THREE.MeshBasicMaterial({ color: "#ffe08a", fog: false })); this.add(sunD, 1500, 1500, -6000);
    const halo = new THREE.Mesh(new THREE.CircleGeometry(520, 48), new THREE.MeshBasicMaterial({ color: "#ffe08a", fog: false, transparent: true, opacity: 0.28 })); this.add(halo, 1500, 1500, -6020);
    const cm = new THREE.MeshBasicMaterial({ color: "#ffe3c0", fog: false });
    for (let i = 0; i < 7; i++) { const g = new THREE.Group(); for (let j = 0; j < 5; j++) { const m = new THREE.Mesh(leaf, cm); m.scale.set(230 - Math.abs(j - 2) * 55, 110 - Math.abs(j - 2) * 22, 40); m.position.set((j - 2) * 190, 0, 0); g.add(m); } this.add(g, -4200 + i * 1500, 1750 + rnd(i) * 800, -5600); const x0 = g.position.x; this.upd.push(u => { g.position.x = x0 + u * 0.9; }); }
    this.upd.push(u => { const dk = u >= 200 && u < HIT; cm.color.set(dk ? "#7a3f86" : "#ffe3c0"); (sunD.material as any).color.set(dk ? "#f7a94a" : "#ffe08a"); });
    // tiền cảnh: chậu cây trôi nhanh hơn khi máy quay di chuyển
    [[-820, 560], [-260, 700], [420, 690], [1180, 600], [1720, 640]].forEach(([x, z], i) => { const g = new THREE.Group(), p = mesh(new THREE.CylinderGeometry(38, 28, 58, 12), "#b5523b", 4, true); p.position.y = 29; g.add(p);
      for (let j = 0; j < 6; j++) { const l = mesh(new THREE.ConeGeometry(11, 96, 5), j % 2 ? "#4f9150" : "#74b05a", 3, true); l.position.set(Math.cos(j) * 14, 88, Math.sin(j) * 14); l.rotation.set(Math.sin(j) * 0.5, 0, -Math.cos(j) * 0.5); g.add(l); } this.add(g, x, 0, z + i); });
  }

  props() {
    // bàn nhựa + ghế đỏ, nảy lên khi cú móc nổ
    const stool = (x: number, z: number, c: string, i: number) => { const g = new THREE.Group(), t = mesh(box(56, 9, 56), c, 3); t.position.y = 62; g.add(t); for (const a of [-1, 1]) for (const b of [-1, 1]) { const l = mesh(box(9, 60, 9), c, 2); l.position.set(a * 21, 30, b * 21); g.add(l); }
      this.add(g, x, 0, z); this.upd.push(u => { const q = (u - HIT - 1 - i % 3) / 30, T = 0.42 + 0.12 * rnd(i), k = q > 0 && q < T ? q / T : 0; g.position.y = 4 * 95 * k * (1 - k) * (0.6 + rnd(i + 4)); g.rotation.set(0.5 * Math.sin(k * Math.PI * 2), i * 0.7, 0.4 * Math.sin(k * Math.PI * 2 + i)); if (!k) g.rotation.set(0, i * 0.7, 0); }); };
    const tb = new THREE.Group(), top = mesh(box(170, 10, 110), "#3a86c8", 4); top.position.y = 100; tb.add(top); for (const a of [-1, 1]) for (const b of [-1, 1]) { const l = mesh(box(10, 98, 10), "#3a86c8", 2); l.position.set(a * 72, 49, b * 42); tb.add(l); } this.add(tb, 140, 0, -330);
    stool(20, -290, "#e63946", 0); stool(265, -300, "#e63946", 1); stool(120, -235, "#ffb703", 2); stool(-560, -330, "#e63946", 3); stool(-470, -350, "#2a9d8f", 4);
    // đống thùng giấy
    const cg = box(94, 94, 94), tape = box(96, 95, 18);
    const base = [[820, 0, 20], [920, 0, -30], [1022, 0, 30], [868, 95, 0], [970, 95, 5], [918, 190, 0], [850, 0, -130], [960, 0, -140], [905, 95, -130]];
    base.forEach(([x0, y, z], i) => { const x = x0 + 120, m = mesh(cg, i % 2 ? "#d9a05a" : "#cf9450", 4, true), t = mesh(tape, "#f0d6a0", 0, true); m.add(t); m.rotation.order = "YXZ"; this.scene.add(m);
      const vx = 230 + rnd(i) * 420, vy = 420 + rnd(i + 3) * 480, vz = (rnd(i + 11) - 0.36) * 900, g = 1900, T = (vy + Math.sqrt(vy * vy + 2 * g * y)) / g, vb = vy * 0.32 + 60, T2 = 2 * vb / g;
      const q = [Math.round((rnd(i + 21) - 0.5) * 6), Math.round((rnd(i + 31) - 0.5) * 6)], yaw0 = (rnd(i + 40) - 0.5) * 0.3, yaw1 = yaw0 + (rnd(i + 41) - 0.5) * 4;
      this.upd.push(u => { const t = Math.max(0, (u - this.crash + 3) / 30), A = T + T2, k = clamp(t / A), e = 1 - (1 - k) ** 1.6, tt = Math.min(t, T) + 0.45 * clamp(t - T, 0, T2);
        const h = t < T ? y + vy * t - g * t * t / 2 : t < A ? vb * (t - T) - g * (t - T) ** 2 / 2 : 0;
        m.position.set(x + vx * tt, 47 + Math.max(0, h) + 22 * Math.sin(Math.PI * k), z + vz * tt); m.rotation.set(q[0] * Math.PI / 2 * e, yaw0 + (yaw1 - yaw0) * e, q[1] * Math.PI / 2 * e); }); });
  }

  fx() {
    const stone = new THREE.DodecahedronGeometry(1, 0), puff = new THREE.IcosahedronGeometry(1, 2), stick = box(8, 60, 8);
    // sỏi bay lên khi gồng lực
    for (let i = 0; i < 26; i++) { const r = 9 + rnd(i) * 13, a = rnd(i + 50) * Math.PI * 2, R = 90 + rnd(i + 60) * 330, m = mesh(stone, "#a8683c", 0, true), o = new THREE.Mesh(stone, inkM); o.scale.setScalar(1 + 3.4 / r); o.layers.enable(1); m.add(o); m.scale.setScalar(r); this.scene.add(m);
      this.upd.push(u => { m.visible = u > 214 && u < HIT; const k = clamp((u - 214 - rnd(i) * 14) / 34); m.position.set(-240 + Math.cos(a + u * 0.012) * R, r * 0.6 + k * (30 + rnd(i + 8) * (Math.sin(a + 3) > -0.3 ? 60 : 330)) + 7 * Math.sin(u * 0.4 + i), Math.sin(a + u * 0.012) * R * 0.8); m.rotation.set(u * 0.07 + i, u * 0.05, 0); }); }
    // đá văng ở cú móc, vài viên bay sát ống kính
    for (let i = 0; i < 38; i++) { const r = 12 + rnd(i + 70) * 26, m = mesh(stone, i % 3 ? "#c07a48" : "#8f5836", 0, true), o = new THREE.Mesh(stone, inkM); o.scale.setScalar(1 + 4 / r); o.layers.enable(1); m.add(o); m.scale.set(r, r * 0.8, r); this.scene.add(m);
      const a = rnd(i + 80) * Math.PI * 2, v = 220 + rnd(i + 90) * 620, vx = Math.cos(a) * v, vz = Math.sin(a) * v * (i % 7 === 0 ? 1.7 : 1), vy = 520 + rnd(i + 100) * 850, g = 1900, T = 2 * vy / g;
      this.upd.push(u => { const t = (u - HIT - 1) / 30; m.visible = t > 0; const q = Math.min(t, T), b = clamp((t - T) / 0.3), s = q + 0.12 * b; m.position.set(-10 + vx * s, Math.max(r * 0.6, vy * q - g * q * q / 2 + 26 * Math.sin(Math.PI * b)), vz * s); m.rotation.set(s * (4 + rnd(i) * 8), i, s * 6); }); }
    // mặt sân: hố, phiến gạch bật lên, vết nứt toả ra
    const crater = new THREE.Mesh(new THREE.CircleGeometry(86, 14), new THREE.MeshBasicMaterial({ color: "#5a3320" })); crater.rotation.x = -Math.PI / 2; this.add(crater, -10, 1.6, 0); this.upd.push(u => { const k = clamp((u - HIT) / 4); crater.visible = k > 0; crater.scale.set(k, k * 0.9, 1); });
    for (let i = 0; i < 13; i++) { const a = i / 13 * Math.PI * 2 + rnd(i) * 0.3, m = mesh(box(56 + rnd(i) * 34, 15, 60 + rnd(i + 3) * 30), i % 2 ? "#dc9463" : "#c97e4e", 4, true); this.scene.add(m);
      this.upd.push(u => { const t = u - HIT, k = t < 0 ? 0 : t < 5 ? 1 - (1 - t / 5) ** 2 : 1; m.visible = t > 0; const R = 74 + 46 * k; m.position.set(-10 + Math.cos(a) * R, 4 + 13 * k + (t < 12 ? 26 * Math.sin(Math.PI * clamp(t / 12)) : 0), Math.sin(a) * R); m.rotation.set(0, 0, 0); m.rotateY(-a); m.rotateZ((0.32 + rnd(i + 6) * 0.3) * k); }); }
    const crackM = new THREE.MeshBasicMaterial({ color: "#4a2a1a", side: THREE.DoubleSide });
    for (let i = 0; i < 12; i++) { const a0 = i / 12 * Math.PI * 2 + rnd(i + 200) * 0.4, L = 260 + rnd(i + 210) * 330, pts: number[] = [], idx: number[] = []; let x = 0, z = 0, a = a0; const N = 8;
      for (let j = 0; j <= N; j++) { const w = 13 * (1 - j / N) + 0.6, nx = -Math.sin(a), nz = Math.cos(a); pts.push(x + nx * w, 0, z + nz * w, x - nx * w, 0, z - nz * w); if (j) { const b = j * 2; idx.push(b - 2, b - 1, b, b - 1, b + 1, b); } a = a0 + (rnd(i * 13 + j) - 0.5) * 1.3; x += Math.cos(a) * L / N; z += Math.sin(a) * L / N; }
      const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pts, 3)); g.setIndex(idx); const m = new THREE.Mesh(g, crackM); this.add(m, -10, 1.2, 0);
      this.upd.push(u => { const t = u - HIT; m.visible = t > 0; g.setDrawRange(0, Math.ceil(clamp(t / 6) * N) * 6); }); }
    // bụi: [x, z, bắt đầu, số cục, lan, vòng tròn?]
    const dustM = new THREE.MeshToonMaterial({ color: "#f6dcb4", gradientMap: grad, emissive: "#7a5638", emissiveIntensity: 0.5 });
    const dust = (x: number, z: number, at: number, n: number, v: number, size: number, ring = false, dur = 26) => { for (let i = 0; i < n; i++) { const m = new THREE.Mesh(puff, dustM); m.layers.enable(1); this.scene.add(m); const a = ring ? i / n * Math.PI * 2 : rnd(i + at) * Math.PI * 2, sp = v * (ring ? 0.85 + 0.3 * rnd(i) : 0.25 + rnd(i + at + 3)), up = 14 + rnd(i + at + 7) * 60;
      this.upd.push(u => { const t = (u - at) / dur; m.visible = t > 0 && t < 1; if (!m.visible) return; const e = 1 - (1 - t) ** 2.2, r = size * (0.6 + rnd(i + 9) * 0.7) * Math.sin(Math.PI * Math.min(1, t * 0.86 + 0.14)); m.position.set(x + Math.cos(a) * sp * e, r * 0.5 + up * e, z + Math.sin(a) * sp * e); m.scale.set(r, r * 0.85, r); }); } };
    for (let k = 0; k < 6; k++) { dust(-350 + k * 34, 10, 79 + k * 5, 4, 70, 20); dust(350 - k * 34, 10, 79 + k * 5, 4, 70, 20); }
    dust(-160, 0, 109, 7, 110, 26); dust(160, 0, 109, 7, 110, 26); dust(-10, 0, HIT + 1, 30, 640, 58, true, 30); dust(-10, 0, HIT + 1, 14, 190, 60); dust(790, 10, this.crash, 22, 330, 66, false, 34); dust(140, 0, 170, 6, 100, 22); dust(-270, 0, 167, 6, 120, 22);
    for (let i = 0; i < 16; i++) { const m = mesh(stick, "#e0b070", 2, true); this.scene.add(m); const vx = 60 + rnd(i) * 700, vy = 380 + rnd(i + 5) * 700, vz = (rnd(i + 6) - 0.4) * 900, T = (vy + Math.sqrt(vy * vy + 2 * 1900 * 60)) / 1900;
      this.upd.push(u => { const t = (u - this.crash) / 30, q = clamp(t, 0, T); m.visible = t > 0; m.position.set(800 + vx * q, 64 + vy * q - 950 * q * q, vz * q); m.rotation.set(t < T ? q * 11 + i : Math.PI / 2, i, t < T ? q * 9 : 0); }); }
  }

  render(s: number, cam: THREE.PerspectiveCamera, bones: Bone[], fist: { x: number; y: number }, glow: number, back: CanvasRenderingContext2D, front: CanvasRenderingContext2D) {
    this.upd.forEach(f => f(s));
    const dk = s >= 200 && s < HIT, tx = clamp(cam.position.x, -900, 1400);
    this.sun.target.position.set(tx * 0.7, 0, -200); this.sun.position.set(tx * 0.7 + 1150, 1500, 900);
    this.sun.color.set(dk ? 0x9a86ff : 0xfff0d0); this.sun.intensity = dk ? 1.15 : 2.4; this.hemi.color.set(dk ? 0x9a6ad0 : 0xffe2c4); this.hemi.groundColor.set(dk ? 0x5a2a5a : 0xb98a78); this.hemi.intensity = dk ? 1.05 : 1.5;
    (this.scene.fog as THREE.Fog).color.set(dk ? 0x8a3a6a : 0xffc890);
    const boom = s >= HIT && s < HIT + 10 ? 1 - (s - HIT) / 10 : 0; this.fist.intensity = glow * 3.2 + boom * 5; this.fist.position.set(fist.x - 960, G - fist.y, 60);
    this.bones.forEach((m, i) => { const b = bones[i]; m.visible = !!b; if (!b) return; const ax = b.a[0] - 960, ay = G - b.a[1], bx = b.b[0] - 960, by = G - b.b[1], L = Math.hypot(bx - ax, by - ay); m.position.set((ax + bx) / 2, Math.max(4, (ay + by) / 2), b.z ?? 0); m.rotation.set(0, 0, Math.atan2(by - ay, bx - ax) - Math.PI / 2); m.scale.set(b.r, Math.max(b.r, L / 2), b.r); });
    const g = back.createLinearGradient(0, 0, 0, H); (dk ? [["#3a1a58", 0], ["#b0406a", 0.62], ["#e0705a", 1]] : [["#ff8f5a", 0], ["#ffc07c", 0.5], ["#ffdca0", 1]]).forEach(([c, o]) => g.addColorStop(o as number, c as string));
    back.fillStyle = g; back.fillRect(0, 0, W, H);
    cam.layers.set(0); this.r.clippingPlanes = []; this.r.shadowMap.needsUpdate = true; this.r.render(this.scene, cam); back.drawImage(this.r.domElement, 0, 0);
    // lần 2: chỉ những vật nằm trước võ sĩ
    cam.layers.set(1); this.r.clippingPlanes = this.front; this.r.shadowMap.needsUpdate = false; this.r.render(this.scene, cam); front.clearRect(0, 0, W, H); front.drawImage(this.r.domElement, 0, 0);
  }
}
let one: World3D | null = null;
export const world = () => (one ??= new World3D());
