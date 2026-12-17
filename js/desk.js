// Two things on the desk: the old Mac and the design book.
import { DESIGNS, GUESTBOOK, MAC } from './content.js';

// Sign it, and read what other people wrote. Notes show up once Jason approves them.
function guestBook(el) {
  const preview = !GUESTBOOK && ['localhost', '127.0.0.1'].includes(location.hostname); if (!GUESTBOOK && !preview) return '';
  const name = el('input', { name: 'name', maxLength: 40, required: true, autocomplete: 'name' }), note = el('textarea', { name: 'note', maxLength: 240, rows: 3, required: true }), trap = el('input', { name: 'website', tabIndex: -1, autocomplete: 'off', className: 'trap' }), go = el('button', { type: 'submit', textContent: 'Sign the guest book' }), word = el('p', { role: 'status' }), list = el('ul', { className: 'notes' });
  trap.setAttribute('aria-hidden', 'true'); const form = el('form', {}, el('label', {}, 'Your name', name), el('label', {}, 'Your note', note), trap, go);
  form.onsubmit = async (e) => {
    e.preventDefault(); if (!name.value.trim() || !note.value.trim()) { word.textContent = 'Add your name and a note first.'; return; } go.disabled = true; word.textContent = 'Signing…';
    try {
      const d = preview ? { ok: true } : await (await fetch(GUESTBOOK, { method: 'POST', body: JSON.stringify({ name: name.value, note: note.value, website: trap.value }) })).json(); if (!d.ok) throw d; // sent as plain text, so no extra permission check is needed
      form.hidden = true; word.textContent = preview ? 'This is a preview, so nothing was saved.' : 'Thanks for signing. Your note shows up here once I’ve read it.';
    } catch (err) { go.disabled = false; word.textContent = err.busy ? 'The book is busy right now. Try again in an hour.' : 'That didn’t go through. Your note is still here, so try again.'; }
  };
  const show = (notes) => { list.replaceChildren(...notes.map((n) => el('li', {}, el('q', { textContent: n.note }), el('b', { textContent: n.name })))); };
  if (!preview) fetch(GUESTBOOK).then((r) => r.json()).then((d) => show(d.notes || [])).catch(() => {});
  return el('div', { className: 'guests' }, el('h3', { textContent: 'Guest book' }), form, word, list);
}

export function oldMac(el) {
  let z = 10, timer = 0; const desk = el('div', { className: 'mac-desk' }), icons = el('div', { className: 'mac-icons' }), wins = new Map();
  function open(id) {
    const f = MAC.find((q) => q.id === id); let w = wins.get(id);
    if (w) { w.style.zIndex = ++z; w.hidden = false; w.querySelector('button').focus(); return; }
    const shut = el('button', { type: 'button', className: 'mac-x', onclick: () => { w.hidden = true; icons.querySelector(`[data-id="${id}"]`)?.focus(); } }); shut.setAttribute('aria-label', `Close ${f.name}`);
    const bar = el('div', { className: 'mac-bar' }, shut, el('span', { textContent: f.name }));
    const body = el('div', { className: 'mac-body' }, ...(f.text || []).map((t) => el('p', { textContent: t })), f.links && el('ul', {}, ...f.links.map(([t, href]) => el('li', {}, el('a', { href, textContent: t, ...(href.startsWith('#') ? {} : { target: '_blank', rel: 'noopener' }) })))), f.guestbook && guestBook(el));
    w = el('div', { className: 'mac-win', role: 'region' }, bar, body); w.setAttribute('aria-label', f.name); const n = wins.size; w.style.cssText = `left:${4 + n % 4 * 3}%;top:${8 + n % 3 * 4}%;z-index:${++z}`; wins.set(id, w); desk.append(w);
    let from = null; bar.onpointerdown = (e) => { if (e.target === shut) return; w.style.zIndex = ++z; bar.setPointerCapture(e.pointerId); from = [e.clientX - w.offsetLeft, e.clientY - w.offsetTop]; };
    bar.onpointermove = (e) => { if (!from) return; w.style.left = `${Math.max(0, Math.min(desk.clientWidth - 60, e.clientX - from[0]))}px`; w.style.top = `${Math.max(24, Math.min(desk.clientHeight - 30, e.clientY - from[1]))}px`; }; bar.onpointerup = bar.onpointercancel = () => { from = null; }; w.onpointerdown = () => { w.style.zIndex = ++z; };
    shut.focus({ preventScroll: true });
  }
  MAC.forEach((f) => { const b = el('button', { type: 'button', className: `mac-icon ${f.icon}`, onclick: () => open(f.id) }, el('i', {}), el('span', { textContent: f.name })); b.dataset.id = f.id; icons.append(b); });
  const boot = el('div', { className: 'mac-boot' }, el('div', { className: 'mac-face' }), el('p', { textContent: 'Welcome' }));
  desk.append(el('div', { className: 'mac-menu' }, el('b', { textContent: 'The Loft' }), el('span', { textContent: new Date().toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }) })), icons, boot);
  timer = setTimeout(() => { boot.remove(); open(MAC[0].id); }, 1500);
  return { node: el('div', { className: 'mac' }, el('div', { className: 'mac-glass' }, desk), el('div', { className: 'mac-chin' }, el('i', {}))), stop() { clearTimeout(timer); } };
}

