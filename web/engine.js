// StoryForge engine for "Do The Do": story narration Shorts/long-form.
// Layers: original procedural first-person parkour (three.js) + story overlays (canvas).
// Deterministic: renderFrame(t) -> JPEG data URL.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const P = new URLSearchParams(location.search);
const S = await (await fetch(P.get('story'))).json();
const W = S.width, H = S.height, U = Math.min(W, H) / 1080, V = H > W;
const ACC = S.accent || '#ffd43b', HOSTC = S.hostColor || '#ff6b9d';

// ───────── helpers ─────────
function rng(seed) { let a = (seed * 2654435761) >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = x => 1 - Math.pow(1 - clamp(x), 3);
const back = x => { x = clamp(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, k) => a + (b - a) * k;

// ───────── background: procedural parkour run ─────────
const gl = document.getElementById('gl');
const renderer = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const scene = new THREE.Scene();
const bg = S.bg || {};
const R = rng(bg.seed || 7);
const sky = bg.sky || ['#1b1446', '#ff7a59'];
{ const cv = document.createElement('canvas'); cv.width = 4; cv.height = 512; const c = cv.getContext('2d');
  const g = c.createLinearGradient(0, 0, 0, 512); g.addColorStop(0, sky[0]); g.addColorStop(0.65, sky[1]); g.addColorStop(1, sky[2] || sky[1]);
  c.fillStyle = g; c.fillRect(0, 0, 4, 512); const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; scene.background = tx; }
scene.fog = new THREE.Fog(sky[1], 30, 140);
const camera = new THREE.PerspectiveCamera(V ? 72 : 60, W / H, 0.05, 400);
scene.add(new THREE.HemisphereLight('#ffffff', '#3a2a55', 1.6));
const sun = new THREE.DirectionalLight('#ffe3c4', 2.2); sun.position.set(20, 40, 10); sun.castShadow = true;
sun.shadow.mapSize.set(1024, 1024); Object.assign(sun.shadow.camera, { left: -20, right: 20, top: 20, bottom: -20, far: 120 });
scene.add(sun, sun.target);
const pal = bg.palette || ['#ff6b6b', '#ffd43b', '#69db7c', '#4dabf7', '#b197fc', '#ff922b'];
const STEP = bg.step || 4.2, SPEED = bg.speed || 6.5;
const plats = [];
let px = 0, py = 0;
for (let i = 0; i < 600; i++) {
  if (i > 2) { px = clamp(px + (R() - 0.5) * 3.2, -4, 4); py = clamp(py + (R() - 0.45) * 1.2, -1.5, 4); }
  const w = 1.6 + R() * 1.2;
  const m = new THREE.Mesh(new RoundedBoxGeometry(w, 0.6, 1.6 + R() * 0.8, 3, 0.12),
    new THREE.MeshStandardMaterial({ color: pal[i % pal.length], roughness: 0.45 }));
  m.position.set(px, py - 0.3, -i * STEP); m.castShadow = m.receiveShadow = true; scene.add(m);
  plats.push({ x: px, y: py, z: -i * STEP, m });
  if (R() < 0.35) {   // floating coin above some platforms
    const c = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.07, 10, 24), new THREE.MeshStandardMaterial({ color: '#ffd43b', metalness: 0.8, roughness: 0.25, emissive: '#7a5a00' }));
    c.position.set(px, py + 1.0, -i * STEP); c.userData.coin = true; scene.add(c); plats[i].coin = c;
  }
}
// distant pillars + floating islands for depth
for (let i = 0; i < 160; i++) {
  const h = 6 + R() * 40, side = R() < 0.5 ? -1 : 1;
  const m = new THREE.Mesh(new THREE.BoxGeometry(3 + R() * 6, h, 3 + R() * 6), new THREE.MeshStandardMaterial({ color: R() < 0.5 ? '#2a2257' : '#3b2f6e', roughness: 0.9 }));
  m.position.set(side * (14 + R() * 40), -10 + h / 2 - R() * 10, -R() * 2400); scene.add(m);
}
const lava = new THREE.Mesh(new THREE.PlaneGeometry(400, 3000), new THREE.MeshStandardMaterial({ color: bg.floor || '#ff5c38', emissive: bg.floor || '#ff5c38', emissiveIntensity: 0.6 }));
lava.rotation.x = -Math.PI / 2; lava.position.set(0, -9, -1400); scene.add(lava);

