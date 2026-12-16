// The stand-in record player: OMA's mix on YouTube, with our track list jumping to each
// song. It loads only when someone asks for music. See OWN_MUSIC in content.js.
import { MIX, TRACKS } from './content.js';

export function createSound(holder) {
  let player = null, loading = null, at = 0, playing = false, wanted = false, held = false, resume = false, jump = null, asked = 0, volume = 80, timer = 0;
  const told = new Set(), tell = () => told.forEach((f) => f());
  const now = () => player?.getCurrentTime?.() || 0, song = (t) => TRACKS.findLastIndex((q) => t >= q.start - .3);
  const go = (t) => { jump = t; asked = performance.now(); player.seekTo(t, true); player.playVideo(); };

  function load() {
    return loading ||= new Promise((done, fail) => {
      const late = setTimeout(() => fail(new Error('YouTube did not answer')), 15000);
      window.onYouTubeIframeAPIReady = () => {
        player = new YT.Player(holder.appendChild(document.createElement('div')), {
          host: 'https://www.youtube-nocookie.com', videoId: MIX, width: '100%', height: '100%',
          playerVars: { playsinline: 1, rel: 0, origin: location.origin, start: TRACKS[at].start },
          events: {
            onReady: () => { clearTimeout(late); player.setVolume(volume); timer ||= setInterval(tick, 400); done(player); },
            onStateChange: ({ data }) => {
              const S = YT.PlayerState;
              if (data === S.PLAYING) { if (held) return player.pauseVideo(); wanted = true; }
              if (data === S.PAUSED && performance.now() - asked > 2500) wanted = false; // jumping to a song also reports a pause
              if (data === S.ENDED) return go(0);
              if (wanted !== playing) playing = wanted; // while an ad runs the player says "not started", so trust what was asked for
              tell();
            },
            onError: () => { wanted = playing = false; tell(); fail(new Error('The video is not available')); },
          },
        });
      };
      const s = document.createElement('script'); s.src = 'https://www.youtube.com/iframe_api'; s.onerror = () => { clearTimeout(late); fail(new Error('YouTube is blocked')); }; document.head.append(s);
    }).catch((e) => { loading = player = null; holder.replaceChildren(); throw e; });
  }
  function tick() {
    if (player?.getPlayerState?.() !== 1) return;
    const t = now();
    if (jump !== null) { if (Math.abs(t - jump) < 6) jump = null; else if (performance.now() - asked > 1500) go(jump); return; } // an ad can swallow the jump: ask again once the music runs
    at = Math.max(0, song(t)); tell();
  }

  const api = {
    own: false, onchange: (f) => told.add(f),
    get playing() { return playing; }, get index() { return at; }, get length() { return TRACKS[at].seconds; }, get time() { return jump !== null ? 0 : Math.min(TRACKS[at].seconds, Math.max(0, now() - TRACKS[at].start)); },
    async play(i = at) {
      i = (i + TRACKS.length) % TRACKS.length; const fresh = i !== at, first = !player; at = i; tell();
      const p = await load(); if (held) return;
      wanted = playing = true; tell();
      if (fresh || (first && TRACKS[at].start)) go(TRACKS[at].start); else p.playVideo();
    },
    pause() { wanted = false; if (playing) { playing = false; tell(); } if (player?.getPlayerState?.() === -1) player.stopVideo(); else player?.pauseVideo?.(); }, // -1: an ad is playing
    back() { if (player && api.time > 4) go(TRACKS[at].start); else api.play(at - 1); },
    seek(p) { if (player) go(TRACKS[at].start + p * TRACKS[at].seconds); },
    setVolume(v) { volume = v * 100; player?.setVolume?.(volume); },
    hold(v) { held = v; if (v) { resume = playing; api.pause(); } else if (resume) { resume = false; api.play(); } },
    // YouTube doesn't share the sound itself, so the shelf lights keep a steady head-nod tempo.
    beat(t) { return Math.exp(-4.2 * ((t * 1.45) % 1)); },
  };
  return api;
}
