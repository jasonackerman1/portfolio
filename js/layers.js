// Pictures drawn into the room after the fact: the sky outside the window and the paint on
// the wall. Each has a mask, so they stay behind the window frame, the couch and the shirts.
import * as THREE from 'three';

/** a canvas hung in space, shown only where its mask (a piece of the 360° picture) is white */
export function createLayer({ corners, size, mask, rect, light = false, eye, scene, order }) {
  const canvas = Object.assign(document.createElement('canvas'), { width: size[0], height: size[1] }), map = new THREE.CanvasTexture(canvas); map.colorSpace = THREE.NoColorSpace; map.generateMipmaps = false; map.minFilter = THREE.LinearFilter;
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(corners.flat(), 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute([0, 1, 1, 1, 1, 0, 0, 0], 2)); geo.setIndex([0, 3, 1, 1, 3, 2]);
  const uniforms = { map: { value: map }, mask: { value: mask }, rect: { value: new THREE.Vector4(...rect) }, eye: { value: eye }, power: { value: 1 } };
  const mesh = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms, transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide, blending: light ? THREE.AdditiveBlending : THREE.NormalBlending,
    vertexShader: 'varying vec3 w; varying vec2 t; void main(){ w = position; t = uv; gl_Position = projectionMatrix * viewMatrix * vec4(position, 1.); }',
    fragmentShader: `uniform sampler2D map, mask; uniform vec4 rect; uniform vec3 eye; uniform float power; varying vec3 w; varying vec2 t;
      void main(){ vec3 d = normalize(w - eye); float u = .5 + atan(d.x, -d.z) / 6.2831853, v = .5 + asin(clamp(d.y, -1., 1.)) / 3.14159265; if (u < rect.x) u += 1.;
        vec2 q = vec2((u - rect.x) / (rect.z - rect.x), (v - rect.y) / (rect.w - rect.y)); float m = q.x < 0. || q.y < 0. || q.x > 1. || q.y > 1. ? 0. : texture2D(mask, q).r; vec4 c = texture2D(map, t); gl_FragColor = vec4(c.rgb, c.a * m * power); }` }));
  mesh.frustumCulled = false; mesh.renderOrder = order; mesh.visible = false; scene.add(mesh);
  return { canvas, g: canvas.getContext('2d', { willReadFrequently: !light }), mesh, uniforms, changed() { map.needsUpdate = true; } };
}

