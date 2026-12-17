// DeadMaus, the arcade game. An original maze game: the mouse eats cheese, the
// cats chase it, and a cheeseburger turns the tables. The cabinet in the loft runs
// the demo; clicking it opens the same game to play.
const MAZE = [
  '###################',
  '#.................#',
  '#.#.###.#.#.###.#.#',
  '#o#.....#.#.....#o#',
  '#.###.###.###.###.#',
  '#...#.........#...#',
  '#.#.###########.#.#',
  '#.#.............#.#',
  '#.###.###-###.###.#',
  ' .#...##CCC##...#. ',
  '#.#.#.#######.#.#.#',
  '#...#.........#...#',
  '#####.#.#.#.#.#####',
  '#.....#.#.#.#.....#',
  '#.#####.#.#.#####.#',
  '#.#...#.....#...#.#',
  '#.#.#.#######.#.#.#',
  '#o..#.........#..o#',
  '#.###.#.###.#.###.#',
  '#.....#.....#.....#',
  '###################',
];
const COLS = 19, ROWS = 21, T = 12, TOP = 24, BOTTOM = 16; // sizes in game units
export const GAME_SIZE = [COLS * T, ROWS * T + TOP + BOTTOM];
const LIME = '#b6f03c', PAPER = '#f4f2ed', WALLS = ['#7fd11f', '#22b8e6', '#ff6a2b', '#e5399b', '#9a6bff'];
export const DIRS = { left: [-1, 0], right: [1, 0], up: [0, -1], down: [0, 1] };
const ALL = Object.values(DIRS), at = (x, y) => MAZE[y]?.[(x + COLS) % COLS] ?? '#';
const open = (x, y, cat) => { const c = at(x, y); return c !== '#' && (cat || (c !== '-' && c !== 'C')); };
const same = (a, b) => a && b && a[0] === b[0] && a[1] === b[1], back = (d) => [-d[0], -d[1]];

/** steps from every square to one square */
function steps(x, y, cat) {
  const map = new Int16Array(COLS * ROWS).fill(999), q = [[x, y]]; map[y * COLS + x] = 0;
  for (let i = 0; i < q.length; i++) { const [a, b] = q[i], n = map[b * COLS + a] + 1; for (const d of ALL) { const u = (a + d[0] + COLS) % COLS, v = b + d[1]; if (open(u, v, cat) && map[v * COLS + u] > n) { map[v * COLS + u] = n; q.push([u, v]); } } }
  return map;
}
const TO_HOME = steps(9, 9, true), TO_EXIT = steps(9, 7, true);

const CATS = [ // color, where it idles, how it hunts, seconds before it comes out
  { color: '#ff3d7f', corner: [17, 1], wait: 0, aim: (g) => [g.me.x, g.me.y] },                                                          // goes straight for you
  { color: '#ff9a2b', corner: [1, 1], wait: 2.5, aim: (g) => [g.me.x + g.me.face[0] * 4, g.me.y + g.me.face[1] * 4] },                      // cuts you off
  { color: '#29d3ff', corner: [17, 19], wait: 6, aim: (g, c) => (Math.hypot(c.x - g.me.x, c.y - g.me.y) > 6 ? [g.me.x, g.me.y] : c.corner) }, // loses its nerve up close
  { color: '#b68cff', corner: [1, 19], wait: 10, aim: () => [Math.random() * COLS, Math.random() * ROWS] },                                 // wanders
];

