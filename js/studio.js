// You stand in the middle of a 360° picture and look around.
// Live screens and floating dust sit on top of it.
import * as THREE from 'three';
import { SCREENS, roomPicture } from './content.js';

const EYE = new THREE.Vector3(0, 1.65, 0);
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

export async function createStudio({ canvas, pins, stops, time, onPick, onMove }) {
  const small = matchMedia('(max-width: 700px), (pointer: coarse)').matches;
  const gl = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  gl.setPixelRatio(Math.min(devicePixelRatio, small ? 1.75 : 2));
  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#05060a');
  const cam = new THREE.PerspectiveCamera(70, 1, .05, 60);
  cam.position.copy(EYE); cam.rotation.order = 'YXZ';

  const loader = new THREE.TextureLoader();
  const load = async (src) => { const t = await loader.loadAsync(src); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const ticks = [];

  const big = !small && gl.capabilities.maxTextureSize >= 8192;
  const room = async (id) => { const t = await load(roomPicture(id, !big)); t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; return t; };
  const ball = (map, order) => {
    const m = new THREE.Mesh(new THREE.SphereGeometry(20, 96, 64), new THREE.MeshBasicMaterial({ map, transparent: order > 0, opacity: order ? 0 : 1, depthWrite: false }));
    m.geometry.scale(-1, 1, 1); m.rotation.y = -Math.PI / 2; m.position.copy(EYE); m.renderOrder = order - 10; scene.add(m); return m;
  };
  const now_ = ball(await room(time), 0), next_ = ball(now_.material.map, 1);
  next_.visible = false;
  let fade = null, wanted = time;
  async function setTime(id) {
    if (id === wanted) return;
    wanted = id;
    const map = await room(id);
    if (wanted !== id) { map.dispose(); return; } // they already clicked another one
    if (fade) finish();
    next_.material.map = map; next_.material.opacity = 0; next_.visible = true; fade = { t: 0 };
  }
  function finish() { now_.material.map.dispose(); now_.material.map = next_.material.map; next_.visible = false; fade = null; }
  ticks.push((now, dt) => {
    if (!fade) return;
    fade.t += dt / (calm ? .01 : 1.6);
    if (fade.t >= 1) finish(); else next_.material.opacity = fade.t * fade.t * (3 - 2 * fade.t);
  });

  // screens that change pictures
  for (const s of SCREENS) {
    const maps = await Promise.all(s.images.map(load));
    const [cx, cy, cw, ch] = s.crop || [0, 0, 1, 1];
    for (const m of maps) { m.offset.set(cx, cy); m.repeat.set(cw, ch); }
    const mesh = () => { const m = new THREE.Mesh(new THREE.PlaneGeometry(...s.size), new THREE.MeshBasicMaterial({ map: maps[0], color: '#d2d2d2', transparent: true })); m.position.set(...s.at); m.rotation.set((s.tilt || 0) * Math.PI / 180, s.turn * Math.PI / 180, 0, 'YXZ'); scene.add(m); return m; };
    const under = mesh(), over = mesh(); over.renderOrder = 1; let i = 0, since = 0;
    over.material.opacity = 0;
    ticks.push((now, dt) => {
      since += dt;
      if (since > s.seconds) { since = 0; under.material.map = maps[i]; i = (i + 1) % maps.length; over.material.map = maps[i]; }
      over.material.opacity = i || since > 0 ? Math.min(1, since / .6) : 0;
    });
  }

  // dust drifting through the light
  if (!calm) {
    const n = small ? 90 : 170, pos = new Float32Array(n * 3), geo = new THREE.BufferGeometry();
    for (let i = 0; i < n; i++) { const a = Math.random() * 6.28, r = 1.2 + Math.random() * 3.4; pos.set([Math.cos(a) * r, .3 + Math.random() * 3.2, Math.sin(a) * r], i * 3); }
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const c = document.createElement('canvas'); c.width = c.height = 32; const g = c.getContext('2d'), d = g.createRadialGradient(16, 16, 0, 16, 16, 16); d.addColorStop(0, '#fff'); d.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = d; g.fillRect(0, 0, 32, 32);
    scene.add(new THREE.Points(geo, new THREE.PointsMaterial({ size: .016, map: new THREE.CanvasTexture(c), color: '#ffd9b0', transparent: true, opacity: .5, blending: THREE.AdditiveBlending, depthWrite: false })));
    ticks.push((now, dt) => { for (let i = 0; i < n; i++) { pos[i * 3] += Math.sin(now * .2 + i) * .02 * dt; pos[i * 3 + 1] += (.012 + (i % 5) * .004) * dt; if (pos[i * 3 + 1] > 3.6) pos[i * 3 + 1] = .3; } geo.attributes.position.needsUpdate = true; });
  }

  /* ---------- looking around ---------- */
  let yaw = 0, pitch = -.02, vy = 0, vp = 0, zoom = 1, shift = 0;
  let tween = null, live = false, paused = false, open = false, raf = 0, last = 0, drag = null;
  const base = () => (innerWidth / innerHeight < .8 ? 82 : 68);
  const clampPitch = (v) => Math.max(-.75, Math.min(.75, v));
  const aim = (at) => { const d = new THREE.Vector3(...at).sub(EYE); return { yaw: Math.atan2(-d.x, -d.z), pitch: Math.atan2(d.y, Math.hypot(d.x, d.z)) }; };
  const ease = (t) => 1 - Math.pow(1 - t, 4);
  function glide(to, ms) {
    vy = vp = 0;
    if (to.yaw !== undefined) to.yaw = yaw + Math.atan2(Math.sin(to.yaw - yaw), Math.cos(to.yaw - yaw)); // shortest way round
    const from = { yaw, pitch, zoom, shift };
    tween = { from, to: { ...from, ...to }, t0: performance.now(), ms: calm ? 1 : ms };
  }

  /* ---------- pins ---------- */
  const marks = stops.map((s) => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = s.personal ? 'pin personal' : 'pin'; b.textContent = s.label;
    b.onclick = () => onPick(s);
    b.onfocus = () => { if (b.matches(':focus-visible') && !open) glide({ ...aim(s.at) }, 700); };
    pins.append(b);
    return { b, p: new THREE.Vector3(...(s.pin || s.at)) };
  });
  const v = new THREE.Vector3();
  function place() {
    const w = innerWidth, h = innerHeight;
    for (const m of marks) {
      v.copy(m.p).project(cam);
      const off = v.z > 1 || Math.abs(v.x) > 1.25 || Math.abs(v.y) > 1.2;
      // Keyboard users can still tab to a pin that is out of view.
      m.b.style.opacity = off ? 0 : '';
      m.b.style.pointerEvents = off ? 'none' : '';
      if (!off) m.b.style.transform = `translate(${(v.x + 1) / 2 * w}px,${(1 - v.y) / 2 * h}px) translate(-50%,-50%)`;
    }
  }

  function resize() {
    gl.setSize(innerWidth, innerHeight, false);
    cam.aspect = innerWidth / innerHeight;
  }
  addEventListener('resize', resize); resize();

  function frame(now) {
    raf = requestAnimationFrame(frame);
    const dt = Math.min(.05, (now - last) / 1000 || 0); last = now;
    if (tween) {
      const k = Math.min(1, (now - tween.t0) / tween.ms), e = ease(Math.max(0, k)), { from: a, to: z } = tween;
      yaw = a.yaw + (z.yaw - a.yaw) * e; pitch = a.pitch + (z.pitch - a.pitch) * e; zoom = a.zoom + (z.zoom - a.zoom) * e; shift = a.shift + (z.shift - a.shift) * e;
      if (k >= 1) tween = null;
    } else if (!drag) {
      const damp = Math.exp(-4.5 * dt); yaw += vy * dt; pitch = clampPitch(pitch + vp * dt); vy *= damp; vp *= damp;
    }
    cam.rotation.set(pitch, yaw, 0);
    cam.fov = base() * zoom;
    const w = innerWidth, h = innerHeight, side = w > 700;
    cam.setViewOffset(w, h, side ? shift * 230 : 0, side ? 0 : shift * h * .31, w, h); // keep the subject clear of the panel
    for (const t of ticks) t(now / 1000, dt);
    cam.updateMatrixWorld();
    gl.render(scene, cam);
    place();
  }
  const run = () => { if (!raf && !paused && !document.hidden) { last = performance.now(); raf = requestAnimationFrame(frame); } };
  const halt = () => { cancelAnimationFrame(raf); raf = 0; };
  document.addEventListener('visibilitychange', () => (document.hidden ? halt() : run()));

  /* ---------- input ---------- */
  // Clicking the picture picks the stop you clicked closest to.
  const dir = new THREE.Vector3(), to = new THREE.Vector3();
  function under(e) {
    dir.set(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2, .5).unproject(cam).sub(cam.position).normalize();
    let best = null, gap = .2; // radians
    for (const s of stops) { const g = dir.angleTo(to.set(...s.at).sub(EYE)); if (g < gap) { gap = g; best = s; } }
    return best;
  }
  canvas.addEventListener('pointerdown', (e) => {
    if (!live || open || drag) return;
    tween = null; vy = vp = 0; canvas.setPointerCapture(e.pointerId);
    drag = { id: e.pointerId, x: e.clientX, y: e.clientY, sx: e.clientX, sy: e.clientY, t: e.timeStamp, moved: false };
  });
  canvas.addEventListener('pointermove', (e) => {
    if (!live || open) return;
    if (!drag) { if (e.pointerType === 'mouse') canvas.classList.toggle('over', !!under(e)); return; }
    if (e.pointerId !== drag.id) return;
    const k = cam.fov * Math.PI / 180 / innerHeight, dx = (e.clientX - drag.x) * k, dy = (e.clientY - drag.y) * k, dt = Math.max(8, e.timeStamp - drag.t) / 1000;
    if (Math.hypot(e.clientX - drag.sx, e.clientY - drag.sy) > 6) { drag.moved = true; canvas.classList.add('dragging'); onMove(); }
    yaw += dx; pitch = clampPitch(pitch + dy); vy = dx / dt; vp = dy / dt;
    Object.assign(drag, { x: e.clientX, y: e.clientY, t: e.timeStamp });
  });
  const drop = (e) => {
    if (!drag || e.pointerId !== drag.id) return;
    const d = drag; drag = null; canvas.classList.remove('dragging');
    if (e.timeStamp - d.t > 90 || calm) vy = vp = 0;
    vy = Math.max(-4, Math.min(4, vy)); vp = Math.max(-2, Math.min(2, vp));
    if (!d.moved && e.type === 'pointerup') { vy = vp = 0; const s = under(e); if (s) onPick(s); }
  };
  canvas.addEventListener('pointerup', drop); canvas.addEventListener('pointercancel', drop);
  canvas.addEventListener('wheel', (e) => { e.preventDefault(); if (live && !open) { tween = null; zoom = Math.max(.5, Math.min(1.1, zoom * Math.exp(e.deltaY * .001))); } }, { passive: false });
  canvas.addEventListener('keydown', (e) => {
    const s = { ArrowLeft: [.4, 0], ArrowRight: [-.4, 0], ArrowUp: [0, .2], ArrowDown: [0, -.2] }[e.key];
    if (!s || !live || open) return;
    e.preventDefault(); onMove(); glide({ yaw: yaw + s[0], pitch: clampPitch(pitch + s[1]) }, 450);
  });

  run();
  return {
    start() { live = true; zoom = 1; if (!calm) { yaw = .55; glide({ yaw: 0, pitch: -.02 }, 2600); } canvas.focus({ preventScroll: true }); },
    focus(s) { open = true; vy = vp = 0; glide({ ...aim(s.at), zoom: s.zoom / 68, shift: 1 }, 1100); },
    release() { open = false; glide({ zoom: 1, shift: 0 }, 900); },
    pause(on) { paused = on; on ? halt() : run(); },
    setTime,
    look(y, p = 0) { tween = null; yaw = y; pitch = p; }, // for testing
  };
}
