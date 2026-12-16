// The record player. The mixes play through YouTube's own player, which loads only
// when someone opens the turntables. Nothing else in the loft makes a sound.
import { RECORDS } from './content.js';

export function createSound(holder) {
  let player = null, loading = null, at = 0, playing = false, held = false, wanted = false, swapped = 0;
  const told = new Set(), tell = () => told.forEach((f) => f());
  const next = () => api.play((at + 1) % RECORDS.length);

  function load() {
    return loading ||= new Promise((done, fail) => {
      const late = setTimeout(() => fail(new Error('YouTube did not answer')), 15000);
      window.onYouTubeIframeAPIReady = () => {
        player = new YT.Player(holder.appendChild(document.createElement('div')), {
          host: 'https://www.youtube-nocookie.com', videoId: RECORDS[at].id, width: '100%', height: '100%',
          playerVars: { playsinline: 1, rel: 0, origin: location.origin },
          events: {
            onReady: () => { clearTimeout(late); done(player); },
            onStateChange: ({ data }) => {
              const S = YT.PlayerState;
              if (data === S.PLAYING) { if (held) return api.pause(); wanted = true; skips = 0; }
              if (data === S.PAUSED && performance.now() - swapped > 3000) wanted = false; // changing records also reports a pause
              if (wanted !== playing) { playing = wanted; tell(); } // while an ad runs the player says "not started", so trust what was asked for
              if (data === YT.PlayerState.ENDED) next();
            },
            onError: () => { if (++skips < RECORDS.length) next(); }, // a mix was taken down: try the next one
          },
        });
      };
      const s = document.createElement('script'); s.src = 'https://www.youtube.com/iframe_api'; s.onerror = () => { clearTimeout(late); fail(new Error('YouTube is blocked')); }; document.head.append(s);
    }).catch((e) => { loading = player = null; holder.replaceChildren(); throw e; });
  }
  let skips = 0;

  const api = {
    onchange: (f) => told.add(f),
    get playing() { return playing; }, get index() { return at; },
    async play(i = at) {
      const fresh = i !== at; at = i; tell();
      const p = await load();
      if (held) return;
      wanted = true;
      if (fresh && p.getVideoData?.().video_id !== RECORDS[at].id) { swapped = performance.now(); p.loadVideoById(RECORDS[at].id); } else p.playVideo();
    },
    pause() {
      wanted = false; if (playing) { playing = false; tell(); }
      if (player?.getPlayerState?.() === -1) player.stopVideo(); else player?.pauseVideo?.(); // -1: an ad is playing
    },
    hold(v) { held = v; if (v) api.pause(); }, // silent while a page with its own video is open
    // YouTube doesn't share the sound itself, so the shelf lights keep a steady head-nod tempo.
    beat(now) { return Math.exp(-4.2 * ((now * 1.45) % 1)); },
  };
  return api;
}
