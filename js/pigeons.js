// Pigeon Patrol: the light gun game for the old TV. Nobody gets hurt. They just lose a feather.
const W = 320, H = 240, INK = '#0b1030';
const rnd = (a, b) => a + Math.random() * (b - a);

export function createPigeons(canvas, { sound = () => {}, onChange = () => {} } = {}) {
  const g = canvas.getContext('2d'); canvas.width = W; canvas.height = H; g.imageSmoothingEnabled = false;
  let best = 0; try { best = +localStorage.getItem('pigeons-best') || 0; } catch { /* private window */ }
  const s = { mode: 'title', score: 0, best, time: 45, streak: 0, birds: [], bits: [], flash: 0, aim: [W / 2, H / 2], next: 0, clock: 0 };
  // the skyline, drawn once
  const city = document.createElement('canvas'); city.width = W; city.height = H; { const c = city.getContext('2d'); ['#151a4a', '#27246a', '#4b2c80', '#8a3a86', '#d2557a'].forEach((k, i) => { c.fillStyle = k; c.fillRect(0, i * 34, W, 40); }); c.fillStyle = '#ffe9b0'; for (let i = 0; i < 40; i++) c.fillRect(rnd(0, W) | 0, rnd(0, 90) | 0, 1, 1); let x = 0; while (x < W) { const w = rnd(16, 34) | 0, h = rnd(40, 96) | 0; c.fillStyle = INK; c.fillRect(x, 186 - h, w, h); if (Math.random() < .3) c.fillRect(x + w / 2 - 1, 186 - h - 14, 2, 14); c.fillStyle = '#ffcf6b'; for (let yy = 190 - h; yy < 178; yy += 6) for (let xx = x + 3; xx < x + w - 3; xx += 5) if (Math.random() < .38) c.fillRect(xx, yy, 2, 3); x += w + (Math.random() < .3 ? 3 : 0); } c.fillStyle = '#05071a'; c.fillRect(0, 186, W, 54); c.fillStyle = '#23264a'; c.fillRect(0, 186, W, 3); for (let i = 8; i < W; i += 14) c.fillRect(i, 189, 2, 12); c.fillRect(0, 200, W, 2); c.fillStyle = '#3a2417'; c.fillRect(236, 150, 34, 24); c.fillRect(239, 174, 3, 14); c.fillRect(264, 174, 3, 14); c.fillRect(232, 147, 42, 4); c.fillRect(242, 141, 22, 6); } // a water tower

  function launch() { const left = Math.random() < .5, gold = Math.random() < .09, v = (gold ? 1.7 : 1) * rnd(44, 74) * (1 + (45 - s.time) * .014); s.birds.push({ x: left ? -12 : W + 12, y: rnd(60, 170), vx: left ? v : -v, vy: rnd(-26, 4), gold, t: rnd(0, 9), turn: rnd(.8, 2.2), hit: 0 }); }
  function start() { Object.assign(s, { mode: 'play', score: 0, time: 45, streak: 0, birds: [], bits: [], next: .3 }); sound('start'); onChange(s); }
  function shoot(x, y) {
    s.aim = [x, y]; if (s.mode !== 'play') { if (s.mode === 'title' || s.clock > .8) start(); return; }
    s.flash = .07; sound('zap'); const b = s.birds.filter((q) => !q.hit && Math.abs(q.x - x) < 14 && Math.abs(q.y - y) < 12).sort((p, q) => Math.hypot(p.x - x, p.y - y) - Math.hypot(q.x - x, q.y - y))[0];
    if (!b) { s.streak = 0; return; }
    b.hit = .01; s.streak++; const n = (b.gold ? 500 : 100) + Math.min(s.streak - 1, 8) * 25; s.score += n; sound(b.gold ? 'gold' : 'coo'); s.bits.push({ x: b.x, y: b.y - 8, n, t: .9 }); for (let i = 0; i < 9; i++) s.bits.push({ x: b.x, y: b.y, vx: rnd(-46, 46), vy: rnd(-58, 12), f: b.gold ? '#ffd23e' : '#c9cfe0', t: rnd(.6, 1.3) });
  }
  function step(dt) {
    s.clock += dt; s.flash = Math.max(0, s.flash - dt); s.bits = s.bits.filter((p) => { p.t -= dt; if (p.vx) { p.x += p.vx * dt; p.y += p.vy * dt; p.vy += 46 * dt; p.vx *= .985; } return p.t > 0; });
    if (s.mode !== 'play') return;
    if ((s.time -= dt) <= 0) { s.time = 0; s.mode = 'over'; s.clock = 0; s.birds = []; if (s.score > s.best) { s.best = s.score; try { localStorage.setItem('pigeons-best', s.best); } catch { /* private window */ } } sound('over'); onChange(s); return; }
    if ((s.next -= dt) < 0) { launch(); s.next = rnd(.35, 1.1) * (.55 + s.time / 90); }
    for (const b of s.birds) { b.t += dt; if (b.hit) { b.hit += dt; b.vy -= 260 * dt; b.x += b.vx * .4 * dt; } else { b.x += b.vx * dt; if ((b.turn -= dt) < 0) { b.turn = rnd(.7, 2); b.vy = rnd(-42, 34); if (Math.random() < .28) b.vx *= -1; } if (b.y < 34) b.vy = Math.abs(b.vy); if (b.y > 176) b.vy = -Math.abs(b.vy); } b.y += b.vy * dt; } // a hit bird takes off straight up, annoyed
    s.birds = s.birds.filter((b) => b.x > -30 && b.x < W + 30 && b.y > -30);
  }
  const R = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(Math.round(x), Math.round(y), w, h); };
  function bird(b) {
    const d = b.vx > 0 ? 1 : -1, up = Math.sin(b.t * (b.hit ? 46 : 20)) > 0, A = b.gold ? '#ffd23e' : '#8e97b5', B = b.gold ? '#c98a12' : '#5d668a', X = (x, w) => (d > 0 ? b.x + x : b.x - x - w);
    R(X(-7, 13), b.y - 3, 13, 7, A); R(X(-12, 5), b.y - 1, 5, 3, B); R(X(4, 6), b.y - 7, 6, 6, b.gold ? '#ffe38a' : '#4f7f78'); R(X(10, 3), b.y - 5, 3, 2, '#f0a24a'); R(X(7, 2), b.y - 6, 2, 2, '#ff5a3c'); if (up) { R(X(-4, 8), b.y - 10, 8, 7, B); R(X(-2, 5), b.y - 13, 5, 3, B); } else { R(X(-4, 8), b.y + 2, 8, 6, B); R(X(-3, 4), b.y + 8, 4, 2, B); } if (!b.hit) R(X(-1, 2), b.y + 4, 2, 3, '#ff7a5c');
  }
  const say = (t, x, y, size, c, al = 'center') => { g.font = `${size}px "Pixelify Sans", monospace`; g.textAlign = al; g.textBaseline = 'middle'; g.fillStyle = '#05071a'; g.fillText(t, x + 1, y + 1); g.fillStyle = c; g.fillText(t, x, y); };
  function draw() {
    g.drawImage(city, 0, 0); if (s.flash) { g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(0, 0, W, H); } // gentle, not a strobe
    s.birds.forEach(bird); for (const p of s.bits) if (p.n) say(`+${p.n}`, p.x, p.y - (.9 - p.t) * 16, 12, '#b6f03c'); else R(p.x, p.y, 3, 2, p.f);
    say(`Score ${s.score}`, 10, 216, 14, '#fff', 'left'); say(`Best ${Math.max(s.best, s.score)}`, W - 10, 216, 14, '#a7b0d8', 'right'); if (s.mode === 'play') { say(Math.ceil(s.time), W / 2, 216, 18, s.time < 10 ? '#ff7a5c' : '#b6f03c'); if (s.streak > 2) say(`${s.streak} in a row`, W / 2, 16, 13, '#ffd23e'); }
    if (s.mode === 'title') { say('Pigeon Patrol', W / 2, 84, 34, '#b6f03c'); say('Aim and click to start', W / 2, 116, 14, '#fff'); } if (s.mode === 'over') { say('Time is up', W / 2, 84, 30, '#b6f03c'); say(s.score && s.score >= s.best ? 'New best score' : `You scored ${s.score}`, W / 2, 114, 14, '#fff'); if (s.clock > .8) say('Click to play again', W / 2, 136, 13, '#ffd23e'); }
    const [x, y] = s.aim; for (const [a, b, w, h] of [[-9, 0, 6, 1], [4, 0, 6, 1], [0, -9, 1, 6], [0, 4, 1, 6]]) R(x + a, y + b, w, h, '#ff5a3c');
  }
  return { state: s, step, draw, start, shoot, aim(x, y) { s.aim = [x, y]; } };
}
