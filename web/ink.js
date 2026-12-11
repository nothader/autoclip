// InkFrame: code-drawn illustrated story engine for "Do The Do".
// Flat colour + ink outline comic style, one illustrated shot per line, slow camera moves, paper grain, serif captions.
// renderFrame(t) -> JPEG data URL. Deterministic.
const P = new URLSearchParams(location.search);
const S = await (await fetch(P.get('story'))).json();
const W = S.width, H = S.height, PORTRAIT = H > W, U = Math.min(W, H) / 1080, WS = PORTRAIT ? W / 1080 : W / 1500;
const out = document.getElementById('out'); out.width = W; out.height = H;
const ctx = out.getContext('2d');
const INK = '#1d1512', LW = 5;
const STICK = S.style === 'stick', PAPER = '#FDFDFC';
let SK = 0;   // 0 = full colour; >0 = wash colours toward paper by (1-SK) (stick style backgrounds/props)
const _cc = document.createElement('canvas').getContext('2d');
function washCol(v, a) {
  if (typeof v !== 'string') return PAPER;
  _cc.fillStyle = '#000'; _cc.fillStyle = v; const n = _cc.fillStyle;
  let r, g, b, al = 1;
  if (n[0] === '#') { r = parseInt(n.slice(1, 3), 16); g = parseInt(n.slice(3, 5), 16); b = parseInt(n.slice(5, 7), 16); }
  else { const m = n.match(/[\d.]+/g).map(Number); [r, g, b] = m; al = m[3] ?? 1; }
  const P = [253, 253, 252]; const mix = (c, i) => Math.round(P[i] + (c - P[i]) * a);
  return `rgba(${mix(r, 0)},${mix(g, 1)},${mix(b, 2)},${al})`;
}
if (STICK) {
  const D = CanvasRenderingContext2D.prototype;
  const fs = Object.getOwnPropertyDescriptor(D, 'fillStyle'), ss = Object.getOwnPropertyDescriptor(D, 'strokeStyle'), lw = Object.getOwnPropertyDescriptor(D, 'lineWidth');
  Object.defineProperty(ctx, 'fillStyle', { get() { return fs.get.call(ctx); }, set(v) { fs.set.call(ctx, SK ? washCol(v, SK) : v); } });
  Object.defineProperty(ctx, 'strokeStyle', { get() { return ss.get.call(ctx); }, set(v) { ss.set.call(ctx, SK ? 'rgba(45,42,40,0.78)' : v); } });
  Object.defineProperty(ctx, 'lineWidth', { get() { return lw.get.call(ctx); }, set(v) { lw.set.call(ctx, SK ? Math.max(2, v * 0.6) : v); } });
}

// ───────── helpers ─────────
function rng(seed) { let a = (seed * 2654435761) >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = x => { x = clamp(x); return x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2; };
const back = x => { x = clamp(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, k) => a + (b - a) * k;
function shade(hex, f) {   // f<0 darker, f>0 lighter
  const n = parseInt(hex.slice(1), 16); let r = n >> 16, g = n >> 8 & 255, b = n & 255;
  if (f < 0) { r *= 1 + f; g *= 1 + f; b *= 1 + f; } else { r += (255 - r) * f; g += (255 - g) * f; b += (255 - b) * f; }
  return `rgb(${r | 0},${g | 0},${b | 0})`;
}
function ink(fill, lw = LW, stroke = INK) { if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (lw) { ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.stroke(); } }
function rect(x, y, w, h, fill, lw = LW) { ctx.beginPath(); ctx.rect(x, y, w, h); ink(fill, lw); }
function rr(x, y, w, h, r, fill, lw = LW) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ink(fill, lw); }
function ell(x, y, rx, ry, fill, lw = LW, rot = 0) { ctx.beginPath(); ctx.ellipse(x, y, Math.abs(rx), Math.abs(ry), rot, 0, Math.PI * 2); ink(fill, lw); }
function poly(pts, fill, lw = LW, close = true) { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]); if (close) ctx.closePath(); ink(fill, lw); }
function line(pts, w = LW, col = INK) { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]); ctx.lineWidth = w; ctx.strokeStyle = col; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke(); }
function curve(a, c, b, w = LW, col = INK) { ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.quadraticCurveTo(c[0], c[1], b[0], b[1]); ctx.lineWidth = w; ctx.strokeStyle = col; ctx.lineCap = 'round'; ctx.stroke(); }
function blob(cx, cy, r, n, seed, wob = 0.2) { const R = rng(seed); ctx.beginPath(); const pts = []; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; const rr2 = r * (1 + (R() - 0.5) * wob * 2); pts.push([cx + Math.cos(a) * rr2, cy + Math.sin(a) * rr2 * 0.85]); }
  ctx.moveTo((pts[0][0] + pts[n - 1][0]) / 2, (pts[0][1] + pts[n - 1][1]) / 2);
  for (let i = 0; i < n; i++) { const p = pts[i], q = pts[(i + 1) % n]; ctx.quadraticCurveTo(p[0], p[1], (p[0] + q[0]) / 2, (p[1] + q[1]) / 2); } ctx.closePath(); }

// ───────── palettes (time of day) ─────────
const TOD = {
  day: { sky: ['#8fd0ff', '#fff2d2'], light: '#fff6dd', tint: 'rgba(255,240,210,0.06)', sun: '#fff3b0', amb: 0 },
  golden: { sky: ['#ff8f5a', '#ffd89a'], light: '#ffe2a8', tint: 'rgba(255,150,60,0.12)', sun: '#fff0a0', amb: 0 },
  dusk: { sky: ['#3a2b6e', '#ff7e63'], light: '#ffb48a', tint: 'rgba(120,60,140,0.14)', sun: '#ffd27a', amb: -0.1 },
  night: { sky: ['#0b1433', '#2b3a73'], light: '#ffd58a', tint: 'rgba(20,40,110,0.28)', sun: '#f4f1d0', amb: -0.25 },
};

// ───────── backgrounds (world: x -100..1180, y -150..2070) ─────────
const BG = {};
function sky(tod, x, y, w, h, seed = 1, moonSun = true) {
  const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, tod.sky[0]); g.addColorStop(1, tod.sky[1]); ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  if (moonSun) { ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); ell(x + w * 0.72, y + h * 0.3, 60, 60, tod.sun, 0); ctx.restore(); }
  const R = rng(seed); ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
  for (let i = 0; i < 4; i++) { blob(x + R() * w, y + R() * h * 0.6, 70 + R() * 60, 7, seed * 10 + i, 0.3); ctx.fillStyle = 'rgba(255,255,255,0.5)'; ctx.fill(); }
  ctx.restore();
}
function floorWall(wall, floor, horizon = 1250) {
  ctx.fillStyle = wall; ctx.fillRect(-200, -200, 1500, horizon + 200);
  ctx.fillStyle = shade(wall, -0.08); for (let x = -200; x < 1300; x += 90) ctx.fillRect(x, -200, 40, horizon + 200);   // stripe wallpaper
  ctx.fillStyle = floor; ctx.fillRect(-200, horizon, 1500, 1200);
  ctx.strokeStyle = shade(floor, -0.15); ctx.lineWidth = 3; for (let x = -400; x < 1600; x += 130) { ctx.beginPath(); ctx.moveTo(540 + (x - 540) * 0.35, horizon); ctx.lineTo(x * 1.6 - 300, 2200); ctx.stroke(); }
  line([[-200, horizon], [1300, horizon]], 6);
  rect(-200, horizon - 40, 1500, 40, shade(wall, -0.2), 4);   // skirting
}
function windowFrame(x, y, w, h, tod, seed) {
  rect(x - 16, y - 16, w + 32, h + 32, '#f4ede0', LW); sky(tod, x, y, w, h, seed); ctx.beginPath(); ctx.rect(x, y, w, h); ink(null, LW);
  line([[x + w / 2, y], [x + w / 2, y + h]], 10, '#f4ede0'); line([[x, y + h / 2], [x + w, y + h / 2]], 10, '#f4ede0');
  // curtains
  ctx.beginPath(); ctx.moveTo(x - 60, y - 40); ctx.quadraticCurveTo(x + 30, y + h * 0.5, x - 30, y + h + 60); ctx.lineTo(x - 90, y + h + 60); ctx.lineTo(x - 90, y - 40); ctx.closePath(); ink('#c0504d');
  ctx.beginPath(); ctx.moveTo(x + w + 60, y - 40); ctx.quadraticCurveTo(x + w - 30, y + h * 0.5, x + w + 30, y + h + 60); ctx.lineTo(x + w + 90, y + h + 60); ctx.lineTo(x + w + 90, y - 40); ctx.closePath(); ink('#c0504d');
}
BG.living = (tod, o) => {
  floorWall(o.wall || '#e9c9a0', o.floor || '#9a6b4b');
  windowFrame(560, 380, 420, 520, tod, 3);
  rr(80, 300, 260, 200, 8, '#f4ede0'); rr(100, 320, 220, 160, 4, '#7fb2a8', 3); ell(210, 420, 70, 30, '#5a8f84', 3);  // frame
  // lamp
  line([[150, 1250], [150, 760]], 10); poly([[70, 760], [230, 760], [190, 640], [110, 640]], '#f6d27a');
  // couch
  rr(-60, 1020, 760, 260, 40, o.couch || '#6c8ebf'); rr(-40, 1110, 720, 130, 30, shade(o.couch || '#6c8ebf', 0.12));
  ell(180, 1080, 70, 50, '#f2b8a2', 4, 0.3);
};
BG.dining = (tod, o) => {
  floorWall(o.wall || '#d8b98f', o.floor || '#7b5236', 1150);
  windowFrame(120, 330, 360, 460, tod, 5);
  rr(640, 300, 330, 240, 6, '#f4ede0'); rr(660, 320, 290, 200, 3, '#d9906a', 3);
  line([[540, -200], [540, 300]], 6); poly([[440, 300], [640, 300], [600, 220], [480, 220]], '#f3c969'); ell(540, 305, 60, 14, '#fff3b0', 0);
  // table (foreground)
  rr(-100, 1500, 1300, 120, 10, '#8b5a3c'); rect(-100, 1560, 1300, 700, '#6e4630');
  ell(300, 1515, 120, 30, '#f8f5ef', 4); ell(780, 1515, 120, 30, '#f8f5ef', 4); ell(300, 1512, 70, 16, '#e6a35c', 3);
  line([[520, 1500], [520, 1380]], 8, '#cfd8dc'); ell(520, 1370, 36, 22, 'rgba(200,220,255,0.5)', 4);
};
BG.bedroom = (tod, o) => {
  floorWall(o.wall || '#b7c4e8', o.floor || '#8d6e63');
  windowFrame(600, 360, 380, 480, tod, 8);
  rr(-80, 980, 700, 180, 24, '#f5efe6'); rr(-80, 1080, 760, 260, 20, o.bed || '#e07a8b'); rr(-60, 900, 260, 120, 30, '#fffaf2');
  rr(720, 1000, 200, 220, 10, '#a1887f'); line([[820, 1000], [820, 860]], 8); poly([[760, 860], [880, 860], [850, 780], [790, 780]], '#ffe08a');
};
BG.kitchen = (tod, o) => {
  floorWall(o.wall || '#cfe3d6', o.floor || '#c9b79c', 1300);
  windowFrame(380, 330, 360, 360, tod, 9);
  rect(-100, 900, 1300, 400, '#f4efe7'); rect(-100, 880, 1300, 40, '#8d6e63');
  for (let x = -60; x < 1200; x += 220) rr(x, 960, 190, 300, 8, '#7fa99b', 4);
  rr(860, 380, 300, 900, 16, '#e8eef1'); line([[880, 700], [1140, 700]], 5);
  ell(160, 860, 90, 24, '#555', 4); line([[160, 840], [160, 760]], 6);
};
BG.church = (tod, o) => {
  ctx.fillStyle = o.wall || '#efe3cf'; ctx.fillRect(-200, -200, 1500, 2300);
  for (const x of [80, 540, 1000]) { ctx.beginPath(); ctx.moveTo(x - 150, 1300); ctx.lineTo(x - 150, 500); ctx.arc(x, 500, 150, Math.PI, 0); ctx.lineTo(x + 150, 1300); ink(shade(o.wall || '#efe3cf', -0.12)); }
  // stained glass
  ctx.save(); ctx.beginPath(); ctx.moveTo(420, 900); ctx.lineTo(420, 480); ctx.arc(540, 480, 120, Math.PI, 0); ctx.lineTo(660, 900); ctx.closePath(); ctx.clip();
  const cols = ['#e57373', '#64b5f6', '#ffd54f', '#81c784', '#ba68c8']; const R = rng(4);
  for (let x = 400; x < 680; x += 46) for (let y = 340; y < 920; y += 60) { rect(x, y, 46, 60, cols[(R() * 5) | 0], 3); }
  ctx.restore(); ctx.beginPath(); ctx.moveTo(420, 900); ctx.lineTo(420, 480); ctx.arc(540, 480, 120, Math.PI, 0); ctx.lineTo(660, 900); ink(null, 8);
  ctx.fillStyle = '#b5523b'; ctx.beginPath(); ctx.moveTo(470, 1300); ctx.lineTo(610, 1300); ctx.lineTo(900, 2200); ctx.lineTo(180, 2200); ctx.closePath(); ink('#b5523b');
  ctx.fillStyle = '#c9b8a0'; ctx.fillRect(-200, 1300, 1500, 0);
  for (let i = 0; i < 5; i++) { const y = 1380 + i * 160, s = 1 + i * 0.25; rr(-200, y, 520 - i * 60 * 0 + 40 * i, 70 * s, 10, '#8b5a3c'); rr(620 - 40 * i, y, 700, 70 * s, 10, '#8b5a3c'); }
  for (let i = 0; i < 6; i++) { ell(380 - i * 60, 1340 + i * 150, 30, 30, '#f8bbd0', 4); ell(700 + i * 60, 1340 + i * 150, 30, 30, '#fff', 4); }
};
BG.street = (tod, o) => {
  sky(tod, -200, -200, 1500, 1500, 12);
  const R = rng(o.seed || 6); const cols = ['#e8a87c', '#85cdca', '#d5a6bd', '#f6d186', '#c38d9e', '#a8d0e6'];
  for (let i = 0; i < 6; i++) { const x = -150 + i * 240, h = 520 + R() * 260, c = cols[i % 6]; rect(x, 1300 - h, 230, h, c); poly([[x - 15, 1300 - h], [x + 115, 1300 - h - 120], [x + 245, 1300 - h]], shade(c, -0.25));
    for (let k = 0; k < 2; k++) rect(x + 40 + k * 90, 1300 - h + 80, 60, 80, tod.amb < -0.2 ? '#ffe08a' : '#cfe8ff', 4); rect(x + 85, 1180, 60, 120, shade(c, -0.35), 4); }
  rect(-200, 1300, 1500, 130, '#bdb6aa'); rect(-200, 1430, 1500, 800, '#5d5d66'); for (let x = -150; x < 1300; x += 260) rect(x, 1700, 140, 22, '#f2f2f2', 0);
  line([[960, 1300], [960, 700]], 14); ell(960, 690, 40, 26, '#ffe8a0');
  for (let i = 0; i < 3; i++) { line([[150 + i * 380, 1300], [150 + i * 380, 1080]], 18, '#5d4037'); blob(150 + i * 380, 1000, 130, 9, 30 + i); ink('#5b8c5a'); }
};
BG.house = (tod, o) => {
  sky(tod, -200, -200, 1500, 1500, 14);
  rect(-200, 1250, 1500, 1000, '#7cb36b'); const c = o.house || '#f1d3a8';
  rect(140, 650, 800, 620, c); poly([[90, 660], [540, 330], [990, 660]], '#a94f3f');
  rect(470, 1000, 140, 270, '#6d4c41'); ell(585, 1140, 8, 8, '#ffd54f', 3);
  for (const x of [230, 720]) { rect(x, 780, 150, 150, tod.amb < -0.2 ? '#ffd97a' : '#cfe8ff'); line([[x + 75, 780], [x + 75, 930]], 5); line([[x, 855], [x + 150, 855]], 5); }
  poly([[540, 1270], [610, 1270], [700, 2200], [380, 2200]], '#d7ccc8');
  for (let i = 0; i < 4; i++) { blob(60 + i * 330, 1290, 90, 8, 40 + i); ink('#4e8a4a'); }
};
BG.office = (tod, o) => {
  floorWall(o.wall || '#d9dde3', o.floor || '#8a8f99', 1250);
  windowFrame(80, 320, 920, 520, tod, 15);
  rr(-100, 1180, 1300, 60, 6, '#6d5c4f'); rr(560, 980, 380, 220, 10, '#2b2f36'); rr(580, 1000, 340, 170, 4, '#9ad0ff', 3);
};
BG.phone = (tod, o) => {   // hand holding phone, screen content drawn by thread/insta props
  ctx.fillStyle = o.wall || '#4b3a5e'; ctx.fillRect(-200, -200, 1500, 2400);
  const R = rng(2); for (let i = 0; i < 14; i++) { ell(R() * 1100, R() * 1900, 30 + R() * 80, 30 + R() * 80, 'rgba(255,220,160,0.12)', 0); }
};
BG.lawoffice = (tod, o) => {
  floorWall(o.wall || '#5b4636', o.floor || '#3f2d22', 1300);
  for (let r = 0; r < 4; r++) { rect(60, 250 + r * 230, 520, 20, '#2e2018', 4); const R = rng(r + 3); let x = 70; while (x < 560) { const w = 24 + R() * 30, h = 120 + R() * 80; rect(x, 250 + r * 230 - h, w, h, ['#8e3b2f', '#2f5d50', '#c9a54a', '#3a4f7a'][(R() * 4) | 0], 3); x += w + 4; } }
  windowFrame(680, 320, 320, 560, tod, 21);
  rr(-100, 1350, 1300, 90, 8, '#6b3f26'); rect(-100, 1420, 1300, 800, '#4e2d1b');
  ell(840, 1330, 70, 18, '#2b2b2b', 4); line([[880, 1330], [940, 1250]], 8, '#c9a54a'); ell(950, 1240, 50, 24, '#3d6b4a', 4);
};
BG.vault = (tod, o) => { ctx.fillStyle = o.wall || '#7b7f86'; ctx.fillRect(-200, -200, 1500, 2400); ell(540, 900, 700, 700, 'rgba(255,230,160,0.18)', 0); PROP.boxes({ open: o.open }); rect(-200, 1500, 1500, 800, '#4a4d52'); };
BG.plain = (tod, o) => { const g = ctx.createRadialGradient(540, 800, 100, 540, 900, 1300); g.addColorStop(0, o.wall || '#f3c98b'); g.addColorStop(1, shade(o.wall || '#f3c98b', -0.35)); ctx.fillStyle = g; ctx.fillRect(-200, -200, 1500, 2400); };

// ── long-form additions (wide-safe: drawn over x -320..1400) ──
BG.courtroom = (tod, o) => {   // "Court Session" home set: panelled wall, seal, judge's bench
  ctx.fillStyle = o.wall || '#5a3b2a'; ctx.fillRect(-400, -300, 1900, 2600);
  for (let x = -320; x < 1400; x += 180) { rr(x + 14, 200, 150, 520, 6, shade(o.wall || '#5a3b2a', 0.08), 4); rr(x + 14, 760, 150, 420, 6, shade(o.wall || '#5a3b2a', 0.08), 4); }
  ell(540, 470, 190, 190, '#c9a54a', 8); ell(540, 470, 150, 150, '#e6c86e', 5);
  ctx.fillStyle = INK; ctx.font = '900 120px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('⚖', 540, 478);
  rect(-400, 1200, 1900, 1100, o.floor || '#3a281d');
  rr(40, 1040, 1000, 420, 10, '#6b3f26'); rr(20, 1010, 1040, 60, 8, '#7d4b2e'); for (const x of [120, 400, 680]) rr(x, 1110, 240, 300, 8, shade('#6b3f26', -0.12), 4);
  if (!o.nogavel) PROP.gavel({ x: 880, y: 1000, s: 0.8 });
  for (const x of [-250, 1330]) { line([[x, 1200], [x, 300]], 16, '#2b1c13'); ell(x, 290, 26, 26, '#c9a54a', 4); }
};
BG.restaurant = (tod, o) => {
  floorWall(o.wall || '#7a3b33', o.floor || '#4a2c22', 1250); ctx.fillStyle = o.wall || '#7a3b33'; ctx.fillRect(-400, -300, 220, 1550); ctx.fillRect(1280, -300, 220, 1550);
  windowFrame(160, 360, 300, 380, TOD.night, 31); windowFrame(760, 360, 300, 380, TOD.night, 32);
  for (let i = 0; i < 16; i++) { const x = -300 + i * 110, y = 210 + Math.sin(i * 0.9) * 26; ell(x, y, 16, 20, '#ffe08a', 3); } curve([-320, 190], [540, 290], [1400, 190], 3);
  rr(-320, 960, 420, 360, 30, '#8e2f2f'); rr(980, 960, 420, 360, 30, '#8e2f2f');
  rr(-200, 1480, 1500, 70, 10, '#e9dcc6'); rect(-200, 1530, 1500, 900, '#d8c8ae');
  for (const x of [180, 540, 900]) { ell(x, 1500, 120, 30, '#ffffff', 4); }
  line([[320, 1500], [320, 1400]], 6, '#cfd8dc'); ell(320, 1385, 30, 24, 'rgba(200,60,80,0.55)', 4);
  rr(700, 1380, 30, 110, 6, '#f6eacb', 3); ell(715, 1370, 10, 16, '#ffb84d', 0);
};
BG.meeting = (tod, o) => {
  floorWall(o.wall || '#cfd6dd', o.floor || '#6e7681', 1250);
  windowFrame(-260, 340, 300, 520, tod, 41); windowFrame(1060, 340, 300, 520, tod, 42);
  rr(170, 250, 740, 470, 8, '#f9f9f7', 7); rr(200, 280, 680, 410, 4, '#ffffff', 3);
  ctx.fillStyle = INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = '900 54px "Bitter"'; ctx.fillText(o.slide || 'Q3 SCHEDULING', 540, 360);
  for (let i = 0; i < 4; i++) rect(260 + i * 140, 620 - [120, 180, 150, 240][i], 90, [120, 180, 150, 240][i], ['#4f8fd6', '#5aa86a', '#e0a83a', '#e86a5a'][i], 4);
  if (o.credit) { ctx.font = 'italic 700 26px "Bitter"'; ctx.fillStyle = '#6b5b4b'; ctx.fillText(o.credit, 540, 668); }
  rr(-260, 1420, 1600, 90, 12, '#3d4148'); rect(-260, 1490, 1600, 900, '#2e3136');
  for (const x of [80, 380, 700, 1000]) { rr(x - 60, 1400, 120, 30, 6, '#f4f4f4', 3); }
};
BG.driveway = (tod, o) => {
  sky(tod, -400, -300, 1900, 1600, 51);
  rect(-400, 1200, 1900, 1100, '#7cb36b');
  const c = o.house || '#e3d3b8'; rect(560, 560, 760, 680, c); poly([[510, 570], [940, 280], [1370, 570]], '#6d4c41');
  rect(620, 860, 300, 380, '#cfc6b8'); for (let i = 1; i < 6; i++) line([[620, 860 + i * 63], [920, 860 + i * 63]], 4);
  rect(1040, 1000, 120, 240, '#4e342e'); rect(1000, 700, 170, 140, tod.amb < -0.2 ? '#ffd97a' : '#cfe8ff');
  poly([[620, 1240], [920, 1240], [1040, 2300], [400, 2300]], '#b8b2a7');
  rect(-400, 1240, 1000, 1060, '#5d5d66'); rect(-400, 1240, 1000, 40, '#bdb6aa'); for (let x = -350; x < 600; x += 260) rect(x, 1640, 140, 20, '#f2f2f2', 0);
  rect(-120, 1260, 30, 20, '#f2f2f2', 0);
  line([[-180, 1240], [-180, 700]], 14); ell(-180, 690, 40, 26, '#ffe8a0');
  blob(1360, 1150, 120, 9, 52); ink('#4e8a4a'); blob(520, 1180, 80, 8, 53); ink('#5b8c5a');
};

// ───────── props ─────────
const PROP = {};
PROP.phoneHand = (p, t) => {   // big phone in a hand, centre (x,y)
  const { x = 540, y = 1000, s = 1, screen = 'insta' } = p;
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.06);
  rr(-230, -420, 460, 860, 60, '#1b1b1f', 6); rr(-205, -385, 410, 790, 40, '#ffffff', 3);
  if (screen === 'insta') {   // a wedding post
    ell(-150, -330, 26, 26, '#e1306c', 3); rr(-110, -350, 160, 18, 9, '#222', 0); rr(-110, -322, 100, 14, 7, '#aaa', 0);
    ctx.save(); ctx.beginPath(); ctx.rect(-205, -290, 410, 420); ctx.clip();
    const g = ctx.createLinearGradient(0, -290, 0, 130); g.addColorStop(0, '#ffd6a0'); g.addColorStop(1, '#f6a5b8'); ctx.fillStyle = g; ctx.fillRect(-205, -290, 410, 420);
    drawChar({ x: 0, y: 130, s: 0.42, hair: 'bun', hairColor: p.hairColor || '#d9a441', outfit: 'gown', outfitColor: '#fbf7ef', expr: 'happy', pose: 'down', skin: p.skin || '#f2c6a0', veil: true }, t);
    ctx.restore();
    ell(-170, 175, 18, 16, '#e1306c', 0); rr(-130, 165, 220, 18, 9, '#222', 0); rr(-180, 205, 330, 14, 7, '#999', 0);
  }
  if (screen === 'cam') {   // doorbell-camera feed: grainy grey-green porch, figure carrying a keg, REC dot
    ctx.save(); ctx.beginPath(); ctx.rect(-205, -385, 410, 790); ctx.clip(); ctx.fillStyle = '#2d3a33'; ctx.fillRect(-205, -385, 410, 790);
    ctx.fillStyle = '#3d4d44'; ctx.fillRect(-205, 120, 410, 300); rect(-150, -260, 120, 300, '#26302b', 3); ell(130, -250, 40, 40, 'rgba(230,255,220,0.25)', 0);
    ell(40, -40, 34, 38, '#7f9384', 0); rr(-10, 0, 100, 160, 30, '#6f8374', 0); rr(-20, 70, 80, 90, 10, '#9aa79c', 0); line([[10, 160], [0, 260]], 18, '#5f7364'); line([[70, 160], [80, 260]], 18, '#5f7364');
    ctx.fillStyle = 'rgba(255,255,255,0.08)'; for (let i = -385; i < 405; i += 8) ctx.fillRect(-205, i, 410, 2);
    ell(-160, -350, 10, 10, '#ff4a3a', 0); ctx.fillStyle = '#e8f5e8'; ctx.font = '700 26px "Inter"'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText('REC  FRONT DOOR  23:41', -140, -350);
    ctx.restore();
  }
  // thumb
  ctx.beginPath(); ctx.ellipse(230, 140, 70, 160, -0.4, 0, Math.PI * 2); ink(p.skin || '#f2c6a0');
  ctx.beginPath(); ctx.ellipse(-250, 60, 60, 150, 0.2, 0, Math.PI * 2); ink(p.skin || '#f2c6a0');
  ctx.restore();
};
PROP.dress = (p) => {   // wedding dress on a hanger / mannequin
  const { x = 540, y = 900, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  line([[0, -420], [0, -380]], 6); curve([-20, -420], [0, -460], [20, -420], 5);
  poly([[-70, -380], [70, -380], [90, -150], [-90, -150]], '#fbf7ef');
  ctx.beginPath(); ctx.moveTo(-90, -150); ctx.quadraticCurveTo(-260, 250, -300, 420); ctx.lineTo(300, 420); ctx.quadraticCurveTo(260, 250, 90, -150); ctx.closePath(); ink('#fbf7ef');
  for (let i = -3; i <= 3; i++) curve([i * 30, -140], [i * 60, 150], [i * 90, 410], 2.5, 'rgba(120,100,90,0.5)');
  for (let i = 0; i < 14; i++) ell(-60 + (i % 7) * 20, -300 + Math.floor(i / 7) * 60, 5, 5, '#e8d9c4', 2);
  ctx.restore();
};
PROP.money = (p) => { const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.15);
  for (let i = 0; i < 3; i++) { rr(-150 + i * 20, -70 + i * 14, 300, 140, 10, '#8fc58c', 5); ell(i * 20, i * 14, 40, 40, '#6aa368', 4); }
  ctx.fillStyle = INK; ctx.font = '900 64px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('$', 40, 28); ctx.restore(); };
PROP.envelope = (p) => { const { x = 540, y = 1100, s = 1, open = false } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.08);
  rr(-260, -170, 520, 340, 8, '#f3e6c8'); poly([[-260, -170], [0, 30], [260, -170]], open ? null : '#e8d6ae', 5, false);
  if (open) { rr(-220, -330, 440, 300, 6, '#fffdf6'); for (let i = 0; i < 5; i++) line([[-180, -280 + i * 45], [180 - (i === 4 ? 140 : 0), -280 + i * 45]], 4, '#9a8f80'); }
  ell(0, 40, 40, 40, '#b3261e', 4); ctx.restore();
  for (const sx of [-1, 1]) { ell(x + sx * 300 * s, y + 80 * s, 70 * s, 110 * s, p.skin || '#f2c6a0', LW, sx * 0.3); } };
