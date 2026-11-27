// node render.mjs still 120 330 ...   → out/still-<frame>.jpg (soát nhanh)
// node render.mjs video               → out/demo.mp4 (chưa có tiếng)
import path from "path";
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
const browserExecutable = process.env.CHROME || "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const [mode, ...frames] = process.argv.slice(2);
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const opts = { serveUrl, id: "BaNhung-ConRoi-Demo", browserExecutable };
const composition = await selectComposition(opts);
if (mode === "still") {
  for (const f of frames) await renderStill({ ...opts, composition, frame: Number(f), output: `out/still-${f}.jpg`, imageFormat: "jpeg", scale: 0.5 });
} else {
  await renderMedia({ ...opts, composition, codec: "h264", outputLocation: "out/demo-silent.mp4", concurrency: 4, timeoutInMilliseconds: 180000, muted: true });
}
console.log("xong");
