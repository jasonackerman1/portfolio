// The record player, playing our own tracks. You hear the first one muffled through
// the alley door, and it clears up as you walk in. Nothing plays before a click.
import { TRACKS } from './content.js';

export function createSound() {
  let ctx = null, song = null, wall = null, loud = null, meter = null, bins = null, at = 0, wanted = false, held = false, misses = 0, volume = .8, door = 1, low = .6, high = .7, level = 0;
  const told = new Set(), tell = () => told.forEach((f) => f());

  function build() {
    ctx = new (window.AudioContext || window.webkitAudioContext)();
    song = new Audio(); song.preload = 'auto';
    for (const e of ['play', 'pause', 'timeupdate', 'loadedmetadata']) song.addEventListener(e, tell);
    song.addEventListener('playing', () => { misses = 0; });
    song.addEventListener('ended', () => api.play(at + 1));
    song.addEventListener('error', () => { if (wanted && ++misses < 4) api.play(at + 1); else { wanted = false; tell(); } });
    wall = ctx.createBiquadFilter(); wall.type = 'lowpass'; wall.Q.value = .6; loud = ctx.createGain(); meter = ctx.createAnalyser(); meter.fftSize = 512; meter.smoothingTimeConstant = .55; bins = new Uint8Array(meter.frequencyBinCount);
    ctx.createMediaElementSource(song).connect(meter).connect(wall).connect(loud).connect(ctx.destination); set(0);
    navigator.mediaSession?.setActionHandler('nexttrack', () => api.play(at + 1)); navigator.mediaSession?.setActionHandler('previoustrack', () => api.back());
  }
  // door: 0 is out in the alley, 1 is inside
  function set(t = .08) { if (!ctx) return; const now = ctx.currentTime, f = 190 * (20000 / 190) ** (door ** 1.5), v = volume ** 1.6 * (.42 + .58 * door); if (t) { wall.frequency.setTargetAtTime(f, now, t); loud.gain.setTargetAtTime(v, now, t); } else { wall.frequency.value = f; loud.gain.value = v; } }

  const api = {
    own: true, onchange: (f) => told.add(f),
    get playing() { return !!song && !song.paused; }, get index() { return at; }, get time() { return song?.currentTime || 0; }, get length() { return song?.duration || TRACKS[at].seconds; },
    async play(i = at) {
      if (!ctx) build();
      ctx.resume(); i = (i + TRACKS.length) % TRACKS.length;
      if (i !== at || !song.src) { at = i; song.src = TRACKS[i].file; if (navigator.mediaSession && window.MediaMetadata) navigator.mediaSession.metadata = new MediaMetadata({ title: TRACKS[i].title, artist: TRACKS[i].artist }); }
      wanted = true; tell(); if (held) return;
      try { await song.play(); } catch (e) { if (e.name !== 'AbortError') throw e; } // skipping again before this one loaded is fine
    },
    pause() { wanted = false; song?.pause(); },
    back() { if (song && song.currentTime > 4) song.currentTime = 0; else api.play(at - 1); }, // like any player: first back restarts the song
    seek(p) { if (song?.duration) song.currentTime = p * song.duration; },
    setVolume(v) { volume = v; set(.04); },
    door(k) { door = k; set(); },
    hold(v) { held = v; if (!song) return; if (v) song.pause(); else if (wanted) song.play().catch(() => {}); }, // quiet while a page with its own video is open, then picks up again
    beat() { // 0 to 1, from the kick and bass, measured against the song's own quiet and loud
      if (!api.playing) return (level *= .9);
      meter.getByteFrequencyData(bins); const b = (bins[1] + bins[2] + bins[3]) / 765;
      low = b < low ? b : low + (b - low) * .006; high = b > high ? b : high + (b - high) * .006;
      const v = Math.max(0, (b - low) / Math.max(.12, high - low)) ** 1.6; level = v > level ? v : level * .86 + v * .14; return Math.min(1, level);
    },
  };
  return api;
}
