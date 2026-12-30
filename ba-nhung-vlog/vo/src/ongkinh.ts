// Ngôn ngữ ống kính: vật mờ sát máy quay (tiền cảnh), nền nhoè theo hướng / xoáy ra từ điểm va chạm, xoá phông khi quay cận, chữ và sơ đồ phấn nằm trên mặt đường.
import * as THREE from "three";
import { Cam, V3, camera, proj } from "./sky3d";
import { rnd } from "./world3d";
type G2 = CanvasRenderingContext2D; type Pj = (v: V3) => { x: number; y: number; k: number };
const mk = (w: number, h: number) => Object.assign(document.createElement("canvas"), { width: w, height: h });
let tmp: HTMLCanvasElement | null = null;
const copy = (g: G2, blur = 0) => { tmp ??= mk(960, 540); const t = tmp.getContext("2d")!; t.globalCompositeOperation = "copy"; t.filter = blur ? `blur(${blur}px)` : "none"; t.drawImage(g.canvas, 0, 0, 960, 540); t.filter = "none"; return tmp; };
const over = (g: G2, n: number, f: (u: number) => void) => { for (let i = 0; i < n; i++) { g.save(); g.globalAlpha = 1 / (i + 1.6); f((i + 1) / n); g.restore(); } };
/** nhoè dọc theo hướng chuyển động (dx, dy điểm ảnh) */
export function smear(g: G2, dx: number, dy: number) { const L = Math.hypot(dx, dy); if (L < 9) return; const c = copy(g, L > 150 ? 5 : 0), n = Math.min(26, 4 + Math.round(L / 14)); over(g, n, u => { const q = u % 1 === 0 ? 0.5 : ((u * n) % 2 ? 1 : -1) * u * 0.5; g.drawImage(c, dx * q, dy * q, 1920, 1080); }); }
/** nhoè toả tròn từ điểm (x, y); tw = độ xoáy (radian) */
export function burst(g: G2, x: number, y: number, k: number, tw = 0) { if (k < 0.012) return; const c = copy(g); over(g, 10, u => { g.translate(x, y); g.rotate(tw * u); g.scale(1 + k * u, 1 + k * u); g.translate(-x, -y); g.drawImage(c, 0, 0, 1920, 1080); }); }
/** ánh sáng toả ra từ lớp hiệu ứng */
export function toa(g: G2, k: number) { if (k <= 0) return; const c = copy(g, 9); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = "lighter"; g.globalAlpha = k; g.drawImage(c, 0, 0, 1920, 1080); g.restore(); }
/** xoá phông */
export function dof(g: G2, r: number) { if (r < 0.5) return; const c = copy(g, r / 2); g.drawImage(c, -8, -5, 1936, 1090); }

// ---------- vật tiền cảnh: vẽ một lần, làm mờ sẵn, viền sáng theo tông cảnh ----------
export type Fg = [kind: "la" | "da" | "cot" | "co" | "go", x: number, y: number, size: number];
const set: Record<string, HTMLCanvasElement> = {};
function sprite(kind: string, dark: string, rim: string) { return set[kind + dark + rim] ??= (() => {
  const S = 512, a = mk(S, S), g = a.getContext("2d")!; g.fillStyle = dark; g.strokeStyle = dark; g.lineCap = "round"; g.lineJoin = "round";
  if (kind === "la") { for (let b = 0; b < 5; b++) { const an = 0.35 + b * 0.36; let x = 40, y = 30; g.lineWidth = 9; g.beginPath(); g.moveTo(x, y); for (let i = 0; i < 9; i++) { x += Math.cos(an + i * 0.03) * 38; y += Math.sin(an + i * 0.05) * 38; g.lineTo(x, y); } g.stroke(); for (let i = 1; i < 10; i++) for (const s of [-1, 1]) { const px = 40 + Math.cos(an + 0.1) * 38 * i, py = 30 + Math.sin(an + 0.15) * 38 * i; g.save(); g.translate(px, py); g.rotate(an + s * 0.9 + rnd(b * 20 + i) * 0.4); g.beginPath(); g.ellipse(30, 0, 34, 15, 0, 0, 7); g.fill(); g.restore(); } } }
  if (kind === "da") { for (const [cx, cy, r, k] of [[190, 390, 190, 1], [390, 440, 130, 9], [60, 470, 110, 17]]) { g.beginPath(); for (let i = 0; i < 11; i++) { const q = i / 11 * 6.283, R = r * (0.78 + 0.34 * rnd(i + k)); g.lineTo(cx + Math.cos(q) * R, cy + Math.sin(q) * R * 0.8); } g.closePath(); g.fill(); } }
  if (kind === "cot") { g.fillRect(200, 0, 100, S); g.fillRect(172, 60, 156, 40); g.fillRect(180, 400, 140, 34); }
  if (kind === "co") for (let i = 0; i < 46; i++) { const x = 20 + rnd(i) * 470, h = 160 + 280 * rnd(i + 50), b = (rnd(i + 90) - 0.5) * 190; g.beginPath(); g.moveTo(x - 11, S); g.quadraticCurveTo(x + b * 0.3, S - h * 0.6, x + b, S - h); g.quadraticCurveTo(x + b * 0.3 + 18, S - h * 0.5, x + 13, S); g.fill(); }
  if (kind === "go") { g.save(); g.translate(256, 300); g.rotate(-0.5); g.fillRect(-330, -44, 660, 88); g.rotate(0.95); g.fillRect(-300, -34, 560, 62); g.restore(); }
  const m = mk(S, S), q = m.getContext("2d")!; q.drawImage(a, 0, 0); q.globalCompositeOperation = "source-out"; q.drawImage(a, -9, 9); q.globalCompositeOperation = "source-in"; q.fillStyle = rim; q.fillRect(0, 0, S, S); // viền sáng phía mặt trời
  const o = mk(S + 120, S + 120), p = o.getContext("2d")!; p.filter = "blur(13px)"; p.drawImage(a, 60, 60); p.globalAlpha = 0.8; p.drawImage(m, 60, 60); return o; })(); }
