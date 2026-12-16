// The stand-in record player: OMA's mix on YouTube, with our track list jumping to each
// song. It loads only when someone asks for music. See OWN_MUSIC in content.js.
import { MIX, TRACKS } from './content.js';

export function createSound(holder) {
  let player = null, loading = null, at = 0, playing = false, wanted = false, held = false, resume = false, jump = null, asked = 0, volume = 80, timer = 0, from = null, made = 0, steady = 0, last = 0, reloaded = false, waits = 0, ad = false;
  const told = new Set(), tell = () => told.forEach((f) => f());
  const now = () => player?.getCurrentTime?.() || 0, song = (t) => TRACKS.findLastIndex((q) => t >= q.start - .3);
  const busy = () => ![0, 1, 2, 5].includes(player?.getPlayerState?.()); // loading, or showing an ad
  const reload = (t) => { reloaded = true; asked = performance.now(); player.loadVideoById({ videoId: MIX, startSeconds: t }); }; // slower, but the song survives any ad
  const go = (t) => { jump = t; steady = 0; reloaded = false; asked = performance.now(); if (busy()) reload(t); else { player.seekTo(t, true); player.playVideo(); } };
  const drop = () => { try { player?.destroy(); } catch { /* already gone */ } player = loading = null; holder.replaceChildren(); };

  function load() {
    return loading ||= new Promise((done, fail) => {
      const late = setTimeout(() => fail(new Error('YouTube did not answer')), 15000);
      const make = () => {
        made = from ?? TRACKS[at].start; from = null; jump = null;
        player = new YT.Player(holder.appendChild(document.createElement('div')), {
          host: 'https://www.youtube-nocookie.com', videoId: MIX, width: '100%', height: '100%',
          playerVars: { playsinline: 1, rel: 0, origin: location.origin, start: Math.floor(made) },
          events: {
            onReady: () => { clearTimeout(late); player.setVolume(volume); timer ||= setInterval(tick, 400); done(player); },
            onStateChange: ({ data }) => {
              const S = YT.PlayerState;
              if (data === S.PLAYING) { if (held) return player.pauseVideo(); wanted = true; }
              if (data === S.PAUSED && performance.now() - asked > 2500) wanted = false; // jumping to a song also reports a pause
              if (data === S.ENDED) { if (now() > TRACKS.at(-1).start) { at = 0; go(0); } return; } // ads report an end too
              if (wanted !== playing) playing = wanted; // while an ad runs the player says "not started", so trust what was asked for
              tell();
            },
            onError: () => { wanted = playing = false; tell(); fail(new Error('The video is not available')); },
          },
        });
      };
      if (window.YT?.Player) return make();
      window.onYouTubeIframeAPIReady = make; const s = document.createElement('script'); s.src = 'https://www.youtube.com/iframe_api'; s.onerror = () => { clearTimeout(late); fail(new Error('YouTube is blocked')); }; document.head.append(s);
    }).catch((e) => { drop(); throw e; });
  }
  function tick() {
    waits = wanted && busy() ? waits + 1 : 0; if ((waits > 5) !== ad) { ad = !ad; tell(); }
    if (player?.getPlayerState?.() !== 1) return;
    const t = now();
    if (jump !== null) { // an ad can swallow a jump, so wait until the song has really been running for a moment
      steady = t > jump + .2 && t < jump + 12 ? steady + 1 : 0;
      if (steady < 3) { if (!reloaded && performance.now() - asked > 3000) reload(jump); return; }
      jump = null;
    } else if (t < 60 && last > 90) return; // an ad in the middle of the mix reports its own clock
    last = t; at = Math.max(0, song(t)); tell();
  }

  const api = {
    own: false, onchange: (f) => told.add(f),
    get playing() { return playing; }, get ad() { return ad && playing; }, get index() { return at; }, get length() { return TRACKS[at].seconds; }, get time() { return jump !== null ? 0 : Math.min(TRACKS[at].seconds, Math.max(0, (player?.getCurrentTime ? now() : from ?? 0) - TRACKS[at].start)); },
    async play(i = at) {
      i = (i + TRACKS.length) % TRACKS.length; const fresh = i !== at; if (fresh) from = null; at = i; tell();
      const p = await load(); if (held) return;
      wanted = playing = true; tell();
      if (p !== player) return; // closed again while it was loading
      if (made !== null) { const t = made; made = null; if (song(t) === at) p.playVideo(); else go(TRACKS[at].start); } else if (fresh) go(TRACKS[at].start); else p.playVideo();
    },
    pause() {
      wanted = false; if (playing) { playing = false; tell(); }
      if (!player?.getPlayerState) return;
      const p = player; if (busy()) api.stop(); else { p.pauseVideo(); setTimeout(() => { if (p === player && !wanted && p.getPlayerState?.() !== 2) api.stop(); }, 500); } // the only sure way to silence an ad is to take the player away
    },
    stop() { wanted = false; if (playing) { playing = false; tell(); } if (player?.getPlayerState) { const t = now(); from = jump === null && song(t) === at ? t : null; } drop(); },
    back() { if (player && !busy() && api.time > 4) go(TRACKS[at].start); else api.play(at - 1); },
    seek(p) { if (player) go(TRACKS[at].start + p * TRACKS[at].seconds); },
    setVolume(v) { volume = v * 100; player?.setVolume?.(volume); },
    hold(v) { held = v; if (v) { resume = playing; api.stop(); } else if (resume) { resume = false; api.play(); } },
    // YouTube doesn't share the sound itself, so the shelf lights keep a steady head-nod tempo.
    beat(t) { return Math.exp(-4.2 * ((t * 1.45) % 1)); },
  };
  return api;
}
