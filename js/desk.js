// Two things on the desk: the old Mac and the design book.
import { DESIGNS, MAC } from './content.js';

export function oldMac(el) {
  let z = 10, timer = 0; const desk = el('div', { className: 'mac-desk' }), icons = el('div', { className: 'mac-icons' }), wins = new Map();
  function open(id) {
    const f = MAC.find((q) => q.id === id); let w = wins.get(id);
    if (w) { w.style.zIndex = ++z; w.hidden = false; w.querySelector('button').focus(); return; }
    const shut = el('button', { type: 'button', className: 'mac-x', onclick: () => { w.hidden = true; icons.querySelector(`[data-id="${id}"]`)?.focus(); } }); shut.setAttribute('aria-label', `Close ${f.name}`);
    const bar = el('div', { className: 'mac-bar' }, shut, el('span', { textContent: f.name }));
    const body = el('div', { className: 'mac-body' }, ...(f.text || []).map((t) => el('p', { textContent: t })), f.links && el('ul', {}, ...f.links.map(([t, href]) => el('li', {}, el('a', { href, textContent: t, ...(href.startsWith('#') ? {} : { target: '_blank', rel: 'noopener' }) })))));
    w = el('div', { className: 'mac-win', role: 'region' }, bar, body); w.setAttribute('aria-label', f.name); const n = wins.size; w.style.cssText = `left:${6 + n * 5 % 24}%;top:${9 + n * 7 % 30}%;z-index:${++z}`; wins.set(id, w); desk.append(w);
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
  let at = 0, busy = 0; const n = Math.ceil(DESIGNS.length / 2);
  const side = (d) => el('div', { className: 'leaf-in' }, ...(d ? [el('img', { src: `img/sketch/${d.image}.webp`, alt: `${d.name} design` }), el('p', { textContent: d.name })] : [el('p', { className: 'blank', textContent: 'More to come' })]));
  const left = el('div', { className: 'pg left' }), right = el('div', { className: 'pg right' }), flap = el('div', { className: 'pg flap', hidden: true }), count = el('span', { className: 'clock', 'aria-live': 'polite' });
  const show = () => { left.replaceChildren(side(DESIGNS[at * 2])); right.replaceChildren(side(DESIGNS[at * 2 + 1])); count.textContent = `Pages ${at * 2 + 1} and ${at * 2 + 2} of ${n * 2}`; prev.disabled = at === 0; next.disabled = at === n - 1; };
  function turn(d) {
    const to = at + d; if (to < 0 || to >= n || busy) return;
    const was = at; at = to; if (matchMedia('(prefers-reduced-motion: reduce)').matches) { show(); return; }
    flap.hidden = false; flap.className = `pg flap ${d > 0 ? 'fwd' : 'back'}`; const a = el('div', { className: 'front' }, side(DESIGNS[d > 0 ? was * 2 + 1 : was * 2])), b = el('div', { className: 'rear' }, side(DESIGNS[d > 0 ? to * 2 : to * 2 + 1])); flap.replaceChildren(a, b);
    (d > 0 ? right : left).replaceChildren(side(DESIGNS[d > 0 ? to * 2 + 1 : to * 2])); busy = setTimeout(() => { busy = 0; flap.hidden = true; show(); }, 620);
  }
  const prev = el('button', { className: 'btn', type: 'button', textContent: 'Previous', onclick: () => turn(-1) }), next = el('button', { className: 'btn', type: 'button', textContent: 'Next', onclick: () => turn(1) });
  left.onclick = () => turn(-1); right.onclick = () => turn(1); const keys = (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d && !e.target.closest('select')) { e.preventDefault(); turn(d); } }; addEventListener('keydown', keys);
  show(); DESIGNS.forEach((d) => { new Image().src = `img/sketch/${d.image}.webp`; });
  return { node: el('div', {}, el('div', { className: 'book' }, left, right, flap), el('div', { className: 'keys' }, prev, next, count)), stop() { removeEventListener('keydown', keys); clearTimeout(busy); } };
}
