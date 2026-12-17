// The drum machine on the coffee table: eight voices made from scratch, sixteen steps.
const VOICES = ['Kick', 'Snare', 'Clap', 'Closed hat', 'Open hat', 'Cowbell', 'Rim', 'Tom'];
const BEATS = {
  'Boom bap': { bpm: 90, swing: 34, rows: ['x......x..x.....', '....x.......x...', '............x...', 'x.x.x.x.x.x.x...', '..............x.', '', '.......x.x......', ''] },
  Electro: { bpm: 124, swing: 0, rows: ['x.....x...x..x..', '....x.......x...', '....x.......x..x', 'x.xxx.xxx.xxx.xx', '..x...x...x...x.', 'x..x..x..x..x.x.', '', '..............xx'] },
  'Slow and low': { bpm: 72, swing: 18, rows: ['x..x......xx....', '........x.......', '........x.....x.', 'x.x.x.xxx.x.xxxx', '......x.........', '', '...x.......x....', '............x.x.'] },
};

/** one drum hit at time t */
function hit(ctx, out, i, t) {
  const osc = (type, f, to, len, v) => { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + len * .35); g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.0008, t + len); o.connect(g).connect(out); o.start(t); o.stop(t + len); return g; };
  const hiss = (type, f, len, v, at = 0, q = .8) => { const n = ctx.createBufferSource(), w = ctx.createBiquadFilter(), g = ctx.createGain(); n.buffer = hiss.b ||= (() => { const b = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate), d = b.getChannelData(0); for (let k = 0; k < d.length; k++) d[k] = Math.random() * 2 - 1; return b; })(); w.type = type; w.frequency.value = f; w.Q.value = q; g.gain.setValueAtTime(v, t + at); g.gain.exponentialRampToValueAtTime(.0008, t + at + len); n.connect(w).connect(g).connect(out); n.start(t + at, Math.random() * .4, len + .02); };
  hiss.b = out.hiss;
  [() => { osc('sine', 155, 48, .62, 1); osc('square', 60, 0, .012, .25); },
    () => { osc('triangle', 238, 180, .16, .5); osc('triangle', 330, 290, .10, .28); hiss('highpass', 1400, .20, .5); },
    () => { for (const at of [0, .011, .023]) hiss('bandpass', 1250, .016, .75, at, 1.4); hiss('bandpass', 1250, .18, .55, .033, 1.1); },
    () => hiss('highpass', 8200, .05, .34), () => hiss('highpass', 7600, .36, .30),
    () => { const w = ctx.createBiquadFilter(), g = ctx.createGain(); w.type = 'bandpass'; w.frequency.value = 2600; w.Q.value = .9; g.gain.setValueAtTime(.5, t); g.gain.exponentialRampToValueAtTime(.0008, t + .34); w.connect(g).connect(out); for (const f of [540, 800]) { const o = ctx.createOscillator(); o.type = 'square'; o.frequency.value = f; o.connect(w); o.start(t); o.stop(t + .35); } },
    () => { osc('triangle', 1700, 1550, .03, .5); osc('square', 480, 0, .018, .16); },
    () => osc('sine', 168, 92, .36, .75)][i]();
  out.hiss = hiss.b;
}