PROP.bill = (p) => { const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.1);
  rr(-330, -150, 660, 300, 12, '#cfe3c0', 6); rr(-300, -120, 600, 240, 6, null, 3); ell(0, 0, 90, 100, '#a9c99a', 4);
  ctx.fillStyle = INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  if (p.back) { ctx.font = 'italic 700 64px "Bitter"'; ctx.fillStyle = '#2b3fa0'; ctx.fillText(p.text ?? 'Box 1147', 0, 0); }
  else { ctx.font = '900 110px "Bitter"'; ctx.fillText('1', -230, -50); ctx.fillText('1', 230, 50); ctx.font = '900 44px "Bitter"'; ctx.fillText('ONE DOLLAR', 0, 95); }
  ctx.restore(); if (p.hand !== false) { ell(x + 330 * s, y + 140 * s, 80 * s, 120 * s, p.skin || '#f2c6a0', LW, 0.5); ell(x - 330 * s, y + 140 * s, 80 * s, 120 * s, p.skin || '#f2c6a0', LW, -0.5); } };
PROP.clock = (p, t) => { const { x = 540, y = 800, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ell(0, 0, 220, 220, '#fdf6e4', 10); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; line([[Math.cos(a) * 180, Math.sin(a) * 180], [Math.cos(a) * 205, Math.sin(a) * 205]], 8); }
  const a1 = (p.hour ?? 10) / 12 * Math.PI * 2 - Math.PI / 2 + t * 0.02, a2 = t * 0.8 - Math.PI / 2; line([[0, 0], [Math.cos(a1) * 110, Math.sin(a1) * 110]], 14); line([[0, 0], [Math.cos(a2) * 170, Math.sin(a2) * 170]], 8); ell(0, 0, 14, 14, INK, 0); ctx.restore(); };
PROP.otsHead = (p) => { if (STICK) { const { x = 160, y = 1700, s = 1.4 } = p; const k = SK; SK = 0; ctx.save(); ctx.filter = 'blur(6px)'; ctx.translate(x, y); ctx.scale(s, s); line([[0, 80], [0, 400]], 12); ell(0, -40, 125, 135, '#ffffff', 8); ctx.beginPath(); ctx.ellipse(0, -110, 120, 70, 0, Math.PI, 0); ink(INK, 0); ctx.restore(); SK = k; return; } const { x = 160, y = 1700, s = 1.4, hair = '#3b2a20', col = '#2f3b2f' } = p; ctx.save(); ctx.filter = 'blur(10px)'; ctx.translate(x, y); ctx.scale(s, s);
  ctx.beginPath(); ctx.moveTo(-260, 400); ctx.quadraticCurveTo(-240, 80, 0, 60); ctx.quadraticCurveTo(240, 80, 260, 400); ctx.closePath(); ctx.fillStyle = shade(col, -0.35); ctx.fill();
  ell(0, -120, 130, 160, shade(hair, -0.2), 0); ctx.restore(); };
PROP.turkey = (p) => {   // roast turkey on a platter
  const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ell(0, 120, 380, 90, '#f4efe6', 6); ell(0, 110, 330, 66, '#e9e1d2', 3);
  ctx.beginPath(); ctx.ellipse(0, 20, 250, 150, 0, 0, Math.PI * 2); ink('#d98a3d', 7);
  for (const sx of [-1, 1]) { ctx.save(); ctx.translate(sx * 150, -70); ctx.rotate(sx * 0.6); ell(0, 0, 62, 95, '#c8782f', 6); line([[0, -90], [0, -160]], 16, '#fbf7ef'); ell(-12, -170, 18, 18, '#fbf7ef', 4); ell(12, -170, 18, 18, '#fbf7ef', 4); ctx.restore(); }
  ctx.save(); ctx.clip(); ell(-70, -40, 120, 60, 'rgba(255,220,150,0.45)', 0); ctx.restore();
  for (let i = 0; i < 3; i++) curve([-150 + i * 120, -60], [-120 + i * 120, 20], [-150 + i * 120, 100], 3, 'rgba(120,60,20,0.5)');
  for (const [gx, gy] of [[-300, 90], [300, 95], [-250, 140], [260, 140]]) ell(gx, gy, 30, 20, '#6aa368', 3);
  if (p.steam) for (let i = 0; i < 3; i++) curve([-60 + i * 60, -180], [-30 + i * 60, -260], [-60 + i * 60, -340], 5, 'rgba(120,110,100,0.45)');
  ctx.restore();
};
PROP.payReq = (p, t) => {   // payment-request card (generic app, no brand)
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.04);
  rr(-400, -300, 800, 600, 40, '#ffffff', 7); rr(-400, -300, 800, 120, 40, p.color || '#3d95ce', 0); rr(-400, -230, 800, 50, 0, p.color || '#3d95ce', 0);
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#ffffff'; ctx.font = '800 52px "Bitter"'; ctx.fillText(p.head || 'PAYMENT REQUEST', 0, -238);
  ell(-260, -60, 70, 70, '#f2d7b5', 5); ctx.fillStyle = INK; ctx.font = '800 60px "Bitter"'; ctx.fillText((p.from || 'D')[0], -260, -58);
  ctx.textAlign = 'left'; ctx.font = '700 48px "Bitter"'; ctx.fillText(p.from || 'Derek', -160, -88); ctx.font = '500 36px "Bitter"'; ctx.fillStyle = '#6b6560'; ctx.fillText(p.note || 'requested', -160, -34);
  ctx.textAlign = 'center'; ctx.fillStyle = '#d62f2f'; ctx.font = '900 150px "Bitter"'; const k = 1 + 0.04 * Math.sin(t * 6); ctx.save(); ctx.translate(0, 110); ctx.scale(k, k); ctx.fillText(p.amount || '$40.00', 0, 0); ctx.restore();
  ctx.fillStyle = '#6b6560'; ctx.font = 'italic 500 38px "Bitter"'; ctx.fillText(p.memo || '', 0, 225);
  ctx.restore();
  if (p.hand !== false) { ell(x + 410 * s, y + 200 * s, 80 * s, 120 * s, '#ffffff', LW, 0.5); ell(x - 410 * s, y + 200 * s, 80 * s, 120 * s, '#ffffff', LW, -0.5); }
};
PROP.boxes = (p) => { for (let r = 0; r < 6; r++) for (let c = 0; c < 5; c++) { rr(80 + c * 190, 300 + r * 160, 170, 140, 8, '#c9a54a', 4); ell(165 + c * 190, 370 + r * 160, 16, 16, '#7a5a1a', 3); } if (p.open) { rr(400, 1250, 300, 220, 10, '#b8932f'); rr(420, 1180, 260, 120, 6, '#fffdf6'); } };

PROP.gavel = (p) => { const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.5);
  rr(-20, -10, 40, 260, 14, '#8b5a3c'); rr(-120, -80, 240, 100, 30, '#6b3f26'); rect(-128, -70, 22, 80, '#c9a54a', 3); rect(106, -70, 22, 80, '#c9a54a', 3); ctx.restore();
  if (p.block !== false) rr(x - 90 * s, y + 170 * s, 180 * s, 50 * s, 12 * s, '#5a3420'); };
PROP.cone = (p) => { const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(-90, -20, 180, 30, 6, '#e8642c'); poly([[-60, -20], [-14, -240], [14, -240], [60, -20]], '#ff7a33'); poly([[-44, -90], [-28, -160], [28, -160], [44, -90]], '#ffffff', 3); ctx.restore(); };
PROP.car = (p) => { const { x = 540, y = 1300, s = 1, col = '#3f6fb5' } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s * (p.flip ? -1 : 1), s);
  ctx.beginPath(); ctx.moveTo(-330, -40); ctx.lineTo(-320, -140); ctx.lineTo(-170, -160); ctx.lineTo(-90, -270); ctx.lineTo(150, -270); ctx.lineTo(240, -160); ctx.lineTo(330, -140); ctx.lineTo(340, -40); ctx.closePath(); ink(col);
  poly([[-70, -250], [40, -250], [40, -165], [-150, -165]], '#bfe0f5', 4); poly([[60, -250], [140, -250], [210, -165], [60, -165]], '#bfe0f5', 4);
  for (const wx of [-200, 210]) { ell(wx, -30, 70, 70, '#2a2a2e'); ell(wx, -30, 32, 32, '#b0b0b8', 4); }
  if (p.boot) { rr(160, -70, 110, 90, 10, '#ffd43b', 5); } ctx.restore(); };
PROP.towtruck = (p) => { const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s * (p.flip ? -1 : 1), s);
  rr(-420, -200, 520, 170, 10, '#f2b134'); rr(100, -330, 240, 300, 16, '#f2b134'); rr(150, -300, 150, 110, 8, '#bfe0f5', 4);
  line([[-380, -200], [-560, -420]], 18, '#555'); line([[-560, -420], [-620, -160]], 6, '#333'); ell(-620, -150, 20, 20, null, 6);
  rr(-60, -360, 90, 30, 10, '#e86a5a', 4); for (const wx of [-300, 220]) { ell(wx, -30, 70, 70, '#2a2a2e'); ell(wx, -30, 30, 30, '#b0b0b8', 4); } ctx.restore(); };
PROP.receipt = (p) => { const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 0.05);
  const rows = p.rows || [['Pasta', '18.00'], ['Lobster', '92.00'], ['Champagne', '140.00']];
  const h = 220 + rows.length * 60; ctx.beginPath(); ctx.moveTo(-200, -h / 2); for (let i = 0; i <= 10; i++) ctx.lineTo(-200 + i * 40, -h / 2 + (i % 2 ? 14 : 0)); ctx.lineTo(200, h / 2); for (let i = 10; i >= 0; i--) ctx.lineTo(-200 + i * 40, h / 2 - (i % 2 ? 14 : 0)); ctx.closePath(); ink('#fffdf6');
  ctx.fillStyle = INK; ctx.font = '900 40px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.title || 'TABLE 12', 0, -h / 2 + 60);
  ctx.font = '700 32px "Bitter"'; rows.forEach(([a, b], i) => { const yy = -h / 2 + 130 + i * 60; ctx.textAlign = 'left'; ctx.fillText(a, -160, yy); ctx.textAlign = 'right'; ctx.fillText(b, 160, yy); });
  line([[-160, h / 2 - 90], [160, h / 2 - 90]], 3); ctx.font = '900 40px "Bitter"'; ctx.textAlign = 'left'; ctx.fillText('TOTAL', -160, h / 2 - 50); ctx.textAlign = 'right'; ctx.fillStyle = p.totalCol || INK; ctx.fillText(p.total || '$250.00', 160, h / 2 - 50);
  ctx.restore(); if (p.hand !== false) ell(x + 210 * s, y + 120 * s, 70 * s, 110 * s, p.skin || '#f2c6a0', LW, 0.4); };
PROP.lobster = (p) => { const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ell(0, 40, 300, 80, '#ffffff', 6); ell(0, 30, 230, 56, '#f3f0ea', 3);
  ell(0, 0, 150, 52, '#e2482f'); for (let i = 0; i < 4; i++) curve([-60 + i * 40, -40], [-50 + i * 40, 0], [-60 + i * 40, 40], 3, '#a02a1a');
  for (const sx of [-1, 1]) { curve([sx * 120, -20], [sx * 200, -90], [sx * 240, -60], 14, '#c93a24'); ell(sx * 260, -70, 50, 30, '#e2482f', LW, sx * 0.5); }
  ell(-60, 60, 30, 16, '#ffe08a', 3); ctx.restore(); };
PROP.badge = (p) => { const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.04);   // name plate / door sign
  rr(-300, -90, 600, 180, 14, p.col || '#2f3e5c', 6); rr(-276, -66, 552, 132, 8, null, 3); ctx.fillStyle = '#f3e6c8'; ctx.font = '900 54px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.text || 'MANAGER', 0, 4); ctx.restore(); };

PROP.cat = (p, t) => { const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); const col = p.col || '#e09a4a';
  ctx.beginPath(); ctx.moveTo(140, -40); ctx.quadraticCurveTo(260, -60 + Math.sin(t * 2) * 20, 230, -200); ink(null, 26, INK); curve([140, -40], [260, -60 + Math.sin(t * 2) * 20], [230, -200], 18, col);
  ell(0, -60, 170, 110, col); ell(-120, -200, 100, 90, col);
  poly([[-200, -250], [-190, -340], [-130, -280]], col); poly([[-60, -270], [-40, -350], [-20, -260]], col);
  const sc = p.scared; for (const ex of [-160, -90]) { ell(ex, -210, sc ? 20 : 16, sc ? 22 : 18, '#f6e27a', 4); ell(ex, -210, sc ? 5 : 6, sc ? 8 : 14, INK, 0); }
  curve([-140, -170], [-125, -160], [-110, -170], 3); for (const sx of [-1, 1]) line([[-125 + sx * 30, -175], [-125 + sx * 90, -185]], 2);
  for (const lx of [-90, 70]) rr(lx - 30, -10, 60, 70, 24, col); ctx.restore(); };
PROP.keg = (p) => { const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(-120, -300, 240, 300, 30, '#b8bec6'); for (const yy of [-250, -60]) line([[-120, yy], [120, yy]], 8, '#7d848c'); rr(-30, -340, 60, 44, 8, '#2a2a2e'); ctx.restore(); };
PROP.stain = (p) => { const { x = 540, y = 1100, s = 1 } = p; blob(x, y, 110 * s, 11, 77, 0.35); ctx.fillStyle = 'rgba(120,20,40,0.75)'; ctx.fill(); blob(x + 120 * s, y + 40 * s, 40 * s, 7, 78, 0.3); ctx.fill(); };

// ───────── characters ─────────
// ── backyard / neighbour set (tree feud) ──
function oak(x, y, s = 1, seed = 61) {   // big old tree, trunk base at (x,y)
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  poly([[-70, 0], [-45, -420], [45, -420], [80, 0]], '#7a5236'); curve([-20, -60], [-10, -200], [-25, -360], 3, 'rgba(60,35,20,0.6)'); curve([30, -40], [20, -180], [28, -330], 3, 'rgba(60,35,20,0.6)');
  line([[0, -380], [-150, -560]], 26, '#7a5236'); line([[10, -400], [170, -600]], 24, '#7a5236');
  for (const [bx, by, r, k] of [[-200, -640, 190, 1], [190, -670, 200, 2], [0, -800, 230, 3], [-60, -560, 170, 4], [110, -560, 160, 5]]) { blob(bx, by, r, 10, seed + k, 0.18); ink('#5f9a55'); }
  ctx.restore();
}
function sapling(x, y, s = 1, seed = 80) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); line([[0, 0], [0, -170]], 10, '#7a5236'); line([[16, 0], [16, -150]], 4, '#c9a46a');
  blob(0, -200, 62, 8, seed, 0.2); ink('#78b05f'); ell(0, 6, 46, 12, '#8b6a4a', 3); ctx.restore();
}
BG.backyard = (tod, o) => {
  sky(tod, -400, -300, 1900, 1600, 61);
  if (o.neighbor !== false) { rect(640, 640, 700, 520, '#dfd3c0'); poly([[600, 650], [990, 420], [1380, 650]], '#8a5a44'); rect(760, 780, 150, 130, '#cfe8ff'); line([[835, 780], [835, 910]], 5); }
  rect(-400, 1150, 1900, 1200, '#86b96f');
  const fy = 1180; for (let x = -380; x < 1480; x += 64) { poly([[x, fy], [x, fy - 230], [x + 26, fy - 262], [x + 52, fy - 230], [x + 52, fy]], '#e9dcc2', 4); }
  line([[-400, fy - 170], [1500, fy - 170]], 8, '#c9b48e'); line([[-400, fy - 60], [1500, fy - 60]], 8, '#c9b48e');
  const tr = o.tree || 'oak';
  if (tr === 'oak') oak(o.treeX ?? 300, 1240, o.treeS ?? 1.05);
  if (tr === 'stump') { PROP.stump({ x: o.treeX ?? 300, y: 1260, s: 0.8 }); }
  if (tr === 'row') for (let i = 0; i < 12; i++) sapling(-300 + i * 140, 1215 + (i % 2) * 12, 0.9, 80 + i);
  if (tr === 'grown') for (let i = 0; i < 9; i++) { line([[-300 + i * 190, 1230], [-300 + i * 190, 900]], 16, '#7a5236'); blob(-300 + i * 190, 700, 200, 10, 90 + i, 0.15); ink(i % 2 ? '#4f8a48' : '#5f9a55'); }
};
BG.pool = (tod, o) => {   // the neighbour's pool, fence behind
  sky(tod, -400, -300, 1900, 1500, 64);
  rect(-400, 1000, 1900, 1400, '#e8dfcf');
  const fy = 1020; for (let x = -380; x < 1480; x += 64) poly([[x, fy], [x, fy - 230], [x + 26, fy - 262], [x + 52, fy - 230], [x + 52, fy]], '#e9dcc2', 4);
  if (o.shade) { for (let i = 0; i < 9; i++) { line([[-300 + i * 190, 790], [-300 + i * 190, 600]], 14, '#7a5236'); blob(-300 + i * 190, 430, 210, 10, 90 + i, 0.15); ink(i % 2 ? '#4f8a48' : '#5f9a55'); } }
  ctx.beginPath(); ctx.moveTo(-100, 1250); ctx.lineTo(1180, 1250); ctx.lineTo(1400, 1900); ctx.lineTo(-320, 1900); ctx.closePath(); ink('#bfe6f2', 8);
  ctx.save(); ctx.clip(); for (let i = 0; i < 7; i++) curve([-200 + i * 220, 1380 + (i % 3) * 140], [-120 + i * 220, 1350 + (i % 3) * 140], [-40 + i * 220, 1380 + (i % 3) * 140], 4, 'rgba(255,255,255,0.9)');
  if (o.shade) { ctx.fillStyle = 'rgba(40,70,60,0.35)'; ctx.fillRect(-400, 1200, 1900, 800); }
  if (o.leaves) { const R = rng(66); for (let i = 0; i < 26; i++) { ell(-200 + R() * 1500, 1290 + R() * 580, 22, 11, ['#c9893a', '#b5652e', '#d8a53f'][i % 3], 3, R() * 3); } }
  ctx.restore();
  line([[980, 1250], [980, 1080]], 7, '#9aa3aa'); line([[1060, 1250], [1060, 1080]], 7, '#9aa3aa'); curve([980, 1080], [1020, 1030], [1060, 1080], 7, '#9aa3aa');
};
PROP.stump = (p) => { const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const R = rng(67); for (let i = 0; i < 30; i++) ell(-260 + R() * 520, 20 + R() * 40, 10, 5, '#e2c48e', 0);
  ctx.beginPath(); ctx.moveTo(-170, 0); ctx.lineTo(-150, -170); ctx.lineTo(150, -170); ctx.lineTo(180, 0); ctx.quadraticCurveTo(0, 50, -170, 0); ink('#7a5236');
  ell(0, -170, 150, 46, '#e8c58c', 6); for (let r = 1; r < 5; r++) ell(0, -170, 150 - r * 30, 46 - r * 9, null, 3, 0);
  ctx.restore(); };
PROP.note = (p, t) => { const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 0.04);
  rr(-330, -380, 660, 760, 6, '#fff7c2', 6); rect(-60, -400, 120, 40, 'rgba(220,220,210,0.85)', 0);
  ctx.fillStyle = INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  (p.lines || ['Your leaves', 'clog my pool.']).forEach((l, i) => { const big = l.startsWith('$') || l.startsWith('!'); ctx.font = big ? '900 110px "Caveat"' : '700 70px "Caveat"'; ctx.fillStyle = big ? '#d62f2f' : INK; ctx.fillText(l.startsWith('!') ? l.slice(1) : l, 0, -260 + i * 120 + (big ? 20 : 0)); });
  ctx.restore();
  if (p.hand !== false) { ell(x + 340 * s, y + 260 * s, 80 * s, 120 * s, '#ffffff', LW, 0.5); ell(x - 340 * s, y + 260 * s, 80 * s, 120 * s, '#ffffff', LW, -0.5); } };
PROP.truck = (p) => { const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s * (p.flip ? -1 : 1), s);
  rr(-460, -230, 560, 200, 10, '#e9e3d6'); rr(100, -330, 260, 300, 16, '#5a8fb5'); rr(160, -300, 160, 110, 8, '#bfe0f5', 4);
  for (let i = 0; i < 5; i++) { line([[-400 + i * 105, -230], [-400 + i * 105, -330]], 8, '#7a5236'); blob(-400 + i * 105, -380, 60, 8, 95 + i, 0.2); ink('#78b05f'); }
  for (const wx of [-320, 240]) { ell(wx, -30, 70, 70, '#2a2a2e'); ell(wx, -30, 30, 30, '#b0b0b8', 4); } ctx.restore(); };

// ── plane cabin + lottery ticket ──
BG.plane = (tod, o) => {   // cabin interior: curved wall, oval windows, rows of seats
  ctx.fillStyle = o.wall || '#eef0f2'; ctx.fillRect(-400, -300, 1900, 2600);
  rect(-400, -300, 1900, 380, '#dfe3e7'); for (let x = -360; x < 1480; x += 300) { rr(x, 20, 240, 50, 10, '#cfd5db', 3); ell(x + 60, 45, 10, 10, '#ffe08a', 2); ell(x + 120, 45, 10, 10, '#ffe08a', 2); }
  for (let x = -300; x < 1480; x += 340) { ell(x, 520, 70, 100, '#c9d3dc', 6); ctx.save(); ctx.beginPath(); ctx.ellipse(x, 520, 52, 80, 0, 0, Math.PI * 2); ctx.clip(); sky(tod, x - 60, 430, 120, 180, 70, false); ctx.restore(); ctx.beginPath(); ctx.ellipse(x, 520, 52, 80, 0, 0, Math.PI * 2); ink(null, 4); }
  rect(-400, 1300, 1900, 1100, '#7d8590');
  for (const [x, c] of [[-260, '#3f5f8a'], [140, '#3f5f8a'], [940, '#3f5f8a'], [1340, '#3f5f8a']]) { rr(x - 150, 760, 300, 560, 40, c); rr(x - 120, 720, 240, 90, 30, '#f4f4f4', 4); }
};
PROP.seat = (p) => { const { x = 540, y = 1300, s = 1, col = '#3f5f8a' } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(-170, -620, 340, 640, 44, col); rr(-140, -660, 280, 100, 30, '#f4f4f4', 4); rr(-200, -120, 400, 140, 30, shade(col, -0.12));
  if (p.tag) { rr(-90, -300, 180, 90, 12, '#ffd43b', 5); ctx.fillStyle = INK; ctx.font = '900 56px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.tag, 0, -254); }
  ctx.restore(); };
PROP.ticket = (p, t) => { const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.06);
  rr(-300, -420, 600, 840, 24, '#fff4d6', 7); rr(-300, -420, 600, 170, 24, '#e86a5a', 0); rr(-300, -300, 600, 50, 0, '#e86a5a', 0);
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#ffffff'; ctx.font = '900 70px "Bitter"'; ctx.fillText(p.head || 'LUCKY 7s', 0, -330);
  const sc = p.scratched;
  for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) { const cx = -180 + c * 180, cy = -140 + r * 150; rr(cx - 75, cy - 60, 150, 120, 14, sc ? '#ffffff' : '#b9bec6', 4);
    if (sc) { ctx.fillStyle = (r === 1) ? '#d62f2f' : INK; ctx.font = '900 76px "Bitter"'; ctx.fillText(r === 1 ? '7' : ['3', '9', '2', '5', '1', '8'][(r * 3 + c) % 6], cx, cy + 4); } }
  ctx.fillStyle = '#d62f2f'; ctx.font = '900 92px "Bitter"'; const k = sc ? 1 + 0.05 * Math.sin(t * 7) : 1; ctx.save(); ctx.translate(0, 330); ctx.scale(k, k); ctx.fillText(sc ? (p.prize || '$50,000') : '$ ? ? ?', 0, 0); ctx.restore();
  ctx.restore();
  if (p.hand !== false) { ell(x + 310 * s, y + 280 * s, 80 * s, 120 * s, '#ffffff', LW, 0.5); ell(x - 310 * s, y + 280 * s, 80 * s, 120 * s, '#ffffff', LW, -0.5); } };
PROP.card = (p) => { const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 0.05);   // folded greeting card with cash
  rr(-280, -360, 560, 720, 10, '#fffdf6', 6); line([[-280, -360], [-280, 360]], 10, '#e86a5a');
  ctx.fillStyle = INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = '700 78px "Caveat"'; (p.lines || ['Thank you!']).forEach((l, i) => ctx.fillText(l, 0, -220 + i * 100));
  ctx.restore(); if (p.cash) PROP.money({ x: x + 40 * s, y: y + 230 * s, s: 0.8 * s }); };

