// The way in: a rundown alley door. The loft is already running behind the picture,
// so when the door swings open you are looking at the real room.
import { ALLEY, BUZZER } from './content.js';

export function createAlley({ root, time, calm, onBuzz = () => {}, onOpen = () => {} }) {
  const $ = (id) => document.getElementById(id), street = $('street'), [W, H] = ALLEY.size, [x0, y0, x1, y1] = ALLEY.doorway;
  const hole = { x: x0 * W, y: y0 * H, w: (x1 - x0) * W, h: (y1 - y0) * H };
  const part = (id, name) => { const i = $(id); i.src = ALLEY.picture(time, name); return i.decode().catch(() => {}); };
  const pictures = part('shut').then(() => Promise.all([part('outside', 'open'), part('door', 'door'), ALLEY.flicker.includes(time) && part('dark', 'off')]));
  street.style.width = `${W}px`; street.style.height = `${H}px`;
  for (const e of [$('door'), $('enter')]) Object.assign(e.style, { left: `${hole.x}px`, top: `${hole.y}px`, width: `${hole.w}px`, height: `${hole.h}px` });

  // press the buzzer and somebody yells back
  let said = 0, quiet = 0; { const [a, b, c, d] = BUZZER.rect; Object.assign($('buzzer').style, { left: `${a * W - 14}px`, top: `${b * H - 14}px`, width: `${(c - a) * W + 28}px`, height: `${(d - b) * H + 28}px` }); Object.assign($('voice').style, { left: `${hole.x + hole.w / 2}px`, top: `${hole.y + hole.h * .42}px` }); }
  $('buzzer').onclick = () => {
    if (moving) return; const n = said++ % BUZZER.lines.length, v = $('voice'), spoken = onBuzz(n + 1, .8); clearTimeout(quiet); v.classList.remove('on');
    quiet = setTimeout(async () => { v.textContent = BUZZER.lines[n]; v.classList.add('on'); const hush = said, long = await Promise.race([spoken, new Promise((r) => setTimeout(r, 1500, 0))]); if (hush === said) quiet = setTimeout(() => v.classList.remove('on'), Math.max(3200, (long || 0) * 1000 + 500)); }, 800);
  };

  // fill the window, keeping the door in view on narrow screens
  let fit = { s: 1, x: 0, y: 0 }, moving = false;
  function place() {
    if (moving) return;
    const w = innerWidth, h = innerHeight, s = Math.max(w / W, h / H), slide = (view, size, at) => Math.min(0, Math.max(view - size, view / 2 - at));
    fit = { s, x: slide(w, W * s, (hole.x + hole.w / 2) * s), y: slide(h, H * s, (hole.y + hole.h / 2) * s) };
    street.style.transform = `translate(${fit.x}px,${fit.y}px) scale(${s})`;
  }
  addEventListener('resize', place); place();

  // the bulb over the door cuts out now and then
  let timer = 0; const dark = $('dark');
  const flicker = () => {
    const at = performance.now(), beats = [[0, .9], [60, 0], [130, .7], [210, .15], [260, 1], [330, 0]];
    (function step() { const t = performance.now() - at, b = beats.findLast(([s]) => t >= s); dark.style.opacity = b[1]; if (t < 340 && !moving) requestAnimationFrame(step); else dark.style.opacity = 0; })();
    timer = setTimeout(flicker, 3500 + Math.random() * 6500);
  };
  if (!calm && ALLEY.flicker.includes(time)) pictures.then(() => { timer = setTimeout(flicker, 1800); });

  let finish = () => {};
  const ease = (t) => (t < .5 ? 4 * t ** 3 : 1 - (-2 * t + 2) ** 3 / 2), part01 = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
  return {
    finish: () => finish(),
    async open(loft, heard) {
      onOpen();
      await pictures; clearTimeout(timer); moving = true; root.classList.add('opening');
      if (calm) { root.style.transition = 'opacity .4s'; root.style.opacity = 0; await new Promise((r) => setTimeout(r, 400)); return; }
      const w = innerWidth, h = innerHeight, big = Math.max(w / hole.w, h / hole.h) * 1.12, far = 46; // how much bigger the alley gets once you are through
      const cx = hole.x + hole.w / 2, cy = hole.y + hole.h / 2, from = { x: fit.x + cx * fit.s, y: fit.y + cy * fit.s }, door = $('door'), shut = $('shut');
      loft.peek(far);
      await new Promise((done) => {
        let over = false; const t0 = performance.now(); finish = () => { over = true; };
        (function frame(now) {
          const t = over ? 1e9 : now - t0;
          shut.style.opacity = 1 - part01(t, 0, 900);                                       // light leaks out around the door
          const crack = ease(part01(t, 500, 1300)) * .09, swing = ease(part01(t, 1900, 4700)), a = crack + (1 - .09) * swing; // it gives an inch, sticks, then swings slow and heavy
          door.style.transform = `perspective(${hole.h * 2.1}px) rotateY(${a * 86}deg)`; door.style.filter = `brightness(${1 - a * .72})`;
          const k = ease(part01(t, 3300, 6400)), s = fit.s * (big / fit.s) ** k, px = from.x + (w / 2 - from.x) * k, py = from.y + (h / 2 - from.y) * k; // and you walk through it
          street.style.transform = `translate(${px - cx * s}px,${py - cy * s}px) scale(${s})`;
          loft.peek(far * (1 - ease(part01(t, 3500, 6900))));
          heard(crack * 1.6 + .38 * swing + .48 * k); // the music gets clearer as the door opens and you step through
          if (t < 6900) requestAnimationFrame(frame); else done();
        })(t0);
      });
    },
    remove() { clearTimeout(timer); removeEventListener('resize', place); root.remove(); },
  };
}