export function drumMachine(el) {
  let ctx = null, out = null, timer = 0, next = 0, step = 0, on = false, shown = -1, raf = 0; const due = [];
  let saved = null; try { saved = JSON.parse(localStorage.getItem('loft-beat')); } catch { /* none yet */ }
  const load = (b) => ({ bpm: b.bpm, swing: b.swing, rows: VOICES.map((_, i) => Array.from({ length: 16 }, (_, k) => b.rows[i]?.[k] === 'x')) });
  let beat = saved?.rows?.length === 8 ? load(saved) : load(BEATS['Boom bap']);
  const keep = () => { try { localStorage.setItem('loft-beat', JSON.stringify({ ...beat, rows: beat.rows.map((r) => r.map((v) => (v ? 'x' : '.')).join('')) })); } catch { /* private window */ } };
  const wake = () => { if (!ctx) { ctx = new (window.AudioContext || window.webkitAudioContext)(); const c = ctx.createDynamicsCompressor(); out = ctx.createGain(); out.gain.value = .75; out.connect(c).connect(ctx.destination); } ctx.resume(); };

  const cells = VOICES.map((v, i) => Array.from({ length: 16 }, (_, k) => { const b = el('button', { type: 'button', className: `step q${k >> 2}`, onclick: () => { beat.rows[i][k] = !beat.rows[i][k]; paint(); keep(); if (!on && beat.rows[i][k]) { wake(); hit(ctx, out, i, ctx.currentTime + .01); } } }); b.setAttribute('aria-label', `${v}, step ${k + 1}`); return b; }));
  const paint = () => { cells.forEach((r, i) => r.forEach((b, k) => b.setAttribute('aria-pressed', beat.rows[i][k]))); tempo.value = beat.bpm; swing.value = beat.swing; tempoText.textContent = `${beat.bpm} bpm`; };
  const play = el('button', { className: 'btn btn-main', type: 'button', textContent: 'Play', onclick: () => toggle() });
  const tempo = el('input', { type: 'range', min: 60, max: 160, oninput: () => { beat.bpm = +tempo.value; tempoText.textContent = `${beat.bpm} bpm`; keep(); } }), tempoText = el('span', { className: 'clock' }), swing = el('input', { type: 'range', min: 0, max: 60, oninput: () => { beat.swing = +swing.value; keep(); } });
  const pads = VOICES.map((v, i) => el('button', { type: 'button', className: 'voice', textContent: v, onpointerdown: () => { wake(); hit(ctx, out, i, ctx.currentTime + .005); }, onkeydown: (e) => { if (e.key === 'Enter') { wake(); hit(ctx, out, i, ctx.currentTime + .005); } } }));

  function ahead() { // line up hits a moment early so the timing stays tight
    while (next < ctx.currentTime + .12) { const s = 60 / beat.bpm / 4, t = next + (step % 2 ? s * beat.swing / 100 : 0); beat.rows.forEach((r, i) => { if (r[step]) hit(ctx, out, i, t); }); due.push([step, t]); next += s; step = (step + 1) % 16; }
  }
  function light() { while (due.length && due[0][1] <= ctx.currentTime) { const k = due.shift()[0]; if (shown >= 0) cells.forEach((r) => r[shown].classList.remove('now')); cells.forEach((r) => r[k].classList.add('now')); shown = k; } raf = requestAnimationFrame(light); }
  function toggle(want = !on) {
    if (want === on) return;
    on = want; play.textContent = on ? 'Stop' : 'Play';
    if (on) { wake(); step = 0; next = ctx.currentTime + .06; due.length = 0; timer = setInterval(ahead, 25); ahead(); light(); } else { clearInterval(timer); cancelAnimationFrame(raf); if (shown >= 0) cells.forEach((r) => r[shown].classList.remove('now')); shown = -1; }
  }
  const keys = (e) => { if (e.key === ' ' && !e.target.closest('.drums button,input')) { e.preventDefault(); toggle(); } }; addEventListener('keydown', keys);
  const node = el('div', { className: 'drums' }, el('div', { className: 'grid' }, ...VOICES.map((_, i) => el('div', { className: 'row', role: 'group' }, pads[i], ...cells[i]))),
    el('div', { className: 'keys' }, play, ...Object.keys(BEATS).map((n) => el('button', { className: 'btn', type: 'button', textContent: n, onclick: () => { beat = load(BEATS[n]); paint(); keep(); toggle(true); } })), el('button', { className: 'btn', type: 'button', textContent: 'Clear', onclick: () => { beat.rows.forEach((r) => r.fill(false)); paint(); keep(); } }), el('label', {}, 'Tempo', tempo, tempoText), el('label', {}, 'Swing', swing)));
  paint();
  return { node, stop() { toggle(false); removeEventListener('keydown', keys); ctx?.close(); } };
}