export function createGame(canvas, { demo = false, sound = () => {}, onChange = () => {} } = {}) {
  const g = canvas.getContext('2d'), scale = canvas.width / GAME_SIZE[0];
  let best = 0; try { best = +localStorage.getItem('deadmaus-best') || 0; } catch { /* private window */ }
  const s = { mode: demo ? 'play' : 'title', score: 0, best, lives: 3, level: 1, crumbs: null, left: 0, me: null, cats: [], power: 0, chain: 0, clock: 0, wait: 0, pops: [], time: 0, chew: 0 };
  let walls = null;

  function fill() { s.crumbs = MAZE.map((r) => [...r].map((c) => (c === '.' || c === 'o' ? c : ''))); s.crumbs[17][9] = ''; s.left = s.crumbs.flat().filter(Boolean).length; }
  function place() {
    s.me = { x: 9, y: 17, p: 0, d: null, want: null, face: [-1, 0], trail: [] };
    s.cats = CATS.map((c, i) => ({ ...c, x: i ? 7 + i : 9, y: i ? 9 : 7, p: 0, d: i ? [0, -1] : [-1, 0], state: i ? 'home' : 'out', timer: c.wait }));
    s.power = 0; s.clock = 0;
  }
  function begin() { Object.assign(s, { score: 0, lives: 3, level: 1, pops: [] }); fill(); place(); s.mode = 'ready'; s.wait = demo ? .8 : 1.8; walls = null; sound('start'); onChange(s); }
  fill(); place(); if (demo) begin();

  const speed = () => Math.min(1.3, 1 + (s.level - 1) * .07);
  function move(e, dist, choose) {
    if (!e.d) { choose(e); if (!e.d) return; }
    e.p += dist;
    while (e.p >= 1) { e.x = (e.x + e.d[0] + COLS) % COLS; e.y += e.d[1]; e.p -= 1; choose(e); if (!e.d) { e.p = 0; return; } }
  }

  /* ---------- the mouse ---------- */
  function steer(m) {
    eat(m);
    if (demo) m.want = think(m);
    if (m.want && open(m.x + m.want[0], m.y + m.want[1])) m.d = m.want;
    else if (m.d && !open(m.x + m.d[0], m.y + m.d[1])) m.d = null;
    if (m.d) m.face = m.d;
  }
  function eat(m) {
    const c = s.crumbs[m.y]?.[m.x]; if (!c) return;
    s.crumbs[m.y][m.x] = ''; s.left--; s.chew = .18; s.score += c === 'o' ? 50 : 10; sound(c === 'o' ? 'burger' : 'crumb');
    if (c === 'o') { s.power = Math.max(2.5, 7.5 - s.level * .6); s.chain = 0; for (const k of s.cats) if (k.state === 'out') { k.state = 'scared'; if (k.d) { k.x = (k.x + k.d[0] + COLS) % COLS; k.y += k.d[1]; k.d = back(k.d); k.p = 1 - k.p; } } }
    if (!s.left) { s.mode = 'clear'; s.wait = 1.8; sound('clear'); }
  }
  /** the demo player: nearest food it can reach before a cat does */
  function think(m) {
    const danger = new Int16Array(COLS * ROWS).fill(999), prey = [];
    for (const c of s.cats) { if (c.state === 'scared' && s.power > 1.5) prey.push(c.y * COLS + c.x); else if (c.state === 'out' || c.state === 'scared') steps(c.x, c.y).forEach((v, i) => { if (v < danger[i]) danger[i] = v; }); }
    let pick = null, score = -1e9;
    for (const d of ALL) {
      if (!open(m.x + d[0], m.y + d[1])) continue;
      const a = (m.x + d[0] + COLS) % COLS, b = m.y + d[1], seen = new Set([m.y * COLS + m.x, b * COLS + a]), q = [[a, b, 1]]; let food = 99, room = 0;
      for (let i = 0; i < q.length; i++) { const [x, y, n] = q[i], k = y * COLS + x; if (danger[k] <= n + 1) continue; room++; if (food === 99 && (s.crumbs[y][x] || prey.includes(k))) food = n - (prey.includes(k) ? 6 : 0); for (const e of ALL) { const u = (x + e[0] + COLS) % COLS, v = y + e[1], j = v * COLS + u; if (open(u, v) && !seen.has(j)) { seen.add(j); q.push([u, v, n + 1]); } } }
      const v = (room ? Math.min(room, 40) * .6 - food * 1.4 : -200 + danger[b * COLS + a] * 3) + (same(d, m.d) ? 1.2 : 0) - (m.d && same(d, back(m.d)) ? 1 : 0);
      if (v > score) { score = v; pick = d; }
    }
    return pick;
  }

  /* ---------- the cats ---------- */
  function hunt(c) {
    if (c.state === 'eaten' && c.x === 9 && c.y === 9) { c.state = 'leaving'; }
    if (c.state === 'leaving' && c.x === 9 && c.y === 7) c.state = 'out';
    const inside = c.state === 'eaten' || c.state === 'leaving', ways = ALL.filter((d) => open(c.x + d[0], c.y + d[1], inside)), on = ways.filter((d) => !c.d || !same(d, back(c.d))), opts = on.length && !inside ? on : ways;
    if (inside) { const map = c.state === 'eaten' ? TO_HOME : TO_EXIT, v = (d) => map[(c.y + d[1]) * COLS + (c.x + d[0] + COLS) % COLS]; c.d = opts.reduce((a, b) => (v(b) < v(a) ? b : a)); return; }
    if (c.state === 'scared') { c.d = opts[Math.floor(Math.random() * opts.length)]; return; }
    const [tx, ty] = s.clock % 26 < 6 ? c.corner : c.aim(s, c), far = (d) => (c.x + d[0] - tx) ** 2 + (c.y + d[1] - ty) ** 2;
    c.d = opts.reduce((a, b) => (far(b) < far(a) ? b : a));
  }
  const spot = (e) => [e.x + (e.d ? e.d[0] * e.p : 0), e.y + (e.d ? e.d[1] * e.p : 0)];

  function step(dt) {
    s.time += dt; s.chew = Math.max(0, s.chew - dt); s.pops = s.pops.filter((p) => (p.t -= dt) > 0);
    if (s.mode === 'title' || s.mode === 'over' || s.mode === 'paused') { if (demo && s.mode === 'over' && (s.wait -= dt) < 0) begin(); return; }
    if (s.mode !== 'play') {
      if ((s.wait -= dt) > 0) return;
      if (s.mode === 'clear') { s.level++; fill(); place(); walls = null; s.mode = 'ready'; s.wait = 1.2; }
      else if (s.mode === 'dead') { if (--s.lives > 0) { place(); s.mode = 'ready'; s.wait = 1.2; } else { s.mode = 'over'; s.wait = 3; if (!demo && s.score > s.best) { s.best = s.score; try { localStorage.setItem('deadmaus-best', s.best); } catch { /* private window */ } } } }
      else s.mode = 'play';
      onChange(s); return;
    }
    s.clock += dt;
    if (s.power > 0 && (s.power -= dt) <= 0) for (const c of s.cats) if (c.state === 'scared') c.state = 'out';
    const m = s.me;
    if (!demo && m.want && m.d && same(m.want, back(m.d))) { m.x = (m.x + m.d[0] + COLS) % COLS; m.y += m.d[1]; m.d = m.want; m.face = m.d; m.p = 1 - m.p; } // turn around at any time
    move(m, dt * 6.3 * speed(), steer); if (m.d) m.trail.unshift(spot(m)); m.trail.length = Math.min(m.trail.length, 19);
    for (const c of s.cats) {
      if (c.state === 'home') { if ((c.timer -= dt) < 0) { c.state = 'leaving'; c.d = null; c.p = 0; } continue; }
      move(c, dt * (c.state === 'eaten' ? 13 : c.state === 'scared' ? 3.4 : c.state === 'leaving' ? 3.5 : 5.6) * speed(), hunt);
      const [ax, ay] = spot(m), [bx, by] = spot(c);
      if (Math.abs(ax - bx) + Math.abs(ay - by) < .72) {
        if (c.state === 'scared') { c.state = 'eaten'; const n = 200 * 2 ** s.chain++; s.score += n; s.pops.push({ x: bx, y: by, n, t: .9 }); sound('cat'); }
        else if (c.state === 'out') { s.mode = 'dead'; s.wait = 2; sound('dead'); onChange(s); return; }
      }
    }
  }

  /* ---------- drawing ---------- */
  const px = (x) => (x + .5) * T, py = (y) => TOP + (y + .5) * T;
  function drawWalls() {
    walls = document.createElement('canvas'); walls.width = canvas.width; walls.height = canvas.height; const w = walls.getContext('2d'); w.scale(scale, scale); w.lineCap = w.lineJoin = 'round';
    const path = () => { w.beginPath(); MAZE.forEach((r, y) => [...r].forEach((c, x) => { if (c !== '#') return; w.moveTo(px(x), py(y)); w.lineTo(px(x), py(y)); if (r[x + 1] === '#') { w.moveTo(px(x), py(y)); w.lineTo(px(x + 1), py(y)); } if (MAZE[y + 1]?.[x] === '#') { w.moveTo(px(x), py(y)); w.lineTo(px(x), py(y + 1)); if (r[x + 1] === '#' && MAZE[y + 1][x + 1] === '#') w.rect(px(x), py(y), T, T); } })); };
    const color = WALLS[(s.level - 1) % WALLS.length];
    w.shadowColor = color; w.shadowBlur = 5 * scale; w.strokeStyle = w.fillStyle = color; w.lineWidth = 6.4; path(); w.stroke(); w.fill(); w.shadowBlur = 0; w.strokeStyle = w.fillStyle = '#050607'; w.lineWidth = 4; path(); w.stroke(); w.fill();
    w.strokeStyle = PAPER; w.lineWidth = 1.6; w.beginPath(); w.moveTo(px(9) - 5, py(8)); w.lineTo(px(9) + 5, py(8)); w.stroke();
  }
  const dot = (x, y, r, c) => { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
  function mouse(x, y, d, click, k = 1) { // a computer mouse seen from above, nose first, its two buttons clicking as it eats
    g.save(); g.translate(x, y); g.rotate(Math.atan2(d[1], d[0])); g.scale(k, k);
    const body = () => { g.beginPath(); g.roundRect(-6.2, -4.1, 12.4, 8.2, [3.9, 3.6, 3.6, 3.9]); };
    g.fillStyle = LIME; body(); g.fill(); g.save(); body(); g.clip(); // click: -1 left button, 1 right button, 0 neither
    g.fillStyle = '#7fb31f'; if (click) g.fillRect(1.1, click < 0 ? -4.2 : 0, 6, 4.2);
    g.strokeStyle = '#0b0d05'; g.lineWidth = .95; g.beginPath(); g.moveTo(1.1, -4.2); g.lineTo(1.1, 4.2); g.moveTo(1.1, 0); g.lineTo(6.4, 0); g.stroke(); g.restore();
    g.fillStyle = '#0b0d05'; g.beginPath(); g.roundRect(2.1, -1.05, 2.9, 2.1, 1); g.fill(); g.fillStyle = PAPER; g.fillRect(3.1, -.55, .9, 1.1); g.restore();
  }
  function cheese(x, y) { g.fillStyle = '#ffd23e'; g.beginPath(); g.moveTo(x - 2.3, y + .5); g.lineTo(x + 2.1, y - 1.9); g.lineTo(x + 2.3, y + .5); g.closePath(); g.fill(); g.fillStyle = '#f2a51e'; g.fillRect(x - 2.3, y + .5, 4.6, 1.5); }
  function burger(x, y, r) {
    g.fillStyle = '#e8a33d'; g.beginPath(); g.arc(x, y - .1 * r, r, Math.PI, 0); g.fill(); g.fillStyle = '#6fcf2c'; g.fillRect(x - r * 1.05, y - .1 * r, r * 2.1, r * .22); g.fillStyle = '#7a3b16'; g.fillRect(x - r * .95, y + .14 * r, r * 1.9, r * .32); g.fillStyle = '#e8a33d'; g.beginPath(); g.roundRect(x - r * .95, y + .5 * r, r * 1.9, r * .42, [0, 0, r * .3, r * .3]); g.fill();
  }
  function cat(c) {
    const [a, b] = spot(c), x = px(a), y = py(b) + (c.state === 'home' ? Math.sin(s.time * 5 + c.wait) * 1.1 : 0), scared = c.state === 'scared', low = s.power < 2 && Math.sin(s.time * 16) > 0, skin = scared ? (low ? PAPER : '#3346ff') : c.color, d = c.d || [0, -1];
    if (c.state !== 'eaten') {
      g.fillStyle = skin; g.beginPath(); g.moveTo(x - 5, y - .5); g.lineTo(x - 4.9, y - 6.4); g.lineTo(x - 1.4, y - 4.3); g.lineTo(x + 1.4, y - 4.3); g.lineTo(x + 4.9, y - 6.4); g.lineTo(x + 5, y - .5); g.closePath(); g.fill(); g.beginPath(); g.ellipse(x, y + .3, 5.2, 4.7, 0, 0, 7); g.fill();
      g.strokeStyle = 'rgba(0,0,0,.55)'; g.lineWidth = .55; g.beginPath(); for (const q of [-1, 1]) for (const v of [1.3, 2.5]) { g.moveTo(x + q * 2.6, y + 1.7); g.lineTo(x + q * 6.2, y + v); } g.stroke();
    }
    if (scared) { const ink = low ? '#d11' : PAPER; dot(x - 2, y - .6, .8, ink); dot(x + 2, y - .6, .8, ink); g.strokeStyle = ink; g.lineWidth = .8; g.beginPath(); for (let i = 0; i <= 6; i++) g.lineTo(x - 2.7 + i * .9, y + 2.6 + (i % 2 ? -.8 : .3)); g.stroke(); return; }
    for (const q of [-2.1, 2.1]) { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x + q, y - .5, 1.55, 1.8, 0, 0, 7); g.fill(); dot(x + q + d[0] * .7, y - .5 + d[1] * .8, .85, '#0a0a10'); }
  }
  function bones(x, y, r, k) { // the logo: what is left when a cat wins
    g.save(); g.translate(x, y); g.scale(k, k); g.strokeStyle = g.fillStyle = PAPER; g.lineWidth = r * .24; g.lineCap = 'round';
    for (const q of [-1, 1]) { g.beginPath(); g.moveTo(-r, r * .95 - q * r * .34); g.lineTo(r, r * .95 + q * r * .34); g.stroke(); for (const e of [-1, 1]) for (const z of [-1, 1]) { g.beginPath(); g.arc(e * r * 1.08, r * .95 + e * q * r * .34 + z * r * .15, r * .19, 0, 7); g.fill(); } }
    g.beginPath(); g.roundRect(-r * .48, -r * .95, r * .96, r * 1.45, r * .46); g.fill(); g.strokeStyle = '#050607'; g.lineWidth = r * .07; g.beginPath(); g.moveTo(-r * .48, -r * .38); g.lineTo(r * .48, -r * .38); g.moveTo(0, -r * .95); g.lineTo(0, -r * .38); g.stroke(); g.restore();
  }
  const say = (t, x, y, size, color, align = 'center') => { g.font = `800 ${size}px Archivo, sans-serif`; g.textAlign = align; g.textBaseline = 'middle'; g.fillStyle = color; g.fillText(t, x, y); };

  function draw() {
    if (!walls) drawWalls();
    const [W, H] = GAME_SIZE; g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = '#050607'; g.fillRect(0, 0, canvas.width, canvas.height);
    g.globalAlpha = s.mode === 'clear' && Math.sin(s.time * 14) > 0 ? .25 : 1; g.drawImage(walls, 0, 0); g.globalAlpha = 1; g.scale(scale, scale);
    say(String(s.score), 8, 13, 12, PAPER, 'left'); say(`Best ${Math.max(s.best, s.score)}`, W - 8, 13, 9, '#a7a9af', 'right');
    s.crumbs.forEach((r, y) => r.forEach((c, x) => { if (c === '.') cheese(px(x), py(y)); else if (c === 'o') burger(px(x), py(y), 3.9 + Math.sin(s.time * 6) * .45); }));
    const [mx, my] = spot(s.me), x = px(mx), y = py(my);
    if (s.mode === 'dead') bones(x, Math.min(Math.max(y, 40), H - 40), 7, 1 + Math.min(1, (2 - s.wait) * 1.6) * 1.6);
    else if (s.mode !== 'over') {
      g.strokeStyle = PAPER; g.lineWidth = 1.3; g.lineJoin = 'round'; g.beginPath(); let last = null; for (const [a, b] of s.me.trail.slice(4)) { if (last && Math.abs(a - last[0]) > 2) break; g.lineTo(px(a), py(b)); last = [a, b]; } g.stroke(); // its cord
      mouse(x, y, s.me.face, s.me.d && s.mode === 'play' && s.chew ? (Math.sin(s.time * 20) > 0 ? 1 : -1) : 0);
    }
    if (s.mode !== 'dead' && s.mode !== 'clear') s.cats.forEach(cat);
    for (const p of s.pops) say(p.n, px(p.x), py(p.y) - (0.9 - p.t) * 8, 8, '#fff');
    for (let i = 0; i < s.lives - 1; i++) mouse(14 + i * 15, H - 8.5, [1, 0], 0, .85); say(`Level ${s.level}`, W - 8, H - 8, 9, '#a7a9af', 'right');
    const banner = (a, b) => { g.fillStyle = 'rgba(5,6,7,.82)'; g.fillRect(0, py(5) - 4, W, b ? 60 : 34); say(a, W / 2, py(6) + 1, 20, LIME); if (b) say(b, W / 2, py(8) + 1, 9.5, PAPER); };
    if (demo) { if (s.time % 1.4 < .9) { g.fillStyle = 'rgba(5,6,7,.8)'; g.fillRect(px(9) - 44, py(13) - 9, 88, 18); say('Insert coin', px(9), py(13) + .5, 11, LIME); } } else if (s.mode === 'title') banner('DeadMaus', 'Press start'); else if (s.mode === 'ready') banner('Ready'); else if (s.mode === 'paused') banner('Paused'); else if (s.mode === 'over') banner('Game over', s.score && s.score >= s.best ? 'New best score' : `You scored ${s.score}`);
  }

  return { state: s, step, draw, start: begin, turn(d) { s.me.want = d; }, pause() { if (s.mode === 'play') s.mode = 'paused'; else if (s.mode === 'paused') s.mode = 'play'; onChange(s); } };
}