// ── vet clinic + beagle + ring (dog swallowed the ring) ──
BG.vet = (tod, o) => {   // exam room: mint wall, steel table, cabinet, X-ray lightbox, paw poster
  floorWall(o.wall || '#d7ebe3', o.floor || '#b9c3c9', 1250);
  for (let x = -380; x < 1500; x += 120) line([[x, 1250], [x - 120, 2300]], 3, 'rgba(90,100,110,0.35)');
  rr(60, 300, 260, 340, 8, '#f9f9f7'); ell(190, 470, 60, 50, '#e9b46a', 4); for (const [px, py] of [[130, 390], [170, 365], [215, 365], [255, 390]]) ell(px, py, 20, 24, '#e9b46a', 4);
  ctx.fillStyle = INK; ctx.font = '900 34px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('GOOD DOG!', 190, 590);
  if (o.xray !== false) { rr(600, 280, 420, 330, 10, '#e8eef1'); rr(624, 304, 372, 282, 4, '#1f2d3d', 3); ctx.save(); ctx.translate(810, 445); ctx.scale(0.42, 0.42); xrayDog(o.ring !== false); ctx.restore(); }
  rr(820, 760, 300, 490, 8, '#e8eef1'); line([[840, 1000], [1100, 1000]], 5); ell(1080, 880, 10, 10, INK, 0); ell(1080, 1120, 10, 10, INK, 0);
  rr(820, 700, 300, 60, 6, '#cfd8dc'); rr(860, 630, 70, 70, 10, '#f4e3b5', 4); rr(960, 650, 40, 50, 8, '#9fd3c7', 4);
  if (o.table !== false) { rr(80, 1180, 640, 60, 10, '#c9d1d6'); line([[400, 1240], [400, 1480]], 22, '#9aa3aa'); rr(260, 1470, 280, 30, 10, '#9aa3aa'); }
};
function xrayDog(ring = true) {   // white bone lines on dark film, ring glowing in the belly
  const W2 = 'rgba(235,245,255,0.9)';
  ell(-260, -120, 110, 90, null, 10, 0); ctx.strokeStyle = W2; ctx.stroke();
  ctx.lineWidth = 12; ctx.strokeStyle = W2;
  ctx.beginPath(); ctx.moveTo(-170, -80); ctx.quadraticCurveTo(0, -150, 260, -60); ctx.stroke();
  for (let i = 0; i < 8; i++) { const x = -120 + i * 45; ctx.beginPath(); ctx.moveTo(x, -110 + i * 4); ctx.quadraticCurveTo(x + 20, 0, x - 10, 70); ctx.lineWidth = 8; ctx.stroke(); }
  ctx.lineWidth = 12; for (const lx of [-120, 210]) { ctx.beginPath(); ctx.moveTo(lx, -70); ctx.lineTo(lx + 20, 120); ctx.lineTo(lx + 10, 240); ctx.stroke(); }
  ctx.beginPath(); ctx.moveTo(260, -60); ctx.quadraticCurveTo(360, -120, 380, -220); ctx.lineWidth = 8; ctx.stroke();
  if (ring) { ctx.lineWidth = 20; ctx.strokeStyle = '#ffffff'; ctx.beginPath(); ctx.ellipse(70, 10, 34, 30, 0, 0, Math.PI * 2); ctx.stroke(); ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.moveTo(70, -42); ctx.lineTo(92, -22); ctx.lineTo(48, -22); ctx.closePath(); ctx.fill(); }
}
PROP.xray = (p, t) => { const { x = 540, y = 1000, s = 1 } = p; const k0 = SK; SK = 0; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(-440, -340, 880, 680, 16, '#e8eef1', 7); rr(-410, -310, 820, 620, 6, '#16222f', 4);
  ctx.save(); ctx.translate(0, 20); xrayDog(p.ring !== false); ctx.restore();
  if (p.circle) { const k = clamp(t / 0.6); ctx.beginPath(); ctx.ellipse(70, 30, 95, 85, 0, -Math.PI / 2, -Math.PI / 2 + k * Math.PI * 2); ctx.lineWidth = 10; ctx.strokeStyle = '#e53935'; ctx.stroke(); }
  ctx.restore(); SK = k0; };
PROP.ringbox = (p, t) => { const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);   // open ring box held out
  rr(-70, -40, 140, 90, 12, '#c0392b', 6); rr(-70, -120, 140, 80, 12, '#a93226', 6); rr(-50, -105, 100, 55, 8, '#f4e3e3', 3);
  if (!p.empty) { ctx.beginPath(); ctx.ellipse(0, -30, 30, 22, 0, 0, Math.PI * 2); ctx.lineWidth = 10; ctx.strokeStyle = '#e8c15a'; ctx.stroke(); poly([[-16, -55], [16, -55], [0, -80]], '#cfefff', 4); } else { rr(-12, -50, 24, 30, 6, '#d9c4c4', 3); }
  if (p.empty) { ctx.restore(); return; }
  const g = 0.5 + 0.5 * Math.sin(t * 6); ctx.globalAlpha = g; line([[40, -90], [70, -90]], 4); line([[55, -105], [55, -75]], 4); ctx.globalAlpha = 1; ctx.restore(); };
PROP.dog = (p, t) => {   // beagle: white + tan + dark saddle; lying (sick) or sitting (happy)
  const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s * (p.flip ? -1 : 1), s);
  const tan = '#d39a55', dark = '#4a3a30', lying = p.lying;
  const wag = p.lying ? 0 : Math.sin(t * 14) * 0.35;
  ctx.save(); ctx.translate(lying ? 230 : 150, lying ? -70 : -120); ctx.rotate(-0.9 + wag); rr(-14, -150, 28, 150, 14, '#ffffff'); ell(0, -150, 16, 18, '#ffffff', 5); ctx.restore();
  if (lying) { ell(0, -70, 250, 85, '#ffffff'); ctx.save(); ctx.beginPath(); ctx.ellipse(0, -70, 250, 85, 0, 0, Math.PI * 2); ctx.clip(); ell(40, -150, 190, 70, dark, 0); ctx.restore(); ctx.beginPath(); ctx.ellipse(0, -70, 250, 85, 0, 0, Math.PI * 2); ink(null);
    for (const lx of [-200, -120]) rr(lx - 70, -30, 110, 36, 18, '#ffffff'); }
  else { ell(40, -150, 150, 120, '#ffffff'); ctx.save(); ctx.beginPath(); ctx.ellipse(40, -150, 150, 120, 0, 0, Math.PI * 2); ctx.clip(); ell(120, -230, 140, 80, dark, 0); ctx.restore(); ctx.beginPath(); ctx.ellipse(40, -150, 150, 120, 0, 0, Math.PI * 2); ink(null);
    for (const lx of [-50, 40]) rr(lx - 24, -110, 48, 110, 20, '#ffffff'); }
  const hx = lying ? -260 : -90, hy = lying ? -110 : -300;
  ctx.save(); ctx.translate(hx, hy);
  ell(0, 0, 105, 95, tan); ell(-60, 50, 70, 50, '#ffffff', LW); ell(-118, 38, 20, 16, INK, 0);   // head, muzzle, nose
  line([[-10, -90], [-14, 40]], 18, '#ffffff');
  ctx.save(); ctx.rotate(lying ? 0.5 : 0.15); rr(40, -40, 70, 170, 34, shade(tan, -0.25)); ctx.restore();   // floppy ear
  const sad = p.sad, eY = -10;
  if (sad) { line([[-62, eY - 4], [-30, eY + 8]], 6); line([[-90, eY - 30], [-50, eY - 34]], 5); }
  else { ell(-46, eY, 12, 14, INK, 0); ell(-42, eY - 5, 4, 4, '#ffffff', 0); }
  if (p.happy) { ctx.beginPath(); ctx.arc(-80, 72, 22, 0.1, Math.PI - 0.1); ink('#e86a7a', 4); }
  ctx.restore();
  ctx.restore(); };
PROP.ringBag = (p, t) => {   // a diamond ring in a little plastic evidence bag, held in two hands
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.05);
  rr(-260, -300, 520, 600, 18, 'rgba(235,245,250,0.55)', 6); rect(-260, -300, 520, 50, '#e53935', 0); line([[-260, -250], [260, -250]], 5);
  ctx.fillStyle = INK; ctx.font = '700 44px "Caveat"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.label ?? 'Biscuit - stomach', 0, -190);
  ctx.beginPath(); ctx.ellipse(0, 60, 110, 90, 0, 0, Math.PI * 2); ctx.lineWidth = 26; ctx.strokeStyle = INK; ctx.stroke(); ctx.lineWidth = 16; ctx.strokeStyle = '#e8c15a'; ctx.stroke();
  poly([[-55, -40], [55, -40], [80, -80], [0, -140], [-80, -80]], '#cfefff', 6); line([[-80, -80], [80, -80]], 4); line([[0, -140], [-25, -80], [0, -40]], 3); line([[0, -140], [25, -80]], 3);
  const g = 0.5 + 0.5 * Math.sin(t * 5); ctx.globalAlpha = g; for (const [sx2, sy2] of [[95, -150], [-110, -120]]) { line([[sx2 - 22, sy2], [sx2 + 22, sy2]], 5, '#ffffff'); line([[sx2, sy2 - 22], [sx2, sy2 + 22]], 5, '#ffffff'); line([[sx2 - 22, sy2], [sx2 + 22, sy2]], 2); line([[sx2, sy2 - 22], [sx2, sy2 + 22]], 2); } ctx.globalAlpha = 1;
  if (p.text) { ctx.font = 'italic 700 40px "Bitter"'; ctx.fillStyle = '#2b3fa0'; ctx.fillText(p.text, 0, 220); }
  ctx.restore();
  if (p.hand !== false) { ell(x + 280 * s, y + 230 * s, 80 * s, 120 * s, '#ffffff', LW, 0.5); ell(x - 280 * s, y + 230 * s, 80 * s, 120 * s, '#ffffff', LW, -0.5); } };
PROP.toybox = (p) => {   // dog toy basket with a little ring box hidden under the toys
  const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  if (p.ringbox) { rr(-40, -260, 120, 100, 14, '#c0392b', 6); rr(-40, -300, 120, 50, 14, '#a93226', 6); ell(20, -300, 22, 10, '#e8c15a', 3); }
  ell(-140, -200, 70, 30, '#f2b134', 5, -0.3); rr(60, -240, 140, 46, 22, '#ffffff'); ell(60, -217, 30, 30, '#ffffff'); ell(200, -217, 30, 30, '#ffffff');   // ball, bone
  poly([[-280, -190], [280, -190], [230, 120], [-230, 120]], '#c9a46a'); for (let i = 0; i < 4; i++) line([[-270 + i * 10, -120 + i * 60], [270 - i * 10, -120 + i * 60]], 4, '#8b6a4a');
  ctx.fillStyle = INK; ctx.font = '900 50px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.name || 'BISCUIT', 0, 40);
  ctx.restore(); };
PROP.cake = (p) => { const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ell(0, 20, 260, 50, '#ffffff'); rr(-200, -200, 400, 210, 20, '#f6c1d0'); ell(0, -200, 200, 40, '#fff3f6');
  ctx.beginPath(); ctx.moveTo(120, -240); ctx.lineTo(60, -150); ctx.lineTo(140, -60); ctx.lineTo(80, 10); ctx.lineTo(210, 10); ctx.lineTo(210, -240); ctx.closePath(); ctx.fillStyle = PAPER; ctx.fill();
  for (const cx of [-120, -40, 40]) { rr(cx - 8, -290, 16, 80, 4, '#9fd3c7', 3); ell(cx, -305, 10, 16, '#ffb84d', 0); }
  ctx.restore(); };
PROP.sock = (p) => { const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 0.3);
  ctx.beginPath(); ctx.moveTo(-40, -160); ctx.lineTo(40, -160); ctx.lineTo(40, 10); ctx.quadraticCurveTo(140, 10, 140, 60); ctx.quadraticCurveTo(140, 100, 40, 100); ctx.lineTo(-40, 100); ctx.closePath(); ink('#e86a5a');
  for (let i = 0; i < 3; i++) line([[-40, -130 + i * 30], [40, -130 + i * 30]], 4, '#ffffff'); ctx.restore(); };

// ── small-town bakery saga: shop front, back room, hospital room + rolls, register, counter, cctv, blueprint, sign, tote bag ──
function bun(x, y, r) {   // one cinnamon roll seen from above-ish: spiral + icing
  ell(x, y, r, r * 0.8, '#d9a066'); ctx.beginPath();
  for (let a = 0; a < Math.PI * 6; a += 0.2) { const rr2 = r * 0.92 * (1 - a / (Math.PI * 6.4)); const px = x + Math.cos(a) * rr2, py = y + Math.sin(a) * rr2 * 0.8; a ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
  ctx.lineWidth = 4; ctx.strokeStyle = '#7a4a22'; ctx.stroke();
  curve([x - r * 0.7, y - r * 0.2], [x, y + r * 0.3], [x + r * 0.6, y - r * 0.3], 6, '#ffffff');
}
BG.bakery = (tod, o) => {   // shop front: shelves of loaves, chalk menu, name board, street window
  floorWall(o.wall || '#f1dfbd', o.floor || '#b98a5e', 1250);
  for (let x = -400; x < 1500; x += 70) for (let y = 1260; y < 2300; y += 70) if (((x + y) / 70) % 2 === 0) rect(x, y, 70, 70, 'rgba(255,255,255,0.18)', 0);
  rr(190, 430, 700, 150, 14, '#2f5d50', 6); ctx.fillStyle = '#f3e6c8'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.font = '900 70px "Bitter"'; ctx.fillText(o.sign || "HARTLEY'S", 540, 492); ctx.font = '700 30px "Bitter"'; ctx.fillText(o.est || 'BAKERY · EST. 1971', 540, 550);
  rr(250, 640, 300, 360, 8, '#3b4a45', 7); ctx.fillStyle = '#f4f1e8'; ctx.textAlign = 'left'; ctx.font = '700 40px "Caveat"';
  ['Cinnamon roll  $3', 'Sourdough  $6', 'Rye  $5', 'Coffee  $2'].forEach((l, i) => ctx.fillText(l, 275, 700 + i * 70));
  for (let r = 0; r < 3; r++) { rect(-390, 690 + r * 200, 520, 18, '#8b5a3c', 4); for (let k = 0; k < 4; k++) ell(-330 + k * 125, 660 + r * 200, 56, 30, '#d9a066'); }
  if (o.window !== false) { windowFrame(700, 640, 380, 420, tod, 71);
    if (o.sold) { ctx.save(); ctx.translate(890, 900); ctx.rotate(-0.08); rr(-150, -60, 300, 120, 10, '#e53935', 6); ctx.fillStyle = '#fff'; ctx.font = '900 76px "Bitter"'; ctx.textAlign = 'center'; ctx.fillText('SOLD', 0, 6); ctx.restore(); } }
  rr(1180, 560, 300, 690, 6, '#9b7653', 7); ell(1205, 950, 10, 10, '#c9a54a', 3);   // door
  rr(1210, 600, 240, 240, 4, '#cfe8ff', 4);
};
PROP.counter = (p) => {   // glass display case + wooden top, drawn in front of staff; optional register on top
  const { x = 540, y = 1520, w = 1500 } = p; ctx.save(); ctx.translate(x, y);
  if (p.register !== false) PROP.register({ x: p.rx ?? 380, y: 0, s: 0.62, open: p.open });
  rr(-w / 2, 0, w, 56, 8, '#8b5a3c'); rr(-w / 2 + 30, 56, w - 60, 330, 6, 'rgba(205,230,240,0.55)', 6);
  for (let r = 0; r < 2; r++) { line([[-w / 2 + 40, 200 + r * 150], [w / 2 - 40, 200 + r * 150]], 5); for (let k = 0; k < 9; k++) bun(-w / 2 + 130 + k * ((w - 220) / 8), 160 + r * 150, 46); }
  rect(-w / 2, 386, w, 600, '#6e4630'); ctx.restore(); };
PROP.register = (p) => {   // old brass cash register; open = drawer out with cash
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  if (p.open) { rr(-230, -30, 460, 110, 8, '#b8893a', 6); for (let k = 0; k < 4; k++) { rr(-200 + k * 105, -10, 90, 60, 4, '#9ccc8a', 3); } }
  poly([[-220, -40], [220, -40], [180, -300], [-180, -300]], '#c9a54a'); rr(-130, -420, 260, 110, 10, '#2b2f36', 6);
  ctx.fillStyle = '#7dff9a'; ctx.font = '900 56px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.amount || '$0.00', 0, -364);
  for (let r = 0; r < 3; r++) for (let c = 0; c < 5; c++) ell(-120 + c * 60, -240 + r * 60, 22, 22, '#f4ede0', 4);
  rr(-240, -40, 480, 50, 8, '#a88430'); ctx.restore(); };
PROP.rolls = (p, t) => {   // baking tray of cinnamon rolls, steaming
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.03);
  rr(-420, -260, 840, 520, 20, '#9aa3aa', 7); rr(-390, -230, 780, 460, 14, '#b9c1c7', 3);
  for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) bun(-280 + c * 187, -140 + r * 145, 78);
  if (p.steam !== false) for (let i = 0; i < 3; i++) { const yy = -300 - ((t * 60 + i * 50) % 150); ctx.globalAlpha = 0.5; curve([-200 + i * 200, yy], [-170 + i * 200, yy - 40], [-200 + i * 200, yy - 80], 6, '#b0b0b0'); ctx.globalAlpha = 1; }
  ctx.restore(); };
BG.backroom = (tod, o) => {   // bakery back room: tiled wall, double oven, proofing rack, flour sacks, office door, little camera
  floorWall(o.wall || '#ece6da', o.floor || '#a89b8a', 1250);
  for (let x = -400; x < 1500; x += 80) line([[x, -200], [x, 1210]], 2, 'rgba(120,110,100,0.35)'); for (let y = -200; y < 1210; y += 80) line([[-400, y], [1500, y]], 2, 'rgba(120,110,100,0.35)');
  rr(800, 560, 520, 690, 12, '#c4cbd1', 7); for (const yy of [620, 920]) { rr(840, yy, 440, 300, 10, '#3a3f45', 5); rr(880, yy + 30, 360, 140, 6, '#ff9e57', 4); line([[860, yy + 230], [1260, yy + 230]], 10, '#e8eef1'); }
  for (let k = 0; k < 6; k++) { ell(900 + k * 60, 590, 14, 14, '#f4ede0', 3); }
  rect(-380, 560, 16, 720, '#8a9197', 3); rect(-80, 560, 16, 720, '#8a9197', 3); for (let r = 0; r < 5; r++) { rect(-380, 600 + r * 130, 316, 12, '#8a9197', 3); for (let k = 0; k < 4; k++) ell(-330 + k * 72, 585 + r * 130, 28, 20, '#f0d2a8', 3); }
  for (const [sx, sy] of [[40, 1150], [150, 1170]]) { rr(sx - 60, sy - 140, 120, 170, 30, '#efe6d2'); ctx.fillStyle = INK; ctx.font = '900 30px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('FLOUR', sx, sy - 60); }
  rr(330, 650, 300, 600, 6, o.office ? '#ffe6a8' : '#9b7653', 7); ell(600, 960, 12, 12, '#c9a54a', 3); if (o.office) { rr(370, 1000, 220, 20, 4, '#6d4c41', 3); rect(390, 900, 180, 100, '#2f5f9e', 3); }
  if (o.camera !== false) { ctx.save(); ctx.translate(480, 560); ctx.rotate(0.35); rr(-60, -30, 120, 60, 10, '#3a3f45', 5); ell(70, 0, 22, 22, '#20242a', 4); ctx.restore(); line([[440, 540], [440, 480]], 6); ell(468, 560, 8, 8, o.rec ? '#e53935' : '#777', 0); }
  };
BG.hospital = (tod, o) => {   // room with blinds, monitor, IV pole, bed head + pillow (pair with PROP.bedfront in front)
  floorWall(o.wall || '#dbe8ee', o.floor || '#bfc7cc', 1250);
  rect(-380, 560, 420, 460, '#cfe8ff', 6); for (let y = 580; y < 1020; y += 34) line([[-380, y], [40, y]], 4, 'rgba(90,100,110,0.55)');
  rr(880, 600, 260, 200, 10, '#2b2f36', 6); ctx.beginPath(); ctx.moveTo(900, 700); [[940, 700], [960, 650], [985, 750], [1010, 700], [1120, 700]].forEach(([a, b]) => ctx.lineTo(a, b)); ctx.lineWidth = 6; ctx.strokeStyle = '#4caf50'; ctx.stroke();
  line([[1240, 1250], [1240, 580]], 8); rr(1190, 580, 100, 150, 30, 'rgba(200,230,255,0.7)', 5); line([[1240, 730], [1100, 1150]], 3);
  rr(210, 880, 660, 520, 30, '#b9c7d0', 7); rr(260, 960, 560, 130, 50, '#ffffff', 5);
  ctx.fillStyle = INK; rr(-300, 960, 220, 290, 10, '#d7c3a5', 5); if (o.flowers !== false) { rr(-230, 860, 80, 100, 10, '#cfe8ff', 4); for (let k = 0; k < 3; k++) ell(-235 + k * 35, 840, 28, 28, ['#e86a5a', '#ffd43b', '#e58fb0'][k], 4); }
};
PROP.bedfront = (p) => {   // blanket + foot rail, drawn in front of a sitting patient
  const { x = 540, y = 1420, w = 760 } = p; ctx.save(); ctx.translate(x, y);
  ctx.beginPath(); ctx.moveTo(-w / 2, 40); ctx.quadraticCurveTo(-w / 4, -20, 0, 10); ctx.quadraticCurveTo(w / 4, 40, w / 2, 0); ctx.lineTo(w / 2, 330); ctx.lineTo(-w / 2, 330); ctx.closePath(); ink(p.col || '#a9c6e8', 7);
  for (let k = 1; k < 4; k++) curve([-w / 2 + k * w / 4, 30], [-w / 2 + k * w / 4 + 30, 160], [-w / 2 + k * w / 4 - 10, 320], 3);
  rr(-w / 2 - 30, 330, w + 60, 60, 12, '#c4cbd1', 6); for (const wx of [-w / 2 + 40, w / 2 - 40]) ell(wx, 430, 36, 36, '#3a3f45', 5); ctx.restore(); };
PROP.cctv = (p, t) => {   // old CRT monitor playing grainy back-room footage with a REC timestamp
  const { x = 540, y = 1000, s = 1 } = p; const k0 = SK; SK = 0; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(-460, -340, 920, 680, 40, '#cfc6b8', 8); rr(-410, -290, 820, 520, 30, '#28352e', 5);
  ctx.save(); ctx.beginPath(); ctx.roundRect(-410, -290, 820, 520, 30); ctx.clip();
  ctx.globalAlpha = 0.55; rect(-410, 60, 820, 30, '#7f9a86', 0); rect(-300, -40, 420, 100, '#6f8a76', 0); rr(-40, -120, 160, 90, 6, '#8fae96', 0);   // counter + register
  if (p.fig !== false) { const fx = -140 + (p.walk ? Math.min(1, t / 3) * 260 : 0); ctx.globalAlpha = 0.8; ell(fx, -170, 34, 34, '#b8d4bf', 0); line([[fx, -136], [fx, -10]], 16, '#b8d4bf'); line([[fx, -100], [fx + 70, -70]], 12, '#b8d4bf'); line([[fx, -10], [fx - 30, 80]], 12, '#b8d4bf'); line([[fx, -10], [fx + 30, 80]], 12, '#b8d4bf'); }
  ctx.globalAlpha = 0.18; for (let yy = -290; yy < 230; yy += 8) rect(-410, yy, 820, 3, '#000', 0); ctx.globalAlpha = 1;
  const R = rng(Math.floor(t * 12) + 5); ctx.globalAlpha = 0.25; for (let i = 0; i < 60; i++) rect(-410 + R() * 820, -290 + R() * 520, 4, 4, '#ffffff', 0); ctx.globalAlpha = 1;
  ctx.fillStyle = '#ffffff'; ctx.font = '700 40px "Inter", monospace'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText(p.stamp || 'DEC 19  11:42 PM', -380, 190);
  if (Math.floor(t * 2) % 2 === 0) { ell(250, -240, 14, 14, '#e53935', 0); } ctx.fillStyle = '#e53935'; ctx.fillText('REC', 275, -238);
  ctx.restore(); ell(330, 290, 16, 16, '#7a7a7a', 4); ell(380, 290, 16, 16, '#7a7a7a', 4);
  ctx.restore(); SK = k0; };
PROP.blueprint = (p) => {   // rolled-out building plans
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.04);
  rr(-460, -320, 920, 640, 6, '#2f5f9e', 7); for (let gx = -440; gx < 460; gx += 60) line([[gx, -300], [gx, 300]], 1.5, 'rgba(255,255,255,0.25)'); for (let gy = -300; gy < 320; gy += 60) line([[-440, gy], [440, gy]], 1.5, 'rgba(255,255,255,0.25)');
  ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 5; ctx.strokeRect(-300, -170, 600, 380); for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(-300, -170 + k * 95); ctx.lineTo(300, -170 + k * 95); ctx.stroke(); }
  for (let k = 0; k < 4; k++) for (let j = 0; j < 5; j++) ctx.strokeRect(-270 + j * 115, -150 + k * 95, 60, 50);
  ctx.fillStyle = '#ffffff'; ctx.font = '900 64px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.title || 'MILLBROOK LOFTS', 0, -240);
  ctx.font = '700 30px "Bitter"'; ctx.fillText(p.sub || '24 UNITS · DEMOLISH EXISTING', 0, 270);
  ell(-470, 0, 40, 330, '#3f71b2', 6); ell(470, 0, 40, 330, '#3f71b2', 6); ctx.restore(); };
PROP.sign = (p) => {   // hanging shop sign on two chains
  const { x = 540, y = 900, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 0.02);
  line([[-220, -260], [-200, -110]], 6); line([[220, -260], [200, -110]], 6);
  rr(-380, -120, 760, 300, 20, p.col || '#2f5d50', 8); rr(-350, -90, 700, 240, 12, null, 3);
  ctx.fillStyle = p.ink || '#f3e6c8'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = '900 78px "Bitter"'; ctx.fillText(p.text || "HARTLEY'S", 0, -10);
  if (p.sub) { ctx.font = '700 italic 40px "Bitter"'; ctx.fillText(p.sub, 0, 90); }
  ctx.restore(); };
PROP.bag = (p) => {   // canvas tote bag with an envelope of cash sticking out
  const { x = 540, y = 1100, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 0.03);
  ctx.beginPath(); ctx.arc(-110, -260, 90, Math.PI, 0); ctx.lineWidth = 22; ctx.strokeStyle = INK; ctx.stroke(); ctx.beginPath(); ctx.arc(110, -260, 90, Math.PI, 0); ctx.stroke();
  if (p.cash !== false) { ctx.save(); ctx.rotate(-0.15); rr(-150, -420, 300, 220, 8, '#f4ede0', 6); for (let k = 0; k < 3; k++) rr(-120 + k * 20, -460 + k * 12, 230, 90, 6, '#9ccc8a', 4); ctx.restore(); }
  poly([[-300, -260], [300, -260], [270, 300], [-270, 300]], '#e9dcc0'); ctx.fillStyle = INK; ctx.font = '700 60px "Caveat"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.text || 'ROSIE', 0, 40);
  ctx.restore(); };

