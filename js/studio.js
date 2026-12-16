// You stand in the middle of a 360° picture and spin around.
// Live screens and floating dust sit on top of it.
import * as THREE from 'three';
import { SCREENS, GLINTS, roomPicture } from './content.js';

const EYE = new THREE.Vector3(0, 1.65, 0);
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

export async function createLoft({ canvas, pins, list, time, onPick, onMove }) {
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

  /* ---------- the room itself ----------
     The picture is wrapped around a shell shaped like the real room (from its
     distances), so near things shift more than far things when your head moves. */
  const big = !small && gl.capabilities.maxTextureSize >= 8192;
  const raw = async (src) => { const t = await loader.loadAsync(src); t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; return t; };
  const room = (id) => raw(roomPicture(id, !big));
  const [first, far, glowTv, glowNeon] = await Promise.all([room(time), raw('img/room/loft-depth.webp'), raw('img/room/loft-glow-tv.webp'), raw('img/room/loft-glow-neon.webp')]);

  function shell() {
    const { width: w, height: h } = far.image, c = Object.assign(document.createElement('canvas'), { width: w, height: h }), g = c.getContext('2d', { willReadFrequently: true });
    g.drawImage(far.image, 0, 0); const px = g.getImageData(0, 0, w, h).data;
    const U = small ? 512 : 1024, V = U / 2, pos = new Float32Array((U + 1) * (V + 1) * 3), idx = [];
    for (let j = 0, n = 0; j <= V; j++) for (let i = 0; i <= U; i++, n += 3) {
      const lon = (i / U - .5) * Math.PI * 2, lat = (.5 - j / V) * Math.PI, q = px[(Math.min(h - 1, Math.round(j / V * h)) * w + Math.round(i / U * w) % w) * 4] / 255;
      const d = Math.min(30, 1 / Math.max(.033, q * q * 2));
      pos[n] = EYE.x + Math.cos(lat) * Math.sin(lon) * d; pos[n + 1] = EYE.y + Math.sin(lat) * d; pos[n + 2] = EYE.z - Math.cos(lat) * Math.cos(lon) * d;
      if (i < U && j < V) { const k = j * (U + 1) + i; idx.push(k, k + 1, k + U + 1, k + 1, k + U + 2, k + U + 1); }
    }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setIndex(idx); return geo;
  }
  const look = {
    a: { value: first }, b: { value: first }, fade: { value: 0 }, tvMap: { value: glowTv }, neonMap: { value: glowNeon }, tv: { value: new THREE.Vector3(1, 1, 1) }, neon: { value: 1 },
    eye: { value: EYE }, spots: { value: GLINTS.map((q) => new THREE.Vector3(...q.at)) }, tints: { value: GLINTS.map((q) => new THREE.Vector3(...q.color)) },
  };
  const walls = new THREE.Mesh(shell(), new THREE.ShaderMaterial({
    uniforms: look, side: THREE.DoubleSide,
    vertexShader: 'varying vec3 w; void main(){ w = position; gl_Position = projectionMatrix * viewMatrix * vec4(position, 1.); }',
    fragmentShader: `
      uniform sampler2D a, b, tvMap, neonMap; uniform float fade, neon; uniform vec3 tv, eye, spots[${GLINTS.length}], tints[${GLINTS.length}]; varying vec3 w;
      float shine(vec3 from, vec3 spot){ vec3 v = normalize(w - from); v.y = -v.y; return pow(max(dot(v, normalize(spot - w)), 0.), 70.); }
      void main(){
        vec3 d = normalize(w - eye); vec2 uv = vec2(.5 + atan(d.x, -d.z) / 6.2831853, .5 + asin(clamp(d.y, -1., 1.)) / 3.14159265);
        vec3 c = mix(texture2D(a, uv).rgb, texture2D(b, uv).rgb, fade);
        c += texture2D(tvMap, uv).rgb * (tv - 1.) + texture2D(neonMap, uv).rgb * (neon - 1.);
        if (w.y < .05) { // the floor: slide the highlights to where they belong for your new position
          vec3 g = vec3(0.); for (int i = 0; i < ${GLINTS.length}; i++) g += tints[i] * (shine(cameraPosition, spots[i]) - shine(eye, spots[i]));
          c += g * (.10 + 1.4 * dot(c, vec3(.333)));
        }
        gl_FragColor = vec4(max(c, 0.), 1.);
      }`,
  }));
  walls.frustumCulled = false; walls.renderOrder = -10; scene.add(walls);

  let fading = false, wanted = time;
  async function setTime(id) {
    if (id === wanted) return;
    wanted = id;
    const map = await room(id);
    if (wanted !== id) { map.dispose(); return; }
    if (fading) finish();
    look.b.value = map; look.fade.value = 0; fading = true;
  }
  function finish() { const old = look.a.value; look.a.value = look.b.value; look.fade.value = 0; fading = false; old.dispose(); }
  let blink = 8, neonAt = 1;
  ticks.push((now, dt) => {
    if (fading) { look.fade.value += dt / (calm ? .01 : 2.5); if (look.fade.value >= 1) finish(); }
    if (calm) return;
    // the DeadMaus neon hums, and once in a while it stutters
    if (now > blink + .5) blink = now + 14 + Math.random() * 22;
    const t = now - blink, stutter = t > 0 && (t < .07 || (t > .3 && t < .36)) ? .35 : 1;
    neonAt += (stutter - neonAt) * Math.min(1, dt * 30); look.neon.value = neonAt * (1 + .035 * Math.sin(now * 2.1) + .015 * Math.sin(now * 13.7));
  });

  // screens that change pictures
  const clips = [];
  const place3d = (m, s) => { m.position.set(...s.at); m.rotation.set((s.tilt || 0) * Math.PI / 180, s.turn * Math.PI / 180, 0, 'YXZ'); scene.add(m); return m; };
  for (const s of SCREENS) {
    if (s.video) { // plays silently once the visitor steps inside
      const v = Object.assign(document.createElement('video'), { muted: true, loop: true, playsInline: true, preload: 'auto', src: s.video });
      const t = new THREE.VideoTexture(v); t.colorSpace = THREE.SRGBColorSpace;
      const m = place3d(new THREE.Mesh(new THREE.PlaneGeometry(...s.size), new THREE.MeshBasicMaterial({ map: t, color: '#d0d0d0', depthTest: false })), s); m.visible = false;
      v.addEventListener('playing', () => { m.visible = true; }, { once: true });
      const tiny = Object.assign(document.createElement('canvas'), { width: 6, height: 4 }), g = tiny.getContext('2d', { willReadFrequently: true }), want = new THREE.Vector3(1, 1, 1); let next = 0;
      ticks.push((now, dt) => {
        if (calm || v.paused || v.readyState < 2) return;
        if (now > next) { next = now + .1; g.drawImage(v, 0, 0, 6, 4); const p = g.getImageData(0, 0, 6, 4).data, c = [0, 0, 0]; for (let i = 0; i < p.length; i++) if (i % 4 < 3) c[i % 4] += p[i]; want.set(...c.map((q) => .12 + q / 24 / 255 * 2.1)); }
        look.tv.value.lerp(want, Math.min(1, dt * 7));
      });
      clips.push(v); continue;
    }
    const maps = await Promise.all(s.images.map(load));
    const [cx, cy, cw, ch] = s.crop || [0, 0, 1, 1];
    for (const m of maps) { m.offset.set(cx, cy); m.repeat.set(cw, ch); }
    const mesh = () => place3d(new THREE.Mesh(new THREE.PlaneGeometry(...s.size), new THREE.MeshBasicMaterial({ map: maps[0], color: '#cfcfcf', transparent: true, depthTest: false })), s);
    const under = mesh(), over = mesh(); over.renderOrder = 1; let i = 0, since = 0;
    over.material.opacity = 0;
    ticks.push((now, dt) => {
      since += dt;
      if (since > s.seconds) { since = 0; under.material.map = maps[i]; i = (i + 1) % maps.length; over.material.map = maps[i]; }
      over.material.opacity = i || since > 0 ? Math.min(1, since / .6) : 0;
    });
  }

  // dust at many depths, catching the light as it turns
  if (!calm) {
    const n = small ? 140 : 340, pos = new Float32Array(n * 3), kind = new Float32Array(n * 2), geo = new THREE.BufferGeometry();
    for (let i = 0; i < n; i++) { const a = Math.random() * 6.28, r = .55 + 2.5 * Math.sqrt(Math.random()); pos.set([Math.cos(a) * r, .2 + Math.random() * 2.7, Math.sin(a) * r], i * 3); kind.set([Math.random() * 6.28, .5 + Math.random()], i * 2); }
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('kind', new THREE.BufferAttribute(kind, 2));
    const clock = { value: 0 }, size = { value: 1 };
    const dust = new THREE.Points(geo, new THREE.ShaderMaterial({
      uniforms: { clock, size }, transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending,
      vertexShader: 'attribute vec2 kind; uniform float clock, size; varying float k; void main(){ vec3 p = position; p.x += .10 * sin(clock * .17 + kind.x * 3.); p.z += .10 * cos(clock * .13 + kind.x * 5.); p.y = .2 + mod(p.y + clock * .012 * kind.y, 2.7); vec4 m = viewMatrix * vec4(p, 1.); gl_Position = projectionMatrix * m; gl_PointSize = clamp(size * kind.y * .0042 / -m.z, 1., 9.); k = (.35 + .65 * pow(.5 + .5 * sin(clock * .7 * kind.y + kind.x), 3.)) * smoothstep(.2, .6, -m.z) * smoothstep(2.9, 2.5, p.y); }',
      fragmentShader: 'varying float k; void main(){ float d = length(gl_PointCoord - .5) * 2.; gl_FragColor = vec4(1., .86, .68, 1.) * (1. - smoothstep(.1, 1., d)) * k * .42; }',
    }));
    dust.frustumCulled = false; dust.renderOrder = 5; scene.add(dust);
    ticks.push((now) => { clock.value = now; size.value = canvas.height / Math.tan(cam.fov * Math.PI / 360); });
  }

  /* ---------- looking around ---------- */
  let yaw = 0, pitch = -.02, vy = 0, vp = 0;
  let tween = null, live = false, paused = false, raf = 0, last = 0, drag = null;
  // Your head: leans toward the pointer, and drifts a little when you're still.
  const lean = new THREE.Vector2(), want = new THREE.Vector2(), side = new THREE.Vector3();
  const sway = (now, dt) => {
    if (calm) return;
    lean.lerp(want, 1 - Math.exp(-3.2 * dt));
    const x = lean.x * .075 + Math.sin(now * .31) * (small ? .030 : .010) - Math.max(-.03, Math.min(.03, vy * .012)), y = lean.y * .04 + Math.sin(now * .23 + 1) * (small ? .014 : .006);
    side.set(Math.cos(yaw), 0, -Math.sin(yaw)); cam.position.copy(EYE).addScaledVector(side, x); cam.position.y += y;
  };
  const fov = () => (innerWidth / innerHeight < .8 ? 78 : 66);
  const clampPitch = (v) => Math.max(-.55, Math.min(.5, v));
  const aim = (at) => { const d = new THREE.Vector3(...at).sub(EYE); return { yaw: Math.atan2(-d.x, -d.z), pitch: Math.atan2(d.y, Math.hypot(d.x, d.z)) }; };
  const ease = (t) => 1 - Math.pow(1 - t, 4);
  function glide(to, ms) {
    vy = vp = 0;
    if (to.yaw !== undefined) to.yaw = yaw + Math.atan2(Math.sin(to.yaw - yaw), Math.cos(to.yaw - yaw)); // shortest way round
    const from = { yaw, pitch };
    tween = { from, to: { ...from, ...to }, t0: performance.now(), ms: calm ? 1 : ms };
  }

  /* ---------- pins ---------- */
  const marks = list.map((s) => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'pin'; b.innerHTML = '<span></span>'; b.firstChild.textContent = s.label;
    b.onclick = () => onPick(s, b);
    b.onfocus = () => { if (b.matches(':focus-visible')) glide({ ...aim(s.at) }, 700); };
    pins.append(b);
    return { b, p: new THREE.Vector3(...s.at) };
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
      yaw = a.yaw + (z.yaw - a.yaw) * e; pitch = a.pitch + (z.pitch - a.pitch) * e;
      if (k >= 1) tween = null;
    } else if (!drag) {
      const damp = Math.exp(-4.5 * dt); yaw += vy * dt; pitch = clampPitch(pitch + vp * dt); vy *= damp; vp *= damp;
    }
    cam.rotation.set(pitch, yaw, 0); sway(now / 1000, dt);
    cam.fov = fov(); cam.updateProjectionMatrix();
    for (const t of ticks) t(now / 1000, dt);
    cam.updateMatrixWorld();
    gl.render(scene, cam);
    place();
  }
  const run = () => { if (!raf && !paused && !document.hidden) { last = performance.now(); raf = requestAnimationFrame(frame); } };
  const halt = () => { cancelAnimationFrame(raf); raf = 0; };
  document.addEventListener('visibilitychange', () => (document.hidden ? halt() : run()));

  /* ---------- input ---------- */
  canvas.addEventListener('pointerdown', (e) => {
    if (!live || drag) return;
    tween = null; vy = vp = 0; canvas.setPointerCapture(e.pointerId);
    drag = { id: e.pointerId, x: e.clientX, y: e.clientY, sx: e.clientX, sy: e.clientY, t: e.timeStamp, moved: false };
  });
  addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') want.set(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2); });
  canvas.addEventListener('pointermove', (e) => {
    if (!live || !drag) return;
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
    if (!d.moved) vy = vp = 0;
  };
  canvas.addEventListener('pointerup', drop); canvas.addEventListener('pointercancel', drop);
  canvas.addEventListener('wheel', (e) => e.preventDefault(), { passive: false }); // you stand still and spin
  canvas.addEventListener('keydown', (e) => {
    const s = { ArrowLeft: [.4, 0], ArrowRight: [-.4, 0], ArrowUp: [0, .2], ArrowDown: [0, -.2] }[e.key];
    if (!s || !live) return;
    e.preventDefault(); onMove(); glide({ yaw: yaw + s[0], pitch: clampPitch(pitch + s[1]) }, 450);
  });

  run();
  const tv = (on) => clips.forEach((v) => (on && live ? v.play().catch(() => {}) : v.pause()));
  return {
    start() { live = true; tv(true); if (!calm) { yaw = .5; glide({ yaw: 0, pitch: -.02 }, 2600); } canvas.focus({ preventScroll: true }); },
    pause(on) { paused = on; tv(!on); on ? halt() : run(); },
    setTime,
  };
}
