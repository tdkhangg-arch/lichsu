// Scene thumbnail for U40 episode 2: Bastion-P launcher (K-340P, 8x8) on a night coast,
// missile making its 90-degree turn toward a grey target ship (no flag, no nationality).
// Usage: NODE_PATH=$(npm root -g) node u40/thumbnail-scene.js [c|d] [out.png]
//   c: pills "BASTION-P + TRUONG SON VCS-01"     d: big "300 KM" number
const path = require("path");
const { chromium } = require("playwright");
const variant = process.argv[2] || "c";
const out = process.argv[3] || path.join(__dirname, `thumbnail-${variant}.png`);
const W = 1280, H = 720, ORANGE = "#ff9a1f", TEAL = "#21e0c8", INK = "#05101b";
const OLIVE = "#56653f", OLIVE_D = "#3b4630", OLIVE_L = "#7d8f5c";
const HORIZON = 470;

let s = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#030914"/><stop offset="0.7" stop-color="#0c2a40"/><stop offset="1" stop-color="#1b4a5e"/></linearGradient>
  <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f3346"/><stop offset="1" stop-color="#04121d"/></linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="0.6" stop-color="#ffb020"/><stop offset="1" stop-color="#ff7a10"/></linearGradient>
  <linearGradient id="tube" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="${OLIVE_D}"/><stop offset="0.45" stop-color="${OLIVE_L}"/><stop offset="1" stop-color="${OLIVE_D}"/></linearGradient>
  <linearGradient id="body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${OLIVE_L}"/><stop offset="1" stop-color="${OLIVE_D}"/></linearGradient>
  <linearGradient id="hull" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b95a1"/><stop offset="1" stop-color="#4f5863"/></linearGradient>
  <radialGradient id="moon" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff4d0" stop-opacity="0.85"/><stop offset="1" stop-color="#fff4d0" stop-opacity="0"/></radialGradient>
  <radialGradient id="flare" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff2c0" stop-opacity="1"/><stop offset="0.35" stop-color="${ORANGE}" stop-opacity="0.7"/><stop offset="1" stop-color="${ORANGE}" stop-opacity="0"/></radialGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="bigglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="16"/></filter>
  <filter id="smoke" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
  <filter id="shadow"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#000" flood-opacity="0.75"/></filter>
  <radialGradient id="fadeL" cx="1" cy="0" r="0.75"><stop offset="0" stop-color="#020812" stop-opacity="0.85"/><stop offset="0.6" stop-color="#020812" stop-opacity="0.5"/><stop offset="1" stop-color="#020812" stop-opacity="0"/></radialGradient>
</defs>
<rect width="${W}" height="${H}" fill="url(#sky)"/>`;
// stars and moon
let seed = 5; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
for (let i = 0; i < 90; i++) s += `<circle cx="${(rnd() * W).toFixed(0)}" cy="${(rnd() * (HORIZON - 60)).toFixed(0)}" r="${(0.6 + rnd() * 1.4).toFixed(1)}" fill="#dbe9ff" opacity="${(0.3 + rnd() * 0.6).toFixed(2)}"/>`;
s += `<circle cx="600" cy="90" r="110" fill="url(#moon)"/><circle cx="600" cy="90" r="26" fill="#fff6dc"/>`;
// sea with moonlight streaks
s += `<rect y="${HORIZON}" width="${W}" height="${H - HORIZON}" fill="url(#sea)"/>`;
for (let i = 0; i < 40; i++) {
  const y = HORIZON + 6 + rnd() * 200, x = 880 + rnd() * 360 - (y - HORIZON) * 0.2, w = 20 + rnd() * 70;
  s += `<line x1="${x.toFixed(0)}" y1="${y.toFixed(0)}" x2="${(x + w).toFixed(0)}" y2="${y.toFixed(0)}" stroke="#cfe4f2" stroke-width="2" opacity="${(0.15 + rnd() * 0.35).toFixed(2)}"/>`;
}
s += `<line x1="0" y1="${HORIZON}" x2="${W}" y2="${HORIZON}" stroke="#5f93b0" stroke-width="2" opacity="0.6"/>`;

// target ship (grey warship, no flag), right side on the horizon
const sx = 860, sy = HORIZON + 10;
s += `<g transform="translate(${sx} ${sy})" filter="url(#shadow)">
  <path d="M-10,250 Q-40,0 0,0" fill="none"/>
  <ellipse cx="120" cy="18" rx="170" ry="8" fill="#9fc3d6" opacity="0.25"/>
  <path d="M-80,0 L300,0 L280,22 L-60,22 Z" fill="url(#hull)" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>
  <path d="M10,0 L10,-22 L70,-22 L70,0 Z M80,0 L80,-38 L150,-38 L150,0 Z M160,0 L160,-20 L210,-20 L210,0 Z" fill="#76808c" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>
  <path d="M105,-38 L110,-82 L120,-82 L125,-38 Z" fill="#5f6873" stroke="${INK}" stroke-width="2.5"/>
  <line x1="96" y1="-66" x2="134" y2="-66" stroke="${INK}" stroke-width="3"/>
  <rect x="108" y="-92" width="14" height="10" fill="#c23b2e" stroke="${INK}" stroke-width="2"/>
  <path d="M240,0 L240,-10 L262,-10 L262,0 Z" fill="#76808c" stroke="${INK}" stroke-width="2.5"/>
  <line x1="262" y1="-6" x2="292" y2="-12" stroke="${INK}" stroke-width="4"/>
  <circle cx="-30" cy="11" r="3" fill="#ffe7a0"/><circle cx="40" cy="11" r="3" fill="#ffe7a0"/><circle cx="190" cy="11" r="3" fill="#ffe7a0"/>