const SKIN = ['#f2c6a0', '#e0ac7e', '#c68a5c', '#8d5a3b', '#5c3a26', '#ffd9bf'];
function drawStick(c, t) {
  const s = c.s ?? 1, f = c.flip ? -1 : 1, R = rng(c.seed || 3), ph = R() * 10;
  const breathe = Math.sin(t * 2 + ph) * 4;
  const blink = ((t + ph) % 3.6) < 0.12 && !['shock', 'scared'].includes(c.expr);
  const talking = (c.talk || []).some(([a, d]) => t >= a && t <= a + d);
  const LWS = 12;
  ctx.save(); ctx.translate(c.x, c.y + (c.legs === 'kneel' ? 170 * s : 0)); ctx.scale(s * f, s);
  const hx = Math.sin(t * 0.9 + ph) * 4 + (c.tilt || 0) * 10, hy = -610 + breathe;
  const neck = [hx * 0.5, -480 + breathe], hip = [0, -30], sh = [hx * 0.3, -400 + breathe];
  // legs
  const stance = c.legs === 'sit' ? [[90, -10], [170, 20], [170, 320]] : null;
  for (const sx of [-1, 1]) {
    if (c.legs === 'kneel') { if (sx > 0) { line([hip, [120, 30], [125, 210]], LWS); line([[125, 210], [170, 212]], LWS); } else { line([hip, [-30, 205], [-210, 210]], LWS); } }
    else if (stance) line([hip, [sx * 30 + stance[0][0], stance[0][1]], [sx * 30 + stance[1][0], stance[1][1]], [sx * 30 + stance[2][0], stance[2][1]]], LWS);
    else { line([hip, [sx * 55, 170], [sx * 75, 380]], LWS); line([[sx * 75, 380], [sx * 75 + sx * 45, 385]], LWS); }
  }
  if (c.outfit === 'gown') { ctx.beginPath(); ctx.moveTo(-60, -400 + breathe); ctx.quadraticCurveTo(0, -420, 60, -400 + breathe); ctx.lineTo(230, 330); ctx.quadraticCurveTo(0, 360, -230, 330); ctx.closePath(); ink('#ffffff', 8);
    for (let i = 0; i < 6; i++) ell(-60 + i * 24, -250, 4, 4, INK, 0); }
  else line([neck, hip], LWS);
  if (c.outfit === 'suit' || c.tie) { poly([[-14 + sh[0], -385], [14 + sh[0], -385], [20, -250], [0, -215], [-20, -250]], c.outfitColor || '#e53935', 4); }
  // arms
  const P0 = POSES[c.pose || 'down'] || POSES.down;
  const sides = [['r', P0.r], ['l', P0.l || P0.r.map(([x, y]) => [-x, y])]];
  for (const [side, pts] of sides) {
    const wave = c.pose === 'wave' && side === 'r' ? Math.sin(t * 9) * 30 : 0;
    const el = [pts[1][0] * 0.7, pts[1][1]], hd = [pts[2][0] * 0.75 + wave, pts[2][1]];
    ctx.beginPath(); ctx.moveTo(sh[0], sh[1]); ctx.quadraticCurveTo(el[0], el[1], hd[0], hd[1]); ctx.lineWidth = LWS; ctx.strokeStyle = INK; ctx.lineCap = 'round'; ctx.stroke();
    if (c.gloves) { ell(hd[0], hd[1], 58, 52, c.gloves, 8); ell(hd[0] + (side === 'r' ? -34 : 34), hd[1] + 8, 20, 28, c.gloves, 6); } else ell(hd[0], hd[1], 20, 20, '#ffffff', 7);
    if (P0.held === 'phone' && side === 'r') { ctx.save(); ctx.translate(hd[0] - 6, hd[1] - 70); ctx.rotate(0.12); rr(-46, -86, 92, 164, 14, '#ffffff', 7); rr(-36, -74, 72, 136, 6, '#e53935', 0); ctx.restore(); }
  }
  if (c.scarf) { poly([[14, -440 + breathe], [66, -440 + breathe], [78, -265 + breathe], [26, -258 + breathe]], c.scarf, 6); for (let i = 0; i < 4; i++) line([[32 + i * 13, -260 + breathe], [33 + i * 14, -236 + breathe]], 5, c.scarf); }
  head(Object.assign({}, c, { stick: true }), hx, hy, '#ffffff', c.stickHair || INK, blink, talking, t);
  if (c.headscarf) { ctx.beginPath(); ctx.moveTo(hx - 118, hy - 48); ctx.bezierCurveTo(hx - 122, hy - 190, hx + 122, hy - 190, hx + 118, hy - 48); ctx.quadraticCurveTo(hx, hy - 98, hx - 118, hy - 48); ctx.closePath(); ink(c.headscarf, 7); poly([[hx + 112, hy - 60], [hx + 185, hy - 20], [hx + 165, hy + 45], [hx + 118, hy - 30]], c.headscarf, 6); for (const k of [-60, 0, 60]) ell(hx + k, hy - 112 + Math.abs(k) * 0.2, 8, 8, '#ffffff', 0); }
  if (c.scarf) rr(hx * 0.5 - 92, -486 + breathe, 184, 58, 28, c.scarf, 6);
  ctx.restore();
}
function drawChar(c, t) {
  if (STICK) return drawStick(c, t);
  const s = c.s ?? 1, f = c.flip ? -1 : 1;
  const skin = c.skin || SKIN[0], hairC = c.hairColor || '#4a2f20', clothes = c.outfitColor || '#5c7cfa';
  const R = rng(c.seed || 3); const ph = R() * 10;
  const breathe = Math.sin(t * 2 + ph) * 4;
  const blink = ((t + ph) % 3.6) < 0.12 && !['shock', 'scared'].includes(c.expr);
  const talking = (c.talk || []).some(([a, d]) => t >= a && t <= a + d);
  ctx.save(); ctx.translate(c.x, c.y); ctx.scale(s * f, s);
  // anchor: (0,0) = bottom centre of torso. Torso top at -420, head centre at -600.
  const hx = Math.sin(t * 0.9 + ph) * 4 + (c.tilt || 0) * 10, hy = -610 + breathe;
  // back hair
  hairBack(c.hair, hx, hy, hairC);
  // torso / outfit
  torso(c.outfit || 'tshirt', clothes, skin, breathe);
  // arms behind for some poses
  arms(c.pose || 'down', skin, clothes, c.outfit, t, c, 'back');
  // neck + head
  rect(-38, -470 + breathe, 76, 80, skin, LW); ctx.fillStyle = shade(skin, -0.18); ctx.fillRect(-36, -468 + breathe, 72, 26);
  head(c, hx, hy, skin, hairC, blink, talking, t);
  arms(c.pose || 'down', skin, clothes, c.outfit, t, c, 'front');
  ctx.restore();
}
function torso(type, col, skin, br) {
  const top = -440 + br;
  if (type === 'gown') {
    ctx.beginPath(); ctx.moveTo(-130, top + 40); ctx.quadraticCurveTo(0, top + 10, 130, top + 40); ctx.lineTo(170, 0); ctx.lineTo(260, 120); ctx.lineTo(-260, 120); ctx.lineTo(-170, 0); ctx.closePath(); ink(col);
    ctx.beginPath(); ctx.moveTo(-130, top + 40); ctx.quadraticCurveTo(-60, top + 120, 0, top + 70); ctx.quadraticCurveTo(60, top + 120, 130, top + 40); ink(skin, 4);
    for (let i = 0; i < 10; i++) ell(-80 + (i % 5) * 40, top + 170 + Math.floor(i / 5) * 50, 5, 5, '#e8d9c4', 2);
    return;
  }
  // shoulders → waist
  ctx.beginPath(); ctx.moveTo(-170, top + 60); ctx.quadraticCurveTo(-160, top, -60, top - 4); ctx.lineTo(60, top - 4); ctx.quadraticCurveTo(160, top, 170, top + 60);
  ctx.lineTo(190, 40); ctx.lineTo(-190, 40); ctx.closePath(); ink(col);
  ctx.save(); ctx.clip(); ctx.fillStyle = shade(col, -0.18); ctx.fillRect(60, top - 10, 200, 500); ctx.restore();
  ctx.beginPath(); ctx.moveTo(-170, top + 60); ctx.quadraticCurveTo(-160, top, -60, top - 4); ctx.lineTo(60, top - 4); ctx.quadraticCurveTo(160, top, 170, top + 60); ctx.lineTo(190, 40); ctx.lineTo(-190, 40); ctx.closePath(); ink(null);
  if (type === 'tshirt' || type === 'hoodie') { ctx.beginPath(); ctx.arc(0, top - 6, 50, 0.1, Math.PI - 0.1); ink(skin, 4); }
  if (type === 'hoodie') { curve([-70, top], [0, top + 70], [70, top], 6); line([[-20, top + 40], [-24, top + 140]], 4, '#eee'); line([[20, top + 40], [24, top + 140]], 4, '#eee'); rr(-90, top + 220, 180, 100, 30, shade(col, -0.1), 4); }
  if (type === 'shirt') { poly([[-55, top - 6], [0, top + 60], [-20, top + 90], [-75, top + 20]], '#fff', 4); poly([[55, top - 6], [0, top + 60], [20, top + 90], [75, top + 20]], '#fff', 4); for (let i = 0; i < 4; i++) ell(0, top + 120 + i * 70, 5, 5, INK, 0); }
  if (type === 'suit') { poly([[-50, top - 6], [0, top + 200], [50, top - 6], [20, top - 6], [0, top + 40], [-20, top - 6]], '#fff', 3); poly([[-12, top + 30], [12, top + 30], [18, top + 180], [0, top + 210], [-18, top + 180]], '#b33a3a', 3);
    poly([[-60, top - 6], [-110, top + 40], [-10, top + 230]], shade(col, 0.1), 4); poly([[60, top - 6], [110, top + 40], [10, top + 230]], shade(col, -0.25), 4); }
  if (type === 'blouse') { ctx.beginPath(); ctx.moveTo(-60, top - 4); ctx.lineTo(0, top + 90); ctx.lineTo(60, top - 4); ink(skin, 4); }
  if (type === 'overalls') { rr(-110, top + 140, 220, 400, 16, '#4f6d8f'); line([[-80, top + 140], [-100, top]], 22, '#4f6d8f'); line([[80, top + 140], [100, top]], 22, '#4f6d8f'); ell(-80, top + 170, 9, 9, '#ffd54f', 3); ell(80, top + 170, 9, 9, '#ffd54f', 3); }
  if (type === 'apron') { rr(-100, top + 120, 200, 420, 20, '#f5f5f5'); line([[-60, top + 120], [-60, top - 4]], 8, '#f5f5f5'); }
}
const POSES = {   // [shoulder, elbow, hand] for right arm (x>0); left mirrored unless given
  down: { r: [[150, -380], [190, -190], [175, -20]], l: null, layer: 'front' },
  crossed: { r: [[150, -380], [175, -230], [-70, -250]], l: [[-150, -380], [-175, -230], [70, -270]], layer: 'front' },
  point: { r: [[150, -380], [260, -380], [360, -470]], l: null, finger: true, layer: 'front' },
  phone: { r: [[150, -380], [180, -230], [70, -420]], l: null, held: 'phone', layer: 'front' },
  face: { r: [[150, -380], [200, -330], [95, -560]], l: [[-150, -380], [-200, -330], [-95, -560]], layer: 'front' },
  shrug: { r: [[150, -380], [250, -300], [300, -420]], l: [[-150, -380], [-250, -300], [-300, -420]], layer: 'front' },
  fist: { r: [[150, -380], [250, -520], [210, -720]], l: null, fist: true, layer: 'front' },
  hips: { r: [[150, -380], [260, -260], [170, -150]], l: [[-150, -380], [-260, -260], [-170, -150]], layer: 'front' },
  hold: { r: [[150, -380], [180, -200], [70, -190]], l: [[-150, -380], [-180, -200], [-70, -190]], layer: 'front' },
  wave: { r: [[150, -380], [270, -470], [300, -660]], l: null, layer: 'front' },
  guard: { r: [[150, -380], [260, -240], [190, -420]], l: [[-150, -380], [-230, -240], [-150, -380]], layer: 'front' },
  punch: { r: [[150, -380], [260, -440], [470, -500]], l: [[-150, -380], [-230, -240], [-110, -380]], layer: 'front' },
  victory: { r: [[150, -380], [300, -420], [300, -760]], l: null, layer: 'front' },
  raise: { r: [[150, -380], [230, -560], [250, -860]], l: [[-150, -380], [-190, -190], [-175, -20]], layer: 'front' },
  mouth: { r: [[150, -380], [210, -320], [30, -540]], l: null, layer: 'front' },
};
function arms(pose, skin, col, outfit, t, c, layer) {
  if (layer !== 'front') return;
  const P0 = POSES[pose] || POSES.down;
  const sleeve = outfit === 'gown' ? skin : col;
  const sides = [['r', P0.r], ['l', P0.l || P0.r.map(([x, y]) => [-x, y])]];
  for (const [side, pts] of sides) {
    const wave = pose === 'wave' && side === 'r' ? Math.sin(t * 9) * 30 : 0;
    const hand = [pts[2][0] + wave, pts[2][1]];
    ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); ctx.quadraticCurveTo(pts[1][0], pts[1][1], hand[0], hand[1]);
    ctx.lineCap = 'round'; ctx.lineWidth = 70; ctx.strokeStyle = INK; ctx.stroke(); ctx.lineWidth = 60; ctx.strokeStyle = sleeve; ctx.stroke();
    if (outfit !== 'gown' && outfit !== 'tshirt') {} // long sleeves default
    if (outfit === 'tshirt' || outfit === 'blouse') {   // bare forearm
      const mx = (pts[1][0] + hand[0]) / 2, my = (pts[1][1] + hand[1]) / 2;
      ctx.beginPath(); ctx.moveTo(mx, my); ctx.quadraticCurveTo((mx + hand[0]) / 2, (my + hand[1]) / 2, hand[0], hand[1]); ctx.lineWidth = 60; ctx.strokeStyle = INK; ctx.stroke(); ctx.lineWidth = 50; ctx.strokeStyle = skin; ctx.stroke();
    }
    // hand
    ell(hand[0], hand[1], 36, 40, skin, LW);
    if (POSES[pose]?.finger && side === 'r') { ctx.save(); ctx.translate(hand[0], hand[1]); ctx.rotate(-0.7); rr(10, -14, 70, 26, 13, skin, 4); ctx.restore(); }
    else if (!POSES[pose]?.fist) { ell(hand[0] + (side === 'r' ? -24 : 24), hand[1] - 18, 13, 22, skin, 4, 0.4); }
    if (POSES[pose]?.held === 'phone' && side === 'r') { ctx.save(); ctx.translate(hand[0] - 10, hand[1] - 70); ctx.rotate(0.12); rr(-48, -90, 96, 170, 14, '#1b1b1f', 5); rr(-40, -80, 80, 150, 8, '#9ad0ff', 2); ctx.restore(); ell(hand[0] + 20, hand[1] - 10, 30, 24, skin, LW); }
  }
}
function hairBack(style, hx, hy, col) {
  if (['long', 'ponytail', 'wavy'].includes(style)) { blob(hx, hy + 120, 175, 12, 9, 0.12); ink(col); if (style === 'long' || style === 'wavy') { rr(hx - 175, hy, 350, 330, 120, col); } }
  if (style === 'bun') { ell(hx + 20, hy - 140, 70, 60, col); }
  if (style === 'bob') { rr(hx - 150, hy - 120, 300, 260, 110, col); }
  if (style === 'curly') { for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; ell(hx + Math.cos(a) * 140, hy - 20 + Math.sin(a) * 140, 60, 60, col); } }
}
function head(c, hx, hy, skin, hairC, blink, talking, t) {
  const old = c.age === 'old';
  // ears
  if (!c.stick) { ell(hx - 112, hy + 10, 22, 34, skin); ell(hx + 112, hy + 10, 22, 34, skin); }
  // head shape
  ctx.beginPath(); ctx.moveTo(hx - 110, hy - 30); ctx.bezierCurveTo(hx - 115, hy - 170, hx + 115, hy - 170, hx + 110, hy - 30);
  ctx.bezierCurveTo(hx + 112, hy + 90, hx + 60, hy + 145, hx, hy + 150); ctx.bezierCurveTo(hx - 60, hy + 145, hx - 112, hy + 90, hx - 110, hy - 30); ink(skin);
  if (!c.stick) { ctx.save(); ctx.clip(); ctx.fillStyle = shade(skin, -0.12); ctx.beginPath(); ctx.ellipse(hx + 110, hy + 20, 70, 160, 0, 0, Math.PI * 2); ctx.fill(); ctx.restore(); }
  const ex = c.expr || 'neutral';
  // eyes
  const shocked = ['shock', 'scared'].includes(ex);
  const ew = shocked ? 30 : 26, eh = blink ? 3 : shocked ? 30 : ex === 'angry' ? 15 : ex === 'smug' ? 12 : 21;
  const look = c.look || 0;
  for (const sx of [-1, 1]) {
    const ex0 = hx + sx * 44, ey0 = hy - 5;
    ell(ex0, ey0, ew, eh, '#fffdf6', 4);
    if (!blink) { ell(ex0 + look * 9, ey0 + 2, shocked ? 9 : 13, shocked ? 9 : Math.min(13, eh - 2), c.eyeColor || '#4a3426', 0); ell(ex0 + look * 9, ey0 + 2, shocked ? 4 : 6, shocked ? 4 : 6, INK, 0); ell(ex0 + look * 9 + 4, ey0 - 3, 3, 3, '#fff', 0); }
    if (ex === 'angry' || ex === 'smug') { ctx.fillStyle = skin; ctx.fillRect(ex0 - ew - 2, ey0 - eh - 12, ew * 2 + 4, 12 + (ex === 'smug' ? 6 : 2)); }
    if (old) { curve([ex0 - 22, ey0 + 26], [ex0, ey0 + 34], [ex0 + 22, ey0 + 26], 3); }
  }
  // brows
  const BR = { neutral: [0, -52], happy: [-6, -58], shock: [8, -70], scared: [18, -64], angry: [-22, -44], sad: [18, -54], smug: [-10, -50], cry: [20, -54], disgust: [-15, -48] }[ex] || [0, -52];
  for (const sx of [-1, 1]) { ctx.save(); ctx.translate(hx + sx * 44, hy + BR[1]); ctx.rotate(sx * BR[0] * Math.PI / 180); rr(-28, -7, 56, 14, 7, shade(hairC, -0.2), 0); ctx.restore(); }
  // nose
  curve([hx + 4, hy + 15], [hx + 18, hy + 48], [hx - 6, hy + 52], 4);
  // cheeks
  if (['happy', 'shy', 'smug'].includes(ex) || c.blush) { ell(hx - 70, hy + 50, 22, 12, 'rgba(255,110,110,0.35)', 0); ell(hx + 70, hy + 50, 22, 12, 'rgba(255,110,110,0.35)', 0); }
  // mouth
  const my = hy + 88; const open = talking ? (0.4 + 0.6 * Math.abs(Math.sin(t * 15))) : 0;
  if (talking || shocked || ex === 'cry') { ell(hx, my + 4, shocked ? 24 : 28, shocked ? 30 : 8 + open * 18, '#6b2030', 4); if (!shocked) { ctx.save(); ctx.beginPath(); ctx.ellipse(hx, my + 4, 28, 8 + open * 18, 0, 0, Math.PI * 2); ctx.clip(); ell(hx, my + 18, 18, 10, '#e57373', 0); ctx.restore(); } }
  else if (ex === 'happy') { ctx.beginPath(); ctx.moveTo(hx - 40, my - 6); ctx.quadraticCurveTo(hx, my + 40, hx + 40, my - 6); ctx.closePath(); ink('#fff', 4); }
  else if (ex === 'smug') curve([hx - 30, my + 6], [hx + 10, my + 10], [hx + 36, my - 10], 5);
  else if (ex === 'angry' || ex === 'disgust') { rr(hx - 34, my - 6, 68, 18, 6, '#fff', 4); line([[hx - 34, my + 3], [hx + 34, my + 3]], 3); }
  else if (ex === 'sad') curve([hx - 30, my + 12], [hx, my - 12], [hx + 30, my + 12], 5);
  else curve([hx - 26, my + 2], [hx, my + 8], [hx + 26, my + 2], 5);
  // tears / sweat
  if (ex === 'cry' || c.tears) for (const sx of [-1, 1]) { const ty = hy + 25 + ((t * 120) % 90); ctx.beginPath(); ctx.moveTo(hx + sx * 52, ty - 16); ctx.quadraticCurveTo(hx + sx * 64, ty + 8, hx + sx * 52, ty + 12); ctx.quadraticCurveTo(hx + sx * 40, ty + 8, hx + sx * 52, ty - 16); ink('#7fc8ff', 3); }
  if (c.sweat) { ctx.beginPath(); ctx.moveTo(hx + 100, hy - 70); ctx.quadraticCurveTo(hx + 118, hy - 36, hx + 100, hy - 30); ctx.quadraticCurveTo(hx + 82, hy - 36, hx + 100, hy - 70); ink('#9fd8ff', 3); }
  if (old) { curve([hx - 40, hy - 95], [hx, hy - 102], [hx + 40, hy - 95], 3); curve([hx - 30, hy - 82], [hx, hy - 88], [hx + 30, hy - 82], 3); curve([hx - 64, hy + 60], [hx - 56, hy + 90], [hx - 40, hy + 110], 3); curve([hx + 64, hy + 60], [hx + 56, hy + 90], [hx + 40, hy + 110], 3); }
  if (c.beard) { ctx.beginPath(); ctx.moveTo(hx - 105, hy + 30); ctx.quadraticCurveTo(hx - 90, hy + 170, hx, hy + 175); ctx.quadraticCurveTo(hx + 90, hy + 170, hx + 105, hy + 30); ctx.quadraticCurveTo(hx + 60, hy + 80, hx, hy + 75); ctx.quadraticCurveTo(hx - 60, hy + 80, hx - 105, hy + 30); ink(c.beard === true ? hairC : c.beard); }
  if (c.beard && c.stick) {   // mouth on top of the beard so bearded faces stay readable
    if (talking || shocked) ell(hx, hy + 106, 28, shocked ? 24 : 10 + open * 16, '#6b2030', 5);
    else if (ex === 'happy') { ctx.beginPath(); ctx.moveTo(hx - 42, hy + 92); ctx.quadraticCurveTo(hx, hy + 142, hx + 42, hy + 92); ctx.closePath(); ink('#fff', 5); }
    else { rr(hx - 34, hy + 98, 68, 16, 8, '#fff', 5); }
  }
  if (c.mustache) { ctx.beginPath(); ctx.ellipse(hx, hy + 66, 40, 13, 0, 0, Math.PI * 2); ink(c.mustache === true ? hairC : c.mustache, 3); }
  // front hair
  hairFront(c.hair || 'short', hx, hy, hairC, c.seed || 1);
  if (c.glasses) { for (const sx of [-1, 1]) ell(hx + sx * 44, hy - 5, 38, 30, 'rgba(255,255,255,0.15)', 6); line([[hx - 6, hy - 8], [hx + 6, hy - 8]], 6); }
  if (c.earrings) { ell(hx - 112, hy + 52, 9, 9, '#ffd54f', 3); ell(hx + 112, hy + 52, 9, 9, '#ffd54f', 3); }
  if (c.veil) { ctx.beginPath(); ctx.moveTo(hx - 60, hy - 150); ctx.quadraticCurveTo(hx - 260, hy + 100, hx - 220, hy + 420); ctx.lineTo(hx + 220, hy + 420); ctx.quadraticCurveTo(hx + 260, hy + 100, hx + 60, hy - 150); ctx.closePath(); ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(29,21,18,0.5)'; ctx.stroke(); ell(hx, hy - 150, 60, 18, '#fff', 3); }
  if (c.hat === 'cowboy') { ell(hx, hy - 120, 200, 40, '#a1774f'); rr(hx - 100, hy - 230, 200, 120, 50, '#a1774f'); }
  if (c.hat === 'cap') { ctx.beginPath(); ctx.arc(hx, hy - 90, 118, Math.PI, 0); ink(c.hatColor || '#d64545'); ell(hx + 90, hy - 92, 90, 20, c.hatColor || '#d64545'); }
}
function hairFront(style, hx, hy, col, seed) {
  ctx.save();
  if (style === 'bald') { ctx.restore(); return; }
  if (style === 'short' || style === 'spiky') {
    ctx.beginPath(); ctx.moveTo(hx - 118, hy - 20); ctx.bezierCurveTo(hx - 130, hy - 190, hx + 130, hy - 200, hx + 118, hy - 20);
    const R = rng(seed); for (let i = 0; i <= 8; i++) { const x = hx + 118 - i * 29.5; ctx.lineTo(x, hy - 70 - R() * 30 - (style === 'spiky' ? 30 : 0)); ctx.lineTo(x - 14, hy - 100 - R() * 25); }
    ctx.closePath(); ink(col);
  } else if (style === 'bun' || style === 'ponytail' || style === 'long' || style === 'bob' || style === 'wavy') {
    ctx.beginPath(); ctx.moveTo(hx - 120, hy + (style === 'bun' || style === 'ponytail' ? -10 : 60)); ctx.bezierCurveTo(hx - 140, hy - 200, hx + 140, hy - 200, hx + 120, hy + (style === 'bun' || style === 'ponytail' ? -10 : 60));
    ctx.quadraticCurveTo(hx + 90, hy - 60, hx + 20, hy - 95); ctx.quadraticCurveTo(hx - 50, hy - 50, hx - 100, hy - 40); ctx.closePath(); ink(col);
    curve([hx - 40, hy - 150], [hx - 10, hy - 120], [hx + 10, hy - 100], 3, shade(col, 0.25));
  } else if (style === 'curly') {
    for (let i = 0; i < 9; i++) ell(hx - 110 + i * 27, hy - 110 - Math.sin(i / 8 * Math.PI) * 50, 40, 40, col);
  } else if (style === 'grey') {
    ctx.beginPath(); ctx.moveTo(hx - 118, hy - 10); ctx.bezierCurveTo(hx - 140, hy - 120, hx - 60, hy - 140, hx - 50, hy - 120); ctx.quadraticCurveTo(hx - 100, hy - 60, hx - 105, hy + 10); ctx.closePath(); ink(col);
    ctx.beginPath(); ctx.moveTo(hx + 118, hy - 10); ctx.bezierCurveTo(hx + 140, hy - 120, hx + 60, hy - 140, hx + 50, hy - 120); ctx.quadraticCurveTo(hx + 100, hy - 60, hx + 105, hy + 10); ctx.closePath(); ink(col);
  }
  ctx.restore();
}

// ── classroom story: classroom set + kid's diary ──
BG.classroom = (tod, o) => {   // 4th-grade room: chalkboard, alphabet strip, clock, window, rows of little desks
  floorWall(o.wall || '#efe3c8', o.floor || '#c9a77a', 1250);
  rr(60, 330, 760, 470, 10, '#7a5a3a', 8); rr(84, 354, 712, 422, 4, '#2f4a3c', 4);
  ctx.save(); ctx.fillStyle = 'rgba(240,240,230,0.9)'; ctx.font = '700 64px "Caveat"'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  (o.board || ['Fractions!', '1/2 + 1/4 = ?', '3/4 - 1/2 = ?']).forEach((l, i) => ctx.fillText(l, 130, 430 + i * 100)); ctx.restore();
  rect(84, 776, 712, 18, '#9a7a56', 3); rr(560, 760, 60, 18, 4, '#ffffff', 2);
  const AB = 'ABCDEFGHIJ'; for (let i = 0; i < 10; i++) { rr(-200 + i * 150, 180, 120, 100, 6, ['#f6d365', '#9fd3c7', '#f4a7a7', '#b5c7f0'][i % 4], 4);
    ctx.fillStyle = INK; ctx.font = '900 64px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(AB[i] + AB[i].toLowerCase(), -140 + i * 150, 232); }
  ell(980, 420, 70, 70, '#ffffff', 6); line([[980, 420], [980, 372]], 6); line([[980, 420], [1014, 436]], 6);
  windowFrame(900, 600, 260, 360, tod, 61);
  if (o.desks !== false) for (const [dx, dy, ds] of [[120, 1330, 0.8], [520, 1330, 0.8], [920, 1330, 0.8], [-80, 1520, 1], [440, 1520, 1], [960, 1520, 1]]) {
    ctx.save(); ctx.translate(dx, dy); ctx.scale(ds, ds); rr(-150, -20, 300, 40, 6, '#d8b98a', 5); line([[-120, 20], [-120, 170]], 8); line([[120, 20], [120, 170]], 8); ctx.restore(); }
};
PROP.diary = (p, t) => {   // small blue kid's notebook; open:true shows a page of pencil handwriting (lines[])
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.05);
  if (!p.open) {
    rr(-230, -300, 460, 600, 18, p.col || '#4a78c2', 7); rect(-230, -300, 50, 600, shade(p.col || '#4a78c2', -0.25), 5);
    rr(-110, -170, 280, 120, 10, '#fdfbf2', 4); ctx.fillStyle = INK; ctx.font = '700 58px "Caveat"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.label || 'LEO', 30, -110);
    for (let k = 0; k < 3; k++) ell(-60 + k * 70, 130, 22, 22, ['#ffd43b', '#e86a5a', '#9fd3c7'][k], 4);   // stickers
  } else {
    rr(-470, -320, 940, 640, 18, p.col || '#4a78c2', 7);
    rr(-450, -300, 440, 600, 6, '#fdfbf2', 4); rr(10, -300, 440, 600, 6, '#fdfbf2', 4); line([[0, -300], [0, 300]], 6);
    for (let r = 0; r < 9; r++) { line([[-430, -220 + r * 60], [-30, -220 + r * 60]], 2, 'rgba(90,130,200,0.5)'); line([[30, -220 + r * 60], [430, -220 + r * 60]], 2, 'rgba(90,130,200,0.5)'); }
    line([[-380, -300], [-380, 300]], 2, 'rgba(220,80,80,0.5)'); line([[80, -300], [80, 300]], 2, 'rgba(220,80,80,0.5)');
    const k = p.write ? clamp(t / 1.2) : 1;
    ctx.fillStyle = '#3a3a48'; ctx.font = '700 50px "Caveat"'; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
    const L = p.lines || ['Mom says we', "can't tell anyone", 'we sleep', 'in the car.'];
    const n = Math.ceil(L.length * k); L.slice(0, n).forEach((l, i) => ctx.fillText(l, i < 4 ? -370 : 90, -232 + (i % 4) * 120 + 60));
    if (p.doodle !== false) { ctx.save(); ctx.translate(250, 160); ctx.scale(0.28, 0.28); PROP.car({ x: 0, y: 0, s: 1, col: '#b0b0b8' }); ctx.restore(); }
  }
  ctx.restore();
  if (p.hand) { ell(x - 420 * s, y + 220 * s, 70 * s, 110 * s, '#ffffff', LW, -0.5); ell(x + 420 * s, y + 220 * s, 70 * s, 110 * s, '#ffffff', LW, 0.5); }
};

// ───────── shot rendering ─────────
const grain = document.createElement('canvas'); grain.width = grain.height = 512;
{ const g = grain.getContext('2d'); const id = g.createImageData(512, 512); const R = rng(99); for (let i = 0; i < id.data.length; i += 4) { const v = 128 + (R() - 0.5) * 255; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 255; } g.putImageData(id, 0, 0); }

function drawShot(sh, lt, t) {
  const tod = TOD[sh.tod || 'day'];
  const k = ease(lt / Math.max(sh.dur, 0.01));
  const c0 = sh.cam?.from || [540, 960, 1.0], c1 = sh.cam?.to || [540, 960, 1.08];
  let cx = lerp(c0[0], c1[0], k), cy = lerp(c0[1], c1[1], k), z = lerp(c0[2], c1[2], k);
  if (lt < 0.25) z *= 1 + (1 - ease(lt / 0.25)) * 0.04;   // tiny push on each cut
  let shx = 0, shy = 0; if ((sh.fx || []).includes('shake')) { shx = Math.sin(t * 50) * 8; shy = Math.cos(t * 43) * 6; }
  ctx.save(); ctx.translate(W / 2 + shx * U, H / 2 + shy * U); ctx.scale(z * WS, z * WS); ctx.translate(-cx, -cy);
  // background (slower parallax)
  ctx.save(); ctx.translate((cx - 540) * 0.25, (cy - 960) * 0.25);
  if (STICK) SK = 0.07;
  (BG[sh.bg] || BG.plain)(STICK ? TOD.day : tod, sh.bgOpts || {});
  SK = 0;
  ctx.restore();
  if (STICK) SK = 0.6;
  for (const p of sh.props || []) if (!p.front) (PROP[p.kind] || (() => { }))(p, lt);
  SK = 0;
  const chars = [...(sh.chars || [])].sort((a, b) => (a.s ?? 1) - (b.s ?? 1));
  for (const c of chars) drawChar(Object.assign({}, S.cast?.[c.id] || {}, c, { talk: (c.talk || []).map(([a, d]) => [a - sh.t0, d]) }), lt);
  if (STICK) SK = 0.6;
  for (const p of sh.props || []) if (p.front) (PROP[p.kind] || (() => { }))(p, lt);
  SK = 0;
  ctx.restore();
  if (STICK) {   // faint square grid on paper, soft edge
    ctx.save(); ctx.strokeStyle = 'rgba(76,90,105,0.05)'; ctx.lineWidth = 1.2 * U; const gs = 64 * U * 1.5;
    for (let x = 0; x < W; x += gs) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
    for (let y = 0; y < H; y += gs) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
    const vg = ctx.createRadialGradient(W / 2, H * 0.45, W * 0.5, W / 2, H / 2, H * 0.8); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(60,50,40,0.10)'); ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
    ctx.restore(); return;
  }
  // grade: cool shadow side + warm light beam (teal/orange), then grain + vignette
  ctx.fillStyle = tod.tint; ctx.fillRect(0, 0, W, H);
  const lx = sh.lightFrom === 'left' ? 0 : W;
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; const cg = ctx.createLinearGradient(lx, 0, W - lx, 0); cg.addColorStop(0, 'rgba(255,255,255,1)'); cg.addColorStop(1, sh.coolShade || 'rgba(70,90,170,1)');
  ctx.globalAlpha = 0.35; ctx.fillStyle = cg; ctx.fillRect(0, 0, W, H); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = 0.22 + 0.04 * Math.sin(t * 1.3);
  const bx = lx === 0 ? W * 0.1 : W * 0.9; ctx.beginPath(); ctx.moveTo(bx - 120 * U, -50); ctx.lineTo(bx + 120 * U, -50); ctx.lineTo(W / 2 + (lx === 0 ? 300 : -300) * U, H + 50); ctx.lineTo(W / 2 + (lx === 0 ? -200 : 200) * U, H + 50); ctx.closePath();
  ctx.fillStyle = tod.light; ctx.filter = 'blur(40px)'; ctx.fill(); ctx.restore();
  ctx.save(); ctx.globalAlpha = 0.07; ctx.globalCompositeOperation = 'overlay'; const R = rng(Math.floor(t * 12));
  const ox = R() * 512, oy = R() * 512; for (let x = -ox; x < W; x += 512) for (let y = -oy; y < H; y += 512) ctx.drawImage(grain, x, y); ctx.restore();
  const vg = PORTRAIT ? ctx.createRadialGradient(W / 2, H * 0.45, W * 0.35, W / 2, H / 2, H * 0.75) : ctx.createRadialGradient(W / 2, H * 0.48, H * 0.55, W / 2, H / 2, W * 0.62); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, PORTRAIT ? 'rgba(10,5,20,0.55)' : 'rgba(10,5,20,0.38)'); ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
}

