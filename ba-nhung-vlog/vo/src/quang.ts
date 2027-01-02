// Quang học thật tính từ chiều sâu cảnh 3D: nhoè theo chuyển động máy quay (chiếu lại từng điểm ảnh về vị trí khung trước) và bokeh khẩu lớn f/1.8.
import * as THREE from "three";
const W = 1920, H = 1080;
const FS = `
precision highp float; uniform sampler2D tC, tD; uniform mat4 inv, prev; uniform float foc, K, mb, zn, zf, ink, fg0; uniform vec3 fogc; varying vec2 vUv;
float lin(float d){ return zn*zf/(zf-d*(zf-zn)); }
// nét mực: chỗ chiều sâu gãy (mép nhà, góc tường, tảng đá) so đạo hàm bậc hai của 1/z nên mặt phẳng nghiêng không bị kẻ nhầm
float iz(vec2 p){ return 1.0/lin(texture2D(tD, p).x); }
vec4 muc(vec4 c, vec2 uv, float z){ if (ink <= 0.0) return c; vec2 e = vec2(1.0/1920.0, 1.0/1080.0)*mix(2.1, 1.0, smoothstep(700.0, 5000.0, z)); float m = iz(uv), a = abs(iz(uv+vec2(e.x,0.0))+iz(uv-vec2(e.x,0.0))-2.0*m), b = abs(iz(uv+vec2(0.0,e.y))+iz(uv-vec2(0.0,e.y))-2.0*m), d = abs(iz(uv+e)+iz(uv-e)-2.0*m); float g = max(max(a,b),d)*z; float k = smoothstep(0.004, 0.013, g)*ink*(1.0-smoothstep(4200.0, 9000.0, z)); c.rgb = mix(c.rgb, vec3(0.02,0.012,0.035)*c.a, k*0.92);
  if (fg0 > 0.0) { float f = smoothstep(900.0, 3400.0, z)*0.34 + smoothstep(2600.0, 8000.0, z)*0.5; c.rgb = mix(c.rgb, fogc*c.a, f*fg0); } return c; }
float coc(float z){ return min(24.0, K*abs(z-foc)/z); }
void main(){
  float d = texture2D(tD, vUv).x, z = lin(d); vec4 w = inv*vec4(vUv*2.0-1.0, d*2.0-1.0, 1.0); w /= w.w; vec4 p = prev*w; vec2 vel = p.w > 0.0 ? (vUv-(p.xy/p.w*0.5+0.5))*mb : vec2(0.0);
  float L = length(vel*vec2(1.0,0.5625)); if (L > 0.07) vel *= 0.07/L; float c0 = d >= 1.0 ? 0.0 : coc(z); vec2 px = vec2(1.0/1920.0, 1.0/1080.0);
  float R = c0; for (int i=0;i<6;i++){ float a = float(i)*1.0472; float zs = lin(texture2D(tD, vUv+vec2(cos(a),sin(a))*px*12.0).x); if (zs < zf*0.98) R = max(R, min(coc(zs), 14.0)); }
  if (R < 0.7 && L < 0.0012) { gl_FragColor = muc(texture2D(tC, vUv), vUv, z); } else {
    float j = fract(52.9829189*fract(dot(gl_FragCoord.xy, vec2(0.06711056,0.00583715)))); vec4 s = texture2D(tC, vUv); float n = 1.0;
    for (int i=0;i<30;i++){ float f = (float(i)+j)/30.0, r = sqrt(f), a = float(i)*2.399963+j*6.2832; vec2 o = vec2(cos(a),sin(a))*r*R; float t = fract(float(i)*0.618034+j)-0.5; vec2 q = vUv+o*px+vel*t; float ds = texture2D(tD, q).x, zs = lin(ds); vec4 c = muc(texture2D(tC, q), q, zs); float cs = ds >= 1.0 ? c0 : coc(zs);
      float k = zs < z-60.0 ? smoothstep(r*R-2.0, r*R+1.0, cs) : smoothstep(r*R-2.0, r*R+1.0, max(min(cs,c0*1.5), 0.0)); k = max(k, L > 0.0012 ? 0.25 : 0.02); float hi = 1.0+2.6*smoothstep(0.7,1.6,max(c.r,max(c.g,c.b)))*step(3.0,R); s += c*k*hi; n += k*hi; }
    gl_FragColor = s/n; }
  #include <colorspace_fragment>
}`;
export class Quang { ink = 0; fog = 0; fogc = new THREE.Color("#a04a38");
  rt = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType, depthTexture: new THREE.DepthTexture(W, H, THREE.UnsignedIntType) }); sc = new THREE.Scene(); cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); m: THREE.ShaderMaterial;
  constructor() { this.m = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, transparent: true, blending: THREE.NoBlending, uniforms: { tC: { value: this.rt.texture }, tD: { value: this.rt.depthTexture }, inv: { value: new THREE.Matrix4() }, prev: { value: new THREE.Matrix4() }, foc: { value: 1 }, K: { value: 1 }, mb: { value: 1 }, zn: { value: 20 }, ink: { value: 0 }, fg0: { value: 0 }, fogc: { value: new THREE.Color() }, zf: { value: 30000 } }, vertexShader: "varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }", fragmentShader: FS }); const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.m); q.frustumCulled = false; this.sc.add(q); }
  render(r: THREE.WebGLRenderer, scene: THREE.Scene, cam: THREE.PerspectiveCamera, prev: THREE.PerspectiveCamera, foc: number, K: number) {
    r.setRenderTarget(this.rt); r.clear(); r.render(scene, cam); r.setRenderTarget(null); const u = this.m.uniforms, vp = (c: THREE.PerspectiveCamera) => new THREE.Matrix4().multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse);
    u.inv.value.copy(vp(cam).invert()); u.prev.value.copy(vp(prev)); u.foc.value = foc; u.ink.value = this.ink; u.fg0.value = this.fog; (u.fogc.value as THREE.Color).copy(this.fogc); u.K.value = K; u.zn.value = cam.near; u.zf.value = cam.far; const cp = r.clippingPlanes; r.clippingPlanes = []; const sh = r.shadowMap.needsUpdate; r.shadowMap.needsUpdate = false; r.render(this.sc, this.cam); r.clippingPlanes = cp; r.shadowMap.needsUpdate = sh; }
}
// ---------- tia sáng xuyên bụi: vùng trời quanh mặt trời quét nhoè ra xa tâm, nhà cửa che thì thành vệt tối ----------
let a: HTMLCanvasElement | null = null, b: HTMLCanvasElement | null = null; const mk = () => Object.assign(document.createElement("canvas"), { width: 320, height: 180 });
export function rays(solid: CanvasImageSource, sx: number, sy: number, col: string): { c: HTMLCanvasElement; k: number } | null {
  const k = Math.min(1, Math.max(0, 1 - Math.max(0, Math.abs(sx - 960) - 960, (Math.abs(sy - 540) - 540) * 1.6) / 900)); if (k <= 0.02) return null; a ??= mk(); b ??= mk(); const x = sx / 6, y = sy / 6, g = a.getContext("2d")!, h = b.getContext("2d")!;
  g.globalCompositeOperation = "copy"; const q = g.createRadialGradient(x, y, 0, x, y, 210); q.addColorStop(0, col); q.addColorStop(0.3, col + "99"); q.addColorStop(1, col + "00"); g.fillStyle = q; g.fillRect(0, 0, 320, 180); g.globalCompositeOperation = "destination-out"; g.drawImage(solid, 0, 0, 320, 180); g.globalCompositeOperation = "source-over";
  let s = a, d = b; for (let i = 0; i < 6; i++) { const e = d.getContext("2d")!; e.setTransform(1, 0, 0, 1, 0, 0); e.globalCompositeOperation = "copy"; e.globalAlpha = 0.56; e.drawImage(s, 0, 0); e.globalCompositeOperation = "lighter"; const z = 1 + 0.022 * 2 ** i; e.globalAlpha = 0.5; e.setTransform(z, 0, 0, z, x * (1 - z), y * (1 - z)); e.drawImage(s, 0, 0); e.setTransform(1, 0, 0, 1, 0, 0); e.globalAlpha = 1; [s, d] = [d, s]; }
  void h; return { c: s, k }; }
