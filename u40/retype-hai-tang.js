// Re-set every text element of the owner's "Hai tầng khóa biển" thumbnail in one typeface
// (Be Vietnam Pro, made for Vietnamese diacritics), on top of a copy with the old text erased.
// Usage: NODE_PATH=$(npm root -g) node u40/retype-hai-tang.js <base.png> <out.png>
const fs = require("fs");
const { chromium } = require("playwright");
const [base, out] = process.argv.slice(2);
const W = 2000, H = 1125, INK = "#071018";
const ORANGE = "#ff9a1f", TEAL = "#27e3cf", GOLD = "#f3c24a";
const img = "data:image/png;base64," + fs.readFileSync(base).toString("base64");
const F = `font-family="'Be Vietnam Pro', sans-serif"`;

// panel with cut corners
const plate = (x, y, w, h, c, fill, stroke, sw = 5) =>
  `<path d="M${x + c},${y} L${x + w - c},${y} L${x + w},${y + c} L${x + w},${y + h - c} L${x + w - c},${y + h} L${x + c},${y + h} L${x},${y + h - c} L${x},${y + c} Z" fill="${fill}" stroke="${stroke}" stroke-width="${sw}" stroke-linejoin="round"/>`;
// 3D title text: extrusion, dark outline, gradient face, thin light rim
function title(txt, cx, y, size, face, edge, depth, glow) {
  let s = `<g ${F} font-weight="900" font-size="${size}" text-anchor="middle" letter-spacing="3">`;
  s += `<text x="${cx}" y="${y + depth + 6}" fill="#000" opacity="0.55" filter="url(#blur8)">${txt}</text>`;
  for (let i = depth; i > 0; i -= 1) s += `<text x="${cx}" y="${y + i}" fill="${edge}" stroke="${edge}" stroke-width="14" stroke-linejoin="round">${txt}</text>`;
  s += `<text x="${cx}" y="${y}" fill="none" stroke="${glow}" stroke-width="22" stroke-linejoin="round" opacity="0.35" filter="url(#blur8)">${txt}</text>`;
  s += `<text x="${cx}" y="${y}" fill="url(#${face})" stroke="${INK}" stroke-width="14" stroke-linejoin="round" paint-order="stroke">${txt}</text>`;
  s += `<text x="${cx}" y="${y}" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.55">${txt}</text>`;
  return s + `</g>`;
}
const label = (x, y, size, col, txt, anchor = "middle") =>
  `<text x="${x}" y="${y}" ${F} font-weight="800" font-size="${size}" text-anchor="${anchor}" fill="${col}" stroke="${INK}" stroke-width="8" paint-order="stroke" stroke-linejoin="round" letter-spacing="1">${txt}</text>`;

let s = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<defs>
  <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6c8"/><stop offset="0.45" stop-color="#ffd25a"/><stop offset="0.75" stop-color="#e59a22"/><stop offset="1" stop-color="#b8650f"/></linearGradient>
  <linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.5" stop-color="#d8eef6"/><stop offset="0.8" stop-color="#8fcfe0"/><stop offset="1" stop-color="#4aa6c0"/></linearGradient>
  <linearGradient id="red" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8342a"/><stop offset="1" stop-color="#7d1410"/></linearGradient>
  <linearGradient id="navy" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16293a" stop-opacity="0.96"/><stop offset="1" stop-color="#08131d" stop-opacity="0.96"/></linearGradient>
  <radialGradient id="shade" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#030a12" stop-opacity="0.6"/><stop offset="1" stop-color="#030a12" stop-opacity="0"/></radialGradient>
  <filter id="blur8" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>
  <filter id="sh"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#000" flood-opacity="0.7"/></filter>
</defs>
<image href="${img}" width="${W}" height="${H}"/>
<ellipse cx="1000" cy="215" rx="720" ry="210" fill="url(#shade)"/>`;

// main title
s += title("HAI TẦNG", 1000, 178, 136, "gold", "#5a3208", 9, GOLD);
s += title("KHÓA BIỂN", 1005, 332, 140, "steel", "#0c3846", 9, TEAL);

// badge "BÓC TÁCH 3D"
s += `<g filter="url(#sh)">${plate(150, 226, 420, 104, 26, "url(#red)", GOLD, 6)}${plate(162, 238, 396, 80, 20, "none", "#ffdf8a", 2)}`;
s += `<text x="360" y="296" ${F} font-weight="900" font-size="54" text-anchor="middle" fill="#ffffff" stroke="#4a0a06" stroke-width="6" paint-order="stroke" letter-spacing="2">BÓC TÁCH 3D</text></g>`;

// subtitle plate
s += `<g filter="url(#sh)">${plate(560, 354, 880, 84, 22, "url(#navy)", GOLD, 5)}`;
s += `<text x="1000" y="410" ${F} font-weight="800" font-size="42" text-anchor="middle" letter-spacing="1"><tspan fill="${ORANGE}">BASTION-P</tspan><tspan fill="#ffffff"> &amp; </tspan><tspan fill="${TEAL}">TRƯỜNG SƠN VCS-01</tspan></text></g>`;

// labels on the scene
s += label(270, 512, 42, ORANGE, "BASTION-P");
s += label(1552, 494, 38, TEAL, "TRƯỜNG SƠN");
s += label(1552, 534, 38, TEAL, "VCS-01");
s += `<g filter="url(#sh)">${plate(614, 626, 236, 58, 12, "url(#navy)", ORANGE, 3)}</g>` + label(732, 666, 28, "#ffe1b8", "ĐẠN SIÊU THANH");
s += `<g filter="url(#sh)">${plate(1178, 626, 184, 58, 12, "url(#navy)", TEAL, 3)}</g>` + label(1270, 666, 28, "#c9fbf4", "ĐẠN TỰ CHỦ");

// range boxes (the right one also covers the old corner mark)
const box = (x, col, big, small) =>
  `<g filter="url(#sh)">${plate(x, 942, 290, 150, 22, "url(#navy)", col, 5)}${plate(x + 10, 952, 270, 130, 16, "none", col, 1.5)}</g>` +
  `<text x="${x + 145}" y="1036" ${F} font-weight="900" text-anchor="middle" fill="${col}" stroke="${INK}" stroke-width="8" paint-order="stroke"><tspan font-size="86">${big}</tspan><tspan font-size="44" dx="6">KM</tspan></text>` +
  `<text x="${x + 145}" y="1074" ${F} font-weight="800" font-size="32" text-anchor="middle" fill="#ffffff" letter-spacing="2">${small}</text>`;
s += box(44, ORANGE, "300", "SIÊU THANH");
s += box(1684, TEAL, "80", "TỰ CHỦ");
s += `</svg>`;

(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(`<html><head><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@800;900&display=block"></head><body style="margin:0;background:#000">${s}</body></html>`);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600);
  await p.screenshot({ path: out, clip: { x: 0, y: 0, width: W, height: H } });
  await b.close(); console.log("wrote", out);
})();