BG.porch = (tod, o) => {   // seen from inside: open front door, snowy night outside, wreath on the door
  floorWall(o.wall || '#d9c4a0', o.floor || '#8a6246', 1500);
  rect(220, 330, 640, 1190, '#f4ede0'); rect(260, 370, 560, 1150, '#9fb4d8');
  ell(700, 520, 50, 50, '#fff3b0', 3);
  poly([[260, 1180], [380, 1120], [540, 1160], [700, 1110], [820, 1170], [820, 1520], [260, 1520]], '#ffffff', 4);
  for (const [x, h] of [[330, 260], [440, 180], [780, 300]]) poly([[x - 60, 1150], [x, 1150 - h], [x + 60, 1150]], '#6f9a7a', 4);
  poly([[860, 330], [1120, 260], [1120, 1640], [860, 1520]], '#a9443a'); ell(890, 980, 12, 16, '#ffd54f', 4);
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; ell(990 + Math.cos(a) * 62, 640 + Math.sin(a) * 84, 24, 24, '#4e8a4a', 3); }
  rr(330, 1530, 420, 70, 10, '#b98a5a');
};
BG.hearth = (tod, o) => {   // brick fireplace at Christmas: mantel, stockings, tree
  floorWall(o.wall || '#e6d2b0', o.floor || '#8a6246', 1350);
  rect(180, 640, 660, 720, '#c9775f');
  for (let r = 0; r < 12; r++) for (let c = 0; c < 6; c++) rect(180 + c * 110 - (r % 2 ? 0 : 0), 640 + r * 60, 110, 60, r % 2 ^ c % 2 ? '#c9775f' : '#b8654e', 3);
  ctx.beginPath(); ctx.moveTo(340, 1360); ctx.lineTo(340, 1060); ctx.quadraticCurveTo(510, 940, 680, 1060); ctx.lineTo(680, 1360); ctx.closePath(); ink('#3a2a26');
  for (const [x, h] of [[440, 150], [510, 220], [580, 140]]) { ctx.beginPath(); ctx.moveTo(x - 45, 1330); ctx.quadraticCurveTo(x - 40, 1330 - h * 0.6, x, 1330 - h); ctx.quadraticCurveTo(x + 45, 1330 - h * 0.5, x + 45, 1330); ctx.closePath(); ink('#ff9a3d', 4); }
  rr(140, 590, 740, 56, 8, '#8b5a3c');
  for (const x of [250, 760]) { ctx.beginPath(); ctx.moveTo(x - 34, 650); ctx.lineTo(x + 34, 650); ctx.lineTo(x + 34, 770); ctx.quadraticCurveTo(x + 90, 800, x + 70, 835); ctx.lineTo(x - 10, 835); ctx.quadraticCurveTo(x - 34, 830, x - 34, 790); ctx.closePath(); ink('#d62f2f', 4); rr(x - 42, 640, 84, 34, 8, '#fff', 4); }
  for (let i = 0; i < 4; i++) poly([[1020, 560 + i * 170], [1020 - 110 - i * 40, 820 + i * 170], [1020 + 110 + i * 40, 820 + i * 170]], '#5c9a62', 4);
  for (let i = 0; i < 9; i++) ell(960 + (i * 67) % 150, 790 + i * 62, 17, 17, ['#d62f2f', '#ffd54f', '#64b5f6'][i % 3], 3);
};
PROP.snow = (p, t) => {   // drifting snowflakes; clip [x,y,w,h]
  const [x, y, w, h] = p.clip || [-100, 0, 1280, 2000], R = rng(p.seed || 9); ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
  for (let i = 0; i < (p.n || 60); i++) { const sx = x + R() * w, sy = R() * h, v = 90 + R() * 90, r = 5 + R() * 9; ell(sx + Math.sin(t * 1.5 + i) * 18, y + (sy + t * v) % h, r, r, '#7fa8d8', 0); } ctx.restore(); };
PROP.portrait = (p, t) => {   // framed portrait on the wall: draws cast member p.who as a photo with a name plate
  const { x = 540, y = 900, s = 1 } = p, k = SK; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); line([[-120, -400], [0, -500], [120, -400]], 5);
  rr(-310, -400, 620, 800, 10, '#a8742e', 8); rr(-250, -340, 500, 680, 4, '#f3e6c8', 5);
  ctx.beginPath(); ctx.rect(-247, -337, 494, 674); ctx.save(); ctx.clip(); SK = 0; drawStick(Object.assign({}, S.cast[p.who], { x: 0, y: 790, s: 1.3, expr: p.expr || 'neutral', look: 0 }), 1.5); SK = k; ctx.restore();
  rr(-190, 345, 380, 84, 8, '#f1cf6a', 5); ctx.fillStyle = INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = '800 38px "Bitter"'; ctx.fillText(p.text || '', 0, 388); ctx.restore(); };
PROP.brickwall = (p, t) => {   // close-up brick wall; the loose brick slides out and shows a tin hidden behind it
  const { x = 540, y = 1000, s = 1 } = p, k = p.open ? 1 : ease((t - (p.at ?? 1)) / 0.7); ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  for (let r = -5; r <= 5; r++) for (let c = -3; c <= 3; c++) { const bx = c * 320 + (r & 1 ? 160 : 0); rr(bx - 152, r * 150 - 68, 304, 136, 10, (r * 3 + c * 5) % 4 ? '#d3806a' : '#bb6650', 5); }
  rr(-152, -68, 304, 136, 8, '#1a1210', 6);
  rr(-104, -42, 208, 108, 14, '#e5b83a', 5); line([[-104, -12], [104, -12]], 5); rr(-28, -24, 56, 26, 6, '#d62f2f', 4);
  ctx.translate(k * 70, k * 235); ctx.rotate(k * 0.16); ctx.scale(1 + k * 0.12, 1 + k * 0.12); rr(-152, -68, 304, 136, 10, '#e0604a', 7); ell(-165, 10, 34, 56, '#ffffff', 7); ell(165, 10, 34, 56, '#ffffff', 7); ctx.restore(); };
PROP.tin = (p, t) => {   // old cookie tin; open = packed with sealed envelopes addressed to p.name
  const { x = 540, y = 1100, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  if (p.open) for (let i = 0; i < 7; i++) { ctx.save(); ctx.translate(-132 + i * 44, -150 - (i * 37) % 60); ctx.rotate((i - 3) * 0.07); rr(-160, -130, 320, 300, 6, ['#fdf3d8', '#ffffff', '#f6dcdc'][i % 3], 5); rect(96, -112, 46, 54, '#d62f2f', 3);
    if (i === 6) { ctx.fillStyle = INK; ctx.font = '700 76px "Caveat"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.name || '', -20, 0); } ctx.restore(); }
  rr(-330, -20, 660, 300, 34, '#e5b83a', 8); if (!p.open) rr(-350, -80, 700, 100, 26, '#d8a52a', 8);
  ctx.fillStyle = '#b3261e'; rr(-210, 70, 420, 130, 16, '#d64a3a', 5); ctx.fillStyle = '#ffffff'; ctx.font = '900 64px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('COOKIES', 0, 138);
  for (const [a, b, r] of [[-285, 225, 26], [270, 40, 20], [290, 235, 30], [-280, 40, 16]]) ell(a, b, r, r * 0.7, '#a0562a', 0);
  ctx.restore(); if (p.hand !== false) for (const sx of [-1, 1]) ell(x + sx * 345 * s, y + 150 * s, 62 * s, 92 * s, '#ffffff', 7, sx * 0.2); };
PROP.addressed = (p) => {   // front of one envelope with handwriting (lines[]), stamp and postmark
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.05); rr(-420, -270, 840, 540, 10, '#fdf3d8', 7); rect(290, -235, 96, 116, '#d64a3a', 5); poly([[338, -220], [306, -150], [370, -150]], '#5c9a62', 3);
  ctx.fillStyle = INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; (p.lines || []).forEach((l, i) => { ctx.font = '700 104px "Caveat"'; ctx.fillText(l, -10, -60 + i * 115); }); ctx.restore(); };
PROP.plates = (p) => {   // two place settings, steam rising
  const { x = 540, y = 1500, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rr(-760, -60, 1520, 130, 12, '#b98255', 6); rect(-760, 70, 1520, 900, '#a06c45', 6); for (const sx of [-1, 1]) { ell(sx * 260, 0, 190, 46, '#ffffff', 6); ell(sx * 260, -6, 120, 28, '#e6a35c', 4); for (const d of [-30, 30]) curve([sx * 260 + d, -50], [sx * 260 + d + 30, -90], [sx * 260 + d, -140], 5); }
  rr(-26, -130, 52, 140, 8, '#d62f2f', 5); ell(0, -156, 13, 26, '#ffb43d', 4); ctx.restore(); };

// ───────── overlays ─────────
const CAP = S.captionColor || '#ffe7a3', ACC = S.accent || '#ff6b5a';
function captions(t) {
  if (S.freezeAt && t >= S.freezeAt) return;
  const ch = S.chunks.find(c => t >= c.t0 && t < c.t1 + 0.05); if (!ch) return;
  const host = ch.who !== 'n';
  const fs = 92 * U; ctx.save(); ctx.font = `800 ${fs}px "Bitter"`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const text = ch.words.map(w => w.w).join(' ');
  const k = 0.92 + 0.08 * back((t - ch.t0) / 0.18);
  const y = H * (PORTRAIT ? (S.thread && t >= S.thread.t0 && t < S.thread.t1 ? 0.84 : 0.79) : 0.85);
  ctx.translate(W / 2, y); ctx.scale(k, k);
  if (STICK) {
    let fz = 124 * U; ctx.font = `700 ${fz}px "Caveat"`; let tw = ctx.measureText(text).width; if (tw > W * 0.86) { fz *= W * 0.86 / tw; ctx.font = `700 ${fz}px "Caveat"`; tw = ctx.measureText(text).width; }
    const hiw = ch.words.some(w => w.hi);
    ctx.fillStyle = 'rgba(253,253,252,0.92)'; ctx.beginPath(); ctx.roundRect(-tw / 2 - 30 * U, -fz * 0.62, tw + 60 * U, fz * 1.2, 18 * U); ctx.fill();
    if (hiw || host) { ctx.fillStyle = host ? 'rgba(255,170,190,0.55)' : 'rgba(255,212,59,0.6)'; ctx.beginPath(); ctx.roundRect(-tw / 2 - 10 * U, fz * 0.05, tw + 20 * U, fz * 0.34, 10 * U); ctx.fill(); }
    ctx.fillStyle = hiw ? '#d62f2f' : INK; ctx.fillText(text, 0, 0); ctx.restore(); return;
  }
  if (host) { ctx.font = `800 ${34 * U}px "Inter", "Noto Color Emoji"`; const lab = `🎙️ ${ch.label || S.host || 'HOST'}`; const bw = ctx.measureText(lab).width + 40 * U; ctx.fillStyle = ACC; ctx.beginPath(); ctx.roundRect(-bw / 2, -fs - 34 * U, bw, 58 * U, 29 * U); ctx.fill(); ctx.fillStyle = '#fff'; ctx.fillText(lab, 0, -fs - 4 * U); ctx.font = `800 ${fs}px "Bitter"`; }
  // wrap if long
  const maxW = W * 0.9; let lines = [text]; if (ctx.measureText(text).width > maxW) { const ws = text.split(' '); const h = Math.ceil(ws.length / 2); lines = [ws.slice(0, h).join(' '), ws.slice(h).join(' ')]; }
  lines.forEach((ln, i) => { const yy = (i - (lines.length - 1) / 2) * fs * 1.05;
    ctx.shadowColor = 'rgba(0,0,0,0.7)'; ctx.shadowBlur = 18 * U; ctx.lineWidth = 10 * U; ctx.strokeStyle = 'rgba(30,15,10,0.85)'; ctx.lineJoin = 'round'; ctx.strokeText(ln, 0, yy);
    ctx.shadowBlur = 0; ctx.fillStyle = host ? '#ffd1dc' : ch.words.some(w => w.hi) ? '#ff8f73' : CAP; ctx.fillText(ln, 0, yy); });
  ctx.restore();
}
function hookTitle(t) {
  const h = S.hookTitle; if (!h || t > h.t1 + 0.3) return;
  const a = t > h.t1 ? 1 - ease((t - h.t1) / 0.3) : 1, k = back(t / 0.35);
  ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, H * 0.14); ctx.scale(k, k); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const fs = 70 * U; ctx.font = `900 ${fs}px "Bitter"`;
  const words = h.text.split(' '); const lines = []; let cur = ''; for (const w of words) { const tt = cur ? cur + ' ' + w : w; if (ctx.measureText(tt).width > W * 0.86 && cur) { lines.push(cur); cur = w; } else cur = tt; } lines.push(cur);
  const bh = lines.length * fs * 1.12 + 50 * U, bw = Math.max(...lines.map(l => ctx.measureText(l).width)) + 70 * U;
  ctx.fillStyle = 'rgba(253,246,228,0.96)'; ctx.beginPath(); ctx.roundRect(-bw / 2, -bh / 2, bw, bh, 18 * U); ctx.fill(); ctx.lineWidth = 6 * U; ctx.strokeStyle = INK; ctx.stroke();
  ctx.fillStyle = INK; lines.forEach((l, i) => ctx.fillText(l, 0, (i - (lines.length - 1) / 2) * fs * 1.12 + 4 * U));
  ctx.restore();
}
function thread(t) {
  const th = (S.threads || (S.thread ? [S.thread] : [])).find(h => t >= h.t0 && t <= h.t1 + 0.3); if (!th) return;
  const a = t > th.t1 ? 1 - ease((t - th.t1) / 0.3) : 1; const msgs = th.msgs.filter(m => t >= m.t);
  const pw = PORTRAIT ? W * 0.8 : W * 0.42, x = PORTRAIT ? (W - pw) / 2 : W * 0.54; let y = H * (PORTRAIT ? 0.17 : 0.15);
  ctx.save(); ctx.globalAlpha = a; const fs = 40 * U; ctx.font = `600 ${fs}px "Inter", "Noto Color Emoji"`; ctx.textBaseline = 'middle';
  ctx.fillStyle = 'rgba(253,246,228,0.97)'; const ph = 110 * U + msgs.length * 140 * U; ctx.beginPath(); ctx.roundRect(x, y, pw, Math.max(ph, 160 * U), 30 * U); ctx.fill(); ctx.lineWidth = 6 * U; ctx.strokeStyle = INK; ctx.stroke();
  ctx.fillStyle = INK; ctx.font = `800 ${36 * U}px "Inter", "Noto Color Emoji"`; ctx.textAlign = 'center'; ctx.fillText(th.title, W / 2, y + 52 * U); ctx.textAlign = 'left';
  y += 100 * U;
  for (const m of msgs) {
    const me = m.from === 'me'; const k = back((t - m.t) / 0.25); ctx.font = `600 ${fs}px "Inter", "Noto Color Emoji"`;
    const tw = Math.min(ctx.measureText(m.text).width, pw * 0.66); const bw = tw + 44 * U, bh = 84 * U; const bx = me ? x + pw - bw - 28 * U : x + 28 * U;
    ctx.save(); ctx.translate(me ? bx + bw : bx, y + bh / 2); ctx.scale(k, k); ctx.translate(-(me ? bx + bw : bx), -(y + bh / 2));
    if (!me) { ctx.fillStyle = '#6b5b4b'; ctx.font = `700 ${24 * U}px "Inter"`; ctx.fillText(m.name || '', bx + 8 * U, y - 4 * U); ctx.font = `600 ${fs}px "Inter", "Noto Color Emoji"`; }
    ctx.fillStyle = me ? '#3d7be0' : '#e3d9c6'; ctx.beginPath(); ctx.roundRect(bx, y + 14 * U, bw, bh, 30 * U); ctx.fill(); ctx.lineWidth = 4 * U; ctx.strokeStyle = INK; ctx.stroke();
    ctx.fillStyle = me ? '#fff' : INK; ctx.save(); ctx.beginPath(); ctx.rect(bx, y, bw - 10 * U, bh + 30 * U); ctx.clip(); ctx.fillText(m.text, bx + 22 * U, y + 14 * U + bh / 2); ctx.restore();
    ctx.restore(); y += 140 * U;
  }
  ctx.restore();
}
function flagCount(t) { const r = (S.flagResets || []).filter(x => x <= t).pop() ?? -1; return S.flags.filter(f => f >= r && t >= f); }
function flags(t) {
  if (!S.flags?.length || (S.freezeAt && t >= S.freezeAt) || (S.vcards || []).some(v => t >= v.t0 && t < v.t1)) return;
  const fl = flagCount(t); if (!fl.length) return; const last = fl[fl.length - 1], k = back((t - last) / 0.3);
  ctx.save(); ctx.translate(W - 60 * U, H * 0.07); ctx.scale(k, k); ctx.font = `900 ${48 * U}px "Bitter", "Noto Color Emoji"`; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  const lab = `🚩×${fl.length}`; const w = ctx.measureText(lab).width + 36 * U; ctx.fillStyle = 'rgba(253,246,228,0.95)'; ctx.beginPath(); ctx.roundRect(-w + 18 * U, -38 * U, w, 76 * U, 38 * U); ctx.fill(); ctx.lineWidth = 5 * U; ctx.strokeStyle = INK; ctx.stroke();
  ctx.fillStyle = INK; ctx.fillText(lab, 0, 2 * U); ctx.restore();
}
function verdict(t) {
  const v = S.verdict; if (!v || t < v.t0) return; const k = ease((t - v.t0) / 0.35);
  ctx.fillStyle = `rgba(20,10,5,${0.5 * k})`; ctx.fillRect(0, 0, W, H);
  const RH = v.options.length > 4 ? 100 : 128; const cw = PORTRAIT ? W * 0.84 : W * 0.46, x = (W - cw) / 2, ch = 230 * U + v.options.length * RH * U, y = H * 0.42 - ch / 2, s = back((t - v.t0) / 0.4);
  ctx.save(); ctx.translate(W / 2, y + ch / 2); ctx.scale(s, s); ctx.rotate(-0.015); ctx.translate(-W / 2, -(y + ch / 2));
  ctx.fillStyle = '#fdf6e4'; ctx.beginPath(); ctx.roundRect(x, y, cw, ch, 26 * U); ctx.fill(); ctx.lineWidth = 7 * U; ctx.strokeStyle = INK; ctx.stroke();
  ctx.fillStyle = INK; ctx.font = `900 ${80 * U}px "Bitter"`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(v.question, W / 2, y + 95 * U);
  const cols = ['#e86a5a', '#4f8fd6', '#5aa86a', '#e0a83a'];
  v.options.forEach((o, i) => { const oy = y + 175 * U + i * RH * U, ok = back((t - v.t0 - 0.3 - i * 0.15) / 0.3);
    ctx.save(); ctx.translate(W / 2, oy + 48 * U); ctx.scale(ok, ok); ctx.translate(-W / 2, -(oy + 48 * U));
    ctx.fillStyle = cols[i % 4]; ctx.beginPath(); ctx.roundRect(x + 44 * U, oy, cw - 88 * U, (RH - 32) * U, (RH - 32) / 2 * U); ctx.fill(); ctx.lineWidth = 5 * U; ctx.strokeStyle = INK; ctx.stroke();
    ctx.fillStyle = '#fff'; ctx.font = `800 ${46 * U}px "Inter", "Noto Color Emoji"`; ctx.fillText(o, W / 2, oy + (RH - 32) / 2 * U + 2 * U); ctx.restore(); });
  ctx.restore();
  const pul = 1 + Math.sin(t * 6) * 0.04; ctx.save(); ctx.translate(W / 2, y + ch + 100 * U); ctx.scale(pul * k, pul * k);
  ctx.font = `800 ${58 * U}px "Bitter", "Noto Color Emoji"`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineWidth = 10 * U; ctx.strokeStyle = 'rgba(30,15,10,0.9)'; ctx.strokeText(v.cta, 0, 0); ctx.fillStyle = CAP; ctx.fillText(v.cta, 0, 0); ctx.restore();
}

function vcard(t) {   // mid-story verdict beat: WHO'S WRONG? + red-flag tally + options (no freeze)
  const v = (S.vcards || []).find(c => t >= c.t0 && t < c.t1 + 0.3); if (!v) return;
  const out_ = t > v.t1 ? 1 - ease((t - v.t1) / 0.3) : 1, k = ease((t - v.t0) / 0.3) * out_;
  ctx.save(); ctx.fillStyle = `rgba(20,10,5,${0.42 * k})`; ctx.fillRect(0, 0, W, H);
  const n = flagCount(t).length, cw = PORTRAIT ? W * 0.86 : W * 0.5, ch = 370 * U, x = PORTRAIT ? (W - cw) / 2 : W * 0.47, y = H * (PORTRAIT ? 0.2 : 0.22), s = back((t - v.t0) / 0.4) * out_ + (1 - out_) * 0.9;
  const MX = x + cw / 2; ctx.globalAlpha = out_; ctx.translate(MX, y + ch / 2); ctx.scale(s, s); ctx.rotate(-0.012); ctx.translate(-MX, -(y + ch / 2));
  ctx.fillStyle = '#fdf6e4'; ctx.beginPath(); ctx.roundRect(x, y, cw, ch, 26 * U); ctx.fill(); ctx.lineWidth = 7 * U; ctx.strokeStyle = INK; ctx.stroke();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = ACC; ctx.font = `800 ${30 * U}px "Inter"`; ctx.fillText(v.label || 'THE VERDICT', MX, y + 48 * U);
  ctx.fillStyle = INK; ctx.font = `900 ${84 * U}px "Bitter"`; ctx.fillText(v.question || "WHO'S WRONG?", MX, y + 120 * U);
  ctx.font = `800 ${44 * U}px "Bitter", "Noto Color Emoji"`; ctx.fillStyle = '#b3261e'; ctx.fillText(`🚩 × ${n}  red flag${n === 1 ? '' : 's'} so far`, MX, y + 196 * U);
  const cols = ['#e86a5a', '#4f8fd6', '#5aa86a', '#e0a83a']; const no = v.options.length, gap = 24 * U, pw = (cw - 80 * U - gap * (no - 1)) / no;
  v.options.forEach((o, i) => { const ox = x + 40 * U + i * (pw + gap), oy = y + 250 * U, ok = back((t - v.t0 - 0.35 - i * 0.15) / 0.3);
    ctx.save(); ctx.translate(ox + pw / 2, oy + 42 * U); ctx.scale(ok, ok); ctx.translate(-(ox + pw / 2), -(oy + 42 * U));
    ctx.fillStyle = cols[i % 4]; ctx.beginPath(); ctx.roundRect(ox, oy, pw, 84 * U, 42 * U); ctx.fill(); ctx.lineWidth = 5 * U; ctx.strokeStyle = INK; ctx.stroke();
    ctx.fillStyle = '#fff'; ctx.font = `800 ${38 * U}px "Inter", "Noto Color Emoji"`; ctx.fillText(o, ox + pw / 2, oy + 44 * U); ctx.restore(); });
  ctx.restore();
}
function caseCard(t) {   // "CASE 2 · THE ONE DOLLAR WILL" slate at the start of each story
  const c = (S.cases || []).find(c => t >= c.t0 && t < c.t1 + 0.4); if (!c) return;
  const a = t > c.t1 ? 1 - ease((t - c.t1) / 0.4) : 1, k = ease((t - c.t0) / 0.35);
  ctx.save(); ctx.globalAlpha = a; ctx.translate(lerp(-500 * U, 0, k), 0);
  const x = 60 * U, y = 70 * U; ctx.font = `900 ${62 * U}px "Bitter"`; const tw = ctx.measureText(c.title).width; const bw = Math.max(tw, 260 * U) + 70 * U, bh = 150 * U;
  ctx.fillStyle = 'rgba(253,246,228,0.97)'; ctx.beginPath(); ctx.roundRect(x, y, bw, bh, 18 * U); ctx.fill(); ctx.lineWidth = 6 * U; ctx.strokeStyle = INK; ctx.stroke();
  ctx.fillStyle = ACC; ctx.beginPath(); ctx.roundRect(x, y, 16 * U, bh, [18 * U, 0, 0, 18 * U]); ctx.fill();
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = ACC; ctx.font = `800 ${30 * U}px "Inter"`; ctx.fillText(c.kicker || `⚖️ CASE ${c.num}`, x + 40 * U, y + 42 * U);
  ctx.fillStyle = INK; ctx.font = `900 ${62 * U}px "Bitter"`; ctx.fillText(c.title, x + 40 * U, y + 100 * U); ctx.restore();
}
function chrome(t) {
  ctx.fillStyle = STICK ? 'rgba(0,0,0,0.08)' : 'rgba(255,255,255,0.2)'; ctx.fillRect(0, 0, W, 9 * U); ctx.fillStyle = STICK ? '#e53935' : CAP; ctx.fillRect(0, 0, W * clamp(t / S.duration), 9 * U);
  ctx.save(); ctx.globalAlpha = 0.7; ctx.font = `700 ${28 * U}px "Bitter"`; ctx.textAlign = 'center'; ctx.fillStyle = STICK ? '#6b6560' : '#fdf6e4'; if (!STICK) { ctx.shadowColor = '#000'; ctx.shadowBlur = 8; } ctx.fillText('@' + S.brand.handle, W / 2, H * 0.955); ctx.restore();
}

window.renderFrame = function (t) {
  const tt = S.freezeAt && t > S.freezeAt ? S.freezeAt : t;
  let sh = S.shots.find(s => tt >= s.t0 && tt < s.t1) || S.shots[S.shots.length - 1];
  ctx.fillStyle = STICK ? PAPER : '#000'; ctx.fillRect(0, 0, W, H);
  drawShot(sh, tt - sh.t0, tt);
  hookTitle(t); thread(t); caseCard(t); vcard(t); captions(t); flags(t); verdict(t); chrome(t);
  return out.toDataURL('image/jpeg', 0.9);
};
await document.fonts.load(`800 40px "Bitter"`); if (STICK) await document.fonts.load(`700 40px "Caveat"`); await document.fonts.load(`900 40px "Bitter"`);
window.READY = true;

// ── diner / health-inspector story: steak, inspection clipboard, steakhouse kitchen ──
PROP.steak = (p) => {   // steak on a plate; floor:true = plate flipped, steak splatted on the floor
  const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 0);
  if (p.floor) { blob(0, 30, 230, 9, 91, 0.3); ctx.fillStyle = 'rgba(120,60,30,0.35)'; ctx.fill(); ell(-260, -10, 150, 40, '#ffffff', 6, 0.5); }
  else { ell(0, 40, 300, 84, '#ffffff', 6); ell(0, 34, 236, 58, '#f3f0ea', 3); }
  ctx.beginPath(); ctx.ellipse(0, 10, 170, 74, -0.12, 0, Math.PI * 2); ink('#8a4a2a', 7);
  for (let i = 0; i < 4; i++) line([[-110 + i * 60, -30], [-60 + i * 60, 50]], 6, '#4e2a16');
  ell(-60, 0, 34, 16, '#f2d7b5', 3, -0.2);
  if (!p.floor) { for (const [gx, gy] of [[200, 50], [230, 20], [180, 80]]) ell(gx, gy, 26, 18, '#6aa368', 3); ell(-210, 60, 50, 30, '#f2d27a', 4); }
  ctx.restore(); };
PROP.clipboard = (p, t) => {   // inspection report on a clipboard; marks: list of 'x'|'v'; grade letter in a red circle
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.05);
  rr(-300, -420, 600, 840, 24, '#a9764a', 7); rr(-260, -370, 520, 760, 6, '#fffdf6', 4); rr(-90, -450, 180, 70, 14, '#b8bec6', 5);
  ctx.fillStyle = INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = '900 46px "Bitter"'; ctx.fillText(p.title || 'HEALTH INSPECTION', 0, -300);
  const rows = p.rows || ['Fridge temp', 'Floors', 'Hand sink', 'Food storage'], marks = p.marks || rows.map(() => 'x');
  rows.forEach((r, i) => { const yy = -190 + i * 100; rect(-220, yy - 28, 56, 56, '#ffffff', 4); ctx.textAlign = 'left'; ctx.fillStyle = INK; ctx.font = '700 40px "Bitter"'; ctx.fillText(r, -140, yy);
    if (marks[i] === 'x') { line([[-212, yy - 22], [-172, yy + 22]], 8, '#d62f2f'); line([[-172, yy - 22], [-212, yy + 22]], 8, '#d62f2f'); }
    else if (marks[i] === 'v') line([[-214, yy], [-196, yy + 18], [-166, yy - 22]], 8, '#3a8a4a'); });
  if (p.grade) { const k = 1 + 0.05 * Math.sin(t * 5); ctx.save(); ctx.translate(140, 270); ctx.scale(k, k); ctx.rotate(-0.15); ell(0, 0, 110, 110, null, 10, 0); ctx.strokeStyle = '#d62f2f'; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(0, 0, 100, 0, Math.PI * 2); ctx.stroke();
    ctx.fillStyle = '#d62f2f'; ctx.textAlign = 'center'; ctx.font = '900 120px "Bitter"'; ctx.fillText(p.grade, 0, 8); ctx.restore(); }
  ctx.restore();
  if (p.hand !== false) { ell(x + 310 * s, y + 220 * s, 80 * s, 120 * s, p.skin || '#ffffff', LW, 0.5); ell(x - 310 * s, y + 220 * s, 80 * s, 120 * s, p.skin || '#ffffff', LW, -0.5); } };
