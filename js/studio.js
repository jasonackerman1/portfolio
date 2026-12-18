// You stand in the middle of a 360° picture and spin around.
// The live screen sits on top of it.
import * as THREE from 'three';
import { CABINET, SCREENS, SECRETS, roomPicture } from './content.js';
import { GAME_SIZE, createGame } from './arcade.js';
import { createLayer, createPaint, createSky } from './layers.js';

const EYE = new THREE.Vector3(0, 1.65, 0);
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

export async function createLoft({ canvas, pins, list, time, sound, noise, onPick, onMove }) {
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
  const signPicture = (id) => raw(`img/room/loft-sign-${id}.webp`);
  const [first, signOff, skyMask, wallMask, glowTv, glowNeon, glowDj] = await Promise.all([room(time), signPicture(time), raw('img/room/mask-sky.webp'), raw('img/room/mask-wall.webp'), raw('img/room/loft-glow-tv.webp'), raw('img/room/loft-glow-neon.webp'), raw('img/room/loft-glow-dj.webp')]);

  const look = {
    a: { value: first }, b: { value: first }, fade: { value: 0 }, tvMap: { value: glowTv }, neonMap: { value: glowNeon }, djMap: { value: glowDj }, dj: { value: 1 }, tv: { value: new THREE.Vector3(1, 1, 1) }, neon: { value: 1 },
    offA: { value: signOff }, offB: { value: signOff }, gold: { value: 0 }, party: { value: 0 }, clock: { value: 0 }, thump: { value: 0 },
  };
  const walls = new THREE.Mesh(new THREE.SphereGeometry(40, 48, 32), new THREE.ShaderMaterial({
    uniforms: look, side: THREE.BackSide, depthWrite: false, depthTest: false,
    vertexShader: 'varying vec3 w; void main(){ w = position + cameraPosition; gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }',
    fragmentShader: `
      uniform sampler2D a, b, tvMap, neonMap, djMap, offA, offB; uniform float fade, neon, dj, gold, party, clock, thump; uniform vec3 tv; varying vec3 w;
      float hash(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5); }
      vec3 hue(float h){ return clamp(abs(fract(h + vec3(0., .667, .333)) * 6. - 3.) - 1., 0., 1.); }
      void main(){
        vec3 d = normalize(w - cameraPosition); vec2 uv = vec2(.5 + atan(d.x, -d.z) / 6.2831853, .5 + asin(clamp(d.y, -1., 1.)) / 3.14159265);
        vec3 c = mix(textureLod(a, uv, 0.).rgb, textureLod(b, uv, 0.).rgb, fade);
        // the neon's light: a sharp before-and-after near the sign, a soft map everywhere else
        vec2 q = (uv - vec2(.3599854, .5419922)) / vec2(.0599365, .0878906), e = smoothstep(vec2(0.), vec2(.12), q) * smoothstep(vec2(0.), vec2(.12), 1. - q);
        vec3 glow = textureLod(neonMap, uv, 0.).rgb; float near = e.x * e.y; if (near > 0.) glow = mix(glow, max(c - mix(textureLod(offA, q, 0.).rgb, textureLod(offB, q, 0.).rgb, fade), 0.), near);
        float g1 = max(glow.r, max(glow.g, glow.b)); vec3 tint = mix(glow, mix(vec3(1., .62, .10), vec3(1., .93, .66), smoothstep(.45, .85, g1)) * min(g1 * 1.35, 1.1), gold); tint = mix(tint, hue(clock * .16) * g1, party); c += tint * neon - glow;
        c += textureLod(tvMap, uv, 0.).rgb * (tv - 1.) + textureLod(djMap, uv, 0.).rgb * (dj - 1.);
        if (party > .001) { // a mirror ball: the room dims and colored spots drift around it
          float lum = dot(c, vec3(.3, .55, .15)); vec2 p = vec2((atan(d.x, -d.z) + clock * .22) * 5.4, asin(d.y) * 5.4 + .5); p.x += mod(floor(p.y), 2.) * .5; vec2 id = floor(p), f = fract(p) - .5; f.x *= max(.25, cos(asin(d.y)));
          float spot = smoothstep(.36, .12, length(f)) * step(.42, hash(mod(id, vec2(64.)))); vec3 col = hue(hash(id + 7.) + clock * .03);
          c = mix(c, c * .50 + c * hue(.62 + .18 * sin(clock * .35)) * .25 + spot * col * (.10 + 1.15 * lum) * (.75 + .5 * thump), party); }
        gl_FragColor = vec4(max(c, 0.), 1.);
      }`,
  }));
  walls.frustumCulled = false; walls.renderOrder = -10; scene.add(walls);

  let fading = false, wanted = time;
  // the Bat-Signal and the fireworks need a dark sky, so they borrow the night for a while
  let real = time, dark = false;
  const setTime = (id) => { real = id; if (!dark) change(id); };
  async function nightfall() { dark = true; await change('night'); while (fading) await new Promise((r) => setTimeout(r, 100)); }
  const daybreak = () => { dark = false; change(real); };
  async function change(id) {
    if (id === wanted) return;
    wanted = id;
    const map = await room(id);
    if (wanted !== id) { map.dispose(); return; }
    if (fading) finish();
    look.offB.value = await signPicture(id); if (wanted !== id) { map.dispose(); return; }
    look.b.value = map; look.fade.value = 0; fading = true;
  }
  function finish() { const old = look.a.value; look.a.value = look.b.value; look.offA.value = look.offB.value; look.fade.value = 0; fading = false; old.dispose(); }
  let blink = 8, neonAt = 1, lit = true, flipped = -9, gold = false, party = false;
  ticks.push((now, dt) => {
    if (fading) { look.fade.value += dt / (calm ? .01 : 2.5); if (look.fade.value >= 1) finish(); }
    look.clock.value = now; look.party.value += ((party ? 1 : 0) - look.party.value) * Math.min(1, dt * 1.8); look.thump.value = party && sound.playing ? sound.beat(now) : 0;
    look.gold.value += ((gold ? 1 : 0) - look.gold.value) * Math.min(1, dt * 1.2);
    if (calm) { look.neon.value = lit ? 1 : 0; return; }
    look.dj.value += ((sound.playing ? .45 + 1.7 * sound.beat(now) : hot === 'deck' ? 1.5 : 0) - look.dj.value) * Math.min(1, dt * (sound.playing ? 22 : 7)); // the shelf is dark until you find it, then keeps time with the record
    // the DeadMaus neon hums, and once in a while it stutters
    if (now > blink + .5) blink = now + 9 + Math.random() * 14;
    const t = now - blink, stutter = t > 0 && (t < .07 || (t > .3 && t < .36)) ? .35 : 1, w1 = now - flipped, want1 = lit ? (w1 < .55 ? [0, 1, .1, .8, .2][Math.min(4, w1 * 9 | 0)] : stutter) : 0; // switching on, it struggles a little
    neonAt += (want1 - neonAt) * Math.min(1, dt * 30); look.neon.value = neonAt * (.94 + .10 * Math.sin(now * 1.7) + .03 * Math.sin(now * 13.7));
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

  /* ---------- drawn into the room: the sky outside and paint on the wall ---------- */
  const sky = createSky(createLayer({ corners: [[-10.9, 7.993, 8.6], [-10.9, 7.993, -8.9], [-10.9, -3.793, -8.9], [-10.9, -3.793, 8.6]], size: small ? [1024, 690] : [1600, 1078], mask: skyMask, rect: [1474 / 8192, 1 - 2499 / 4096, 2703 / 8192, 1 - 1557 / 4096], light: true, eye: EYE, scene, order: 2 }), { noise, calm });
  const wall = createLayer({ corners: [[3.9, 3.4, 3.3], [-3.9, 3.4, 3.3], [-3.9, 0, 3.3], [3.9, 0, 3.3]], size: [1560, 680], mask: wallMask, rect: [2908 / 8192 + .5, 1 - 2704 / 4096, 5283 / 8192 + .5, 1 - 1455 / 4096], eye: EYE, scene, order: 2 }), paint = createPaint(wall, { noise }); wall.uniforms.power.value = .88;
  ticks.push((now, dt) => { sky.tick(now, dt); paint.tick(dt); });
  let spraying = false; const wallSpot = (e) => { ray.setFromCamera(new THREE.Vector2(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2), cam); const { origin: o, direction: d } = ray.ray; if (d.z < .05) return null; const k = (3.3 - o.z) / d.z; return [(3.9 - o.x - d.x * k) / 7.8 * 1560, (3.4 - o.y - d.y * k) / 3.4 * 680]; };
  async function show(what) { const borrowed = real !== 'night' || dark; if (borrowed) await nightfall(); sky[what](); const wait = setInterval(() => { if (sky.busy) return; clearInterval(wait); if (dark) daybreak(); }, 1200); }

  /* ---------- things to click: nothing is labeled, you find them by pointing ---------- */
  let hot = null; const key = (q) => q.id || q.page;
  const boxes = [...list, ...SECRETS].map((q) => ({ q, box: new THREE.Box3(new THREE.Vector3(...q.box[0]), new THREE.Vector3(...q.box[1])) })), ray = new THREE.Raycaster(), hit = new THREE.Vector3();
  const under = (e) => { ray.setFromCamera(new THREE.Vector2(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2), cam); let best = null, near = 1e9; for (const { q, box } of boxes) if (ray.ray.intersectBox(box, hit)) { const k = hit.distanceToSquared(EYE); if (k < near) { near = k; best = q; } } return best; };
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
  // One invisible button per thing, so the keyboard can reach them too; the name shows only on keyboard focus or when pointed out.
  const marks = [...list, ...SECRETS].map((s) => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'pin secret'; b.innerHTML = '<span></span>'; b.firstChild.textContent = s.label;
    b.onclick = () => onPick(s, b);
    b.onfocus = () => { if (b.matches(':focus-visible')) { glide({ ...aim(s.at) }, 700); warm(key(s)); } };
    b.onblur = () => warm(null);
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
      m.b.style.pointerEvents = 'none';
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
    if (spraying) { const p = wallSpot(e); if (p) { canvas.setPointerCapture(e.pointerId); drag = { id: e.pointerId, spray: true }; tween = null; paint.down(...p); } return; }
    tween = null; vy = vp = 0; canvas.setPointerCapture(e.pointerId);
    drag = { id: e.pointerId, x: e.clientX, y: e.clientY, sx: e.clientX, sy: e.clientY, t: e.timeStamp, moved: false };
  });
  canvas.addEventListener('pointermove', (e) => {
    if (drag?.spray) { if (e.pointerId === drag.id) for (const q of e.getCoalescedEvents?.() || [e]) { const p = wallSpot(q); if (p) paint.to(...p); } return; }
    if (live && !drag && !spraying && e.pointerType === 'mouse') { const q = under(e); warm(q ? key(q) : null); }
    if (!live || !drag) return;
    if (e.pointerId !== drag.id) return;
    const k = cam.fov * Math.PI / 180 / innerHeight, dx = (e.clientX - drag.x) * k, dy = (e.clientY - drag.y) * k, dt = Math.max(8, e.timeStamp - drag.t) / 1000;
    if (Math.hypot(e.clientX - drag.sx, e.clientY - drag.sy) > 6) { drag.moved = true; canvas.classList.add('dragging'); onMove(); }
    yaw += dx; pitch = clampPitch(pitch + dy); vy = dx / dt; vp = dy / dt;
    Object.assign(drag, { x: e.clientX, y: e.clientY, t: e.timeStamp });
  });
  const drop = (e) => {
    if (!drag || e.pointerId !== drag.id) return;
    const d = drag; drag = null; canvas.classList.remove('dragging'); if (d.spray) { paint.up(); return; }
    if (e.timeStamp - d.t > 90 || calm) vy = vp = 0;
    vy = Math.max(-4, Math.min(4, vy)); vp = Math.max(-2, Math.min(2, vp));
    if (!d.moved) { vy = vp = 0; const q = e.type === 'pointerup' && under(e); if (q) { warm(key(q)); onPick(q, marks.find((m) => m.s === q).b); if (e.pointerType !== 'mouse') setTimeout(() => warm(null), 900); } }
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
    setTime, paint,
    bat: () => show('signal'), fireworks: () => show('fireworks'),
    sign(on = !lit) { lit = on; flipped = performance.now() / 1000; return lit; }, gold(on) { gold = on; },
    party(on = !party) { party = on; return party; },
    face(at, ms = 1100) { glide({ ...aim(at) }, ms); },
    // turn to something and show its name for a moment (from the list behind the i)
    point(id) { const m = marks.find((q) => key(q.s) === id); if (!m) return false; glide({ ...aim(m.s.at) }, calm ? 1 : 900); m.b.classList.remove('show'); void m.b.offsetWidth; m.b.classList.add('show'); clearTimeout(m.t); m.t = setTimeout(() => m.b.classList.remove('show'), 3600); return true; },
    spray(on) { spraying = on; warm(null); canvas.classList.toggle('spraying', on); if (on) glide({ ...aim([.1, 1.75, 3.3]) }, 1200); },
  };
}