</g>`;
// enemy radar sweep (red) from the ship mast
s += `<path d="M${sx + 115},${sy - 88} L${sx - 300},${sy - 230} A440,440 0 0,0 ${sx - 330},${sy - 60} Z" fill="#ff3b30" opacity="0.10"/>`;
s += `<path d="M${sx + 115},${sy - 88} L${sx - 300},${sy - 230}" stroke="#ff3b30" stroke-width="2" opacity="0.5" stroke-dasharray="6 6"/>`;

// coast: dark sand bank in the foreground with casuarina trees
s += `<path d="M0,585 Q220,560 440,590 Q520,605 600,640 L640,${H} L0,${H} Z" fill="#141b20" stroke="#2a3a45" stroke-width="2"/>`;
for (const [tx, ty, h] of [[560, 625, 120], [610, 640, 90]]) {
  s += `<line x1="${tx}" y1="${ty}" x2="${tx}" y2="${ty - h}" stroke="#0b0f12" stroke-width="6"/>`;
  for (let k = 0; k < 5; k++) s += `<ellipse cx="${tx + (k % 2 ? 14 : -14)}" cy="${ty - h + k * 22}" rx="${28 - k * 2}" ry="12" fill="#0b1310"/>`;
}

// Bastion-P launcher K-340P (MZKT-7930 8x8), side view, cab on the right, tubes raised vertically
const bx = 60, by = 665;   // rear-left corner of the chassis bottom
let t = `<g transform="translate(${bx} ${by})" filter="url(#shadow)">`;
// launch tubes (two, slightly offset) raised to vertical at the rear
t += `<rect x="40" y="-330" width="58" height="300" rx="6" fill="url(#tube)" stroke="${INK}" stroke-width="4"/>`;
t += `<rect x="86" y="-318" width="58" height="288" rx="6" fill="url(#tube)" stroke="${INK}" stroke-width="4"/>`;
for (const y of [-280, -200, -120]) t += `<rect x="38" y="${y}" width="108" height="10" fill="${OLIVE_D}" stroke="${INK}" stroke-width="2"/>`;
// hydraulic lift arm
t += `<line x1="150" y1="-60" x2="110" y2="-200" stroke="#2c3326" stroke-width="12" stroke-linecap="round"/><line x1="150" y1="-60" x2="110" y2="-200" stroke="#8d9a72" stroke-width="5" stroke-linecap="round"/>`;
// chassis and body
t += `<rect x="0" y="-70" width="420" height="40" rx="6" fill="url(#body)" stroke="${INK}" stroke-width="4"/>`;
t += `<rect x="150" y="-110" width="160" height="44" rx="5" fill="${OLIVE}" stroke="${INK}" stroke-width="4"/>`;
// cab
t += `<path d="M320,-30 L320,-120 L390,-120 Q430,-118 440,-80 L446,-30 Z" fill="url(#body)" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>`;
t += `<path d="M386,-110 Q420,-108 428,-82 L386,-82 Z" fill="#1d3442" stroke="${INK}" stroke-width="3"/>`;
t += `<rect x="334" y="-108" width="40" height="26" rx="3" fill="#1d3442" stroke="${INK}" stroke-width="3"/>`;
// stabiliser legs down
t += `<rect x="12" y="-30" width="14" height="38" fill="#2c3326" stroke="${INK}" stroke-width="3"/><rect x="300" y="-30" width="14" height="38" fill="#2c3326" stroke="${INK}" stroke-width="3"/>`;
// 8x8: four axles visible
for (const wx of [70, 150, 300, 380]) t += `<circle cx="${wx}" cy="-18" r="32" fill="#151a1d" stroke="${INK}" stroke-width="4"/><circle cx="${wx}" cy="-18" r="13" fill="#4b5560" stroke="${INK}" stroke-width="3"/>`;
t += `</g>`;
s += t;

// missile: out of the left tube, straight up, 90-degree turn, toward the ship
const mx = bx + 69, my = by - 330;          // top of the first tube
const turnY = 110;
const trail = `M${mx},${my} L${mx},${turnY + 50} Q${mx},${turnY} ${mx + 50},${turnY + 6} L${sx - 40},${sy - 62}`;
// launch smoke at the tube mouth
s += `<ellipse cx="${mx + 10}" cy="${my - 10}" rx="90" ry="40" fill="#c9d3db" opacity="0.35" filter="url(#smoke)"/>`;
s += `<path d="${trail}" fill="none" stroke="${ORANGE}" stroke-width="28" stroke-linecap="round" opacity="0.45" filter="url(#bigglow)"/>`;
s += `<path d="${trail}" fill="none" stroke="#ffd27a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>`;
s += `<path d="${trail}" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>`;
const ex = sx - 40, ey = sy - 62, ang = (Math.atan2(ey - (turnY + 6), ex - (mx + 50)) * 180) / Math.PI;
s += `<circle cx="${ex - 70 * Math.cos(ang * Math.PI / 180)}" cy="${ey - 70 * Math.sin(ang * Math.PI / 180)}" r="40" fill="url(#flare)"/>`;
s += `<g transform="translate(${ex} ${ey}) rotate(${ang.toFixed(1)})" filter="url(#shadow)">
  <rect x="-78" y="-12" width="84" height="24" rx="4" fill="#d8dde4" stroke="${INK}" stroke-width="3"/>
  <path d="M6,-12 L32,0 L6,12 Z" fill="#e9edf2" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>
  <path d="M-78,-12 L-92,-24 L-62,-12 Z M-78,12 L-92,24 L-62,12 Z" fill="#9aa4b0" stroke="${INK}" stroke-width="2.5"/></g>`;