PROP.closed = (p) => {   // red "CLOSED BY ORDER OF THE HEALTH DEPT" notice taped on glass
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 0.03);
  rr(-320, -230, 640, 460, 10, '#d62f2f', 7); rr(-290, -200, 580, 400, 6, null, 3);
  ctx.fillStyle = '#ffffff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = '900 120px "Bitter"'; ctx.fillText('CLOSED', 0, -50);
  ctx.font = '700 38px "Bitter"'; ctx.fillText('BY ORDER OF THE', 0, 60); ctx.fillText('HEALTH DEPARTMENT', 0, 110);
  for (const [tx, ty] of [[-300, -220], [300, -220]]) rect(tx - 50, ty - 18, 100, 36, 'rgba(220,220,210,0.85)', 0);
  ctx.restore(); };
BG.steakkitchen = (tod, o) => {   // restaurant back kitchen: steel walls, hanging pans, range hood, walk-in fridge door with a thermometer
  ctx.fillStyle = o.wall || '#d9dde0'; ctx.fillRect(-200, -200, 1500, 1500);
  for (let yy = -200; yy < 1300; yy += 80) line([[-200, yy], [1300, yy]], 2, 'rgba(90,100,110,0.35)');
  for (let xx = -200; xx < 1300; xx += 80) line([[xx, -200], [xx, 1300]], 2, 'rgba(90,100,110,0.35)');
  rr(-120, 250, 560, 220, 10, '#b8bec6', 6); poly([[-120, 470], [440, 470], [480, 560], [-160, 560]], '#a3aab2', 6);
  line([[-60, 640], [500, 640]], 8, '#7d848c'); [0, 120, 240, 360].forEach((px, i) => { line([[px, 640], [px, 700]], 4); ell(px, 760, 50 + i * 6, 50 + i * 6, '#8d949c', 6); line([[px, 810], [px, 900]], 12, '#4e342e'); });
  rr(700, 220, 420, 1080, 16, '#c3c9cf', 7); rr(1040, 600, 40, 200, 12, '#7d848c', 4);
  rr(780, 300, 200, 120, 10, '#ffffff', 5); ctx.fillStyle = o.temp ? '#d62f2f' : INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = '900 64px "Bitter"'; ctx.fillText(o.temp || '38°F', 880, 362);
  ctx.font = '800 40px "Bitter"'; ctx.fillStyle = INK; ctx.fillText('WALK-IN', 910, 500);
  rect(-200, 1100, 1500, 220, '#b8bec6', 6); rect(-200, 1080, 1500, 30, '#9aa1a9', 4);
  rect(-200, 1300, 1500, 1000, o.floor || '#8f8a80');
  for (let xx = -200; xx < 1300; xx += 120) line([[xx, 1300], [xx, 2300]], 3, 'rgba(60,50,40,0.3)');
  if (o.dirty) { const R = rng(93); for (let i = 0; i < 9; i++) { blob(-100 + R() * 1300, 1380 + R() * 700, 30 + R() * 50, 7, 94 + i, 0.4); ctx.fillStyle = 'rgba(90,70,40,0.45)'; ctx.fill(); } }
};
BG.hallway = (tod, o) => {   // apartment corridor: numbered doors, ceiling lights, runner carpet; o.door = 'open' (middle door ajar), o.note = taped note on middle door
  ctx.fillStyle = o.wall || '#e4d9c3'; ctx.fillRect(-300, -300, 1700, 1600);
  for (let xx = -300; xx < 1400; xx += 70) line([[xx, 820], [xx, 1300]], 2, 'rgba(90,70,50,0.25)'); line([[-300, 820], [1400, 820]], 6);
  for (const lx of [100, 540, 980]) { ell(lx, 90, 90, 24, '#fff4c8', 5); }
  const nums = o.nums || ['2A', '3C', '2B'];
  [[-140, nums[0]], [380, nums[1]], [900, nums[2]]].forEach(([dx, n], i) => {
    rect(dx - 20, 380, 360, 940, '#f4ede0', 6);
    if (i === 1 && o.door === 'open') { rect(dx, 400, 320, 900, '#3a2e28', 4); poly([[dx, 400], [dx + 120, 360], [dx + 120, 1340], [dx, 1300]], '#8b5a3c', 6); }
    else { rect(dx, 400, 320, 900, '#8b5a3c', 6); rr(dx + 40, 450, 240, 330, 6, null, 4); rr(dx + 40, 830, 240, 400, 6, null, 4); ell(dx + 270, 860, 18, 18, '#e0c060', 4);
      rr(dx + 120, 500, 80, 50, 6, '#e0c060', 3); ctx.fillStyle = INK; ctx.font = '900 34px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(n, dx + 160, 527); }
    if (i === 1 && o.note) { ctx.save(); ctx.translate(dx + 160, 660); ctx.rotate(0.05); rr(-90, -70, 180, 150, 4, '#fff7c2', 4); for (let k = 0; k < 4; k++) line([[-60, -35 + k * 30], [60, -35 + k * 30]], 4); rect(-30, -84, 60, 22, 'rgba(220,220,210,0.9)', 0); ctx.restore(); }
  });
  rect(-300, 1300, 1700, 1000, o.floor || '#9a8c7a'); poly([[300, 1300], [780, 1300], [1100, 2300], [-20, 2300]], '#a8463d', 5);
  for (let yy = 1380; yy < 2300; yy += 160) line([[300 - (yy - 1300) * 0.32 + 30, yy], [780 + (yy - 1300) * 0.32 - 30, yy]], 4, '#d9b25a');
};
BG.bathroom = (tod, o) => {   // tiled bathroom with a shower curtain on a rail and a little steam
  ctx.fillStyle = o.wall || '#d6eaf0'; ctx.fillRect(-300, -300, 1700, 2600);
  for (let yy = -200; yy < 1400; yy += 110) line([[-300, yy], [1400, yy]], 3, 'rgba(70,110,130,0.35)');
  for (let xx = -300; xx < 1400; xx += 110) line([[xx, -200], [xx, 1400]], 3, 'rgba(70,110,130,0.35)');
  rect(-300, 1400, 1700, 1000, '#c9d4d8', 5); line([[-200, 180], [1300, 180]], 14, '#9aa4aa');
  const curtain = o.curtain || '#9fc7e0';
  for (let i = 0; i < 9; i++) { const x0 = -200 + i * 110; ell(x0 + 50, 180, 16, 16, null, 5); }
  ctx.beginPath(); ctx.moveTo(-200, 190); for (let i = 0; i <= 8; i++) ctx.quadraticCurveTo(-200 + i * 120 + 60, 230, -200 + (i + 1) * 120, 190);
  ctx.lineTo(760, 1700); for (let i = 8; i >= 0; i--) ctx.quadraticCurveTo(-200 + i * 120 + 60, 1740, -200 + i * 120, 1700); ctx.closePath(); ink(curtain, 6);
  for (let i = 1; i < 8; i++) line([[-200 + i * 120, 230], [-200 + i * 120, 1690]], 3, shade(curtain, -0.2));
  if (!o.nosteam) for (let i = 0; i < 4; i++) { blob(820 + i * 90, 300 + i * 60, 60, 8, 120 + i, 0.3); ctx.fillStyle = 'rgba(255,255,255,0.55)'; ctx.fill(); }
  rr(860, 1100, 300, 300, 20, '#ffffff', 6); rr(880, 1000, 260, 120, 30, '#ffffff', 5);   // sink
};
PROP.keys = (p, t) => {   // key ring: n keys; shiny:true = one bright brand-new brass key
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate((p.rot ?? 0.1) + Math.sin(t * 2) * 0.03);
  const n = p.n ?? 1; if (n > 1) ell(0, -220, 90, 90, null, 12);
  for (let i = 0; i < n; i++) { const a = n > 1 ? (i - (n - 1) / 2) * 0.35 : 0; ctx.save(); if (n > 1) { ctx.translate(0, -220); ctx.rotate(a); ctx.translate(0, 220); }
    const col = p.shiny || n === 1 ? '#f2c94c' : ['#c9c9c9', '#d9b25a', '#b0b8c0', '#c99a5a', '#a6a6a6', '#e0c060'][i % 6];
    ell(0, -120, 80, 80, col, 7); ell(0, -140, 26, 26, '#fdfdfc', 5); rr(-26, -50, 52, 340, 8, col, 7);
    for (const [ty, w] of [[200, 60], [250, 40], [150, 46]]) rect(20, ty, w, 26, col, 5); ctx.restore(); }
  if (p.shiny) for (let k = 0; k < 3; k++) { const ph = (t * 2 + k) % 3; ctx.save(); ctx.globalAlpha = Math.max(0, 1 - ph); line([[-110 + k * 120, -260 - k * 20], [-110 + k * 120, -200 - k * 20]], 6, '#e0a83a'); line([[-140 + k * 120, -230 - k * 20], [-80 + k * 120, -230 - k * 20]], 6, '#e0a83a'); ctx.restore(); }
  ctx.restore(); };
PROP.smokealarm = (p, t) => {   // ceiling smoke alarm with a steady green "OK" light
  const { x = 540, y = 900, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rect(-500, -500, 1000, 260, '#f4ede0', 0); line([[-500, -240], [500, -240]], 6);
  ell(0, -120, 300, 110, '#f7f7f4', 8); ell(0, -150, 300, 80, '#ffffff', 6);
  for (let i = -4; i <= 4; i++) line([[i * 45, -180], [i * 45, -120]], 6, '#c8c8c0');
  const on = Math.sin(t * 4) > -0.3; ell(200, -60, 22, 22, on ? '#3ec46d' : '#2a6a3e', 4);
  ctx.fillStyle = '#3a8a4a'; ctx.font = '900 54px "Bitter"'; ctx.textAlign = 'center'; ctx.fillText(p.label || 'TEST: OK', 0, 110); ctx.restore(); };
PROP.calendar = (p) => {   // wall calendar page; marks = day numbers circled in red
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.03);
  rr(-360, -440, 720, 880, 10, '#fffdf6', 7); rect(-360, -440, 720, 150, '#d65a4a', 7); ell(-200, -460, 22, 22, '#ffffff', 5); ell(200, -460, 22, 22, '#ffffff', 5);
  ctx.fillStyle = '#ffffff'; ctx.font = '900 72px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.month || 'MARCH', 0, -362);
  const marks = p.marks || [4, 11, 19]; ctx.font = '700 40px "Bitter"';
  for (let d = 1; d <= 31; d++) { const c = (d - 1) % 7, r = Math.floor((d - 1) / 7); const cx = -300 + c * 100, cy = -230 + r * 120; ctx.fillStyle = INK; ctx.fillText(String(d), cx, cy);
    if (marks.includes(d)) { ctx.strokeStyle = '#d62f2f'; ctx.lineWidth = 9; ctx.beginPath(); ctx.ellipse(cx, cy, 48, 42, 0.2, 0, Math.PI * 2); ctx.stroke(); } }
  ctx.restore(); };
// ── court session 2026-12-06: road-trip gas station + babysitter fridge note ──
BG.gasstation = (tod, o) => {   // roadside gas station: canopy on posts, two pumps, little shop with a lit sign, empty highway behind
  sky(tod, -400, -300, 1900, 1600, 77);
  rect(-400, 1000, 1900, 260, '#9fbf8a'); for (let i = 0; i < 5; i++) { blob(-300 + i * 380, 1010, 110, 8, 160 + i); ink('#6f9a5e'); }
  rect(-400, 1240, 1900, 1100, '#8a8a90'); rect(-400, 1240, 1900, 30, '#bdb6aa');
  const shop = o.shop || '#e8d9b8'; rect(640, 640, 640, 620, shop); rect(640, 600, 640, 70, '#c0392b', 6);
  ctx.fillStyle = '#ffffff'; ctx.font = '900 54px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(o.name || 'FUEL & SNACKS', 960, 637);
  rect(700, 760, 260, 220, tod.amb < -0.2 ? '#ffe08a' : '#cfe8ff'); line([[830, 760], [830, 980]], 5); rect(1020, 820, 170, 440, '#6d4c41');
  rect(-360, 420, 960, 90, '#f4ede0', 7); rect(-360, 490, 960, 26, '#c0392b', 4);
  for (const px of [-260, 460]) rect(px, 516, 50, 760, '#d9d4c8', 6);
  for (const [px, n] of [[-120, '1'], [240, '2']]) { rr(px, 820, 170, 430, 16, '#f4ede0', 7); rr(px + 25, 860, 120, 90, 6, '#2f3a40', 4);
    ctx.fillStyle = '#7fe07f'; ctx.font = '900 40px "Bitter"'; ctx.textAlign = 'center'; ctx.fillText(o.price || '3.89', px + 85, 906);
    rr(px + 55, 990, 60, 60, 30, '#c0392b', 5); ctx.fillStyle = '#ffffff'; ctx.font = '900 36px "Bitter"'; ctx.fillText(n, px + 85, 1022);
    ctx.beginPath(); ctx.moveTo(px + 170, 960); ctx.quadraticCurveTo(px + 240, 1080, px + 190, 1180); ctx.lineWidth = 10; ctx.strokeStyle = INK; ctx.stroke(); }
  rect(-400, 1250, 1900, 18, '#f2d34a', 0);
};
PROP.fridgeNote = (p) => {   // sticky note under a fruit magnet on a white fridge door; lines[] in handwriting, '!' prefix = red
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(-460, -560, 920, 1120, 30, '#f7f7f4', 8); rr(330, -300, 50, 300, 20, '#c8c8c0', 5);
  ctx.save(); ctx.rotate(p.rot ?? -0.04); rr(-300, -330, 600, 600, 6, p.col || '#fff3a6', 6);
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  (p.lines || ['Back in', 'ONE hour!', '- Kim']).forEach((l, i) => { const red = l.startsWith('!'); ctx.fillStyle = red ? '#d62f2f' : '#3a3a48'; ctx.font = `700 ${red ? 92 : 80}px "Caveat"`; ctx.fillText(red ? l.slice(1) : l, 0, -200 + i * 120); });
  ell(0, -330, 56, 56, p.magnet || '#e86a5a', 6); line([[0, -386], [14, -420]], 6, '#4e8a4a');
  ctx.restore(); ctx.restore(); };

// ── boxing story: school-gym ring, lockers, judge's scorecard, wheelchair, hanging gloves ──
BG.ring = (tod, o) => {   // school gym boxing ring: banner, crowd, ropes and corner posts
  rect(-400, -300, 1900, 1500, '#d9c7a8'); for (let x = -300; x < 1500; x += 300) line([[x, -300], [x + 120, 180]], 5);
  for (let i = 0; i < 4; i++) { poly([[-160 + i * 400, 120], [0 + i * 400, 120], [-80 + i * 400, 300]], i & 1 ? '#c0392b' : '#2f5f9e', 5); }
  const R = rng(17); for (let r = 0; r < 3; r++) for (let c = 0; c < 15; c++) { const px = -360 + c * 130 + (r & 1 ? 60 : 0), py = 720 + r * 120 + R() * 24; ell(px, py, 40, 46, '#f2d7b5', 5); curve([px - 60, py + 110], [px, py + 20], [px + 60, py + 110], 5); }
  rect(-400, 1330, 1900, 1100, '#8fb3d9', 6); line([[-400, 1400], [1500, 1400]], 4);
  for (const y of [960, 1080, 1200]) { rect(-400, y, 1900, 18, y === 1080 ? '#ffffff' : '#d62f2f', 5); }
  for (const x of [-60, 1080]) { rr(x, 880, 60, 480, 14, '#c0392b', 7); }
};
BG.lockers = (tod, o) => {   // locker room: row of lockers and a bench
  rect(-400, -300, 1900, 1700, '#dfe5e8'); for (let i = 0; i < 9; i++) { const x = -380 + i * 205; rr(x, 420, 195, 900, 8, '#7fa3bf', 6); for (let k = 0; k < 3; k++) line([[x + 50, 500 + k * 28], [x + 145, 500 + k * 28]], 5); rr(x + 150, 850, 18, 70, 6, '#555', 4); }
  rect(-400, 1330, 1900, 1100, '#b9c3c9', 6); rr(-200, 1480, 1500, 60, 10, '#b98255', 6); for (const x of [40, 1000]) rect(x, 1540, 40, 260, '#8b5a3c', 5);
};
PROP.scorecard = (p, t) => {   // judge's card: p.red / p.blue names + totals, p.circle = 0|1 circled winner drawn at p.at
  const { x = 540, y = 950, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.04);
  rr(-400, -420, 800, 840, 12, '#fffdf6', 8); rect(-400, -420, 800, 150, '#f2d34a', 7); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = INK; ctx.font = '900 70px "Bitter"'; ctx.fillText(p.title || 'JUDGE 2', 0, -342);
  (p.rows || []).forEach(([n, v], i) => { const yy = -130 + i * 230; ctx.fillStyle = INK; ctx.textAlign = 'left'; ctx.font = '700 124px "Caveat"'; ctx.fillText(n, -330, yy); ctx.textAlign = 'right'; ctx.font = '900 110px "Bitter"'; ctx.fillText(v, 320, yy); line([[-340, yy + 90], [340, yy + 90]], 3); });
  if (p.circle != null) { const k = ease((t - (p.at ?? 0.2)) / 0.4); if (k > 0) { const q = SK; SK = 0; ctx.beginPath(); ctx.ellipse(0, -130 + p.circle * 230, 375, 100, -0.03, -2.6, -2.6 + k * 6.5); ctx.lineWidth = 16; ctx.lineCap = 'round'; ctx.strokeStyle = '#d62f2f'; ctx.stroke(); SK = q; } }
  ctx.restore(); };
PROP.wheelchair = (p) => {   // front view; draw once behind the sitter (default) and once with blanket:true, front:true
  const { x = 540, y = 2000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  if (p.blanket) { ctx.beginPath(); ctx.moveTo(-150, -70); ctx.quadraticCurveTo(0, -120, 150, -70); ctx.lineTo(180, 260); ctx.quadraticCurveTo(0, 300, -180, 260); ctx.closePath(); ink(p.col || '#e58fb0', 8); for (const k of [-70, 0, 70]) line([[k, -90], [k * 1.2, 270]], 4); for (const k of [30, 140]) line([[-165, k], [165, k]], 4); for (const sx of [-1, 1]) rr(sx * 75 - 45, 300, 90, 34, 10, '#555', 6); }
  else { rr(-170, -360, 340, 380, 24, '#4f7fae', 8); for (const sx of [-1, 1]) { line([[sx * 170, -340], [sx * 230, -390]], 16); ell(sx * 225, 110, 44, 240, '#ffffff', 14); ell(sx * 225, 110, 12, 40, '#9aa3aa', 5); line([[sx * 170, -130], [sx * 225, -130]], 18); } }
  ctx.restore(); };
PROP.hungGloves = (p, t) => {   // pair of boxing gloves hanging by their laces
  const { x = 540, y = 900, s = 1 } = p, a = Math.sin(t * 1.6) * 0.05; ctx.save(); ctx.translate(x, y - 500 * s); ctx.rotate(a); ctx.scale(s, s); ell(0, 0, 20, 20, '#555', 5);
  for (const sx of [-1, 1]) { line([[0, 0], [sx * 130, 330]], 8); ctx.save(); ctx.translate(sx * 150, 520); ctx.scale(sx, 1); ctx.rotate(-0.1); rr(-75, -200, 150, 130, 16, '#ffffff', 8); ctx.beginPath(); ctx.moveTo(-90, -80); ctx.bezierCurveTo(-170, 260, 190, 280, 130, -20); ctx.lineTo(90, -80); ctx.closePath(); ink(p.col || '#d62f2f', 9); ell(-100, 30, 46, 90, p.col || '#d62f2f', 8, 0.2); ctx.restore(); }
  ctx.restore(); };
BG.gymfront = (tod, o) => {   // school gym entrance: brick wall, double doors, sign, ramp
  sky(tod, -400, -300, 1900, 900, 88); rect(-300, 420, 1700, 900, '#d08a70', 6); for (let r = 0; r < 12; r++) for (let c = 0; c < 9; c++) rect(-300 + c * 200 + (r & 1 ? 100 : 0), 450 + r * 72, 70, 26, '#b96f58', 2);
  rr(190, 500, 700, 170, 12, '#2f5f9e', 7); ctx.fillStyle = SK ? '#000000' : '#ffffff'; { const q = SK; SK = q ? 0.6 : 0; ctx.fillStyle = q ? '#000000' : '#ffffff'; ctx.font = '900 84px "Bitter"'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('SCHOOL GYM', 540, 588); SK = q; }
  for (const x of [320, 545]) { rr(x, 780, 215, 540, 6, '#6d7f8f', 7); rr(x + 40, 840, 135, 220, 4, '#cfe8ff', 5); } rect(-400, 1320, 1900, 1100, '#c9c4ba', 6); poly([[320, 1320], [760, 1320], [980, 2300], [100, 2300]], '#ddd8cd', 5);
};

// ── motel story: lobby, front desk, motel exterior, key-card note, security mirror, cookies ──
const inkText = (s, x, y, font, col = INK) => { const q = SK; SK = 0; ctx.fillStyle = col; ctx.font = font; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(s, x, y); SK = q; };
BG.lobby = (tod, o) => {   // motel lobby. o.view 'desk' (behind the clerk: key hooks, office door) or 'door' (guest side: glass doors, vending machine)
  rect(-400, -300, 1900, 1600, '#e6d8bd', 0); rect(-400, 1300, 1900, 1100, '#a88a6a', 6);
  if (o.view === 'door') {
    for (const x of [140, 420]) { rr(x, 420, 270, 880, 6, '#b9cfe0', 8); line([[x + (x < 200 ? 235 : 35), 820], [x + (x < 200 ? 235 : 35), 960]], 14); }
    rr(760, 520, 360, 780, 16, '#c0504d', 8); rr(800, 570, 210, 520, 8, '#ffffff', 5); for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) rr(818 + c * 62, 600 + r * 120, 44, 80, 8, '#f2b134', 4);
    inkText('EXIT', 415, 350, '900 64px "Bitter"', 'rgba(200,50,50,0.55)');
  } else {
    rr(80, 420, 470, 480, 10, '#b98a5a', 8); for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) { const x = 140 + c * 115, y = 490 + r * 145; ell(x, y, 8, 8, INK, 3); line([[x, y], [x, y + 26]], 4); rr(x - 22, y + 26, 44, 62, 8, '#f2b134', 4); }
    rect(700, 480, 330, 820, o.office ? '#fff0b8' : '#9b7653', 8); if (!o.office) ell(740, 920, 14, 14, '#c9a54a', 4); inkText('OFFICE', 865, 430, '900 54px "Bitter"', 'rgba(45,42,40,0.5)');
  }
};
PROP.desk = (p) => {   // front desk counter (draw front:true over the clerk) with a brass bell
  const { x = 540, y = 1600, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(-800, 0, 1600, 70, 10, '#8b5a3c', 8); rect(-770, 70, 1540, 900, '#c99a6e', 8); for (const k of [-520, -180, 160, 500]) rr(k - 130, 130, 260, 500, 10, '#b98255', 5);
  if (p.bell !== false) { const bx = p.bellX ?? 300; ctx.beginPath(); ctx.arc(bx, -14, 62, Math.PI, 0); ctx.closePath(); ink('#f2c53a', 7); rr(bx - 78, -18, 156, 20, 8, '#555', 5); ell(bx, -84, 12, 12, '#555', 4); } ctx.restore(); };
BG.motel = (tod, o) => {   // roadside motel: long low building with numbered doors, parking lot, big sign
  rect(-400, -300, 1900, 1600, '#c9d3ea', 0); ell(230, 330, 80, 80, '#fff3b0', 5); for (const [x, y] of [[90, 560], [420, 250], [480, 480], [980, 180]]) ell(x, y, 6, 6, INK, 0);
  rect(-400, 860, 1900, 430, '#eed2b0', 7); rect(-430, 800, 1960, 70, '#b5534a', 7);
  for (let i = 0; i < 5; i++) { const x = -330 + i * 370; rect(x, 960, 130, 330, '#4f8a8b', 6); rect(x + 170, 980, 140, 150, '#ffe08a', 6); inkText(String(101 + i), x + 65, 1010, '900 40px "Bitter"', 'rgba(45,42,40,0.5)'); }
  rect(-400, 1290, 1900, 1100, '#8a8a90', 6); for (let x = -300; x < 1500; x += 330) line([[x, 1300], [x - 90, 1560]], 8);
};
PROP.motelSign = (p, t) => { const { x = 760, y = 560, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);   // tall neon sign, flickering
  rect(-22, 130, 44, 640, '#777', 6); rr(-240, -150, 480, 280, 30, '#d62f2f', 9); rr(-212, -122, 424, 224, 20, null, 4); inkText('MOTEL', 0, -20, '900 120px "Bitter"', Math.sin(t * 23) > 0.93 ? 'rgba(255,255,255,0.35)' : '#ffffff'); inkText('VACANCY', 0, 72, '800 44px "Bitter"', '#ffe08a'); ctx.restore(); };
PROP.keycard = (p, t) => {   // paper key sleeve with a card peeking out; p.lines = handwriting on the sleeve; p.finger = clerk's hand pinning it
  const { x = 540, y = 950, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.05);
  rr(-250, -500, 500, 340, 26, '#3f7fd6', 8); rect(-250, -430, 500, 60, '#2a2a2e', 0); rr(-310, -360, 620, 760, 14, '#fffdf6', 9); ctx.beginPath(); ctx.arc(0, -360, 70, 0, Math.PI); ink('#3f7fd6', 7);
  if (p.lines) { p.lines.forEach((l, i) => { const red = l.startsWith('!'); inkText(red ? l.slice(1) : l, 0, -175 + i * 150, '700 140px "Caveat"', red ? '#d62f2f' : INK); }); }
  else { inkText('ROOM', 0, -150, '900 70px "Bitter"'); inkText('114', 0, 10, '900 190px "Bitter"'); }
  ctx.restore();
  if (p.finger) { const q = SK; SK = 0; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.moveTo(520, 760); ctx.quadraticCurveTo(420, 420, 260, 330); ctx.lineWidth = 26; ctx.strokeStyle = INK; ctx.lineCap = 'round'; ctx.stroke(); ell(225, 300, 78, 66, '#ffffff', 11, 0.5); rr(60, 225, 150, 44, 22, '#ffffff', 10); ctx.restore(); SK = q; } };
PROP.mirror = (p, t) => {   // round convex security mirror showing a cast member (p.who) by the doors
  const { x = 540, y = 900, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); line([[0, -440], [0, -640]], 26, '#777'); ell(0, 0, 440, 440, '#c0504d', 10); ell(0, 0, 395, 395, '#dfeaf2', 8);
  ctx.save(); ctx.beginPath(); ctx.arc(0, 0, 391, 0, Math.PI * 2); ctx.clip(); for (const k of [-250, 70]) rr(k, -270, 190, 480, 8, '#b9cfe0', 6); curve([-400, 210], [0, 290], [400, 210], 6);
  const q = SK; SK = 0; drawChar(Object.assign({}, S.cast[p.who], { x: 20, y: 330, s: 0.72, expr: p.expr || 'angry', look: p.look || 0 }), t); SK = q; ctx.restore();
  ctx.beginPath(); ctx.arc(0, 0, 340, Math.PI * 1.08, Math.PI * 1.35); ctx.lineWidth = 16; ctx.lineCap = 'round'; ctx.strokeStyle = '#ffffff'; { const q2 = SK; SK = 0; ctx.strokeStyle = 'rgba(255,255,255,0.9)'; ctx.stroke(); SK = q2; } ctx.restore(); };
PROP.cookies = (p, t) => {   // gift box of cookies with a tag (p.tag lines)
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  for (const [a, b] of [[-230, -70], [-80, -110], [80, -100], [230, -70], [-150, -20], [0, -40], [150, -20]]) { ell(a, b, 100, 88, '#d9a066', 7); for (const [u, v] of [[-35, -20], [25, -35], [10, 20], [45, 10]]) ell(a + u, b + v, 12, 11, '#4a2a18', 0); }
  rr(-390, 0, 780, 330, 16, '#d62f2f', 9); rect(-45, 0, 90, 330, '#ffffff', 6);
  ctx.rotate(-0.05); rr(-290, 70, 580, 220, 16, '#fffdf6', 7); (p.tag || []).forEach((l, i) => inkText(l, 0, 132 + i * 92, '700 92px "Caveat"')); ctx.restore(); };
PROP.bunnies = (p) => { const { x = 540, y = 2200, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);   // pair of pink bunny slippers at a stick figure's feet (x = figure x, y = foot line)
  for (const sx of [-1, 1]) { const a = sx * 100; for (const k of [-24, 24]) ell(a + k, -70, 17, 50, '#ff9fc0', 6, k * 0.008); ell(a, 0, 78, 48, '#ff9fc0', 7); ell(a - 24, -8, 6, 7, INK, 0); ell(a + 24, -8, 6, 7, INK, 0); ell(a, 10, 9, 6, '#d62f2f', 0); } ctx.restore(); };
// ── road-trip story: inside the minivan, dashboard, front seats, empty snack bag, minivan pulling away, coffee cup ──
BG.carinside = (tod, o) => {   // inside a minivan seen from the windshield, looking back: roof lining, dark side windows, rear window with the night road and snow
  rect(-400, -300, 1900, 2700, '#7d7f86', 0);
  ctx.beginPath(); ctx.moveTo(-400, -300); ctx.lineTo(1500, -300); ctx.lineTo(1500, 380); ctx.quadraticCurveTo(540, 300, -400, 380); ctx.closePath(); ink('#c9c3b6', 6);
  for (const sx of [-1, 1]) { rr(sx < 0 ? -380 : 1160, 470, 300, 620, 40, '#22304a', 8); for (let k = 0; k < 3; k++) line([[sx < 0 ? -340 + k * 70 : 1200 + k * 70, 540 + k * 40], [sx < 0 ? -300 + k * 70 : 1240 + k * 70, 620 + k * 40]], 5, 'rgba(255,255,255,0.35)'); }
  rr(150, 420, 780, 430, 60, o.day ? '#bcd6ee' : '#1f2b45', 9);
  ctx.save(); ctx.beginPath(); ctx.roundRect(150, 420, 780, 430, 60); ctx.clip();
  poly([[540, 640], [300, 860], [780, 860]], '#3a3f4a', 0); for (let k = 0; k < 4; k++) line([[540, 660 + k * 50], [540, 690 + k * 50]], 6 + k * 2, '#f2d34a');
  for (let i = 0; i < 26; i++) ell(170 + (i * 97) % 760, 440 + (i * 61) % 220, 5, 5, '#ffffff', 0); ell(800, 500, 30, 30, '#fff3b0', 0);
  ctx.restore();
  rr(-120, 900, 1320, 380, 70, '#b8ab94', 8); for (const k of [130, 540, 950]) rr(k - 120, 720, 240, 200, 50, '#b8ab94', 7);
  rect(-400, 1270, 1900, 1200, '#6e6a63', 6);
};
PROP.carseat = (p) => {   // front seat back + headrest, drawn behind a sitting figure (x = figure x, y = figure foot line)
  const { x = 540, y = 2000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(-230, -780, 460, 820, 90, p.col || '#9c8f78', 9); rr(-140, -1000, 280, 200, 60, p.col || '#9c8f78', 8); line([[-60, -800], [-60, -760]], 14); line([[60, -800], [60, -760]], 14);
  ctx.restore(); };
PROP.dash = (p, t) => {   // dashboard across the bottom (front:true), steering wheel on p.wheelX (null = no wheel), glowing gauges, coffee in the cup holder
  const { y = 1760 } = p; ctx.beginPath(); ctx.moveTo(-400, y + 60); ctx.quadraticCurveTo(540, y - 80, 1500, y + 60); ctx.lineTo(1500, 2600); ctx.lineTo(-400, 2600); ctx.closePath(); ink('#3d3f45', 9);
  for (let i = 0; i < 5; i++) ell(380 + i * 80, y + 120, 26, 26, '#5be0c8', 4);
  if (p.wheelX !== null) { const wx = p.wheelX ?? 240; ell(wx, y + 40, 250, 200, null, 34); ctx.lineWidth = 22; ctx.strokeStyle = '#2b2d31'; ctx.beginPath(); ctx.ellipse(wx, y + 40, 250, 200, 0, 0, Math.PI * 2); ctx.stroke(); line([[wx - 230, y + 60], [wx + 230, y + 60]], 26, '#2b2d31'); ell(wx, y + 60, 60, 50, '#2b2d31', 6); }
  if (p.cup) { rr(860, y - 70, 110, 150, 14, '#ffffff', 7); rect(860, y - 30, 110, 50, '#c0392b', 5); for (let k = 0; k < 3; k++) curve([890 + k * 25, y - 90], [870 + k * 25, y - 130 - Math.sin(t * 3 + k) * 10], [900 + k * 25, y - 170], 5, 'rgba(45,42,40,0.4)'); }
};
PROP.chips = (p, t) => {   // crumpled, empty snack bag turned upside down, last crumbs falling; p.text = brand
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 2.9);
  poly([[-260, -360], [-120, -330], [10, -370], [140, -330], [260, -360], [300, 320], [150, 360], [0, 330], [-150, 360], [-300, 320]], '#f2b134', 8);
  rr(-200, -120, 400, 200, 30, '#d62f2f', 6); ctx.save(); ctx.rotate(Math.PI); inkText(p.text || 'CHEESY', 0, 20, '900 84px "Bitter"', '#ffffff'); ctx.restore();
  for (const [a, b] of [[-120, -200], [130, 210], [-180, 180], [160, -240]]) line([[a, b], [a + 40, b + 30]], 5, 'rgba(45,42,40,0.5)');
  ctx.restore();
  for (let i = 0; i < 9; i++) { const ph = (t * 0.9 + i * 0.37) % 1.6; ell(x - 120 * s + (i * 53) % 240 * s, y + (330 + ph * 520) * s, 14 * s, 11 * s, '#f2a024', 4); }
};
PROP.minivan = (p, t) => {   // boxy family minivan, side view, glowing red taillights; p.go = pulls away left after p.at seconds, puffing exhaust
  const k = p.go ? Math.max(0, t - (p.at ?? 0.4)) : 0, dx = -k * k * 260 * (p.speed || 1);
  const { x = 540, y = 1400, s = 1, col = '#7a8c9e' } = p; ctx.save(); ctx.translate(x + dx, y); ctx.scale(s, s);
  if (p.go) for (let i = 0; i < 4; i++) { const q = (t * 1.4 + i * 0.25) % 1; ell(430 + q * 220, -60 - q * 60, 30 + q * 50, 26 + q * 40, `rgba(200,200,205,${0.7 - q * 0.6})`, 0); }
  ctx.beginPath(); ctx.moveTo(-420, -40); ctx.lineTo(-420, -200); ctx.lineTo(-300, -380); ctx.lineTo(380, -390); ctx.quadraticCurveTo(420, -390, 420, -340); ctx.lineTo(420, -40); ctx.closePath(); ink(col);
  poly([[-290, -350], [-150, -350], [-150, -230], [-380, -220]], '#bfe0f5', 5); rr(-120, -350, 220, 120, 8, '#bfe0f5', 5); rr(130, -350, 240, 120, 8, '#bfe0f5', 5);
  line([[110, -220], [110, -60]], 5); rr(390, -320, 40, 110, 8, '#ff3b30', 5); { const q = SK; SK = 0; ell(410, -265, 70, 80, 'rgba(255,60,50,0.18)', 0); SK = q; }
  rect(-430, -80, 870, 40, shade(col, -0.25), 6); for (const wx of [-250, 250]) { ell(wx, -30, 78, 78, '#2a2a2e'); ell(wx, -30, 34, 34, '#b0b0b8', 4); }
  ctx.restore(); };
PROP.coffee = (p, t) => {   // two gas-station coffees in hands (or one), steaming
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  for (const [cx, r] of (p.n === 1 ? [[0, 0]] : [[-170, -0.06], [170, 0.06]])) { ctx.save(); ctx.translate(cx, 0); ctx.rotate(r);
    poly([[-120, -260], [120, -260], [95, 260], [-95, 260]], '#ffffff', 8); rr(-140, -300, 280, 60, 20, '#3d3f45', 7); rect(-112, -80, 224, 150, '#c0392b', 5); inkText('HOT', 0, -5, '900 70px "Bitter"', '#ffffff');
    for (let k = 0; k < 3; k++) curve([-50 + k * 50, -320], [-80 + k * 50, -400 - Math.sin(t * 3 + k) * 20], [-40 + k * 50, -480], 7, 'rgba(45,42,40,0.35)');
    ell(-140, 60, 58, 80, '#ffffff', 7); ctx.restore(); }
  ctx.restore(); };
PROP.backrow = (p, t) => {   // a kid in the back row: draws cast member p.who sitting, adds pigtails, then the rear bench/console over her lower body
  const { x = 540, y = 1560, s = 0.62 } = p, q = SK; SK = 0;
  drawStick(Object.assign({}, S.cast[p.who], { x, y, s, expr: p.expr || 'neutral', look: p.look || 0, blush: p.blush, talk: p.talking ? [[0, 99]] : [], legs: 'sit' }), t);
  if (p.talking) { /* mouth anim handled by talk */ }
  const hy = y - 610 * s; for (const sx of [-1, 1]) { ell(x + sx * 150 * s, hy - 10 * s, 34 * s, 58 * s, p.hairCol || '#6b3a20', 7 * s, sx * 0.4); ell(x + sx * 118 * s, hy - 52 * s, 20 * s, 14 * s, '#d62f2f', 5 * s); }
  SK = q;
  rr(x - (p.w || 240) * s, y - 150 * s, (p.w || 240) * 2 * s, 2400, 40 * s, p.col || '#6e6a63', 8); };
// ── nursing-home story: care-home room, walker, napkin map, pawn shop, ring tray, engraved ring, subscribe button, locker loot ──
BG.carehome = (tod, o) => {   // care-home room: sage wall with a hand rail, window, bed with side rail, nightstand (lamp, photo, ring box), door "12"
  floorWall(o.wall || '#dfe6d6', o.floor || '#bdb3a2', 1250);
  windowFrame(60, 330, 380, 440, tod, 91);
  rr(-400, 1010, 1900, 26, 12, '#b98a5a', 5); for (const x of [-200, 380, 1000]) line([[x, 1036], [x, 1070]], 8);
  if (o.door !== false) { rect(1040, 420, 380, 830, '#f4ede0', 6); rect(1060, 440, 340, 810, '#a9764a', 6); rr(1130, 520, 120, 80, 8, '#f2d34a', 4); inkText(o.room || '12', 1190, 562, '900 54px "Bitter"'); ell(1095, 860, 16, 16, '#c9a54a', 4); }
  rr(520, 760, 470, 330, 26, '#cfc6b8', 7); rr(540, 1010, 430, 210, 20, '#ffffff', 6); rr(580, 940, 200, 90, 30, '#fffaf2', 5);
  for (let k = 0; k < 5; k++) line([[560 + k * 100, 1110], [560 + k * 100, 1230]], 5, '#9aa3aa'); line([[540, 1110], [990, 1110]], 7, '#9aa3aa');
  rr(330, 940, 170, 310, 8, '#b98255', 6); line([[340, 1080], [490, 1080]], 4); ell(470, 1010, 8, 8, INK, 0);
  line([[380, 940], [380, 820]], 7); poly([[330, 820], [430, 820], [410, 750], [350, 750]], '#f6d27a');
  rr(420, 860, 70, 80, 6, '#f4ede0', 4); ell(455, 892, 14, 16, '#f2d7b5', 3);
  if (o.ringbox !== false) { rr(285, 905, 50, 34, 6, '#c0392b', 4); }
};
PROP.walker = (p) => {   // aluminium walker with tennis-ball feet, drawn front:true at a standing figure (x,y = figure hip anchor)
  const { x = 540, y = 2000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  for (const sx of [-1, 1]) { line([[sx * 150, -30], [sx * 120, 330]], 10, '#9aa3aa'); line([[sx * 190, -30], [sx * 215, 370]], 14, '#b8bec6'); rr(sx * 190 - 34, -60, 68, 50, 18, '#3d3f45', 6); ell(sx * 215, 385, 34, 28, '#d4e157', 6); ell(sx * 120, 345, 26, 22, '#d4e157', 5); }
  line([[-190, 140], [190, 140]], 12, '#b8bec6'); line([[-190, -30], [-150, -30]], 10, '#9aa3aa'); line([[150, -30], [190, -30]], 10, '#9aa3aa');
  ctx.restore(); };
PROP.napkin = (p, t) => {   // paper diner napkin with a hand-drawn map: wobbly road, home square, red X; p.labels = [start, end]
  const { x = 540, y = 960, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 0.06);
  ctx.beginPath(); for (let i = 0; i <= 40; i++) { const a = i / 40, e = Math.sin(a * Math.PI * 20) * 8; if (i < 10) ctx.lineTo(-360 + a * 4 * 720, -360 + e); else if (i < 20) ctx.lineTo(360 + e, -360 + (a - 0.25) * 4 * 720); else if (i < 30) ctx.lineTo(360 - (a - 0.5) * 4 * 720, 360 + e); else ctx.lineTo(-360 + e, 360 - (a - 0.75) * 4 * 720); } ctx.closePath(); ink('#fbf8f1', 7);
  for (const k of [-300, 300]) line([[k, -340], [k, 340]], 2, 'rgba(45,42,40,0.2)');
  const k = clamp(t / 1.2); ctx.setLineDash([22, 18]); ctx.beginPath(); ctx.moveTo(-230, 200); ctx.bezierCurveTo(-100, 60, -260, -60, 0, -60); ctx.bezierCurveTo(200, -60, 120, -200, 220, -220); ctx.lineWidth = 9; ctx.strokeStyle = INK; ctx.lineDashOffset = 0; ctx.globalAlpha = 0.25 + 0.75 * k; ctx.stroke(); ctx.setLineDash([]); ctx.globalAlpha = 1;
  rr(-290, 200, 110, 90, 6, '#cfe3c0', 6); poly([[-300, 205], [-235, 150], [-170, 205]], '#c0504d', 5);
  const L = p.labels || ['HOME', 'PAWN']; inkText(L[0], -235, 330, '700 64px "Caveat"');
  line([[190, -260], [250, -190]], 14, '#d62f2f'); line([[250, -260], [190, -190]], 14, '#d62f2f'); inkText(L[1], 180, -300, '700 70px "Caveat"', '#d62f2f');
  inkText(p.note || 'laundry door!', 40, 160, '700 58px "Caveat"');
  ctx.restore();
  if (p.hand !== false) { ell(x + 360 * s, y + 280 * s, 80 * s, 120 * s, '#ffffff', LW, 0.5); ell(x - 360 * s, y + 280 * s, 80 * s, 120 * s, '#ffffff', LW, -0.5); } };
BG.pawnshop = (tod, o) => {   // small-town pawn shop front: brick, PAWN & GOLD band, big display window (guitar, TV, ring tray), glass door, sidewalk
  sky(tod, -400, -300, 1900, 900, 93);
  rect(-400, 300, 1900, 1000, '#c98a70', 6); for (let r = 0; r < 14; r++) for (let c = 0; c < 10; c++) rect(-380 + c * 200 + (r & 1 ? 100 : 0), 330 + r * 70, 70, 24, '#b6735c', 2);
  rect(-300, 360, 1500, 150, '#2f3e5c', 7); inkText(o.name || 'PAWN & GOLD', 400, 440, '900 96px "Bitter"', '#f3e6c8');
  for (const [bx, by] of [[1060, 600], [1010, 680], [1110, 680]]) { ell(bx, by, 40, 40, '#e0b040', 6); } line([[1060, 520], [1060, 560]], 6);
  rect(-120, 580, 900, 660, '#2a3346', 8); rect(-100, 600, 860, 620, '#c9dbe8', 4);
  ctx.save(); ctx.translate(40, 1000); ctx.rotate(-0.25); ell(0, 120, 90, 100, '#b5713c', 6); ell(0, 0, 70, 80, '#b5713c', 6); ell(0, 60, 26, 26, '#3a2a20', 3); rr(-16, -360, 32, 300, 8, '#7a5236', 5); ctx.restore();
  rr(230, 700, 240, 180, 12, '#3d3f45', 6); rr(250, 718, 200, 140, 6, '#7f9a86', 3);
  rr(500, 1060, 220, 110, 10, '#5a2a3a', 6); ctx.beginPath(); ctx.ellipse(610, 1105, 26, 20, 0, 0, Math.PI * 2); ctx.lineWidth = 9; ctx.strokeStyle = '#e0b040'; ctx.stroke();
  rr(640, 980, 80, 50, 6, '#fffdf6', 4); inkText(o.price || '$300', 680, 1005, '900 30px "Bitter"', '#d62f2f'); line([[640, 1005], [622, 1090]], 3);
  rr(-100, 1170, 860, 50, 4, '#8b5a3c', 5);
  rect(880, 760, 300, 540, '#2a3346', 7); rect(900, 780, 260, 500, '#c9dbe8', 4); ell(1130, 1040, 12, 12, '#c9a54a', 3); rr(940, 840, 180, 70, 6, '#ffffff', 3); inkText('OPEN', 1030, 876, '900 40px "Bitter"', '#d62f2f');
  rect(-400, 1300, 1900, 1100, '#bdb6aa', 6); for (let x = -350; x < 1500; x += 260) line([[x, 1300], [x - 60, 2400]], 4, 'rgba(45,42,40,0.3)');
};
PROP.ringtray = (p, t) => {   // insert through the shop glass: velvet tray, one gold ring with a little diamond, string price tag; glare streak
  const { x = 540, y = 980, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(-440, -260, 880, 520, 30, '#5a2a3a', 8); rr(-400, -220, 800, 440, 20, '#6e3448', 4); for (let k = -1; k <= 1; k++) line([[-380, k * 120], [380, k * 120]], 3, 'rgba(0,0,0,0.25)');
  ctx.beginPath(); ctx.ellipse(-60, 20, 120, 92, 0, 0, Math.PI * 2); ctx.lineWidth = 34; ctx.strokeStyle = INK; ctx.stroke(); ctx.lineWidth = 24; ctx.strokeStyle = '#e0b040'; ctx.stroke();
  poly([[-100, -80], [-20, -80], [-60, -140]], '#e8f6ff', 5); poly([[-100, -80], [-20, -80], [-60, -40]], '#cfefff', 5);
  const g = 0.5 + 0.5 * Math.sin(t * 5); ctx.globalAlpha = g; line([[-140, -170], [-140, -120]], 6); line([[-165, -145], [-115, -145]], 6); ctx.globalAlpha = 1;
  line([[50, -10], [180, -70]], 4); ctx.save(); ctx.translate(250, -90); ctx.rotate(-0.12); rr(-90, -60, 180, 120, 10, '#fffdf6', 6); ell(-60, 0, 10, 10, '#5a2a3a', 3); inkText(p.price || '$300', 15, 4, '900 62px "Bitter"', '#d62f2f'); ctx.restore();
  ctx.restore();
  const q = SK; SK = 0; ctx.save(); ctx.globalAlpha = 0.35; poly([[x - 520 * s, y + 300 * s], [x - 380 * s, y + 300 * s], [x + 60 * s, y - 360 * s], [x - 80 * s, y - 360 * s]], '#ffffff', 0); ctx.restore(); SK = q; };
PROP.engraved = (p, t) => {   // huge close-up of a gold band held between two fingertips, engraving inside the band appears letter by letter from p.at
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ell(0, 0, 420, 300, '#e0b040', 9); ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, 420, 300, 0, 0, Math.PI * 2); ctx.clip(); ell(0, -40, 380, 250, '#f2d27a', 0); ctx.restore();
  ell(0, 90, 330, 185, '#fdfaf3', 8); ctx.beginPath(); ctx.ellipse(0, 90, 330, 185, 0, Math.PI * 1.1, Math.PI * 1.9); ctx.lineWidth = 6; ctx.strokeStyle = 'rgba(160,110,20,0.5)'; ctx.stroke();
  const lines = p.lines || ['STOLEN FROM WALTER', 'ROOM 12']; let n = 0; const tot = lines.join('').length; const shown = Math.floor(clamp((t - (p.at ?? 0.2)) / (p.dur ?? 1.1)) * tot + 0.001);
  lines.forEach((l, i) => { const yy = -205 + i * 72, f = i ? '900 64px "Bitter"' : '900 48px "Bitter"'; ctx.font = f; const w = ctx.measureText(l).width; let cx = -w / 2;
    for (const ch of l) { const cw = ctx.measureText(ch).width; if (n < shown) inkText(ch, cx + cw / 2, yy + Math.pow((cx + cw / 2) / 300, 2) * 26, f, '#6b4a10'); cx += cw; n++; } });
  const g = 0.5 + 0.5 * Math.sin(t * 4); ctx.globalAlpha = g; line([[300, -230], [300, -170]], 6, '#ffffff'); line([[270, -200], [330, -200]], 6, '#ffffff'); ctx.globalAlpha = 1;
  ctx.restore();
  if (p.hand !== false) { ell(x - 440 * s, y + 40 * s, 90 * s, 130 * s, '#ffffff', LW, -0.3); ell(x + 440 * s, y + 40 * s, 90 * s, 130 * s, '#ffffff', LW, 0.3); } };
PROP.subscribe = (p, t) => {   // pill button "SUBSCRIBE" with a bell; a stick hand cursor taps it at p.at and it flips to "SUBSCRIBED"
  const { x = 540, y = 1000, s = 1 } = p; const at = p.at ?? 0.7, done = t > at + 0.15, k = t < at ? ease(t / at) : 1, press = Math.abs(t - at - 0.07) < 0.1 ? 0.94 : 1;
  ctx.save(); ctx.translate(x, y); ctx.scale(s * press, s * press);
  rr(-360, -100, 720, 200, 100, done ? '#d9d4c8' : '#d62f2f', 9); inkText(done ? 'SUBSCRIBED' : 'SUBSCRIBE', -20, 4, '900 76px "Bitter"', done ? INK : '#ffffff');
  ctx.save(); ctx.translate(470, 0); ctx.rotate(done ? Math.sin(t * 18) * 0.25 * Math.max(0, 1 - (t - at) * 0.8) : 0); ctx.beginPath(); ctx.moveTo(-60, 50); ctx.quadraticCurveTo(-60, -80, 0, -80); ctx.quadraticCurveTo(60, -80, 60, 50); ctx.closePath(); ink('#f2d34a', 8); ell(0, 70, 18, 14, INK, 0); ctx.restore();
  ctx.restore();
  const hx = x + lerp(520, 250, k) * s, hy = y + lerp(560, 70, k) * s; ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s); line([[60, 360], [10, 40]], 22); rr(-40, -10, 90, 150, 40, '#ffffff', 9); rr(-24, -120, 44, 140, 22, '#ffffff', 9); ctx.restore(); };
PROP.loot = (p, t) => {   // pulled-out locker drawer full of residents' things: watches, brooch, pearls, rings, a name tag
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  poly([[-430, -120], [430, -120], [380, 230], [-380, 230]], '#9aa3aa', 9); poly([[-400, -100], [400, -100], [360, 200], [-360, 200]], '#5a6068', 5);
  for (let i = 0; i < 12; i++) ell(-260 + i * 46, -20 + Math.sin(i) * 10, 18, 18, '#f4f1ea', 4);
  for (const [wx, wy, c] of [[-230, 90, '#e0b040'], [60, 60, '#c9ccd2'], [250, 110, '#e0b040']]) { rr(wx - 70, wy - 14, 140, 28, 10, '#6d4c41', 4); ell(wx, wy, 46, 46, c, 6); ell(wx, wy, 30, 30, '#ffffff', 3); line([[wx, wy], [wx, wy - 18]], 4); line([[wx, wy], [wx + 14, wy]], 4); }
  ell(-60, 140, 50, 36, '#4f7fae', 6); for (const a of [0, 1.3, 2.6, 3.9, 5.2]) ell(-60 + Math.cos(a) * 52, 140 + Math.sin(a) * 38, 14, 14, '#e0b040', 3);
  for (const [rx, ry] of [[160, 170], [310, 20], [-320, 170]]) { ctx.beginPath(); ctx.ellipse(rx, ry, 26, 20, 0, 0, Math.PI * 2); ctx.lineWidth = 9; ctx.strokeStyle = '#e0b040'; ctx.stroke(); }
  ctx.save(); ctx.translate(-120, -170); ctx.rotate(-0.08); rr(-190, -50, 380, 100, 10, '#ffffff', 6); inkText(p.tag || 'DEREK  ·  NIGHTS', 0, 4, '900 44px "Bitter"'); ctx.restore();
  ctx.restore(); };
// ── HOA Christmas-lights saga: string lights (house outline / close garland), charity box, official notice, paper map ──
const BULBS = ['#e8453c', '#3fae5a', '#f2c230', '#3d7fe0', '#fff4c8'];
function bulb(x, y, i, t, off, r = 13) {
  const c = BULBS[i % 5], on = !off && (0.6 + 0.4 * Math.sin(t * 3 + i * 1.7)) > 0.45;
  if (on) { const g = ctx.createRadialGradient(x, y, 2, x, y, r * 3.2); g.addColorStop(0, c + 'aa'); g.addColorStop(1, c + '00'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r * 3.2, 0, Math.PI * 2); ctx.fill(); }
  ell(x, y, r * 0.8, r, off ? '#8a8a86' : c, 3);
}
function strand(pts, t, off, step = 46, sag = 14, i0 = 0) {   // wire + bulbs along a polyline
  let n = i0; for (let k = 0; k < pts.length - 1; k++) { const [ax, ay] = pts[k], [bx, by] = pts[k + 1], d = Math.hypot(bx - ax, by - ay), m = Math.max(1, Math.round(d / step));
    for (let j = 0; j < m; j++) { const u0 = j / m, u1 = (j + 1) / m; curve([ax + (bx - ax) * u0, ay + (by - ay) * u0], [ax + (bx - ax) * (u0 + u1) / 2, ay + (by - ay) * (u0 + u1) / 2 + sag], [ax + (bx - ax) * u1, ay + (by - ay) * u1], 3, '#2a3a2a');
      bulb(ax + (bx - ax) * (u0 + u1) / 2, ay + (by - ay) * (u0 + u1) / 2 + sag * 0.55 + 12, n++, t, off); } }
  return n; }
PROP.lights = (p, t) => {   // mode 'house' = covers BG.house (roof, windows, door, bushes, roof star); 'string' = close garland across frame; cut:true = snipped cord
  const k0 = SK; SK = 0; const off = !!p.off;
  if ((p.mode || 'house') === 'house') {
    let n = strand([[90, 660], [540, 330], [990, 660]], t, off, 44, 10);
    n = strand([[140, 660], [940, 660]], t, off, 44, 18, n);
    for (const x of [230, 720]) n = strand([[x - 10, 770], [x + 160, 770]], t, off, 40, 12, n);
    n = strand([[460, 990], [620, 990]], t, off, 40, 12, n);
    for (let i = 0; i < 4; i++) { const bx = 60 + i * 330; n = strand([[bx - 90, 1260], [bx, 1200], [bx + 90, 1260]], t, off, 34, 8, n); }
    if (!off) { ctx.save(); ctx.translate(540, 300); const g = ctx.createRadialGradient(0, 0, 4, 0, 0, 110); g.addColorStop(0, 'rgba(255,240,160,0.9)'); g.addColorStop(1, 'rgba(255,240,160,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, 110, 0, Math.PI * 2); ctx.fill(); ctx.restore(); }
    const st = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 22 : 52; st.push([540 + Math.cos(a) * r, 300 + Math.sin(a) * r]); } poly(st, off ? '#9a9a94' : '#f7d64a', 5);
    if (p.yard !== false) for (const [rx, ry] of [[-120, 1500], [1180, 1520]]) { line([[rx, ry], [rx, ry - 190]], 6, '#2a3a2a'); for (let i = 0; i < 7; i++) bulb(rx + Math.sin(i * 1.1) * (14 + i * 9), ry - 190 + i * 28, i + 3, t, off, 11); }
  } else {
    const { x = 540, y = 900, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    const pts = [[-760, -80], [-380, 60], [0, -20], [380, 60], [760, -60]];
    if (p.cut) { strand(pts.slice(0, 3).map((q, i) => i === 2 ? [-60, 40] : q), t, true, 120, 30); strand([[60, 40], [380, 60], [760, -60]], t, true, 120, 30, 9);
      for (const [cx, dir] of [[-60, -1], [60, 1]]) for (let i = 0; i < 4; i++) line([[cx, 40], [cx + dir * (16 + i * 5), 40 + (i - 1.5) * 14]], 3, i % 2 ? '#c98a2a' : '#7a7a7a');
      line([[-60, 40], [-40, 40]], 10, '#2a3a2a'); line([[60, 40], [40, 40]], 10, '#2a3a2a');
    } else { const k = SK; strand(pts, t, off, 120, 30); SK = k; }
    ctx.restore(); }
  SK = k0; };
PROP.donbox = (p, t) => {   // wooden charity box with a slot; cash:true bills peeking; tag:true small tracker disc under the lid; empty: open lid nothing inside
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 0);
  poly([[-300, -120], [300, -120], [260, 260], [-260, 260]], '#b9824a', 8); poly([[-330, -170], [330, -170], [300, -110], [-300, -110]], '#9a6a3a', 7);
  rr(-130, -152, 260, 22, 8, '#2a1d14', 3);
  if (p.cash) for (let i = 0; i < 3; i++) { ctx.save(); ctx.translate(-70 + i * 70, -160); ctx.rotate(-0.2 + i * 0.2); rr(-40, -70, 80, 80, 4, '#8fc58c', 4); ctx.restore(); }
  rr(-200, -40, 400, 160, 10, '#fbf3e4', 5); inkText(p.label || 'FOR THE KIDS', 0, 10, '900 52px "Bitter"', '#c0392b'); inkText('♥ St. Agnes Children\'s', 0, 80, '700 30px "Bitter"');
  rr(-40, 170, 80, 70, 10, '#d9b23a', 5); ctx.beginPath(); ctx.arc(0, 170, 28, Math.PI, 0); ctx.lineWidth = 9; ctx.strokeStyle = '#6a6a6a'; ctx.stroke();
  if (p.tag) { ell(250, 230, 44, 44, '#2b2f36', 5); ell(250, 230, 14, 14, '#e8453c', 0); }
  ctx.restore(); };
PROP.notice = (p, t) => {   // official letter: head, title, lines, red amount; stamp (rotated red box); paper colour; seal (gold circle)
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.03);
  rr(-340, -440, 680, 880, 6, p.paper || '#ffffff', 6); line([[-280, -310], [280, -310]], 4);
  inkText(p.head || 'JUNIPER COURT HOA', 0, -370, '900 40px "Bitter"', '#2f3e5c');
  inkText(p.title || 'NOTICE OF VIOLATION', 0, -250, '900 46px "Bitter"');
  (p.lines || []).forEach((l, i) => inkText(l, 0, -175 + i * 58, '600 38px "Bitter"', '#3a3330'));
  if (p.amount) inkText(p.amount, 0, 115, '900 104px "Bitter"', '#c0392b');
  if (p.seal) { ell(210, 330, 80, 80, '#d9b23a', 6); ell(210, 330, 56, 56, null, 3); }
  if (p.stamp) { const k = ease((t - (p.at ?? 0.3)) / 0.25); if (k > 0) { ctx.save(); ctx.translate(-20, -40); ctx.rotate(-0.25); ctx.scale(2 - k, 2 - k); ctx.globalAlpha = k; const q = SK; SK = 0; rr(-250, -70, 500, 140, 10, null, 0); ctx.lineWidth = 12; ctx.strokeStyle = '#d62f2f'; ctx.stroke(); inkText(p.stamp, 0, 6, '900 86px "Bitter"', '#d62f2f'); SK = q; ctx.restore(); } }
  ctx.restore(); };
PROP.map = (p, t) => {   // paper street map of the cul-de-sac; houses as squares, labels; red pin pulses at p.pin index of p.places
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? 0.02);
  rr(-560, -380, 1120, 760, 8, '#f6efdc', 6);
  line([[-560, 60], [200, 60]], 70, '#d8d0bf'); ell(300, 60, 150, 150, '#d8d0bf', 0); line([[-560, 60], [200, 60]], 3, '#ffffff');
  const places = p.places || [[-380, -110, 'LOT 1'], [-130, -110, ''], [120, -110, ''], [-380, 230, ''], [-130, 230, ''], [470, 60, 'CLUBHOUSE']];
  places.forEach(([px, py, lab], i) => { rr(px - 70, py - 60, 140, 120, 6, i === places.length - 1 ? '#cfd6dd' : '#eadcc0', 5); if (lab) inkText(lab, px, py + 100, '900 34px "Bitter"'); });
  if (p.pin != null) { const [px, py] = places[p.pin], k = 1 + 0.12 * Math.sin(t * 6); ctx.save(); ctx.translate(px, py - 40); ctx.scale(k, k); const q = SK; SK = 0;
    ctx.beginPath(); ctx.moveTo(0, 40); ctx.bezierCurveTo(-60, -20, -50, -100, 0, -100); ctx.bezierCurveTo(50, -100, 60, -20, 0, 40); ink('#e8453c', 6); ell(0, -55, 18, 18, '#ffffff', 4); SK = q; ctx.restore(); }
  inkText(p.title || 'JUNIPER COURT', -330, -320, '900 40px "Bitter"', '#2f3e5c');
  ctx.restore(); };
