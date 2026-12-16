// The record player. Music comes from Spotify's own player, which loads only when
// someone opens the turntables. Nothing else in the loft makes a sound.
import { RECORDS } from './content.js';

export function createSound(holder) {
  let player = null, loading = null, at = 0, playing = false, wanted = false;
  const told = new Set(), tell = () => told.forEach((f) => f());

  function load() {
    return loading ||= new Promise((done, fail) => {
      const spot = holder.appendChild(document.createElement('div')), late = setTimeout(() => fail(new Error('Spotify did not answer')), 15000);
      window.onSpotifyIframeApiReady = (api) => api.createController(spot, { uri: RECORDS[at].uri, width: '100%', height: 152, theme: 'dark' }, (c) => {
        player = c;
        c.addListener('ready', () => { clearTimeout(late); done(c); });
        c.addListener('playback_update', ({ data }) => { const now = !data.isPaused && !data.isBuffering; if (now && !wanted) { if (held) return c.pause(); wanted = true; } if (data.isPaused) wanted = false; if (now !== playing) { playing = now; tell(); } });
      });
      const s = document.createElement('script'); s.src = 'https://open.spotify.com/embed/iframe-api/v1'; s.async = true; s.onerror = () => { clearTimeout(late); fail(new Error('Spotify is blocked')); }; document.head.append(s);
    }).catch((e) => { loading = null; holder.replaceChildren(); throw e; });
  }
  let held = false; // true while a page with its own video is open

  const api = {
    onchange: (f) => told.add(f),
    get playing() { return playing; }, get index() { return at; },
    open: load,
    async play(i = at) {
      const fresh = i !== at; at = i; wanted = true; tell();
      const had = !!player, c = await load();
      if (had && fresh) c.loadUri(RECORDS[at].uri);
      if (wanted) fresh || !had ? c.play() : c.resume();
    },
    pause() { wanted = false; player?.pause(); },
    hold(v) { held = v; if (v) api.pause(); },
    // Spotify doesn't share the sound itself, so the lights keep time at the record's tempo.
    beat(now) { const t = (now * RECORDS[at].bpm / 60) % 1; return Math.exp(-4.2 * t); },
  };
  return api;
}
