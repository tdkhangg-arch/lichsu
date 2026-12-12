// Thumbnail for U40 episode 2 "Hai tầng khóa biển" (1280x720).
// Needs the npm packages world-atlas@2.0.2 and topojson-client@3.1.0 (point NODE_PATH at them).
// Usage: NODE_PATH=<dir>/node_modules node u40/thumbnail.js [variant] [out.png]
//   variant "a" (default): map with both range rings and the missile's 90-degree turn
//   variant "b": same map, big "300 KM" / "80 KM" numbers instead of the subtitle
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const topo = require("topojson-client");
const world = require("world-atlas/countries-10m.json");

const variant = process.argv[2] || "a";
const out = process.argv[3] || path.join(__dirname, `thumbnail-${variant}.png`);
const W = 1280, H = 720;
const ORANGE = "#ff9a1f", TEAL = "#21e0c8", INK = "#05101b";

// map window (lon/lat) drawn into the right part of the frame
const lon0 = 99, lon1 = 121, lat0 = 7, lat1 = 24;
const mx0 = 470, mx1 = 1300;                 // map spans a little past the right edge
const kx = (mx1 - mx0) / (lon1 - lon0);
const ky = kx / Math.cos((15 * Math.PI) / 180);  // equirectangular, corrected at 15°N
const P = (lon, lat) => [mx0 + (lon - lon0) * kx, H / 2 - (lat - (lat0 + lat1) / 2) * ky];
const KM = 1 / 111.2;                        // degrees of latitude per km

function pathOf(geom) {
  const polys = geom.type === "Polygon" ? [geom.coordinates] : geom.coordinates;
  let d = "";
  for (const poly of polys) for (const ring of poly) {
    if (!ring.some(([lo, la]) => lo > lon0 - 6 && lo < lon1 + 6 && la > lat0 - 6 && la < lat1 + 6)) continue;
    ring.forEach(([lo, la], i) => { const [x, y] = P(lo, la); d += `${i ? "L" : "M"}${x.toFixed(1)},${y.toFixed(1)}`; });
    d += "Z";
  }
  return d;
}
const countries = topo.feature(world, world.objects.countries).features;
const vn = countries.find(f => f.id === "704");
let land = "";
for (const f of countries) if (f !== vn) land += pathOf(f.geometry);
const vnPath = pathOf(vn.geometry);

// range ring around a point: radius in km, drawn as a closed path
function ring(lat, lon, km) {
  let d = "";
  for (let a = 0; a <= 360; a += 3) {
    const r = (a * Math.PI) / 180;
    const la = lat + km * KM * Math.sin(r), lo = lon + (km * KM * Math.cos(r)) / Math.cos((lat * Math.PI) / 180);
    const [x, y] = P(lo, la); d += `${a ? "L" : "M"}${x.toFixed(1)},${y.toFixed(1)}`;
  }
  return d + "Z";
}
const binhThuan = [10.93, 108.1];
const tsSites = [[20.86, 106.68], [16.05, 108.2], [12.25, 109.19], [10.35, 107.08], [18.68, 105.69]];

// missile: rises from the launcher on the Binh Thuan coast, turns 90 degrees, heads out to sea
const [lx, ly] = P(binhThuan[1], binhThuan[0]);
const turnY = ly - 150, endX = lx + 330, endY = turnY - 40;
const trail = `M${lx},${ly} L${lx},${turnY + 40} Q${lx},${turnY} ${lx + 40},${turnY - 4} L${endX},${endY}`;
const ang = (Math.atan2(endY - (turnY - 4), endX - (lx + 40)) * 180) / Math.PI;

const T = (x, y, size, fill, txt, extra = "") =>
  `<text x="${x}" y="${y}" font-family="'Be Vietnam Pro', sans-serif" font-weight="900" font-size="${size}" fill="${fill}" ${extra}>${txt}</text>`;
const pill = (x, y, w, col, txt) =>
  `<rect x="${x}" y="${y}" width="${w}" height="54" rx="27" fill="${col}" stroke="${INK}" stroke-width="4"/>` +
  `<text x="${x + w / 2}" y="${y + 37}" text-anchor="middle" font-family="'Be Vietnam Pro', sans-serif" font-weight="800" font-size="27" fill="${INK}">${txt}</text>`;

let s = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<defs>
  <radialGradient id="bg" cx="0.72" cy="0.55" r="0.9"><stop offset="0" stop-color="#0d3550"/><stop offset="0.55" stop-color="#081e30"/><stop offset="1" stop-color="#030b14"/></radialGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="0.6" stop-color="#ffb020"/><stop offset="1" stop-color="#ff7a10"/></linearGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="bigglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
  <filter id="shadow"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#000" flood-opacity="0.7"/></filter>
  <linearGradient id="fadeL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#030b14" stop-opacity="0.95"/><stop offset="0.42" stop-color="#030b14" stop-opacity="0.75"/><stop offset="0.62" stop-color="#030b14" stop-opacity="0"/></linearGradient>