BG.garage = (tod, o) => {   // dad's garage: pegboard with tools, workbench, shelves of light boxes; o.frames = n framed letters on the wall
  floorWall(o.wall || '#c9c2b4', o.floor || '#8f8a80', 1250);
  rr(-260, 360, 620, 420, 6, '#d8b98f', 5); for (let i = 0; i < 8; i++) for (let j = 0; j < 5; j++) ell(-220 + i * 76, 400 + j * 80, 5, 5, '#6b5b4b', 0);
  line([[-150, 450], [-150, 620]], 12, '#6d4c41'); rr(-190, 420, 80, 50, 8, '#7a7f86', 4); curve([-20, 440], [40, 560], [0, 680], 10, '#c0392b'); ell(150, 520, 60, 60, null, 10); ell(260, 480, 26, 70, '#e0a83a', 4);
  rr(-300, 1040, 760, 50, 6, '#8b5a3c'); rect(-280, 1090, 40, 160, '#6e4630'); rect(400, 1090, 40, 160, '#6e4630');
  ell(0, 1010, 70, 34, '#3fae5a', 5); ell(160, 1012, 60, 30, '#e8453c', 5);
  for (let r = 0; r < 3; r++) { rect(820, 420 + r * 280, 460, 16, '#6b5b4b', 4); for (let b = 0; b < 3; b++) rr(840 + b * 140, 420 + r * 280 - 150, 120, 150, 4, '#d9b98a', 4); }
  const n = o.frames || 0; for (let i = 0; i < n; i++) { const fx = 420 + (i % 4) * 92, fy = 380 + Math.floor(i / 4) * 120; rr(fx, fy, 76, 100, 3, '#3a2a20', 5); rr(fx + 10, fy + 10, 56, 80, 2, '#ffffff', 2); for (let l = 0; l < 4; l++) line([[fx + 18, fy + 26 + l * 16], [fx + 58, fy + 26 + l * 16]], 2, '#9a8f80'); }
};
// ── college roommate story: dorm room, a stranger asleep in her bed, the roommate's booking notebook, a stack of towels ──
BG.dorm = (tod, o) => {   // dorm double: painted cinder-block wall, window, string lights, pennant + poster, two narrow beds along the sides, desk; o.bare = right bed stripped
  const wall = o.wall || '#e4dccb'; ctx.fillStyle = wall; ctx.fillRect(-400, -200, 1900, 1450);
  ctx.strokeStyle = shade(wall, -0.12); ctx.lineWidth = 3; for (let r = 0; r < 16; r++) { const y = -160 + r * 90; ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(1500, y); ctx.stroke(); for (let x = -400 + (r % 2) * 90; x < 1500; x += 180) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 90); ctx.stroke(); } }
  ctx.fillStyle = o.floor || '#b9a58a'; ctx.fillRect(-400, 1250, 1900, 1000); line([[-400, 1250], [1500, 1250]], 6); rect(-400, 1210, 1900, 40, shade(wall, -0.2), 4);
  windowFrame(390, 330, 300, 400, tod, 141);
  curve([-300, 230], [100, 330], [380, 240], 4); curve([700, 240], [1000, 330], [1400, 230], 4);
  const bulbs = ['#ffd54a', '#ff8a65', '#81c784', '#64b5f6']; for (let i = 0; i < 14; i++) { const k = i / 13, x = -300 + k * 680; const y = 230 + Math.sin(k * Math.PI) * 70; ell(x < 380 ? x : x, y + 18, 11, 15, bulbs[i % 4], 3); }
  for (let i = 0; i < 12; i++) { const k = i / 11, x = 700 + k * 700, y = 240 + Math.sin(k * Math.PI) * 70; ell(x, y + 18, 11, 15, bulbs[(i + 2) % 4], 3); }
  poly([[40, 420], [300, 470], [40, 520]], '#c0392b', 5); inkText('GO OWLS', 140, 472, '900 30px "Bitter"', '#ffffff');
  rr(800, 380, 240, 320, 6, '#2f3e5c', 5); ell(920, 500, 70, 70, '#f2d34a', 0); poly([[820, 680], [900, 560], [960, 620], [1020, 540], [1020, 680]], '#7fb2a8', 0);
  // left bed (Jess) — messy, purple comforter
  rr(-360, 1010, 560, 120, 14, '#8a8f96', 5); rr(-360, 1030, 560, 170, 20, o.leftBed || '#9b7fc0', 6); rr(-330, 960, 170, 80, 30, '#fffaf2', 5);
  // right bed (Maya) — tidy teal blanket, or bare mattress
  rr(880, 1010, 560, 120, 14, '#8a8f96', 5);
  if (o.bare) { rr(880, 1040, 560, 150, 20, '#e9e1cf', 6); for (let i = 0; i < 5; i++) ell(960 + i * 100, 1110, 10, 10, '#c9bfa9', 0); }
  else { rr(880, 1030, 560, 170, 20, o.rightBed || '#5fa8a0', 6); rr(1220, 960, 170, 80, 30, '#fffaf2', 5); }
  // desk under the window
  rr(330, 900, 420, 40, 6, '#b98255', 5); rect(350, 940, 30, 300, '#8b5a3c', 4); rect(700, 940, 30, 300, '#8b5a3c', 4);
  rr(400, 830, 120, 70, 6, '#3a3f4a', 4); rr(560, 840, 70, 60, 6, '#f4ede0', 4); line([[600, 840], [600, 800]], 5); ell(600, 790, 30, 14, '#f6d27a', 4);
};
PROP.sleeper = (p, t) => {   // big man asleep in a narrow dorm bed: frame, teal blanket lump, head on pillow, closed eyes, mustache, snoring; Zzz rise
  const { x = 540, y = 1500, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s * (p.flip ? -1 : 1), s);
  rr(-560, -40, 1120, 200, 16, '#8a8f96', 6); rect(-540, 160, 30, 160, '#6b6f76', 5); rect(510, 160, 30, 160, '#6b6f76', 5);
  rr(-560, -220, 60, 260, 12, '#8a8f96', 6);
  rr(-500, -150, 260, 120, 50, '#fffaf2', 6);
  const br = 1 + 0.03 * Math.sin(t * 2.4);
  ctx.save(); ctx.translate(80, 0); ctx.scale(1, br); ctx.beginPath(); ctx.moveTo(-380, 20); ctx.bezierCurveTo(-300, -170, 120, -200, 480, -60); ctx.lineTo(500, 60); ctx.lineTo(-380, 60); ctx.closePath(); ink(p.blanket || '#5fa8a0', 7);
  for (let i = 0; i < 4; i++) curve([-260 + i * 170, -110 + i * 15], [-200 + i * 170, -60], [-250 + i * 170, 30], 4, shade(p.blanket || '#5fa8a0', -0.25)); ctx.restore();
  // head on the pillow, tilted
  ctx.save(); ctx.translate(-360, -140); ctx.rotate(-0.25);
  ell(0, 0, 105, 115, '#ffffff', 7);
  ctx.beginPath(); ctx.ellipse(0, -60, 98, 60, 0, Math.PI, 0); ink(p.hair || '#6b5a4a', 0);
  for (const sx of [-1, 1]) curve([sx * 40 - 22, -5], [sx * 40, 10], [sx * 40 + 22, -5], 6);
  curve([-6, 18], [10, 44], [-10, 46], 4);
  rr(-42, 52, 84, 22, 11, p.stache || '#6b5a4a', 0);
  const m = 0.5 + 0.5 * Math.sin(t * 2.4); ell(0, 92, 16, 8 + m * 12, '#6b2030', 4);
  ctx.restore();
  // Zzz
  for (let i = 0; i < 3; i++) { const k = ((t * 0.6 + i / 3) % 1); ctx.save(); ctx.globalAlpha = Math.sin(k * Math.PI); inkText('Z', -300 + k * 160 + i * 10, -300 - k * 260, `900 ${50 + i * 18}px "Bitter"`, '#2f3e5c'); ctx.restore(); }
  ctx.restore(); };
