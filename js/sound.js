// Everything you hear: the room (city hum and neon buzz, made in code) and the
// record player. Nothing plays until the visitor asks for it.
import { RECORDS, DECKS, NEON } from './content.js';

export function createSound() {
  let ctx, master, room, deck, meter, bins, song, crackle, level = 0, low = .6, high = .7, on = false, at = 0, dim = 1, loud = .8;
  const told = new Set(), tell = () => told.forEach((f) => f());

  function noise(seconds, shape) {
    const b = ctx.createBuffer(1, ctx.sampleRate * seconds, ctx.sampleRate), d = b.getChannelData(0); shape(d);
    const n = ctx.createBufferSource(); n.buffer = b; n.loop = true; return n;
  }
  const gain = (v) => { const g = ctx.createGain(); g.gain.value = v; return g; };
  const filter = (type, frequency, Q = 1) => { const f = ctx.createBiquadFilter(); f.type = type; f.frequency.value = frequency; f.Q.value = Q; return f; };
  const placed = (p) => { const n = ctx.createPanner(); n.panningModel = 'HRTF'; n.refDistance = 2.2; n.rolloffFactor = .7; n.positionX.value = p[0]; n.positionY.value = p[1] - 1.65; n.positionZ.value = p[2]; return n; };
  const chain = (...n) => n.reduce((a, b) => (a.connect(b), b));

  function build() {
    ctx = new (window.AudioContext || window.webkitAudioContext)();
    master = gain(0); master.connect(ctx.destination);
    room = gain(1); room.connect(master);
    // the city through the glass: low rumble that swells and fades like traffic
    const rumble = noise(9, (d) => { let v = 0; for (let i = 0; i < d.length; i++) { v = (v + .02 * (Math.random() * 2 - 1)) / 1.02; d[i] = v * 3.2; } const k = 4000; for (let i = 0; i < k; i++) { const t = i / k; d[i] = d[i] * t + d[d.length - k + i] * (1 - t); } });
    const swell = gain(.34), slow = ctx.createOscillator(), depth = gain(.13); slow.frequency.value = .045; chain(slow, depth).connect(swell.gain); slow.start();
    chain(rumble, filter('lowpass', 330, .4), swell, placed([-4.4, 1.7, 0]), room); rumble.start();
    // the DeadMaus neon: 120-cycle mains buzz
    const buzz = gain(.0075), mains = ctx.createOscillator(); mains.type = 'sawtooth'; mains.frequency.value = 120; chain(mains, filter('bandpass', 1150, .7), buzz, placed(NEON), room); mains.start();
    // the record player: half from the speakers across the room, half all around
    song = new Audio(); song.preload = 'none'; song.addEventListener('ended', () => api.play(at + 1)); ['play', 'pause', 'timeupdate', 'loadedmetadata', 'error'].forEach((e) => song.addEventListener(e, tell));
    deck = gain(loud); meter = ctx.createAnalyser(); meter.fftSize = 512; meter.smoothingTimeConstant = .55; bins = new Uint8Array(meter.frequencyBinCount);
    const src = ctx.createMediaElementSource(song); src.connect(meter); src.connect(deck); chain(deck, gain(.62), placed(DECKS), master); chain(deck, filter('lowpass', 9000, .3), gain(.42), master);
    const dust = noise(4, (d) => { for (let i = 0; i < d.length; i++) d[i] = Math.random() < .00022 ? (Math.random() * 2 - 1) * .5 : (Math.random() * 2 - 1) * .0035; });
    crackle = gain(0); chain(dust, filter('highpass', 900, .3), crackle, placed(DECKS), master); dust.start();
  }
  const ease = (p, v, t = .35) => p.setTargetAtTime(v, ctx.currentTime, t);

  const api = {
    onchange: (f) => told.add(f),
    get on() { return on; }, get playing() { return !!song && !song.paused; }, get index() { return at; }, get volume() { return loud; },
    get progress() { return song?.duration ? song.currentTime / song.duration : 0; },
    async set(v) { // the room's sound, on or off
      if (v && !ctx) build();
      on = v; if (!ctx) return;
      if (v) await ctx.resume();
      ease(master.gain, v ? dim : 0, .25); if (!v) song.pause(); tell();
    },
    async play(i = at) {
      if (!on) await api.set(true);
      i = (i + RECORDS.length) % RECORDS.length;
      if (i !== at || !song.src) { at = i; song.src = RECORDS[i].file; }
      ease(crackle.gain, .55, .1); tell();
      try { await song.play(); } catch { /* changed records before this one loaded */ }
      tell();
    },
    pause() { song?.pause(); if (ctx) ease(crackle.gain, 0, .2); tell(); },
    seek(p) { if (song?.duration) song.currentTime = p * song.duration; },
    setVolume(v) { loud = v; if (ctx) ease(deck.gain, v, .05); },
    dim(v) { dim = v; if (ctx && on) ease(master.gain, v, .3); }, // quieter while reading, silent for videos
    face(yaw) { if (!ctx || !on) return; const l = ctx.listener, x = -Math.sin(yaw), z = -Math.cos(yaw); if (l.forwardX) { l.forwardX.value = x; l.forwardZ.value = z; } else l.setOrientation(x, 0, z, 0, 1, 0); },
    beat() { // 0 to 1, from the kick and bass
      if (!api.playing) { level *= .9; return level; }
      meter.getByteFrequencyData(bins); const b = (bins[1] + bins[2] + bins[3]) / 765;
      // measure against this record's own recent quiet and loud, so every track swings the full range
      low = b < low ? b : low + (b - low) * .006; high = b > high ? b : high + (b - high) * .006;
      const v = Math.max(0, (b - low) / Math.max(.12, high - low)) ** 1.6; level = v > level ? v : level * .86 + v * .14; return Math.min(1, level);
    },
  };
  return api;
}