function placeCam(t) {
  const s = t * SPEED, i = Math.floor(s / STEP), u = (s % STEP) / STEP;
  const a = plats[i], b = plats[i + 1], c = plats[i + 2];
  const k = ease(u);
  const x = lerp(a.x, b.x, k), z = lerp(a.z, b.z, u), y = lerp(a.y, b.y, u) + Math.sin(Math.PI * u) * 1.15 + 1.7;
  camera.position.set(x, y, z);
  camera.lookAt(lerp(b.x, c.x, u), lerp(b.y, c.y, u) + 1.2, lerp(b.z, c.z, u) - 2);
  camera.rotation.z += Math.sin(t * 2.1) * 0.015 + (b.x - a.x) * -0.02;
  sun.position.set(x + 20, 40, z + 10); sun.target.position.set(x, 0, z - 10);
  for (let j = Math.max(0, i - 1); j < i + 25 && j < plats.length; j++) if (plats[j].coin) { plats[j].coin.rotation.y = t * 3 + j; }
}

// ───────── overlay ─────────
const out = document.getElementById('out'); out.width = W; out.height = H;
const ctx = out.getContext('2d');
function rr(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
function wrapLines(text, font, maxW) {
  ctx.font = font; const words = text.split(/\s+/); const lines = []; let cur = '';
  for (const w of words) { const test = cur ? cur + ' ' + w : w; if (ctx.measureText(test).width > maxW && cur) { lines.push(cur); cur = w; } else cur = test; }
  if (cur) lines.push(cur); return lines;
}
const EMO = '"Noto Color Emoji"';

function brandAvatar(x, y, r) {
  ctx.save(); ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fillStyle = S.brand.color || '#7048e8'; ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = `900 ${r * 0.72}px "Inter", sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(S.brand.mono || 'DTD', x, y + r * 0.04); ctx.restore();
}

function postCard(t) {
  const c = S.card; if (!c || t > c.t1 + 0.35) return;
  const inK = back((t - (c.t0 || 0)) / 0.35), outK = t > c.t1 ? 1 - ease((t - c.t1) / 0.35) : 1;
  const cw = W * 0.86, x = (W - cw) / 2, pad = 40 * U;
  const tf = `800 ${54 * U}px "Inter", ${EMO}, sans-serif`;
  const lines = wrapLines(c.title, tf, cw - pad * 2);
  const ch = pad + 96 * U + lines.length * 66 * U + 30 * U + 60 * U + pad * 0.6;
  const y = H * 0.36 - ch / 2 + Math.sin(t * 2) * 4 * U;
  ctx.save(); ctx.globalAlpha = outK; ctx.translate(W / 2, y + ch / 2); ctx.scale(inK * (0.9 + 0.1 * outK), inK * (0.9 + 0.1 * outK)); ctx.translate(-W / 2, -(y + ch / 2));
  ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 40 * U; ctx.fillStyle = '#ffffff'; rr(x, y, cw, ch, 34 * U); ctx.fill(); ctx.shadowBlur = 0;
  brandAvatar(x + pad + 38 * U, y + pad + 38 * U, 38 * U);
  ctx.fillStyle = '#111'; ctx.font = `800 ${36 * U}px "Inter", sans-serif`; ctx.textBaseline = 'middle';
  ctx.fillText(S.brand.name, x + pad + 92 * U, y + pad + 24 * U);
  const nw = ctx.measureText(S.brand.name).width;
  ctx.beginPath(); ctx.arc(x + pad + 92 * U + nw + 24 * U, y + pad + 24 * U, 14 * U, 0, Math.PI * 2); ctx.fillStyle = '#1d9bf0'; ctx.fill();
  ctx.strokeStyle = '#fff'; ctx.lineWidth = 4 * U; ctx.beginPath(); const cx = x + pad + 92 * U + nw + 24 * U, cy = y + pad + 24 * U;
  ctx.moveTo(cx - 6 * U, cy); ctx.lineTo(cx - 1 * U, cy + 5 * U); ctx.lineTo(cx + 7 * U, cy - 5 * U); ctx.stroke();
  ctx.fillStyle = '#868e96'; ctx.font = `600 ${28 * U}px "Inter", sans-serif`; ctx.fillText(c.sub || '', x + pad + 92 * U, y + pad + 60 * U);
  ctx.fillStyle = '#111'; ctx.font = tf; ctx.textBaseline = 'top';
  lines.forEach((l, i) => ctx.fillText(l, x + pad, y + pad + 100 * U + i * 66 * U));
  const fy = y + pad + 100 * U + lines.length * 66 * U + 30 * U;
  ctx.font = `700 ${30 * U}px "Inter", ${EMO}, sans-serif`; ctx.fillStyle = '#495057'; ctx.textBaseline = 'middle';
  ctx.fillText(c.stats || '❤️ 24.1K     💬 3.8K     ↗ Share', x + pad, fy + 24 * U);
  ctx.restore();
}

function captions(t) {
  if (S.freezeAt && t >= S.freezeAt) return;
  const ch = S.chunks.find(c => t >= c.t0 && t < c.t1 + 0.05); if (!ch) return;
  const host = ch.who === 'h';
  const k = back((t - ch.t0) / 0.16);
  const words = ch.words;
  const fs = (host ? 84 : 96) * U;
  ctx.save(); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  ctx.font = `900 ${fs}px "Montserrat", "Inter", ${EMO}, sans-serif`;
  const sp = ctx.measureText(' ').width;
  const ws = words.map(w => ctx.measureText(w.w.toUpperCase()).width);
  // wrap to max 2 lines
  const maxW = W * 0.86; const lines = [[]]; let lw = 0;
  words.forEach((w, i) => { if (lw + ws[i] > maxW && lines[lines.length - 1].length) { lines.push([]); lw = 0; } lines[lines.length - 1].push(i); lw += ws[i] + sp; });
  const cy = (S.card && t < S.card.t1 + 0.35) ? H * 0.72 : (S.thread && t >= S.thread.t0 && t < S.thread.t1) ? H * 0.74 : H * 0.55;
  ctx.translate(W / 2, cy); ctx.scale(k, k); ctx.rotate(host ? -0.025 : 0);
  if (host) {   // host badge
    ctx.font = `900 ${40 * U}px "Inter", ${EMO}, sans-serif`;
    const lab = `🎙️ ${S.host || 'HOST'}`; const bw = ctx.measureText(lab).width + 44 * U;
    ctx.fillStyle = HOSTC; rr(-bw / 2, -fs * (lines.length * 0.6) - 86 * U, bw, 68 * U, 34 * U); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.fillText(lab, 0, -fs * (lines.length * 0.6) - 51 * U); ctx.textAlign = 'left';
    ctx.font = `900 ${fs}px "Montserrat", "Inter", ${EMO}, sans-serif`;
  }
  lines.forEach((ln, li) => {
    const tw = ln.reduce((a, i) => a + ws[i], 0) + sp * (ln.length - 1);
    let x = -tw / 2; const y = (li - (lines.length - 1) / 2) * fs * 1.08;
    for (const i of ln) {
      const w = words[i], txt = w.w.toUpperCase(); const active = t >= w.t0 && t < w.t1 + 0.04;
      ctx.lineWidth = 16 * U; ctx.strokeStyle = '#000'; ctx.strokeText(txt, x, y);
      ctx.fillStyle = w.hi ? '#ff4d4d' : active ? (host ? HOSTC : ACC) : '#ffffff';
      if (active) { ctx.save(); ctx.translate(x + ws[i] / 2, y); ctx.scale(1.08, 1.08); ctx.translate(-(x + ws[i] / 2), -y); ctx.strokeText(txt, x, y); ctx.fillText(txt, x, y); ctx.restore(); }
      else ctx.fillText(txt, x, y);
      x += ws[i] + sp;
    }
  });
  ctx.restore();
}

function thread(t) {
  const th = S.thread; if (!th || t < th.t0 || t > th.t1 + 0.3) return;
  const outK = t > th.t1 ? 1 - ease((t - th.t1) / 0.3) : 1, inK = ease((t - th.t0) / 0.3);
  const pw = W * 0.82, x = (W - pw) / 2, y0 = H * 0.1;
  const msgs = th.msgs.filter(m => t >= m.t);
  const fs = 38 * U;
  // measure
  ctx.font = `600 ${fs}px "Inter", ${EMO}, sans-serif`;
  const items = msgs.map(m => ({ m, lines: wrapLines(m.text, ctx.font, pw * 0.62) }));
  let ph = 110 * U + items.reduce((a, it) => a + it.lines.length * fs * 1.25 + 62 * U, 0) + 20 * U;
  ph = Math.max(ph, 200 * U);
  ctx.save(); ctx.globalAlpha = outK; ctx.translate(0, (1 - inK) * -60 * U);
  ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 40 * U; ctx.fillStyle = 'rgba(18,18,24,0.94)'; rr(x, y0, pw, ph, 36 * U); ctx.fill(); ctx.shadowBlur = 0;
  ctx.fillStyle = '#fff'; ctx.font = `800 ${34 * U}px "Inter", ${EMO}, sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(th.title, W / 2, y0 + 50 * U);
  ctx.fillStyle = '#2c2c34'; ctx.fillRect(x + 30 * U, y0 + 88 * U, pw - 60 * U, 2 * U);
  let y = y0 + 110 * U;
  for (const it of items) {
    const me = it.m.from === 'me'; const k = back((t - it.m.t) / 0.25);
    ctx.font = `600 ${fs}px "Inter", ${EMO}, sans-serif`;
    const bw = Math.max(...it.lines.map(l => ctx.measureText(l).width)) + 44 * U, bh = it.lines.length * fs * 1.25 + 26 * U;
    const bx = me ? x + pw - bw - 30 * U : x + 30 * U;
    if (!me) { ctx.fillStyle = '#adb5bd'; ctx.font = `700 ${24 * U}px "Inter", sans-serif`; ctx.textAlign = 'left'; ctx.fillText(it.m.name || '', bx + 10 * U, y + 10 * U); }
    const by = y + (me ? 6 : 28) * U;
    ctx.save(); ctx.translate(me ? bx + bw : bx, by + bh / 2); ctx.scale(k, k); ctx.translate(-(me ? bx + bw : bx), -(by + bh / 2));
    ctx.fillStyle = me ? '#0a84ff' : '#3a3a44'; rr(bx, by, bw, bh, 26 * U); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = `600 ${fs}px "Inter", ${EMO}, sans-serif`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    it.lines.forEach((l, i) => ctx.fillText(l, bx + 22 * U, by + 13 * U + fs * 0.62 + i * fs * 1.25));
    ctx.restore();
    y += bh + (me ? 22 : 44) * U;
  }
  ctx.restore();
}

function flags(t) {
  const fl = (S.flags || []).filter(f => t >= f); if (!S.flags || !S.flags.length || t < S.flags[0]) return;
  const n = fl.length, last = fl[fl.length - 1], k = back((t - last) / 0.3), shake = t - last < 0.4 ? Math.sin((t - last) * 60) * 6 * U : 0;
  ctx.save(); ctx.translate(48 * U + shake, H * (V ? 0.08 : 0.1));
  ctx.font = `900 ${50 * U}px "Inter", ${EMO}, sans-serif`; const label = `🚩 × ${n}`; const w = ctx.measureText(label).width + 40 * U;
  ctx.fillStyle = 'rgba(0,0,0,0.6)'; rr(0, -40 * U, w, 80 * U, 40 * U); ctx.fill();
  ctx.save(); ctx.translate(w / 2, 0); ctx.scale(k, k); ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(label, 0, 2 * U); ctx.restore();
  ctx.restore();
}

function verdict(t) {
  const v = S.verdict; if (!v || t < v.t0) return;
  const k = ease((t - v.t0) / 0.35);
  ctx.save(); ctx.fillStyle = `rgba(0,0,0,${0.55 * k})`; ctx.fillRect(0, 0, W, H);
  const cw = W * 0.86, x = (W - cw) / 2, ch = 230 * U + v.options.length * 130 * U, y = H * 0.45 - ch / 2;
  ctx.translate(W / 2, y + ch / 2); ctx.scale(back((t - v.t0) / 0.4), back((t - v.t0) / 0.4)); ctx.translate(-W / 2, -(y + ch / 2));
  ctx.fillStyle = '#fff'; rr(x, y, cw, ch, 40 * U); ctx.fill();
  ctx.fillStyle = '#111'; ctx.font = `900 ${74 * U}px "Anton", "Inter", sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(v.question, W / 2, y + 90 * U);
  const cols = ['#ff6b6b', '#4dabf7', '#69db7c', '#fcc419'];
  v.options.forEach((o, i) => {
    const oy = y + 170 * U + i * 130 * U, ok = back((t - v.t0 - 0.3 - i * 0.15) / 0.3);
    ctx.save(); ctx.translate(W / 2, oy + 50 * U); ctx.scale(ok, ok); ctx.translate(-W / 2, -(oy + 50 * U));
    ctx.fillStyle = cols[i % 4]; rr(x + 40 * U, oy, cw - 80 * U, 100 * U, 50 * U); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = `900 ${48 * U}px "Inter", ${EMO}, sans-serif`; ctx.fillText(o, W / 2, oy + 52 * U); ctx.restore();
  });
  const pulse = 1 + Math.sin(t * 6) * 0.04;
  ctx.restore();
  ctx.save(); ctx.translate(W / 2, y + ch + 90 * U); ctx.scale(pulse * k, pulse * k);
  ctx.font = `900 ${56 * U}px "Inter", ${EMO}, sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  ctx.lineWidth = 12 * U; ctx.strokeStyle = '#000'; ctx.strokeText(v.cta || 'COMMENT YOUR VERDICT 👇', 0, 0); ctx.fillStyle = ACC; ctx.fillText(v.cta || 'COMMENT YOUR VERDICT 👇', 0, 0);
  ctx.restore();
}

function chrome(t) {
  ctx.fillStyle = 'rgba(255,255,255,0.22)'; ctx.fillRect(0, 0, W, 10 * U); ctx.fillStyle = ACC; ctx.fillRect(0, 0, W * clamp(t / S.duration), 10 * U);
  ctx.save(); ctx.globalAlpha = 0.75; ctx.font = `800 ${30 * U}px "Inter", sans-serif`; ctx.textAlign = 'center'; ctx.fillStyle = '#fff';
  ctx.shadowColor = '#000'; ctx.shadowBlur = 8 * U; ctx.fillText('@' + S.brand.handle, W / 2, H * 0.93); ctx.restore();
}

window.renderFrame = function (t) {
  const bt = S.freezeAt && t > S.freezeAt ? S.freezeAt : t;
  placeCam(bt + 0.5);
  renderer.render(scene, camera);
  ctx.drawImage(gl, 0, 0);
  const vg = ctx.createLinearGradient(0, 0, 0, H); vg.addColorStop(0, 'rgba(0,0,0,0.35)'); vg.addColorStop(0.3, 'rgba(0,0,0,0.05)'); vg.addColorStop(0.7, 'rgba(0,0,0,0.1)'); vg.addColorStop(1, 'rgba(0,0,0,0.45)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
  thread(t); postCard(t); captions(t); flags(t); verdict(t); chrome(t);
  return out.toDataURL('image/jpeg', 0.9);
};
window.READY = true;