const inkTextA = (s, x, y, font, col, align) => { const q = SK; SK = 0; ctx.fillStyle = col; ctx.font = font; ctx.textAlign = align; ctx.textBaseline = 'middle'; ctx.fillText(s, x, y); SK = q; };
PROP.ledger = (p, t) => {   // spiral notebook page: booking rows appear one by one (rows: [date, name, amount]); total circled in red at the end
  const { x = 540, y = 1000, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(p.rot ?? -0.04);
  rr(-380, -500, 760, 1000, 10, '#fbf8ee', 7); for (let i = 0; i < 16; i++) line([[-340, -390 + i * 56], [360, -390 + i * 56]], 2, 'rgba(90,140,200,0.35)'); line([[-260, -480], [-260, 480]], 3, 'rgba(214,47,47,0.45)');
  for (let i = 0; i < 9; i++) { ell(-380, -440 + i * 110, 20, 20, '#d8d0bf', 5); }
  inkText(p.title || 'BED B — weekends', 40, -440, '700 62px "Caveat"', '#2f3e5c');
  const rows = p.rows || []; const per = p.every ?? 0.22;
  rows.forEach((r, i) => { const a = clamp((t - i * per) / 0.18); if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; const yy = -350 + i * 56 + 40;
    inkTextA(r[0], -230, yy, '700 46px "Caveat"', '#2d2a28', 'left'); inkTextA(r[1], -60, yy, '700 46px "Caveat"', '#2d2a28', 'left'); inkTextA(r[2], 340, yy, '700 50px "Caveat"', '#2d6a3a', 'right'); ctx.restore(); });
  if (p.total) { const k = clamp((t - (p.at ?? rows.length * per + 0.2)) / 0.4); if (k > 0) { const yy = -350 + rows.length * 56 + 120; inkText(p.total, 160, yy, '900 92px "Caveat"', '#d62f2f');
    ctx.beginPath(); ctx.ellipse(160, yy - 10, 190, 80, -0.05, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * k); ctx.lineWidth = 8; ctx.strokeStyle = '#d62f2f'; ctx.stroke(); } }
  ctx.restore(); };
PROP.towels = (p) => {   // folded stack of towels held out
  const { x = 540, y = 1300, s = 1 } = p; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const cols = ['#f4ede0', '#8fc1e3', '#f4ede0', '#e8a0a0']; cols.forEach((c, i) => rr(-150, -i * 55, 300, 60, 22, c, 6));
  ctx.restore(); };
