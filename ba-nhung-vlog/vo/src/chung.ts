// Chữ đập vào hình, dùng chung cho mọi trận.
import { Easing } from "remotion"; type G2 = CanvasRenderingContext2D; const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x)), oc = Easing.out(Easing.cubic);
export const chu = (e: G2, s: string, x: number, y: number, co: number, u: number, a: number, col = "#fff", goc = -0.03) => { if (a <= 0) return; const z = 1 + 0.55 * (1 - oc(cl(u / 0.16))); e.save(); e.translate(x, y); e.rotate(goc); e.scale(z, z); e.globalAlpha = a; e.font = `900 ${co}px Inter, Arial Black, Arial`; e.textAlign = "center"; e.lineJoin = "round"; e.strokeStyle = "#150a18"; e.lineWidth = co * 0.15; e.strokeText(s, 0, 0); e.fillStyle = col; e.fillText(s, 0, 0); e.restore(); };
export const sap = 0;
