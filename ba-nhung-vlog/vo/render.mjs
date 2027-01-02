// node render.mjs still 120 330 ...   → out/still-<frame>.jpg (soát nhanh)
// COMP=BaNhung-Vo-3D: nhân vật 2D trong cảnh 3D; OUT=...: tên file; FROM/TO: chỉ xuất một đoạn khung
// node render.mjs video               → out/demo.mp4 (chưa có tiếng)
import path from "path";
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
const browserExecutable = process.env.CHROME || "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const [mode, ...frames] = process.argv.slice(2);
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const opts = { serveUrl, id: process.env.COMP || "BaNhung-Vo-Demo", browserExecutable, chromiumOptions: { gl: "swangle" }, timeoutInMilliseconds: 180000 };
const composition = await selectComposition(opts);
if (mode === "still") {
  for (const f of frames) await renderStill({ ...opts, composition, frame: Number(f), output: `out/still-${f}.jpg`, imageFormat: "jpeg", scale: Number(process.env.SCALE || 0.5) });
} else {
  await renderMedia({ ...opts, composition, codec: "h264", outputLocation: process.env.OUT || "out/demo-silent.mp4", concurrency: Number(process.env.CC || 4), frameRange: process.env.TO ? [Number(process.env.FROM || 0), Number(process.env.TO)] : null, timeoutInMilliseconds: 180000, muted: true });
}
console.log("xong");
