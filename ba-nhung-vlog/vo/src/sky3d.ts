// Bầu trời và thành phố cho cảnh bay: kế thừa sân xóm 3D, thêm phố trải rộng, mây khối, bụi bật nhảy, hố rơi.
import * as THREE from "three";
import { Bone, H, W, World3D, inkM, hull, rnd, toon } from "./world3d";
export type V3 = [number, number, number];
export type Cam = { t: V3; d: number; yaw: number; pitch: number; r: number; fov?: number; eye?: V3 };
const rad = (d: number) => d * Math.PI / 180, clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export function camera(c: Cam) {
  const fov = c.fov ?? 40, cam = new THREE.PerspectiveCamera(fov, W / H, 20, 30000), t = new THREE.Vector3(...c.t), y = rad(c.yaw), p = rad(c.pitch);
  if (c.eye) cam.position.set(...c.eye); else cam.position.set(t.x + c.d * Math.sin(y) * Math.cos(p), Math.max(30, t.y + c.d * Math.sin(p)), t.z + c.d * Math.cos(y) * Math.cos(p));
  cam.lookAt(t); cam.rotateZ(rad(c.r)); cam.updateMatrixWorld(); cam.updateProjectionMatrix(); return cam;
}
export function proj(cam: THREE.PerspectiveCamera, v: V3) {
  const p = new THREE.Vector3(...v), depth = -p.clone().applyMatrix4(cam.matrixWorldInverse).z; p.project(cam);
  return { x: (p.x + 1) / 2 * W, y: (1 - p.y) / 2 * H, k: depth > 20 ? H / 2 / Math.tan(rad(cam.fov / 2)) / depth : 0 };
}
export class Sky3D extends World3D {
  up2: ((s: number) => void)[] = []; cloudM = new THREE.MeshToonMaterial({ color: "#fff1df", gradientMap: (toon("#fff") as THREE.MeshToonMaterial).gradientMap, emissive: "#c98a70", emissiveIntensity: 0.35 });
  blast: { at: number; p: V3 };
  constructor(launch: { at: number; x: number; k?: number }[], blast: { at: number; p: V3 }) { super(1e9); this.blast = blast; this.city(); this.clouds(); launch.forEach(l => this.burst(l.x, l.at, l.k)); }
  city() {
    const land = new THREE.Mesh(new THREE.PlaneGeometry(60000, 50000), toon("#b9a27c")); land.rotation.x = -Math.PI / 2; land.position.set(0, -8, -8000); this.scene.add(land);
    const cv = document.createElement("canvas"); cv.width = 128; cv.height = 256; const g = cv.getContext("2d")!; g.fillStyle = "#fff"; g.fillRect(0, 0, 128, 256);
    for (let i = 0; i < 2; i++) for (let j = 0; j < 4; j++) { g.fillStyle = "#1d1a1f"; g.fillRect(16 + i * 56, 14 + j * 62, 40, 36); g.fillStyle = (i + j) % 3 ? "#ffe39a" : "#6d8aa3"; g.fillRect(20 + i * 56, 18 + j * 62, 32, 28); }
    const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 4;
    const cells: [number, number, number, number, number][] = [];
    for (let i = -34; i <= 40; i++) for (let j = -26; j <= 7; j++) { const x = i * 400 + (rnd(i * 3 + j) - 0.5) * 60, z = j * 420; if (i % 6 === 0 || j % 5 === 0) continue; if (Math.abs(x - 300) < 3300 && z > -2100 && z < 1700) continue; const k = i * 91 + j; cells.push([x, z, 250 + rnd(k) * 90, 260 + Math.floor(rnd(k + 5) * 5) * 130, k]); }
    const box = new THREE.BoxGeometry(1, 1, 1), n = cells.length, wall = new THREE.InstancedMesh(box, new THREE.MeshToonMaterial({ map: tx, gradientMap: this.cloudM.gradientMap }), n), roof = new THREE.InstancedMesh(box, new THREE.MeshToonMaterial({ gradientMap: this.cloudM.gradientMap }), n), ink = new THREE.InstancedMesh(box, inkM, n);
    const m = new THREE.Matrix4(), C = ["#ffd166", "#8ecae6", "#f4978e", "#b7e4c7", "#fbc4ab", "#cdb4db", "#f6e7cb"], D = ["#c8553d", "#a63d40", "#5b7b7a", "#f7efe0"];
    cells.forEach(([x, z, w, h, k], i) => { m.makeScale(w, h, w); m.setPosition(x, h / 2, z); wall.setMatrixAt(i, m); wall.setColorAt(i, new THREE.Color(C[Math.floor(rnd(k + 2) * 7)])); m.makeScale(w + 26, 26, w + 26); m.setPosition(x, h + 10, z); roof.setMatrixAt(i, m); roof.setColorAt(i, new THREE.Color(D[Math.floor(rnd(k + 7) * 4)])); m.makeScale(w + 44, h + 44, w + 44); m.setPosition(x, h / 2 + 6, z); ink.setMatrixAt(i, m); });
    for (const o of [wall, roof, ink]) { o.frustumCulled = false; this.scene.add(o); }
    const leaf = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshToonMaterial({ gradientMap: this.cloudM.gradientMap }), 420);
    for (let i = 0; i < 420; i++) { const a = Math.floor(rnd(i) * 13 - 6) * 2400 + (rnd(i + 3) - 0.5) * 160, z = -10500 + rnd(i + 5) * 13000, near = Math.abs(a) < 3400 && z > -2100 && z < 1700, r = near ? 0.01 : 80 + rnd(i + 9) * 60; m.makeScale(r, r * 1.1, r); m.setPosition(a, r, z); leaf.setMatrixAt(i, m); leaf.setColorAt(i, new THREE.Color(i % 2 ? "#5fa052" : "#74b05a")); }
    leaf.frustumCulled = false; this.scene.add(leaf);
  }
  clouds() {
    const geo = new THREE.IcosahedronGeometry(1, 3);
    for (let i = 0; i < 64; i++) { const g = new THREE.Group(), S = 0.7 + rnd(i) * 1.1, n = 5 + Math.floor(rnd(i + 2) * 3);
      for (let j = 0; j < n; j++) { const m = new THREE.Mesh(geo, this.cloudM), q = j - (n - 1) / 2, r = (190 - Math.abs(q) * 34 + rnd(i * 9 + j) * 60) * S; m.scale.set(r * 1.15, r * 0.72, r); m.position.set(q * 185 * S, (rnd(i * 7 + j) - 0.3) * 80 * S, (rnd(i * 5 + j) - 0.5) * 200 * S); m.layers.enable(1); g.add(m); }
      const near = i % 5 === 0, x0 = -5200 + rnd(i + 11) * 11500, y0 = near ? 1350 + rnd(i + 13) * 500 : 1150 + rnd(i + 13) * 2600, z0 = near ? 420 + rnd(i + 17) * 260 : -700 - rnd(i + 17) * 4200; this.scene.add(g);
      this.up2.push(s => { const b = this.blast, dx = x0 - b.p[0], dy = y0 - b.p[1], dz = z0 - b.p[2], d = Math.hypot(dx, dy, dz) || 1, t = clamp((s - b.at) / 26), e = (1 - (1 - t) ** 3) * 1500 * Math.max(0, 1 - d / 4200) ; g.position.set(x0 + s * 1.2 + dx / d * e, y0 + dy / d * e * 0.6, z0 + dz / d * e); g.visible = !(near && s > 150); }); }
  }
  burst(x: number, at: number, sc = 1) {
    const geo = new THREE.IcosahedronGeometry(1, 2), mt = new THREE.MeshToonMaterial({ color: "#f6dcb4", gradientMap: this.cloudM.gradientMap, emissive: "#7a5638", emissiveIntensity: 0.5 });
    for (let i = 0; i < 34; i++) { const m = new THREE.Mesh(geo, mt), a = i / 34 * Math.PI * 2, v = 330 + rnd(i) * 260, col = i % 4 === 0; m.layers.enable(1); this.scene.add(m);
      this.up2.push(s => { const t = (s - at) / 28; m.visible = t > 0 && t < 1; if (!m.visible) return; const e = 1 - (1 - t) ** 2.4, r = (col ? 46 : 56) * (0.6 + rnd(i + 4) * 0.7) * Math.sin(Math.PI * Math.min(1, t * 0.86 + 0.14)); m.position.set(x + Math.cos(a) * v * e * (col ? 0.12 : 1), r * 0.5 + (col ? 620 * e * rnd(i + 8) : 40 * e), Math.sin(a) * v * e * (col ? 0.12 : 1)); m.position.set(x + (m.position.x - x) * sc, m.position.y * sc, m.position.z * sc); m.scale.setScalar(r * sc); }); }
  }
  draw(s: number, u: number, cam: THREE.PerspectiveCamera, bones: Bone[], glow: { p: V3; c: number; i: number }, dark: number, near: V3, back: CanvasRenderingContext2D, front: CanvasRenderingContext2D) {
    this.upd.forEach(f => f(u)); this.up2.forEach(f => f(s));
    const mix = (a: number, b: number) => new THREE.Color(a).lerp(new THREE.Color(b), dark);
    this.sun.target.position.set(0, 0, -200); this.sun.position.set(1150, 1500, 900); this.sun.color.copy(mix(0xfff0d0, 0x8f86ff)); this.sun.intensity = 2.4 - 1.35 * dark; this.hemi.color.copy(mix(0xffe2c4, 0x8a6ad8)); this.hemi.groundColor.copy(mix(0xb98a78, 0x4a2a5a)); this.hemi.intensity = 1.5 - 0.55 * dark;
    const fog = this.scene.fog as THREE.Fog; fog.color.copy(mix(0xffc890, 0x6a3070)); fog.near = 2600; fog.far = 13000; this.cloudM.emissive.copy(mix(0xc98a70, 0x3a2060));
    this.fist.position.set(...glow.p); this.fist.color.set(glow.c); this.fist.intensity = glow.i; this.fist.distance = 2600;
    this.bones.forEach((m, i) => { const b = bones[i]; m.visible = !!b && b.a[1] > 860 - 1300; if (!m.visible) return; const ax = b.a[0] - 960, ay = 860 - b.a[1], bx = b.b[0] - 960, by = 860 - b.b[1], L = Math.hypot(bx - ax, by - ay); m.position.set((ax + bx) / 2, Math.max(4, (ay + by) / 2), b.z ?? 0); m.rotation.set(0, 0, Math.atan2(by - ay, bx - ax) - Math.PI / 2); m.scale.set(b.r, Math.max(b.r, L / 2), b.r); });
    // trời: chân trời đi theo góc ngẩng của máy quay
    const f = new THREE.Vector3(0, 0, -1).applyQuaternion(cam.quaternion), hz = H / 2 + Math.tan(Math.asin(clamp(f.y, -0.98, 0.98))) * H / 2 / Math.tan(rad(cam.fov / 2)), gr = back.createLinearGradient(0, hz - 1500, 0, hz + 60), c = (a: number, b: number) => "#" + mix(a, b).getHexString();
    gr.addColorStop(0, c(0x7d74c4, 0x1a1040)); gr.addColorStop(0.45, c(0xff9a6a, 0x4a1f6a)); gr.addColorStop(0.8, c(0xffc48a, 0xa0406a)); gr.addColorStop(1, c(0xffe0b0, 0xe07060)); back.fillStyle = gr; back.fillRect(0, 0, W, H);
    cam.layers.set(0); this.r.clippingPlanes = []; this.r.shadowMap.needsUpdate = true; this.r.render(this.scene, cam); back.drawImage(this.r.domElement, 0, 0);
    const nrm = f.clone().negate(), pt = new THREE.Vector3(...near).addScaledVector(nrm, 40); cam.layers.set(1); this.r.clippingPlanes = [new THREE.Plane().setFromNormalAndCoplanarPoint(nrm, pt)]; this.r.shadowMap.needsUpdate = false; this.r.render(this.scene, cam); front.clearRect(0, 0, W, H); front.drawImage(this.r.domElement, 0, 0);
  }
}