// labels next to the objects
const tag = (x, y, w, col, txt, fg = INK) =>
  `<g filter="url(#shadow)"><rect x="${x}" y="${y}" width="${w}" height="40" rx="20" fill="${col}" stroke="${INK}" stroke-width="3"/>` +
  `<text x="${x + w / 2}" y="${y + 28}" text-anchor="middle" font-family="'Be Vietnam Pro', sans-serif" font-weight="800" font-size="21" fill="${fg}">${txt}</text></g>`;
s += tag(sx - 10, sy + 34, 210, "#6c7682", "TÀU MỤC TIÊU", "#ffffff");
s += tag(bx + 150, by + 8, 230, ORANGE, "XE PHÓNG K-340P");

// left fade and title
s += `<rect width="${W}" height="${H}" fill="url(#fadeL)" opacity="0.9"/>`;
const T = (x, y, size, fill, txt, sw = 10) =>
  `<text x="${x}" y="${y}" text-anchor="end" font-family="'Be Vietnam Pro', sans-serif" font-weight="900" font-size="${size}" fill="${fill}" stroke="${INK}" stroke-width="${sw}" paint-order="stroke">${txt}</text>`;
const R = 1240;
s += `<g filter="url(#shadow)">`;
s += `<rect x="${R - 190}" y="22" width="190" height="40" rx="6" fill="${TEAL}"/><text x="${R - 95}" y="51" text-anchor="middle" font-family="'Be Vietnam Pro', sans-serif" font-weight="900" font-size="26" fill="${INK}">BÓC TÁCH 3D</text>`;
s += T(R, 196, 104, "#ffffff", "HAI TẦNG");
s += T(R, 312, 118, "url(#gold)", "KHÓA BIỂN", 12);
if (variant === "d") {
  s += T(R - 300, 400, 76, ORANGE, "300 KM");
  s += T(R - 252, 392, 52, "#ffffff", "+", 8);
  s += T(R, 400, 76, TEAL, "80 KM");
} else {
  s += tag(R - 270, 340, 270, TEAL, "TRƯỜNG SƠN VCS-01");
  s += `<text x="${R - 296}" y="370" font-family="'Be Vietnam Pro', sans-serif" font-weight="900" font-size="30" fill="#ffffff">+</text>`;
  s += tag(R - 520, 340, 210, ORANGE, "BASTION-P");
}
s += `</g></svg>`;

(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(`<html><head><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@800;900&display=block"></head><body style="margin:0;background:#000">${s}</body></html>`);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  await p.screenshot({ path: out, clip: { x: 0, y: 0, width: W, height: H } });
  await b.close(); console.log("wrote", out);
})();