/** small blips, only while someone is playing */
export function createBlips() {
  let ctx = null, on = true, flip = 0;
  const note = (f, at, len, type = 'square', v = .035, to = f) => { const o = ctx.createOscillator(), a = ctx.createGain(), t = ctx.currentTime + at; o.type = type; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(to, t + len); a.gain.setValueAtTime(v, t); a.gain.exponentialRampToValueAtTime(.0001, t + len); o.connect(a).connect(ctx.destination); o.start(t); o.stop(t + len); };
  const play = { crumb: () => note((flip ^= 1) ? 330 : 262, 0, .05, 'square', .018), burger: () => [0, 1, 2, 3].forEach((i) => note(220 * 1.26 ** i, i * .05, .08)), cat: () => note(300, 0, .28, 'square', .04, 1300), dead: () => note(520, 0, .9, 'sawtooth', .04, 60), start: () => [392, 523, 659, 784].forEach((f, i) => note(f, i * .11, .14)), clear: () => [523, 659, 784, 1047].forEach((f, i) => note(f, i * .09, .16)) };
  return { get on() { return on; }, toggle() { on = !on; }, play(n) { if (!on) return; ctx ||= new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === 'suspended') ctx.resume(); play[n]?.(); }, close() { ctx?.close(); ctx = null; } };
}
