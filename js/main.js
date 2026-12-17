import { ABOUT, ALLEY, ARTIST_LINK, OWN_MUSIC, TIMES, PINS, PAGES, PRODUCTS, TRACKS } from './content.js';
import { createSound } from './sound.js';
import { createSound as createTube } from './tube.js';
import { createAlley } from './alley.js';
import { DIRS, GAME_SIZE, createBlips, createGame } from './arcade.js';
import { createFinds, createNoises } from './secrets.js';

const $ = (id) => document.getElementById(id);
const body = document.body, page = $('page');
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const wait = (ms) => new Promise((r) => setTimeout(r, calm ? 0 : ms));
let loft = null, inside = false, cleanup = null, lastPin = null, trip = 0;

function el(tag, props = {}, ...kids) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) if (v !== undefined) (k in n ? (n[k] = v) : n.setAttribute(k, v));
  n.append(...kids.filter(Boolean));
  return n;
}
$('name').textContent = ABOUT.name;
$('line').textContent = ABOUT.line;

/* ---------- building blocks ---------- */
const lede = (p) => el('div', { className: 'lede' }, el('h1', { id: 'pageTitle', textContent: p.title }), el('div', {}, ...(p.text || []).map((t) => el('p', { textContent: t }))));
function shots(images, wide) {
  return el('div', { className: `shots${wide ? ' wide' : images.length % 2 ? ' odd' : ''}` }, ...images.map((i) =>
    el('figure', { className: i.plain ? 'plain' : '' }, el('img', { src: i.src, alt: i.alt, loading: 'lazy' }), i.caption && el('figcaption', { textContent: i.caption }))));
}
const sections = (p) => (p.sections || []).map((s) => el('section', { className: 'sec' }, s.title && el('h2', { textContent: s.title }), s.text && el('p', { textContent: s.text }), shots(s.images, s.wide)));
const vimeo = (v, play) => el('iframe', { src: `https://player.vimeo.com/video/${v.id}?dnt=1&title=0&byline=0&portrait=0${play ? '&autoplay=1' : ''}`, title: v.title, allow: 'autoplay; fullscreen; picture-in-picture' });

