// Keeps track of what a visitor has found. A small "i" opens the list of everything you can click,
// with a check by what you've already tried. Tap a row and the room turns to it.
import { FINDS } from './content.js';

export function createFinds({ el, dock, onAll, onPoint, foot = '' }) {
  let got = new Set(); try { got = new Set(JSON.parse(localStorage.getItem('loft-finds') || '[]').filter((q) => FINDS.some((f) => f.id === q))); } catch { /* start fresh */ }
  const button = el('button', { type: 'button', className: 'finds', textContent: 'i' }), list = el('div', {}), card = el('div', { className: 'finds-card', hidden: true, id: 'findsCard' }, el('h2', { textContent: 'In the loft' }), el('p', { className: 'finds-how', textContent: 'Everything here can be clicked. Tap a name to see where it is.' }), list, foot), toast = el('p', { className: 'toast', role: 'status' }); let timer = 0;
  dock.append(card, button, toast); button.setAttribute('aria-expanded', 'false'); button.setAttribute('aria-controls', 'findsCard'); button.setAttribute('aria-label', 'What you can click in the loft');
  const flip = (on) => { card.hidden = !on; button.setAttribute('aria-expanded', on); }; button.onclick = () => flip(card.hidden);
  addEventListener('pointerdown', (e) => { if (!card.hidden && !e.target.closest('.finds,.finds-card')) flip(false); }); addEventListener('keydown', (e) => { if (e.key === 'Escape' && !card.hidden) { flip(false); button.focus(); } });
  const row = (f) => { const b = el('button', { type: 'button', className: got.has(f.id) ? 'got' : '', onclick: () => { if (onPoint(f.id)) flip(false); } }, el('i', { 'aria-hidden': 'true' }), el('b', { textContent: f.name }), el('span', { textContent: f.what })); b.setAttribute('aria-label', `${f.name}${got.has(f.id) ? ', done' : ''}. ${f.what}`); return el('li', {}, b); };
  function paint() { const n = FINDS.filter((f) => got.has(f.id)).length; button.classList.toggle('all', n === FINDS.length); list.replaceChildren(el('h3', { textContent: 'The work' }), el('ul', {}, ...FINDS.filter((f) => !f.hidden).map(row)), el('h3', { textContent: 'For fun' }), el('ul', {}, ...FINDS.filter((f) => f.hidden).map(row))); }
  function say(t, ms = 3800) { toast.textContent = t; toast.classList.add('on'); clearTimeout(timer); timer = setTimeout(() => toast.classList.remove('on'), ms); }
  const fun = () => FINDS.filter((f) => f.hidden).every((f) => got.has(f.id));
  paint();
  return {
    say, get all() { return fun(); },
    found(id) { // quietly: no pop-up, just a check in the list
      if (!FINDS.some((q) => q.id === id) || got.has(id)) return false;
      const before = fun(); got.add(id); try { localStorage.setItem('loft-finds', JSON.stringify([...got])); } catch { /* private window */ }
      paint(); if (!before && fun()) onAll(); return true;
    },
  };
}

/** short sounds for things you click. Nothing here plays on its own. */
export function createNoises() {
  let ctx = null, hiss = null;
  const up = () => { if (!ctx) { ctx = new (window.AudioContext || window.webkitAudioContext)(); hiss = ctx.createBuffer(1, ctx.sampleRate * 3, ctx.sampleRate); const d = hiss.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; } ctx.resume(); return ctx.currentTime; };
  const tone = (f, to, at, len, v, type = 'sine') => { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = type; o.frequency.setValueAtTime(f, at); if (to) o.frequency.exponentialRampToValueAtTime(to, at + len); g.gain.setValueAtTime(.0001, at); g.gain.linearRampToValueAtTime(v, at + .004); g.gain.exponentialRampToValueAtTime(.0001, at + len); o.connect(g).connect(ctx.destination); o.start(at); o.stop(at + len + .02); };
  const air = (type, f, at, len, v, q = .7, rise = .004) => { const n = ctx.createBufferSource(), w = ctx.createBiquadFilter(), g = ctx.createGain(); n.buffer = hiss; n.loop = true; w.type = type; w.frequency.value = f; w.Q.value = q; g.gain.setValueAtTime(.0001, at); g.gain.linearRampToValueAtTime(v, at + rise); g.gain.exponentialRampToValueAtTime(.0001, at + len); n.connect(w).connect(g).connect(ctx.destination); n.start(at, Math.random() * 2); n.stop(at + len + .02); };
  const play = {
    switch: (t) => { tone(1900, 700, t, .03, .12, 'square'); air('highpass', 3000, t, .03, .12); }, lamp: (t) => { tone(70, 46, t, .5, .35); air('lowpass', 500, t, .4, .3); },
    bat: (t) => { air('highpass', 2200, t, .05, .9); tone(950, 380, t, .07, .5, 'triangle'); tone(210, 120, t, .1, .4); }, crowd: (t) => { air('bandpass', 900, t + .25, 4.2, .22, .5, .9); air('bandpass', 1700, t + .5, 3.4, .10, .8, 1.1); },
    boom: (t) => { tone(88, 34, t, .7, .30); air('lowpass', 420, t, .8, .32); for (let i = 0; i < 5; i++) air('highpass', 4200, t + .25 + Math.random() * .6, .03, .05); },
    buzzer: (t) => { tone(118, 0, t, .75, .10, 'sawtooth'); tone(121, 0, t, .75, .10, 'square'); air('bandpass', 2400, t, .75, .03); },
    zap: (t) => tone(1300, 180, t, .09, .05, 'square'), coo: (t) => { tone(430, 560, t, .10, .10); tone(520, 400, t + .11, .18, .10); }, gold: (t) => [660, 880, 1320].forEach((f, i) => tone(f, 0, t + i * .06, .12, .06, 'square')), start: (t) => [392, 523, 659].forEach((f, i) => tone(f, 0, t + i * .09, .12, .05, 'square')), over: (t) => [523, 392, 262].forEach((f, i) => tone(f, 0, t + i * .14, .18, .05, 'square')),
    secret: (t) => [523, 659, 784, 1047, 1319].forEach((f, i) => tone(f, 0, t + i * .07, .22, .05, 'triangle')), spray: (t) => air('highpass', 3400, t, .10, .05, .7, .02),
  };
  const clips = {}; let talking = null;
  const noise = (n) => { const t = up(); play[n]?.(t + .005); };
  noise.hush = () => { try { talking?.stop(); } catch { /* not started yet */ } talking = null; };
  /** plays a recorded line after `wait` seconds and answers with how long it runs, or 0 if it can't play */
  noise.speak = async (url, wait = 0) => {
    noise.hush(); up(); const at = ctx.currentTime + wait, me = talking = ctx.createBufferSource();
    try {
      const b = await (clips[url] ||= fetch(url).then((r) => { if (!r.ok) throw r.status; return r.arrayBuffer(); }).then((a) => ctx.decodeAudioData(a)));
      if (talking !== me) return 0; me.buffer = b; me.connect(ctx.destination); me.start(Math.max(at, ctx.currentTime)); return b.duration;
    } catch { delete clips[url]; return 0; }
  };
  return noise;
}
