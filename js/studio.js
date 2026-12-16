// You stand in the middle of a 360° picture and spin around.
// The live screen sits on top of it.
import * as THREE from 'three';
import { CABINET, SCREENS, SECRETS, roomPicture } from './content.js';
import { GAME_SIZE, createGame } from './arcade.js';

const EYE = new THREE.Vector3(0, 1.65, 0);
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

export async function createLoft({ canvas, pins, list, time, sound, onPick, onMove }) {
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
     One picture all the way around you. You only turn, never move, so every line
     stays straight. The extra pictures are the light the TV, neon and shelf throw. */
  const big = !small && gl.capabilities.maxTextureSize >= 8192;
  const raw = async (src) => { const t = await loader.loadAsync(src); t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; return t; };
  const room = (id) => raw(roomPicture(id, !big));
  const [first, glowTv, glowNeon, glowDj] = await Promise.all([room(time), raw('img/room/loft-glow-tv.webp'), raw('img/room/loft-glow-neon.webp'), raw('img/room/loft-glow-dj.webp')]);

  const look = {
    a: { value: first }, b: { value: first }, fade: { value: 0 }, tvMap: { value: glowTv }, neonMap: { value: glowNeon }, djMap: { value: glowDj }, dj: { value: 1 }, tv: { value: new THREE.Vector3(1, 1, 1) }, neon: { value: 1 },
  };
  const walls = new THREE.Mesh(new THREE.SphereGeometry(40, 48, 32), new THREE.ShaderMaterial({
    uniforms: look, side: THREE.BackSide, depthWrite: false, depthTest: false,
    vertexShader: 'varying vec3 w; void main(){ w = position + cameraPosition; gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }',
    fragmentShader: `
      uniform sampler2D a, b, tvMap, neonMap, djMap; uniform float fade, neon, dj; uniform vec3 tv; varying vec3 w;
      void main(){
        vec3 d = normalize(w - cameraPosition); vec2 uv = vec2(.5 + atan(d.x, -d.z) / 6.2831853, .5 + asin(clamp(d.y, -1., 1.)) / 3.14159265);
        vec3 c = mix(textureLod(a, uv, 0.).rgb, textureLod(b, uv, 0.).rgb, fade);
        c += textureLod(tvMap, uv, 0.).rgb * (tv - 1.) + textureLod(neonMap, uv, 0.).rgb * (neon - 1.) + textureLod(djMap, uv, 0.).rgb * (dj - 1.);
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
    look.dj.value += ((sound.playing ? .45 + 1.7 * sound.beat(now) : hot === 'deck' ? 1.5 : 0) - look.dj.value) * Math.min(1, dt * (sound.playing ? 22 : 7)); // the shelf is dark until you find it, then keeps time with the record
    // the DeadMaus neon hums, and once in a while it stutters
    if (now > blink + .5) blink = now + 9 + Math.random() * 14;
    const t = now - blink, stutter = t > 0 && (t < .07 || (t > .3 && t < .36)) ? .35 : 1;
    neonAt += (stutter - neonAt) * Math.min(1, dt * 30); look.neon.value = neonAt * (.94 + .10 * Math.sin(now * 1.7) + .03 * Math.sin(now * 13.7));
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
        if (now > next) { next = now + .1; g.drawImage(v, 0, 0, 6, 4); const p = g.getImageData(0, 0, 6, 4).data, c = [0, 0, 0]; for (let i = 0; i < p.length; i++) if (i % 4 < 3) c[i % 4] += p[i]; want.set(...c.map((q) => .05 + q / 24 / 255 * 2.6)); }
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

  // the arcade cabinet runs its demo
  {
    const c = Object.assign(document.createElement('canvas'), { width: 456, height: Math.round(456 * GAME_SIZE[1] / GAME_SIZE[0]) }), game = createGame(c, { demo: true });
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; const geo = new THREE.BufferGeometry(), mid = new THREE.Vector3(); CABINET.forEach((p) => mid.add(new THREE.Vector3(...p).multiplyScalar(.25)));
    geo.setAttribute('position', new THREE.Float32BufferAttribute(CABINET.flat(), 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute([0, 1, 1, 1, 1, 0, 0, 0], 2)); geo.setIndex([0, 3, 1, 1, 3, 2]);
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: t, color: '#e6e6e6', side: THREE.DoubleSide, depthTest: false })); scene.add(m); const way = mid.clone().sub(EYE).normalize(), look1 = new THREE.Vector3(); let owed = 0; game.draw();
    ticks.push((now, dt) => { if (calm || cam.getWorldDirection(look1).dot(way) < .35) return; game.step(dt); if ((owed += dt) > 1 / 31) { owed = 0; game.draw(); t.needsUpdate = true; } });
  }

  /* ---------- hidden things to click ---------- */
  let hot = null;
  const boxes = SECRETS.map((q) => ({ q, box: new THREE.Box3(new THREE.Vector3(...q.box[0]), new THREE.Vector3(...q.box[1])) })), ray = new THREE.Raycaster(), hit = new THREE.Vector3();
  const under = (e) => { ray.setFromCamera(new THREE.Vector2(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2), cam); return boxes.find(({ box }) => ray.ray.intersectBox(box, hit))?.q || null; };
  const warm = (id) => { hot = id; canvas.classList.toggle('found', !!id); };

  /* ---------- looking around ---------- */
  let yaw = 0, pitch = -.02, vy = 0, vp = 0;
  let tween = null, live = false, paused = false, raf = 0, last = 0, drag = null;
  let wide = 0; // extra view while you look in from the alley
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
  const marks = [...list, ...SECRETS.map((q) => ({ ...q, secret: true }))].map((s) => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = s.secret ? 'pin secret' : 'pin'; b.innerHTML = '<span></span>'; b.firstChild.textContent = s.label;
    b.onclick = () => onPick(s, b);
    b.onfocus = () => { if (b.matches(':focus-visible')) { glide({ ...aim(s.at) }, 700); if (s.secret) warm(s.id); } };
    if (s.secret) b.onblur = () => warm(null);
    pins.append(b);
    return { b, s, p: new THREE.Vector3(...s.at) };
  });
  const v = new THREE.Vector3();
  function place() {
    const w = innerWidth, h = innerHeight;
    for (const m of marks) {
      v.copy(m.p).project(cam);
      const off = v.z > 1 || Math.abs(v.x) > 1.25 || Math.abs(v.y) > 1.2;
      // Keyboard users can still tab to a pin that is out of view.
      m.b.style.opacity = off ? 0 : '';
      m.b.style.pointerEvents = off || m.s.secret ? 'none' : '';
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
    cam.rotation.set(pitch, yaw, 0); 
    cam.fov = fov() + wide; cam.updateProjectionMatrix();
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
  canvas.addEventListener('pointermove', (e) => {
    if (live && !drag && e.pointerType === 'mouse') warm(under(e)?.id || null);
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
    if (!d.moved) { vy = vp = 0; const q = e.type === 'pointerup' && under(e); if (q) { warm(q.id); onPick(q, marks.find((m) => m.s.id === q.id).b); if (e.pointerType !== 'mouse') setTimeout(() => warm(null), 900); } }
  };
  canvas.addEventListener('pointerup', drop); canvas.addEventListener('pointercancel', drop);
  canvas.addEventListener('pointerleave', () => warm(null));
  canvas.addEventListener('wheel', (e) => e.preventDefault(), { passive: false }); // you stand still and spin
  canvas.addEventListener('keydown', (e) => {
    const s = { ArrowLeft: [.4, 0], ArrowRight: [-.4, 0], ArrowUp: [0, .2], ArrowDown: [0, -.2] }[e.key];
    if (!s || !live) return;
    e.preventDefault(); onMove(); glide({ yaw: yaw + s[0], pitch: clampPitch(pitch + s[1]) }, 450);
  });

  run();
  const tv = (on, early) => clips.forEach((v) => (on && (live || early) ? v.play().catch(() => {}) : v.pause()));
  return {
        // seen through the open door the room is far away; it comes closer as you walk in
    peek(far) { wide = far; yaw = 0; pitch = -.02; tv(true, true); },
    start() { live = true; tv(true); canvas.focus({ preventScroll: true }); },
    pause(on) { paused = on; tv(!on); on ? halt() : run(); },
    setTime,
  };
}