/* ---------- page types ---------- */
const build = {
  standard: (p) => [lede(p), p.video && el('div', { className: 'player' }, vimeo(p.video)), ...sections(p)],

  tv(p) {
    const snow = el('canvas', { width: 320, height: 180 }), screen = el('div', { className: 'player' }), now = el('div', { className: 'now', 'aria-live': 'polite' });
    const g = snow.getContext('2d'), px = g.createImageData(320, 180);
    let at = 0, run = 0, busy = 0;
    const fizz = () => { for (let i = 0; i < px.data.length; i += 4) { px.data[i] = px.data[i + 1] = px.data[i + 2] = Math.random() * 210; px.data[i + 3] = 255; } g.putImageData(px, 0, 0); run = requestAnimationFrame(fizz); };
    const rows = p.channels.map((c, i) => el('button', { type: 'button', onclick: () => tune(i, true) }, el('b', { textContent: i + 2 }), c.title));
    async function tune(i, play) {
      at = (i + p.channels.length) % p.channels.length;
      const mine = ++busy, c = p.channels[at];
      now.textContent = `Channel ${at + 2}: ${c.title}`;
      rows.forEach((r, n) => r.setAttribute('aria-current', n === at));
      if (play && !calm) { cancelAnimationFrame(run); snow.classList.add('on'); fizz(); }
      screen.replaceChildren(vimeo(c, play), snow);
      await wait(play ? 650 : 0);
      if (mine === busy) { cancelAnimationFrame(run); snow.classList.remove('on'); }
    }
    const keys = (e) => { const s = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (s && !e.target.closest('select')) { e.preventDefault(); tune(at + s, true); } };
    addEventListener('keydown', keys);
    cleanup = () => { removeEventListener('keydown', keys); cancelAnimationFrame(run); };
    tune(0, false);
    return [lede(p), screen,
      el('div', { className: 'dial' }, now, el('button', { className: 'btn', type: 'button', textContent: 'Previous channel', onclick: () => tune(at - 1, true) }), el('button', { className: 'btn', type: 'button', textContent: 'Next channel', onclick: () => tune(at + 1, true) })),
      el('ol', { className: 'guide' }, ...rows.map((r) => el('li', {}, r)))];
  },

  shop(p, filter) {
    const rack = el('div', { className: 'rack' }), types = ['All', ...new Set(PRODUCTS.map((x) => x.type))];
    const bar = types.map((t) => el('button', { type: 'button', textContent: t, onclick: () => show(t) }));
    function show(t) {
      bar.forEach((b) => b.setAttribute('aria-pressed', b.textContent === t));
      rack.replaceChildren(...PRODUCTS.filter((x) => t === 'All' || x.type === t).map((x) => el('article', { className: 'item' },
        el('div', { className: 'pic' }, el('img', { src: `img/shop/${x.image}.webp`, alt: `${x.name}, ${x.type.toLowerCase()}`, loading: 'lazy' }), x.worn && el('img', { className: 'worn', src: `img/shop/${x.worn}.webp`, alt: '', loading: 'lazy' })),
        el('h3', { textContent: x.name }),
        x.link && el('a', { className: 'btn buy', href: x.link, target: '_blank', rel: 'noopener', textContent: 'Buy on Storenvy', 'aria-label': `Buy ${x.name} on Storenvy (opens a new tab)` }))));
    }
    show(types.includes(filter) ? filter : 'All');
    return [lede(p), el('div', { className: 'filters', role: 'group', 'aria-label': 'Show' }, ...bar), rack, ...sections(p)];
  },

  arcade() {
    const c = el('canvas', { width: 912, height: Math.round(912 * GAME_SIZE[1] / GAME_SIZE[0]), tabIndex: 0 }), blips = createBlips();
    c.setAttribute('aria-label', 'DeadMaus arcade game. Use the arrow keys.');
    const go1 = el('button', { className: 'btn btn-main', type: 'button', textContent: 'Start' }), hold = el('button', { className: 'btn', type: 'button', textContent: 'Pause', hidden: true }), hush = el('button', { className: 'btn', type: 'button', textContent: 'Sound off' });
    const label = (s) => { const off = s.mode === 'title' || s.mode === 'over'; go1.hidden = !off; go1.textContent = s.mode === 'over' ? 'Play again' : 'Start'; hold.hidden = off; hold.textContent = s.mode === 'paused' ? 'Resume' : 'Pause'; };
    const game = createGame(c, { sound: blips.play, onChange: label });
    const begin = () => { game.start(); c.focus({ preventScroll: true }); };
    go1.onclick = begin; hold.onclick = () => { game.pause(); c.focus({ preventScroll: true }); }; hush.onclick = () => { blips.toggle(); hush.textContent = blips.on ? 'Sound off' : 'Sound on'; c.focus({ preventScroll: true }); };
    const keys = (e) => {
      const d = DIRS[{ ArrowLeft: 'left', a: 'left', ArrowRight: 'right', d: 'right', ArrowUp: 'up', w: 'up', ArrowDown: 'down', s: 'down' }[e.key.length === 1 ? e.key.toLowerCase() : e.key]], idle = ['title', 'over'].includes(game.state.mode);
      if (e.target.closest('select')) return;
      if (d) { e.preventDefault(); if (idle && !e.repeat) begin(); game.turn(d); } else if (e.key.toLowerCase() === 'p') game.pause(); else if ((e.key === ' ' || e.key === 'Enter') && !e.target.closest('button,a')) { e.preventDefault(); idle ? begin() : game.pause(); }
    };
    let from = null, run = 0, last = performance.now();
    c.onpointerdown = (e) => { c.setPointerCapture(e.pointerId); from = [e.clientX, e.clientY]; if (['title', 'over'].includes(game.state.mode)) begin(); };
    c.onpointermove = (e) => { if (!from) return; const x = e.clientX - from[0], y = e.clientY - from[1]; if (Math.max(Math.abs(x), Math.abs(y)) < 16) return; game.turn(Math.abs(x) > Math.abs(y) ? (x > 0 ? DIRS.right : DIRS.left) : y > 0 ? DIRS.down : DIRS.up); from = [e.clientX, e.clientY]; };
    c.onpointerup = c.onpointercancel = () => { from = null; };
    const away = () => { if (document.hidden && game.state.mode === 'play') game.pause(); };
    (function frame(now = performance.now()) { game.step(Math.min(.05, Math.max(0, now - last) / 1000)); last = now; game.draw(); run = requestAnimationFrame(frame); })();
    addEventListener('keydown', keys); document.addEventListener('visibilitychange', away);
    cleanup = () => { cancelAnimationFrame(run); removeEventListener('keydown', keys); document.removeEventListener('visibilitychange', away); blips.close(); };
    return [el('div', { className: 'arcade' }, c, el('div', {}, el('h1', { id: 'pageTitle', textContent: 'DeadMaus' }), el('p', { textContent: 'Eat all the cheese and stay away from the cats. Grab a cheeseburger and you can eat them instead.' }), el('p', { textContent: 'Arrow keys or WASD to move. P to pause.' }), el('div', { className: 'keys' }, go1, hold, hush)))];
  },

  async drums() {
    const m = (await import('./drums.js')).drumMachine(el); cleanup = m.stop;
    return [el('div', { className: 'lede' }, el('h1', { id: 'pageTitle', textContent: 'Drum machine' }), el('div', {}, el('p', { textContent: 'Tap the squares to build a beat. Tap a name to hear that drum. Space starts and stops it, and your beat is saved for next time.' }))), m.node];
  },

  async pigeons() {
    const { createPigeons } = await import('./pigeons.js'); if (!document.querySelector('#pixelFont')) document.head.append(el('link', { id: 'pixelFont', rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@500&display=swap' }));
    const c = el('canvas', { tabIndex: 0 }), game = createPigeons(c, { sound: noise }); c.setAttribute('aria-label', 'Pigeon Patrol. Aim with the mouse or arrow keys and click or press space to shoot.');
    const at = (e) => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 320, (e.clientY - r.top) / r.height * 240]; }, held = new Set();
    c.onpointermove = (e) => game.aim(...at(e)); c.onpointerdown = (e) => { e.preventDefault(); c.focus({ preventScroll: true }); game.shoot(...at(e)); };
    const keys = (e) => { if (e.target.closest('select,a')) return; const on = e.type === 'keydown'; if (e.key.startsWith('Arrow')) { e.preventDefault(); on ? held.add(e.key) : held.delete(e.key); } else if (on && !e.repeat && (e.key === ' ' || e.key === 'Enter')) { e.preventDefault(); game.shoot(...game.state.aim); } };
    let run = 0, last = performance.now(); (function frame(now = performance.now()) { const dt = Math.min(.05, Math.max(0, now - last) / 1000), [x, y] = game.state.aim, v = 190 * dt; last = now; if (held.size) game.aim(Math.max(4, Math.min(316, x + v * (held.has('ArrowRight') - held.has('ArrowLeft')))), Math.max(4, Math.min(200, y + v * (held.has('ArrowDown') - held.has('ArrowUp'))))); if (!document.hidden) game.step(dt); game.draw(); run = requestAnimationFrame(frame); })();
    addEventListener('keydown', keys); addEventListener('keyup', keys); cleanup = () => { cancelAnimationFrame(run); removeEventListener('keydown', keys); removeEventListener('keyup', keys); };
    return [el('div', { className: 'tvset' }, el('div', { className: 'tube-glass' }, c), el('div', { className: 'knobs' }, el('i', {}), el('i', {}), el('b', {}))), el('div', { className: 'under-tv' }, el('h1', { id: 'pageTitle', textContent: 'Pigeon Patrol' }), el('p', { textContent: 'Shoo as many pigeons off the skyline as you can in 45 seconds. Hits in a row are worth more, and gold ones are worth a lot. Nobody gets hurt.' }))];
  },

  async mac() {
    if (!document.querySelector('#pixelFont')) document.head.append(el('link', { id: 'pixelFont', rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@500&display=swap' }));
    const m = (await import('./desk.js')).oldMac(el); cleanup = m.stop; return [el('h1', { id: 'pageTitle', className: 'unseen', textContent: 'The old Mac' }), m.node];
  },

  async book() {
    const m = (await import('./desk.js')).designBook(el); cleanup = m.stop;
    return [el('div', { className: 'lede' }, el('h1', { id: 'pageTitle', textContent: 'Design book' }), el('div', {}, el('p', { textContent: 'Logos, screens, storyboards, and shirts, redrawn in pencil from the finished work. Click a page to turn it.' }))), m.node];
  },

  index() {
    const thumb = (p) => p.kind === 'shop' ? 'img/shop/ph-deadmaus.webp' : p.kind === 'tv' ? 'img/work/amg7.webp' : (p.sections.find((s) => !s.images[0].plain) || p.sections[0]).images[0].src;
    return [el('div', { className: 'lede' }, el('h1', { id: 'pageTitle', textContent: 'All the work' })),
      el('ul', { className: 'index' }, ...PAGES.map((p) => el('li', {}, el('a', { href: `#${p.id}` }, el('h2', { textContent: p.title }), el('img', { src: thumb(p), alt: '', loading: 'lazy' })))))];
  },
};

/* ---------- hidden things ---------- */
const noise = createNoises(), finds = createFinds({ el, dock: $('dock'), onAll: () => { loft?.gold(true); setTimeout(() => noise('secret'), 600); } });
const SPRAY = { colors: [['Lime', '#b6f03c'], ['White', '#f4f2ed'], ['Pink', '#ff3d8b'], ['Orange', '#ff8a1f'], ['Blue', '#2fb4ff'], ['Purple', '#9b5cff'], ['Black', '#0b0b0e']], sizes: [['Thin', 12], ['Medium', 26], ['Fat', 48]] };
function startSpray() {
  const bar = $('spray'), pick = (set, b) => set.forEach((q) => q.setAttribute('aria-pressed', q === b));
  const colors = SPRAY.colors.map(([n, c]) => { const b = el('button', { type: 'button', className: 'can', onclick: () => { loft.paint.color = c; pick(colors, b); } }); b.style.setProperty('--c', c); b.setAttribute('aria-label', n); return b; }), sizes = SPRAY.sizes.map(([n, v]) => { const b = el('button', { type: 'button', className: 'btn', textContent: n, onclick: () => { loft.paint.size = v; pick(sizes, b); } }); return b; });
  bar.replaceChildren(el('div', {}, ...colors), el('div', {}, ...sizes), el('div', {}, el('button', { type: 'button', className: 'btn', textContent: 'Undo', onclick: () => loft.paint.undo() }), el('button', { type: 'button', className: 'btn', textContent: 'Clear', onclick: () => loft.paint.clear() }), el('button', { type: 'button', className: 'btn btn-main', textContent: 'Done', onclick: stopSpray })));
  colors[0].click(); sizes[1].click(); bar.hidden = false; deck.hidden = true; body.classList.add('painting'); $('hint').classList.add('gone'); loft.spray(true); finds.say('Paint the wall. Only you will see it.', 4200);
}
function stopSpray() { $('spray').hidden = true; body.classList.remove('painting'); loft.spray(false); $('view').focus({ preventScroll: true }); }
function party() { if (!inside || !loft) return; const on = loft.party(); if (on) { noise('secret'); finds.found('party') || finds.say('Party mode. Same code turns it off.'); if (!sound.playing && own) spin(sound.index); } else finds.say('Party’s over.'); }
const TOYS = { // what happens when you click something in the room
  deck: () => { if (own) { noise('switch'); $('soundBtn').click(); } else openDeck(); finds.found('deck'); }, paint: () => { startSpray(); finds.found('paint'); },
  bat: () => { noise('lamp'); loft.face([-3.9, 2.35, .25]); loft.bat(); setTimeout(() => finds.found('bat'), 2600); },
  mets: () => { noise('bat'); noise('crowd'); loft.face([-3.9, 2.2, .1]); loft.fireworks(); finds.found('mets') || finds.say('That one is in the river.'); },
  sign: () => { noise('switch'); loft.sign(); finds.found('sign'); },
};
const CODE = ['ArrowUp', 'ArrowUp', 'ArrowDown', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight', 'b', 'a']; let typed = [], taps = [];
addEventListener('keydown', (e) => { if (!page.hidden || !inside) return; typed = [...typed, e.key.length === 1 ? e.key.toLowerCase() : e.key].slice(-CODE.length); if (typed.join() === CODE.join()) { typed = []; party(); } });
$('logo').onclick = () => { const t = performance.now(); taps = [...taps.filter((q) => t - q < 2200), t]; if (taps.length >= 5) { taps = []; party(); } };

/* ---------- the record player ---------- */
const deck = $('deck'), own = OWN_MUSIC, sound = own ? createSound() : createTube($('tube')), clock = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
$('tube').hidden = own; $('record').hidden = !own; $('subscribe').href = ARTIST_LINK;
TRACKS.forEach((q, i) => $('crate').append(el('button', { type: 'button', onclick: () => spin(i) }, el('i', { textContent: i + 1 }), el('b', { textContent: q.title }), el('i', { textContent: clock(q.seconds) }))));
let shown = -1, told = -1, fade = 0;
// With our own music there is no player to open: the turntables and the button up top turn it on and off.
// Each song introduces itself for a few seconds, with OMA's credit and links and a way to skip.
const np = $('np'); $('npSub').href = ARTIST_LINK; $('npNext').onclick = () => spin(sound.index + 1);
const rest = (ms = 7000) => { clearTimeout(fade); fade = setTimeout(() => (np.matches(':hover,:focus-within') ? rest(1500) : np.classList.remove('on')), ms); };
function nowPlaying() {
  if (!own) return;
  if (!sound.playing) { told = -1; if (!np.matches(':focus-within')) np.classList.remove('on'); return; }
  if (body.classList.contains('waiting') || $('hello').classList.contains('on') || !page.hidden || told === sound.index) return; // after the door and the welcome
  told = sound.index; $('npSong').textContent = TRACKS[told].title; $('npFrom').textContent = `Cover by OMA. Original by ${TRACKS[told].from}${TRACKS[told].from.endsWith('.') ? '' : '.'}`; np.classList.add('on'); rest();
}
function showDeck() {
  deck.classList.toggle('playing', sound.playing); $('soundBtn').textContent = sound.playing ? 'Pause music' : 'Play music'; $('play').textContent = sound.playing ? 'Pause' : 'Play';
  $('clock').textContent = `${clock(sound.time)} / ${clock(sound.length)}`; if (!$('seek').matches(':active')) $('seek').value = sound.time / sound.length * 1000;
  $('adNote').hidden = !sound.ad; nowPlaying();
  if (shown === sound.index) return;
  shown = sound.index; $('song').textContent = TRACKS[shown].title; $('artist').textContent = TRACKS[shown].artist;
  const list = $('crate'); [...list.children].forEach((b, i) => b.setAttribute('aria-pressed', i === shown)); const b = list.children[shown]; list.scrollTop = b.offsetTop - list.clientHeight / 2 + b.offsetHeight / 2;
}
sound.onchange(showDeck); showDeck();
function spin(i) { $('deckNote').hidden = true; return sound.play(i).catch(() => { $('deckNote').hidden = false; if (own) finds.say('The music isn’t loading. An ad blocker or your network may be stopping it.', 6000); }); }
function openDeck() {
  $('hint').classList.add('gone'); $('hello').classList.remove('on'); deck.hidden = false; deck.classList.remove('mini'); $('deckClose').setAttribute('aria-label', own ? 'Close the record player' : 'Shrink the record player');
  shown = -1; showDeck(); $('play').focus({ preventScroll: true });
  if (!sound.playing) spin(sound.index);
}
$('soundBtn').onclick = () => (sound.playing ? sound.pause() : own || !deck.hidden ? spin(sound.index) : openDeck());
$('play').onclick = () => (sound.playing ? sound.pause() : spin(sound.index));
$('prev').onclick = () => sound.back(); $('next').onclick = () => spin(sound.index + 1);
$('seek')[own ? 'oninput' : 'onchange'] = (e) => sound.seek(e.target.value / 1000); $('vol').oninput = (e) => sound.setVolume(e.target.value / 100);
// Our own music keeps playing when the player closes. YouTube's has to stay visible, so it shrinks to a corner first.
$('deckClose').onclick = () => {
  if (own) deck.hidden = true;
  else if (sound.playing && !deck.classList.contains('mini')) { deck.classList.add('mini'); $('deckClose').setAttribute('aria-label', 'Stop the music'); } else { sound.stop(); deck.hidden = true; }
  (lastPin?.isConnected ? lastPin : $('view')).focus({ preventScroll: true });
};

/* ---------- moving between the loft and a page ---------- */
// Every page has its own address (#shop, #videos...), so links and the browser's Back button work.
const menu = el('select', { 'aria-label': 'Go to', onchange: () => { location.hash = menu.value; } }, el('option', { value: 'work', textContent: 'All the work' }), ...PAGES.map((p) => el('option', { value: p.id, textContent: p.title })));
$('nav').append(menu);

const HIDDEN = { arcade: 'DeadMaus', drums: 'Drum machine', pigeons: 'Pigeon Patrol', mac: 'The old Mac', book: 'Design book' }; // pages you only reach by finding them
async function go() {
  const [id, filter] = decodeURIComponent(location.hash.slice(1)).split('/'), p = HIDDEN[id] ? { id, kind: id, title: HIDDEN[id] } : PAGES.find((x) => x.id === id), mine = ++trip;
  cleanup?.(); cleanup = null;
  if (!p && id !== 'work') { // back to the loft
    if (page.hidden) return;
    body.classList.remove('reading', 'leaving');
    loft?.pause(false); sound.hold(false);
    await wait(420);
    if (mine !== trip) return;
    page.hidden = true; $('pageBody').replaceChildren();
    $('loft').inert = !inside;
    document.title = 'Jason Ackerman | The Loft';
    (lastPin?.isConnected ? lastPin : $('view')).focus({ preventScroll: true });
    return;
  }
  const first = page.hidden;
  if (first) { body.classList.add('leaving'); $('loft').inert = true; await wait(480); if (mine !== trip) return; }
  const made = await build[p ? p.kind || 'standard' : 'index'](p, filter); if (mine !== trip) return;
  $('pageBody').replaceChildren(...made.filter(Boolean)); $('pageBody').className = `page-body${p && HIDDEN[p.id] ? ` play-${p.id}` : ''}`;
  sound.hold(!!p && (p.kind === 'tv' || !!p.video || p.kind === 'drums')); // videos have their own sound
  $('credits').hidden = !!p;
  menu.value = p ? p.id : 'work'; menu.hidden = !!HIDDEN[id]; if (HIDDEN[id]) finds.found(id);
  document.title = `${p ? p.title : 'All the work'} | Jason Ackerman`;
  page.hidden = false; page.scrollTop = 0;
  void page.offsetWidth; // let the fade start from the beginning
  body.classList.add('reading'); body.classList.remove('leaving');
  $('back').focus({ preventScroll: true });
  if (first) { await wait(600); if (mine === trip) loft?.pause(true); }
}
addEventListener('hashchange', go);
$('back').onclick = (e) => { e.preventDefault(); history.pushState(null, '', location.pathname + location.search); go(); if (!inside && loft) enter(true); };
addEventListener('popstate', () => { if (!location.hash) go(); });
addEventListener('keydown', (e) => { if (e.key !== 'Escape') return; if (!page.hidden) $('back').click(); else if (!$('spray').hidden) stopSpray(); else if (!deck.hidden && !deck.classList.contains('mini')) $('deckClose').click(); });

/* ---------- time of day ---------- */
// Uses only the visitor's clock: estimates sunrise and sunset for the season.
function localTime(d = new Date()) {
  const y = d.getFullYear(), jan = -new Date(y, 0, 1).getTimezoneOffset(), jul = -new Date(y, 6, 1).getTimezoneOffset();
  const south = jan > jul, saving = -d.getTimezoneOffset() > Math.min(jan, jul) ? 1 : 0;
  const day = (d - new Date(y, 0, 1)) / 864e5, swing = 1.45 * Math.cos((day - 172) / 365 * 2 * Math.PI) * (south ? -1 : 1);
  const rise = 6 + saving - swing, set = 18 + saving + swing, h = d.getHours() + d.getMinutes() / 60;
  if (h < rise - .6 || h > set + .7) return 'night';
  if (h < rise + 2.5) return 'morning';
  return h > set - 1.7 ? 'sunset' : 'day';
}
const asked = new URLSearchParams(location.search).get('time'), fixed = TIMES.includes(asked); // ?time=sunset, for testing
if (!fixed) setInterval(() => loft?.setTime(localTime()), 60000);

/* ---------- start ---------- */
const startTime = fixed ? asked : localTime();
const alley = createAlley({ root: $('alley'), time: startTime, calm, onBuzz: (n, wait) => { noise('buzzer'); finds.found('buzzer'); return noise.speak(`sfx/buzzer-${n}.mp3`, wait); }, onOpen: () => noise.hush() });
let ready = false, knocked = false;
$('loft').inert = true; // nothing inside can be reached until the door opens

async function enter(quick) {
  if (inside) return;
  if (!ready) { knocked = true; $('knock').textContent = 'Opening'; return; } // the loft is still loading: open as soon as it can
  inside = true;
  if (own) { sound.door(quick ? 1 : 0); sound.play().catch(() => {}); } // muffled through the door, clear once you are in
  if (!quick) await alley.open(loft, own ? sound.door : () => {});
  if (own) sound.door(1);
  loft.peek(0); alley.remove(); body.classList.remove('waiting'); $('loft').inert = !page.hidden; loft.start();
  if (!page.hidden || !deck.hidden) return;
  $('hello').classList.add('on'); setTimeout(() => $('hello').classList.remove('on'), 4200);
}
$('enter').onclick = () => enter();
$('skip').onclick = () => (inside ? alley.finish() : enter(true));
go();

try {
  const { createLoft } = await import('./studio.js');
  loft = await createLoft({
    canvas: $('view'), pins: $('pins'), list: PINS, time: startTime, sound, noise,
    onPick: (p, b) => { lastPin = b; if (TOYS[p.id]) TOYS[p.id](); else if (HIDDEN[p.id]) location.hash = p.id; else location.hash = p.filter ? `${p.page}/${p.filter}` : p.page; },
    onMove: () => { $('hint').classList.add('gone'); $('hello').classList.remove('on'); },
  });
  if (!page.hidden) loft.pause(true);
  if (finds.all) loft.gold(true);
  ready = true; $('skip').hidden = false;
  $('knock').textContent = matchMedia('(pointer: coarse)').matches ? 'Tap the door' : 'Click the door';
  if (knocked) enter();
} catch (err) {
  // No 3D on this device: the work is still one click away.
  console.error(err);
  $('knock').textContent = 'See the work';
  $('enter').setAttribute('aria-label', 'See the work');
  $('enter').onclick = () => { location.hash = 'work'; };
  if (knocked) location.hash = 'work';
  $('back').hidden = true;
}