/** cắm vật vào không gian ngay trước ống kính lúc giữa cú máy, nên khi máy chạy nó trôi đúng thị sai */
export function fore(g: G2, pj: Pj, mid: Cam, L: Fg[], dark: string, rim: string, t: number) {
  const cm = camera(mid), D = 620, h = Math.tan((mid.fov ?? 40) * Math.PI / 360) * D, w = h * 16 / 9;
  L.forEach(([kind, x, y, size], i) => { const p = new THREE.Vector3(x * w, y * h, -D).applyMatrix4(cm.matrixWorld), q = pj([p.x, p.y, p.z]); if (!q.k) return; const R = size * h * 2 * q.k; if (R > 2600 || q.x < -R || q.x > 1920 + R || q.y < -R || q.y > 1080 + R) return;
    g.save(); g.translate(q.x, q.y); g.rotate(mid.r * -0.0174 + (kind === "la" || kind === "co" ? 0.05 * Math.sin(t * 0.09 + i * 2) : 0)); g.scale(x > 0 && kind !== "cot" ? -1 : 1, 1); g.globalAlpha = 0.95; g.drawImage(sprite(kind, dark, rim), -R / 2, -R / 2, R, R); g.restore(); }); }

// ---------- chữ và nét phấn trên mặt phẳng 3D ----------
const texts: Record<string, HTMLCanvasElement> = {};
const phan = (s: string, font: string) => texts[s] ??= (() => { const c = mk(1024, 256), g = c.getContext("2d")!; g.font = `900 190px ${font}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#fffaf0"; g.fillText(s, 512, 134, 1000); g.globalCompositeOperation = "destination-out"; for (let i = 0; i < 2600; i++) { g.globalAlpha = 0.25 + 0.6 * rnd(i + 0.5); g.fillRect(rnd(i) * 1024, rnd(i + 7) * 256, 2 + 9 * rnd(i + 3), 1.5 + 2 * rnd(i + 4)); } return c; })();
/** o = tâm, u = hướng ngang chữ, w = hướng xuống dòng (đơn vị), W = bề ngang; op hiện dần từ trái sang phải theo k */
export function quad(g: G2, pj: Pj, c: HTMLCanvasElement, o: V3, u: V3, w: V3, W: number, H: number, k0 = 0, k1 = 1, op = 1, N = 6, M = 24) {   // dán ảnh lên mặt phẳng 3D, chỉ hiện phần dọc k0..k1
  const P = (a: number, b: number) => pj([o[0] + u[0] * a * W + w[0] * b * H, o[1] + u[1] * a * W + w[1] * b * H, o[2] + u[2] * a * W + w[2] * b * H]), sw = c.width / N, sh = c.height / M; g.save(); g.globalAlpha = op;
  for (let j = Math.floor(k0 * M); j < k1 * M; j++) for (let i = 0; i < N; i++) { const a = P(i / N - 0.5, j / M), b = P((i + 1) / N - 0.5, j / M), d = P(i / N - 0.5, (j + 1) / M); if (!a.k || !b.k || !d.k) continue; g.setTransform((b.x - a.x) / sw, (b.y - a.y) / sw, (d.x - a.x) / sh, (d.y - a.y) / sh, a.x, a.y); g.drawImage(c, i * sw, j * sh, sw, sh, 0, 0, sw + 0.6, sh + 0.6); } g.restore(); }
export function chalk(g: G2, pj: Pj, s: string, font: string, o: V3, u: V3, w: V3, W: number, k: number, op = 0.9) {
  if (k <= 0 || op <= 0) return; const c = phan(s, font), N = 32, M = 4, H = W / 4, P = (a: number, b: number) => pj([o[0] + u[0] * a * W + w[0] * b * H, o[1] + u[1] * a * W + w[1] * b * H, o[2] + u[2] * a * W + w[2] * b * H]);
  g.save(); g.globalAlpha = op; for (let i = 0; i < N * Math.min(1, k); i++) for (let j = 0; j < M; j++) { const a = P(i / N - 0.5, j / M - 0.5), b = P((i + 1) / N - 0.5, j / M - 0.5), d = P(i / N - 0.5, (j + 1) / M - 0.5); if (!a.k || !b.k || !d.k) continue; const sw = 1024 / N, sh = 256 / M; g.setTransform((b.x - a.x) / sw, (b.y - a.y) / sw, (d.x - a.x) / sh, (d.y - a.y) / sh, a.x, a.y); g.drawImage(c, i * sw, j * sh, sw, sh, 0, 0, sw + 0.7, sh + 0.7); } g.restore(); }
export function net(g: G2, pj: Pj, P: V3[], k: number, w = 5, dash: number[] = []) { const q = P.map(pj), n = Math.floor((q.length - 1) * Math.min(1, k)); if (n < 1) return; g.save(); g.strokeStyle = "#fffaf0"; g.lineCap = "round"; g.setLineDash(dash); for (const [o, a] of [[0, 0.8], [2.2, 0.3]]) { g.globalAlpha = a; g.lineWidth = w * (o ? 0.5 : 1); g.beginPath(); let on = false; for (let i = 0; i <= n; i++) { if (!q[i].k) { on = false; continue; } const x = q[i].x + o + 1.4 * Math.sin(i * 2.7), y = q[i].y - o + 1.4 * Math.cos(i * 3.1); on ? g.lineTo(x, y) : g.moveTo(x, y); on = true; } g.stroke(); } g.restore(); }
export { proj };