</defs>
<rect width="${W}" height="${H}" fill="url(#bg)"/>`;
// HUD grid
for (let x = 0; x <= W; x += 40) s += `<line x1="${x}" y1="0" x2="${x}" y2="${H}" stroke="#2a6f8f" stroke-width="1" opacity="0.13"/>`;
for (let y = 0; y <= H; y += 40) s += `<line x1="0" y1="${y}" x2="${W}" y2="${y}" stroke="#2a6f8f" stroke-width="1" opacity="0.13"/>`;
// land
s += `<path d="${land}" fill="#16324a" stroke="#2d5b7c" stroke-width="1.2"/>`;
s += `<path d="${vnPath}" fill="#1d4a63" stroke="${TEAL}" stroke-width="3" opacity="0.95" filter="url(#glow)"/>`;
// outer layer: Bastion-P 300 km
s += `<path d="${ring(...binhThuan, 300)}" fill="${ORANGE}" fill-opacity="0.10" stroke="${ORANGE}" stroke-width="4" stroke-dasharray="14 8" filter="url(#glow)"/>`;
// inner layer: Truong Son 80 km rings along the coast
for (const [la, lo] of tsSites) s += `<path d="${ring(la, lo, 80)}" fill="${TEAL}" fill-opacity="0.16" stroke="${TEAL}" stroke-width="3" filter="url(#glow)"/>`;
// missile trail with the 90-degree turn
s += `<path d="${trail}" fill="none" stroke="${ORANGE}" stroke-width="26" stroke-linecap="round" opacity="0.45" filter="url(#bigglow)"/>`;
s += `<path d="${trail}" fill="none" stroke="#ffd27a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>`;
s += `<path d="${trail}" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>`;
// missile body at the end of the trail
s += `<g transform="translate(${endX} ${endY}) rotate(${ang.toFixed(1)})" filter="url(#shadow)">
  <rect x="-62" y="-11" width="70" height="22" rx="4" fill="#d8dde4" stroke="${INK}" stroke-width="3"/>
  <path d="M8,-11 L30,0 L8,11 Z" fill="#e9edf2" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>
  <path d="M-62,-11 L-74,-22 L-48,-11 Z M-62,11 L-74,22 L-48,11 Z" fill="#9aa4b0" stroke="${INK}" stroke-width="2.5"/>
  <circle cx="-66" cy="0" r="9" fill="#ffe27a" filter="url(#glow)"/></g>`;
// launcher point
s += `<circle cx="${lx}" cy="${ly}" r="9" fill="${ORANGE}" stroke="#fff" stroke-width="3" filter="url(#glow)"/>`;
// range labels on the map
const [rx, ry] = P(binhThuan[1] + 300 * KM / Math.cos(0.19) * 0.72, binhThuan[0] - 300 * KM * 0.72);
s += `<text x="${rx}" y="${ry}" font-family="'Be Vietnam Pro', sans-serif" font-weight="900" font-size="34" fill="${ORANGE}" stroke="${INK}" stroke-width="6" paint-order="stroke" filter="url(#shadow)">300 KM</text>`;
const [tx, ty] = P(109.4, 16.3);
s += `<text x="${tx}" y="${ty}" font-family="'Be Vietnam Pro', sans-serif" font-weight="900" font-size="28" fill="${TEAL}" stroke="${INK}" stroke-width="6" paint-order="stroke">80 KM</text>`;
// left fade so the text reads
s += `<rect width="${W}" height="${H}" fill="url(#fadeL)"/>`;
// title
s += `<g filter="url(#shadow)">`;
s += `<rect x="44" y="44" width="190" height="44" rx="6" fill="${TEAL}"/>`;
s += `<text x="139" y="76" text-anchor="middle" font-family="'Be Vietnam Pro', sans-serif" font-weight="900" font-size="26" fill="${INK}">BÓC TÁCH 3D</text>`;
s += T(40, 214, 124, "#ffffff", "HAI TẦNG", `stroke="${INK}" stroke-width="10" paint-order="stroke"`);
s += T(40, 352, 138, "url(#gold)", "KHÓA BIỂN", `stroke="${INK}" stroke-width="12" paint-order="stroke"`);
if (variant === "b") {
  s += T(44, 470, 88, ORANGE, "300 KM", `stroke="${INK}" stroke-width="10" paint-order="stroke"`);
  s += T(412, 460, 60, "#ffffff", "+", `stroke="${INK}" stroke-width="8" paint-order="stroke"`);
  s += T(466, 470, 88, TEAL, "80 KM", `stroke="${INK}" stroke-width="10" paint-order="stroke"`);
  s += `<text x="46" y="520" font-family="'Be Vietnam Pro', sans-serif" font-weight="800" font-size="30" fill="#ffffff">BASTION-P  ·  TRƯỜNG SƠN VCS-01</text>`;
} else {
  s += pill(44, 402, 300, ORANGE, "BASTION-P");
  s += `<text x="358" y="442" font-family="'Be Vietnam Pro', sans-serif" font-weight="900" font-size="34" fill="#ffffff">+</text>`;
  s += pill(392, 402, 360, TEAL, "TRƯỜNG SƠN VCS-01");
  s += `<text x="46" y="510" font-family="'Be Vietnam Pro', sans-serif" font-weight="800" font-size="32" fill="#d9eef7">Siêu thanh nhập khẩu · Cận âm tự chủ</text>`;
}
s += `</g></svg>`;

(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(`<html><head><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@800;900&display=block"></head><body style="margin:0;background:#000">${s}</body></html>`);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  await p.screenshot({ path: out, clip: { x: 0, y: 0, width: W, height: H } });
  await b.close(); console.log("wrote", out);
})();