export function designBook(el) {
  const one = matchMedia('(max-width: 700px)').matches, per = one ? 1 : 2, n = Math.ceil(DESIGNS.length / per), still = matchMedia('(prefers-reduced-motion: reduce)').matches; let at = 0, busy = 0;
  const side = (d) => el('div', { className: 'leaf-in' }, ...(d ? [el('img', { src: `img/sketchbook/${d.image}.webp`, alt: `Pencil drawing: ${d.name}`, width: 1050, height: 1400 }), el('p', { textContent: d.name })] : [el('p', { className: 'blank', textContent: 'More to come' })]));
  const left = el('div', { className: 'pg left', hidden: one }), right = el('div', { className: 'pg right' }), flap = el('div', { className: 'pg flap', hidden: true }), count = el('span', { className: 'clock', 'aria-live': 'polite' });
  const L = (i) => side(DESIGNS[i * 2]), R = (i) => side(DESIGNS[one ? i : i * 2 + 1]), ready = new Set();
  const fetchAhead = () => { for (let i = at * per; i < (at + 2) * per && i < DESIGNS.length; i++) if (!ready.has(i)) { ready.add(i); new Image().src = `img/sketchbook/${DESIGNS[i].image}.webp`; } };
  const show = () => { if (!one) left.replaceChildren(L(at)); right.replaceChildren(R(at)); count.textContent = one ? `Page ${at + 1} of ${n}` : `Pages ${at * 2 + 1} and ${at * 2 + 2} of ${n * 2}`; prev.disabled = at === 0; next.disabled = at === n - 1; fetchAhead(); };
  function turn(d) {
    const to = at + d; if (to < 0 || to >= n || busy) return;
    const was = at; at = to; if (one || still) { show(); return; }
    flap.hidden = false; flap.className = `pg flap ${d > 0 ? 'fwd' : 'back'}`; flap.replaceChildren(el('div', { className: 'front' }, d > 0 ? R(was) : L(was)), el('div', { className: 'rear' }, d > 0 ? L(to) : R(to)));
    (d > 0 ? right : left).replaceChildren(d > 0 ? R(to) : L(to)); busy = setTimeout(() => { busy = 0; flap.hidden = true; show(); }, 620);
  }
  const prev = el('button', { className: 'btn', type: 'button', textContent: 'Previous', onclick: () => turn(-1) }), next = el('button', { className: 'btn', type: 'button', textContent: 'Next', onclick: () => turn(1) });
  left.onclick = () => turn(-1); right.onclick = () => turn(1); const keys = (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d && !e.target.closest('select')) { e.preventDefault(); turn(d); } }; addEventListener('keydown', keys);
  show();
  return { node: el('div', {}, el('div', { className: `book${one ? ' one' : ''}` }, left, right, flap), el('div', { className: 'keys' }, prev, next, count)), stop() { removeEventListener('keydown', keys); clearTimeout(busy); } };
}