/* ---------- outside the window ---------- */
export function createSky(layer, { noise, calm }) {
  const { g, canvas: { width: W, height: H } } = layer, M = W / 17.5; // pixels per meter
  let signal = 0, goal = 0, off = 0, sparks = [], rockets = [], flashes = [], left = 0, next = 0, busy = false;
  const shape = () => { // a bat, drawn here
    const s = M * .66; g.beginPath(); const P = [[0, -.20], [.05, -.34], [.10, -.20], [.17, -.22], [.20, -.36], [.62, -.42], [1.0, -.20], [.78, -.16], [.66, .02], [.50, -.02], [.36, .16], [.22, .08], [0, .42]]; g.moveTo(P[0][0] * s, P[0][1] * s); for (const [x, y] of P.slice(1)) g.lineTo(x * s, y * s); for (const [x, y] of P.slice(0, -1).reverse()) g.lineTo(-x * s, y * s); g.closePath();
  };
  function drawSignal(now) {
    const x = M * 6.8 + Math.sin(now * .4) * M * .09, y = M * 3.98 + Math.sin(now * .31) * M * .05, r = M * .84, bx = M * 8.9, by = M * 6.1, k = signal * (.93 + .07 * Math.sin(now * 7));
    g.globalCompositeOperation = 'lighter'; const beam = g.createLinearGradient(bx, by, x, y); beam.addColorStop(0, `rgba(255,236,170,${.34 * k})`); beam.addColorStop(1, `rgba(255,236,170,${.05 * k})`); g.fillStyle = beam; const a = Math.atan2(y - by, x - bx) + Math.PI / 2; g.beginPath(); g.moveTo(bx - 3, by); g.lineTo(x - Math.cos(a) * r, y - Math.sin(a) * r); g.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r); g.lineTo(bx + 3, by); g.fill();
    for (const [dx, dy, s, v] of [[-1.0, .25, 1.3, .16], [.9, -.2, 1.5, .14], [.1, .55, 1.7, .14], [-.2, -.6, 1.4, .12]]) { const q = g.createRadialGradient(x + dx * r, y + dy * r, 0, x + dx * r, y + dy * r, s * r); q.addColorStop(0, `rgba(255,232,170,${v * k})`); q.addColorStop(1, 'rgba(255,232,170,0)'); g.fillStyle = q; g.fillRect(x - 3 * r, y - 3 * r, 6 * r, 6 * r); }
    const d = g.createRadialGradient(x, y, r * .2, x, y, r * 1.04); d.addColorStop(0, `rgba(255,238,168,${.92 * k})`); d.addColorStop(.9, `rgba(255,220,120,${.80 * k})`); d.addColorStop(1, 'rgba(255,220,120,0)'); g.fillStyle = d; g.beginPath(); g.ellipse(x, y, r * 1.06, r * .86, 0, 0, 7); g.fill();
    g.globalCompositeOperation = 'destination-out'; g.save(); g.translate(x, y + M * .03); g.globalAlpha = .96 * Math.min(1, k * 1.4); g.fillStyle = '#000'; shape(); g.fill(); g.restore(); g.globalCompositeOperation = 'source-over';
  }
  const COLORS = ['#ff6a1f', '#2f6bff', '#ffffff', '#ff8a3c', '#4d8dff', '#ffd27a'];
  function burst(x, y) { const c = COLORS[Math.random() * COLORS.length | 0], c2 = COLORS[Math.random() * COLORS.length | 0], n = calm ? 50 : 150, p = M * (1.7 + Math.random() * 1.1), ring = Math.random() < .22; flashes.push({ x, y, t: .5, c, r: p * .9 }); for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, v = (ring ? 1 : Math.sqrt(Math.random())) * p; sparks.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, t: 1.5 + Math.random() * .7, c: Math.random() < .75 ? c : c2 }); } noise('boom'); }
  function drawFire(dt) {
    if (left > 0 && (left -= dt) >= 0 && (next -= dt) < 0) { next = left < 2.4 ? .16 : .28 + Math.random() * .42; const t = .7 + Math.random() * .25; rockets.push({ x: M * (4.9 + Math.random() * 7.2), y: M * 7.2, vy: -M * (2.6 + Math.random() * 1.5) / t, t }); }
    g.globalCompositeOperation = 'lighter'; flashes = flashes.filter((f) => { f.t -= dt; const q = g.createRadialGradient(f.x, f.y, 0, f.x, f.y, f.r); q.addColorStop(0, f.c + Math.round(Math.max(0, f.t) * 230).toString(16).padStart(2, '0')); q.addColorStop(1, f.c + '00'); g.fillStyle = q; g.fillRect(f.x - f.r, f.y - f.r, f.r * 2, f.r * 2); return f.t > 0; });
    rockets = rockets.filter((r) => { r.y += r.vy * dt; r.t -= dt; g.fillStyle = '#ffd9a0'; g.fillRect(r.x - 1.5, r.y, 3, 12); if (r.t < 0) burst(r.x, r.y); return r.t >= 0; });
    sparks = sparks.filter((p) => { p.t -= dt; const px = p.x, py = p.y; p.x += p.vx * dt; p.y += p.vy * dt; p.vx *= 1 - 1.5 * dt; p.vy = p.vy * (1 - 1.5 * dt) + M * .55 * dt; g.globalAlpha = Math.max(0, Math.min(1, p.t * 1.1)); g.strokeStyle = p.c; g.lineWidth = 3.4; g.beginPath(); g.moveTo(px - p.vx * .075, py - p.vy * .075); g.lineTo(p.x, p.y); g.stroke(); return p.t > 0; }); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
  }
  return {
    get busy() { return busy; },
    signal(sec = 15) { goal = 1; off = sec; busy = true; }, fireworks(sec = 9) { left = sec; next = .1; busy = true; },
    tick(now, dt) {
      if (!busy) return;
      if (goal && (off -= dt) < 0) goal = 0; signal += (goal - signal) * Math.min(1, dt * (goal ? 2.2 : 1.6)); g.clearRect(0, 0, W, H); if (signal > .01) drawSignal(now); if (left > 0 || rockets.length || sparks.length) drawFire(dt);
      busy = goal > 0 || signal > .01 || left > 0 || rockets.length > 0 || sparks.length > 0; if (!busy) g.clearRect(0, 0, W, H); layer.mesh.visible = busy; layer.changed();
    },
  };
}

