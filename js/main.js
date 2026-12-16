import { STOPS, ABOUT, TIMES } from './content.js';

const $ = (id) => document.getElementById(id);
const body = document.body;
let studio = null, lastPin = null;

$('name').textContent = ABOUT.name;
$('line').textContent = ABOUT.line;
body.classList.add('waiting');

/* ---------- one project, as a page fragment ---------- */
function el(tag, props = {}, ...kids) {
  const n = Object.assign(document.createElement(tag), props);
  n.append(...kids);
  return n;
}
function shots(images) {
  return el('div', { className: 'shots' }, ...images.map((p) => {
    const f = el('figure', { className: p.plain ? 'plain' : '' }, el('img', { src: p.src, alt: p.alt, loading: 'lazy' }));
    if (p.caption) f.append(el('figcaption', { textContent: p.caption }));
    return f;
  }));
}
function work(stop, titleId) {
  const a = el('article', { className: 'work' }, el('h2', { textContent: stop.title, id: titleId || '' }));
  stop.text.forEach((t) => a.append(el('p', { textContent: t })));
  for (const v of stop.videos || []) {
    a.append(el('figure', { className: 'clip' },
      el('div', { className: 'reel' }, el('iframe', { src: `https://player.vimeo.com/video/${v.id}?dnt=1&title=0&byline=0&portrait=0`, title: v.title, loading: 'lazy', allow: 'fullscreen; picture-in-picture' })),
      el('figcaption', { textContent: v.title })));
  }
  if (stop.images.length) a.append(shots(stop.images));
  for (const m of stop.more || []) a.append(el('h3', { textContent: m.title }), el('p', { textContent: m.text }), shots(m.images));
  return a;
}

/* ---------- panel ---------- */
function openStop(stop) {
  lastPin = document.activeElement;
  $('panelBody').replaceChildren(work(stop, 'panelTitle'));
  $('panel').scrollTop = 0;
  $('panel').inert = false;
  body.classList.add('open');
  studio?.focus(stop);
  $('close').focus({ preventScroll: true });
}
function closeStop() {
  if (!body.classList.contains('open')) return;
  body.classList.remove('open');
  $('panel').inert = true;
  $('panelBody').replaceChildren(); // also stops the video
  studio?.release();
  (lastPin?.isConnected ? lastPin : $('view')).focus({ preventScroll: true });
}
$('close').onclick = closeStop;
addEventListener('keydown', (e) => { if (e.key === 'Escape') closeStop(); });

/* ---------- plain list ---------- */
function showList(on) {
  closeStop();
  if (on && !$('listBody').childElementCount) $('listBody').append(...STOPS.map((s) => work(s)));
  $('list').hidden = !on;
  studio?.pause(on);
  history.replaceState(null, '', on ? '#work' : location.pathname + location.search);
  (on ? $('toRoom') : $('toList')).focus({ preventScroll: true });
}
$('toList').onclick = () => showList(true);
$('toRoom').onclick = () => showList(false);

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
const asked = new URLSearchParams(location.search).get('time');
let time = TIMES.some((t) => t.id === asked) ? asked : localTime();
function showTime(id) {
  time = id;
  for (const b of $('times').children) b.setAttribute('aria-pressed', b.dataset.time === id);
  studio?.setTime(id);
}
$('times').append(...TIMES.map((t) => { const b = el('button', { type: 'button', textContent: t.label }); b.dataset.time = t.id; b.onclick = () => showTime(t.id); return b; }));
showTime(time);

/* ---------- start ---------- */
function enter() {
  $('intro').classList.add('gone');
  $('intro').inert = true;
  body.classList.remove('waiting');
  studio.start();
}
$('enter').onclick = enter;
if (location.hash === '#work') showList(true);

try {
  const { createStudio } = await import('./studio.js');
  studio = await createStudio({ canvas: $('view'), pins: $('pins'), stops: STOPS, time, onPick: openStop, onMove: () => $('hint').classList.add('gone') });
  if (!$('list').hidden) studio.pause(true);
  $('enter').disabled = false;
  $('enter').textContent = 'Step inside';
} catch (err) {
  // No 3D on this device: the work is still one click away.
  console.error(err);
  $('enter').disabled = false;
  $('enter').textContent = 'See the work';
  $('enter').onclick = () => showList(true);
  $('toRoom').hidden = true;
}