/* ---------- paint on the wall ---------- */
export function createPaint(layer, { noise }) {
  const { g, canvas } = layer, KEY = 'loft-tag'; let color = '#b6f03c', size = 26, last = null, undo = [], drips = [], hiss = 0, dirty = false;
  const keep = () => { if (!dirty) { try { localStorage.removeItem(KEY); } catch { /* private window */ } return; } try { localStorage.setItem(KEY, canvas.toDataURL('image/webp', .8)); } catch { /* too big or private: it lasts for this visit */ } };
  { let old = null; try { old = localStorage.getItem(KEY); } catch { /* private window */ } if (old) { const i = new Image(); i.onload = () => { g.drawImage(i, 0, 0); dirty = true; layer.mesh.visible = true; layer.changed(); }; i.src = old; } }
  function puff(x, y) {
    const q = g.createRadialGradient(x, y, 0, x, y, size); q.addColorStop(0, color); q.addColorStop(.72, color + 'e6'); q.addColorStop(1, color + '00'); g.globalAlpha = .62; g.fillStyle = q; g.fillRect(x - size, y - size, size * 2, size * 2); g.globalAlpha = .55; g.fillStyle = color;
    for (let i = 0; i < 7; i++) { const a = Math.random() * 6.283, r = size * (.8 + Math.random() * .75); g.fillRect(x + Math.cos(a) * r, y + Math.sin(a) * r, 1.6, 1.6); } g.globalAlpha = 1; if (Math.random() < .012) drips.push({ x: x + (Math.random() - .5) * size * .6, y, left: 24 + Math.random() * 90, w: 2 + Math.random() * 2.4, c: color });
  }
  return {
    set color(c) { color = c; }, set size(v) { size = v; },
    down(x, y) { undo.push(g.getImageData(0, 0, canvas.width, canvas.height)); if (undo.length > 8) undo.shift(); last = [x, y]; puff(x, y); dirty = true; layer.mesh.visible = true; layer.changed(); },
    to(x, y) { if (!last) return; const d = Math.hypot(x - last[0], y - last[1]), n = Math.max(1, Math.round(d / (size * .22))); for (let i = 1; i <= n; i++) puff(last[0] + (x - last[0]) * i / n, last[1] + (y - last[1]) * i / n); last = [x, y]; layer.changed(); if (performance.now() > hiss) { hiss = performance.now() + 85; noise('spray'); } },
    up() { last = null; keep(); }, undo() { const i = undo.pop(); if (i) { g.putImageData(i, 0, 0); drips = []; layer.changed(); keep(); } }, clear() { undo.push(g.getImageData(0, 0, canvas.width, canvas.height)); g.clearRect(0, 0, canvas.width, canvas.height); drips = []; dirty = false; layer.changed(); keep(); },
    tick(dt) { if (!drips.length) return; drips = drips.filter((d) => { const n = Math.min(d.left, 62 * dt); g.fillStyle = d.c; g.globalAlpha = .9; g.fillRect(d.x - d.w / 2, d.y, d.w, n + 1); if (d.left - n <= 0) { g.beginPath(); g.arc(d.x, d.y + n, d.w * .8, 0, 7); g.fill(); } g.globalAlpha = 1; d.y += n; d.left -= n; return d.left > 0; }); layer.changed(); if (!drips.length && !last) keep(); },
  };
}
