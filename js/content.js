// Everything a visitor reads lives here. Edit this file to change the words,
// swap pictures, or add a project. The loft and the plain list both use it.

const pics = (name, n, alt) =>
  Array.from({ length: n }, (_, i) => ({ src: `img/work/${name}${i + 1}.webp`, alt: `${alt}, image ${i + 1} of ${n}` }));

export const ABOUT = {
  name: 'Jason Ackerman',
  line: 'Designer, animator, and builder of things people learn from.',
};

/* ---------- the room ---------- */
// The loft at four times of day. Visitors see the one that matches their own
// clock. Phones get the smaller copy.
export const TIMES = ['morning', 'day', 'sunset', 'night'];
export const roomPicture = (time, small) => `img/room/loft-${time}-${small ? '4k' : '8k'}.webp`;

// The alley outside. doorway: left, top, right, bottom of the door, as a share of the picture.
export const ALLEY = {
  size: [2560, 1440], doorway: [.37344, .40486, .50977, .84792], flicker: ['night', 'sunset'],
  picture: (time, part = '') => `img/alley/${time}${part && '-' + part}.webp`,
};

// Live screens that sit exactly on top of the screens in the picture.
// at: meters from where you stand (x right, y up from the floor, z behind you).
export const SCREENS = [
  { at: [3.826, 1.64, -1.33], size: [2.9, 1.63125], turn: -90, video: 'img/room/tv-loop.mp4' },
];

// The labels floating in the room. page: which page below it opens.
export const PINS = [
  { page: 'dashboards', label: 'Dashboards', at: [-0.93, 1.11, -3.0], box: [[-1.26, .86, -3.18], [-.60, 1.36, -2.86]] },
  { page: 'branding', label: 'Branding and websites', at: [0, 1.14, -3.12], box: [[-.58, .88, -3.20], [.58, 1.40, -3.06]] },
  { page: 'apps', label: 'Apps', at: [0.86, 1.16, -3.02], box: [[.67, .84, -3.14], [1.05, 1.48, -2.94]] },
  { page: 'amg', label: 'Mercedes-Benz', at: [3.6, 0.55, -2.22], box: [[3.18, .38, -2.68], [3.95, .80, -1.78]] },
  { page: 'videos', label: 'Videos', at: [3.8, 0.86, -1.33], box: [[3.78, .02, -2.80], [3.93, 1.68, .14]] },
  { page: 'gallery', label: 'The Way I Am', at: [2.86, 1.96, -3.42], box: [[1.96, 1.50, -3.52], [3.76, 2.44, -3.36]] },
  { page: 'shop', label: 'Mindless Tees', at: [1.29, 0.90, 2.2], box: [[-.55, 0, 1.45], [3.30, 1.90, 3.30]] },
];

// More things to click. Nothing in the room is labeled: the pointer changes, and some of them react.
// box: two opposite corners, in meters. at: where to look when reached by keyboard.
export const SECRETS = [
  { id: 'deck', label: 'Turntables: music on or off', box: [[-3.62, 0, 2.80], [-1.68, 1.30, 3.30]], at: [-2.66, 1.0, 3.05] },
  { id: 'arcade', label: 'Play DeadMaus, the arcade game', box: [[-3.90, 0, -2.84], [-3.02, 1.74, -2.02]], at: [-3.46, 1.0, -2.43] },
  { id: 'bat', label: 'Batman', box: [[-2.65, .50, -3.20], [-2.49, .67, -3.04]], at: [-2.57, .58, -3.12] },
  { id: 'drums', label: 'Play the drum machine', box: [[-2.31, .22, -1.03], [-1.97, .38, -.57]], at: [-2.14, .30, -.80] },
  { id: 'paint', label: 'Spray paint the wall', box: [[-1.18, 0, 2.50], [-.56, .32, 2.96]], at: [-.9, .15, 2.75] },
  { id: 'pigeons', label: 'Light gun', box: [[-3.0, 1.90, -3.47], [-2.56, 2.18, -3.37]], at: [-2.78, 2.04, -3.42] },
  { id: 'pigeons', label: 'Old TV', box: [[-3.26, .50, -3.41], [-2.67, .97, -2.93]], at: [-2.96, .73, -3.0] },
  { id: 'mac', label: 'Old Mac', box: [[1.13, .74, -3.28], [1.53, 1.12, -2.88]], at: [1.33, .92, -3.0] },
  { id: 'book', label: 'Design book', box: [[-1.06, .74, -2.96], [-.64, .82, -2.66]], at: [-.84, .77, -2.81] },
  { id: 'mets', label: 'Mets banner', box: [[-3.93, 2.08, -2.57], [-3.80, 2.92, -1.97]], at: [-3.89, 2.5, -2.27] },
  { id: 'sign', label: 'Neon switch', box: [[-3.18, 2.40, -3.52], [-2.50, 3.08, -3.36]], at: [-2.84, 2.74, -3.44] },
];
// What counts toward "found", with a nudge for the ones still hidden.
export const FINDS = [
  { id: 'dashboards', name: 'Dashboards', what: 'On the desk.' },
  { id: 'branding', name: 'Branding and websites', what: 'The big screen.' },
  { id: 'apps', name: 'Apps I built', what: 'The baseball poster.' },
  { id: 'amg', name: 'Mercedes-Benz work', what: 'The model AMG GT R.' },
  { id: 'videos', name: 'Videos', what: 'The video wall.' },
  { id: 'gallery', name: 'The Way I Am', what: 'The framed collages.' },
  { id: 'shop', name: 'Mindless Tees', what: 'The store.' },
  { id: 'deck', name: 'The turntables', what: 'Music on and off. Double-click skips a song.', hidden: true },
  { id: 'arcade', name: 'DeadMaus', what: 'The arcade game.', hidden: true },
  { id: 'bat', name: 'The Bat-Signal', what: 'Lights up the skyline.', hidden: true },
  { id: 'drums', name: 'The drum machine', what: 'Make your own beat.', hidden: true },
  { id: 'paint', name: 'The spray cans', what: 'Tag the wall.', hidden: true },
  { id: 'pigeons', name: 'Pigeon Patrol', what: 'The light gun game.', hidden: true },
  { id: 'mac', name: 'The old Mac', what: 'Says hello.', hidden: true },
  { id: 'book', name: 'The design book', what: 'Flip through it.', hidden: true },
  { id: 'mets', name: 'A home run', what: 'Fireworks over the river.', hidden: true },
  { id: 'sign', name: 'The neon switch', what: 'Turns the sign off and on.', hidden: true },
  { id: 'buzzer', name: 'The buzzer', what: 'Out in the alley, by the door.', hidden: true },
  { id: 'party', name: 'Party mode', what: 'Up, up, down, down, left, right, left, right, B, A. On a phone, tap the logo five times.', hidden: true },
];
// What someone yells back when you press the buzzer outside.
/** each line has a recording: sfx/buzzer-1.mp3, -2 and so on (made by _room-source/voice.py) */
export const BUZZER = { rect: [.5391, .5587, .5668, .6365], lines: ['Who is it?', 'It’s open. Push hard.', 'We don’t want any.', 'Is that the pizza? Come upstairs.', 'You know that’s not a piano, right?', 'OK, now you’re just doing it for fun.'] };
// The pages of the design book, two at a time. Pictures are in img/sketchbook/, drawn in pencil
// from the finished work by _room-source/sketchbook.py.
export const DESIGNS = [['jayack', 'My logo'], ['mindless', 'Mindless Tees'], ['amghome', 'AMG Visualizer, home'], ['amgpaint', 'AMG Visualizer, exterior'], ['amginterior', 'AMG Visualizer, interior'], ['amggallery', 'AMG Visualizer, gallery'], ['storyreel', 'Animation reel'], ['storymaybach', 'Mercedes-Maybach S600'],
  ['vickys', 'Vicky’s Cake Bar'], ['vickyskit', 'Vicky’s Cake Bar, the kit'], ['silversky', 'Silver Sky Photography'], ['phancy', 'Phancy Screens'], ['ackademic', 'ACKademic'], ['ackkit', 'ACKademic, the kit'],
  ['deadmaus', 'DeadMaus'], ['splatmaus', 'SplatMaus'], ['selfmade', 'SelfMade'], ['think', 'Think'], ['haterhater', 'Hater Hater Motivator'], ['meetthevillians', 'Meet the Villains'], ['deadmeat', 'DeadMeat'], ['mindblown', 'MindBlown']].map(([image, name]) => ({ image, name }));
// The guest book. Paste the web app address from guestbook/SETUP.md here. While it's empty the
// live site shows only the links; on your own computer you see a preview that saves nothing.
export const GUESTBOOK = '';
// What is on the old Mac. links: [words, address].
export const MAC = [
  { id: 'hello', name: 'Read me', icon: 'doc', text: ['Hi, I’m Jason. I design, animate, and build things people learn from.', 'I’ve made touchscreens for Mercedes-Benz showrooms, training videos, dashboards, brands for small businesses, a T-shirt line, and apps for travel baseball.', 'I also made this loft. There’s more hiding in it than you think.'] },
  { id: 'resume', name: 'Résumé', icon: 'doc', text: [`I’ve been designing since 1998. That’s ${new Date().getFullYear() - 1998} years.`, 'I’ve worked with clients of all types. I’ve designed and animated hundreds of e-learning courses at Mercedes-Benz, and created corporate identities that gave start-ups instant credibility.', 'I’ve also designed for Lego, Nickelodeon, and the YMCA.', 'Jobs I’ve had along the way: designer, animator, clothing creator, copywriter, video producer, audio editor, and web developer.'], links: [['The rest is on LinkedIn', 'https://www.linkedin.com/in/jasonackermanny']] },
  { id: 'story', name: 'My story', icon: 'doc', text: ['I’ve been drawing, doodling, and making things my whole life. I took classes in community programs and private lessons, but street art and graffiti always pulled me in, so I knew traditional art wasn’t my path.', 'Junior year of high school, around 1998, I mixed mediums on a computer for the first time and realized that’s what graphic design was. I knew I wanted to do it for the rest of my life.', 'Still do.'] },
  { id: 'work', name: 'Work', icon: 'folder', links: [['Mercedes-Benz', '#amg'], ['Videos', '#videos'], ['Branding and websites', '#branding'], ['Dashboards', '#dashboards'], ['Apps', '#apps'], ['Mindless Tees', '#shop'], ['The Way I Am', '#gallery']] },
  { id: 'contact', name: 'Say hi', icon: 'mail', guestbook: true, text: ['LinkedIn is the best way to reach me.'], links: [['LinkedIn', 'https://www.linkedin.com/in/jasonackermanny'], ['jayack.com', 'https://www.jayack.com/'], ['Mindless Tees on Storenvy', 'https://mindlesstees.storenvy.com/']] },
  { id: 'trash', name: 'Trash', icon: 'trash', text: ['One guitar. Two mannequins with no heads. A room full of brick walls. Some posters nobody liked.'] },
];
// The glass of the arcade cabinet, where the game's demo plays: top left, top right, bottom right, bottom left.
export const CABINET = [[-3.7257, 1.0785, -2.3441], [-3.6371, 1.0785, -2.6529], [-3.339, 0.7861, -2.5674], [-3.4276, 0.7861, -2.2587]];

/* ---------- the record player ---------- */
// One 90-minute mix by OMA, 33 songs. It plays from audio/, cut up by
// _room-source/split.py, with OMA's written permission (December 16, 2026) to host it and split
// it. The deal: keep OMA's credit and links. Set OWN_MUSIC to false to stream OMA's YouTube
// video (MIX) with the same song list instead.
export const OWN_MUSIC = true;
export const MIX = '9LGnNDdjXRk';
// [song, file, seconds, who made the original]. They play in this order, so move lines to change it.
// Now sorted by Spotify plays of the originals (kworb.net, December 16, 2026), most played first,
// except the opener: Survival of the Fittest, a Queens classic, is what plays as people walk in (Jason's pick).
const SONGS = [
  ['Survival of the Fittest', '28-survival-of-the-fittest', 147, 'Mobb Deep'], // 347 million
  ['Hypnotize', '24-hypnotize', 63, 'The Notorious B.I.G.'], // 1784 million
  ['Big Poppa', '26-big-poppa', 140, 'The Notorious B.I.G.'], // 1658 million
  ['Juicy', '25-juicy', 86, 'The Notorious B.I.G.'], // 974 million
  ['Regulate', '23-regulate', 152, 'Warren G and Nate Dogg'], // 714 million
  ['C.R.E.A.M.', '09-cream', 122, 'Wu-Tang Clan'], // 611 million
  ['Gin and Juice', '27-gin-and-juice', 133, 'Snoop Dogg'], // 595 million
  ['Do For Love', '01-do-for-love', 154, '2Pac'], // 588 million
  ['Can I Kick It', '03-can-i-kick-it', 152, 'A Tribe Called Quest'], // 388 million
  ['Doomsday', '20-doomsday', 106, 'MF DOOM'], // 370 million
  ['If I Ruled the World', '22-if-i-ruled-the-world', 181, 'Nas'], // 360 million
  ['93 ’til Infinity', '06-93-til-infinity', 189, 'Souls of Mischief'], // 306 million
  ['Didn’t Cha Know', '11-didnt-cha-know', 176, 'Erykah Badu'], // 283 million
  ['Fu-Gee-La', '21-fu-gee-la', 185, 'Fugees'], // 241 million
  ['Electric Relaxation', '05-electric-relaxation', 164, 'A Tribe Called Quest'], // 224 million
  ['Runnin’', '02-runnin', 202, 'The Pharcyde'], // 189 million
  ['It Ain’t Hard to Tell', '31-it-aint-hard-to-tell', 133, 'Nas'], // 148 million
  ['Put It On', '30-put-it-on', 135, 'Big L'], // 143 million
  ['Represent', '17-represent', 195, 'Nas'], // 124 million
  ['Life’s a Bitch', '12-lifes-a-bitch', 166, 'Nas'], // 116 million
  ['Get Down', '15-get-down', 187, 'Nas'], // 110 million
  ['Footsteps in the Dark', '13-footsteps-in-the-dark', 175, 'The Isley Brothers'], // 109 million
  ['Halftime', '19-halftime', 193, 'Nas'], // 85 million
  ['Fall in Love', '33-fall-in-love', 201, 'Slum Village'], // 77 million
  ['What They Do', '07-what-they-do', 212, 'The Roots'], // 76 million
  ['Hip 2 Da Game', '16-hip-2-da-game', 158, 'Lord Finesse'], // 71 million
  ['Memory Lane', '04-memory-lane', 202, 'Nas'], // 69 million
  ['Invocation', '10-invocation', 152, 'Common'], // 64 million
  ['Anti-Matter', '14-anti-matter', 269, 'King Geedorah'], // no count found, placed by guess
  ['One Love', '08-one-love', 179, 'Nas'], // 50 million
  ['One Time 4 Ya Mind', '29-one-time-4-ya-mind', 171, 'Nas'], // 33 million
  ['Respiration', '18-respiration', 212, 'Black Star'], // 31 million
  ['The Look of Love', '32-the-look-of-love', 148, 'Slum Village'], // 28 million
];
// OMA's YouTube video can only play in its own order.
export const TRACKS = (OWN_MUSIC ? SONGS : [...SONGS].sort((a, b) => a[1].localeCompare(b[1]))).map(([title, file, seconds, from], i, all) => ({ title, from, artist: 'OMA', file: `audio/${file}.mp3`, seconds, start: all.slice(0, i).reduce((t, q) => t + q[2], 0) }));
export const ARTIST_LINK = 'https://www.youtube.com/channel/UCgtSzqR7D0-BgEFcfhrmWVA?sub_confirmation=1';

/* ---------- the pages ---------- */
export const PAGES = [
  {
    id: 'amg', title: 'Mercedes-Benz',
    text: ['I designed the AMG version of the Visualizer, a touchscreen that let people customize any car right in the showroom. The computer was hidden inside the stand. It went into hundreds of Mercedes-Benz dealerships across the country.'],
    video: { id: '126338789', title: 'AMG Visualizer demo' },
    sections: [
      { title: 'AMG Visualizer', images: pics('amg', 7, 'AMG Visualizer screen') },
      { title: 'Print', text: 'Trade show materials, dealership signage, and mailers.', images: pics('mb', 7, 'Mercedes-Benz print piece') },
      { title: 'eLearning', text: 'Courses I designed at All Things Media, built in Captivate with interactive assessments.', images: pics('el', 8, 'eLearning course screen') },
    ],
  },
  {
    id: 'videos', kind: 'tv', title: 'Videos',
    text: ['Animation and training videos, mostly for Mercedes-Benz.'],
    channels: [
      { id: '117699160', title: 'Animation reel' },
      { id: '126338789', title: 'AMG Visualizer demo' },
      { id: '126304789', title: '2016 Mercedes-Maybach S600' },
      { id: '126293422', title: 'Create Lasting Memories' },
      { id: '126329875', title: 'Automatic Transmission: Principles of Operation' },
      { id: '126304791', title: '2015 C-Class: PRE-SAFE' },
      { id: '126304793', title: '2015 GLA-Class: Sport-tuned suspension' },
    ],
  },
  {
    id: 'branding', title: 'Branding and websites',
    text: ['Logos, websites, and everything in between for small businesses and one very good teacher.'],
    sections: [
      { title: 'Vicky’s Cake Bar', text: 'The full identity for a new bakery: brand, logo, website, business cards, signs, flyers, staff shirts, and a mini-commercial.', images: pics('vcb', 5, 'Vicky’s Cake Bar piece') },
      { title: 'Silver Sky Photography', text: 'Brand, logo, website, and business cards for a new photography company in 2009, then a full site redesign in 2013.', images: pics('sky', 6, 'Silver Sky Photography piece') },
      { title: 'Phancy Screens', text: 'A redrawn logo, a new website, and their social media.', images: pics('phancy', 5, 'Phancy Screens piece') },
      { title: 'ACKademic', text: 'A logo and website for a middle school special education teacher, with features that helped students keep learning.', images: pics('ack', 6, 'ACKademic piece') },
      { title: 'Digital Media', text: 'A website design for a design firm. The firm voted on several designs and picked mine.', images: pics('dm', 5, 'Digital Media website') },
      { title: 'Trixmatic Designs', text: 'The site for my previous design company, designed and programmed by me. It includes work for LEGO.', images: pics('trix', 5, 'Trixmatic Designs website') },
      { title: 'Niagara University', text: 'Shirts for the theater department.', images: pics('nu', 3, 'Niagara University shirt') },
    ],
  },
  {
    id: 'shop', kind: 'shop', title: 'Mindless Tees',
    text: ['My clothing brand. I created the name, the logo, the website, and every design on the rack.'],
    sections: [{ title: 'The brand', images: pics('tees', 8, 'Mindless Tees brand piece') }],
  },
  {
    id: 'gallery', title: 'The Way I Am',
    text: ['A collage series that tells the story of my life.'],
    sections: [{ images: [['[bus]pass', 1], ['[not]forgotten', 2], ['[college]life', 3], ['[hiphop]music', 4], ['[play]time', 5]].map(([caption, i]) => ({ src: `img/work/way${i}.webp`, alt: `Collage titled ${caption}`, caption })) }],
  },
  {
    id: 'apps', title: 'Apps I built for baseball',
    text: [
      'Heads Up teaches young players what to do before the ball gets to them, with animated plays, a cast of characters, and a coach who talks them through it.',
      'Storm plays walk-up songs at travel ball games, and keeps working with no signal at the field.',
    ],
    sections: [{ images: [
      { src: 'img/room/headsup-logo.webp', alt: 'Heads Up logo', plain: true },
      { src: 'img/room/storm-wordmark.png', alt: 'Storm logo', plain: true },
    ] }],
  },
  {
    id: 'dashboards', title: 'Dashboards',
    text: [
      'I build reporting dashboards that turn raw spreadsheets into something a sales leader can read in a minute: who is certified, who is falling behind, and what changed this week.',
      'Every number on these screens is made up. The real ones stay at work.',
    ],
    sections: [{ wide: true, images: pics('dash', 3, 'Sample dashboard with made-up numbers') }],
  },
];

/* ---------- the store ---------- */
// No link means it is shown, not sold. worn: a photo that appears on hover.
const STORE = 'https://mindlesstees.storenvy.com/';
export const PRODUCTS = [
  { name: 'DeadMaus', type: 'Tees', image: 'deadmaus', worn: 'ph-deadmaus', link: STORE + 'products/340597-deadmaus-tee' },
  { name: 'SplatMaus', type: 'Tees', image: 'splatmaus', worn: 'ph-splatmaus', link: STORE + 'products/352791-splatmaus-tee' },
  { name: 'DeadMeat', type: 'Tees', image: 'deadmeat', worn: 'ph-deadmeat', link: STORE + 'products/352777-deadmeat-tee' },
  { name: 'MindBlown', type: 'Tees', image: 'mindblown', link: STORE + 'products/844556-mindblown-tee' },
  { name: 'SelfMade', type: 'Tees', image: 'selfmade', worn: 'ph-selfmade', link: STORE + 'products/340929-selfmade-tee' },
  { name: 'Think', type: 'Tees', image: 'think' },
  { name: 'Hater Hater Motivator', type: 'Tees', image: 'haterhater' },
  { name: 'Meet the Villains', type: 'Tees', image: 'meetthevillians' },
  { name: 'MT', type: 'Tees', image: 'MT' },
  { name: 'FlexFit DeadMaus', type: 'Hats', image: 'hat', link: STORE + 'collections/268230-hats/products/352786-flexfit-deadmaus-hat' },
  { name: 'DeadFamilie Sk8Deck', type: 'Decks', image: 'deck', link: STORE + 'collections/268229-skateboards/products/352773-deadfamilie-sk8deck' },
  { name: 'DeadMaus Stickr', type: 'Stickers', image: 'stk-deadmaus', link: STORE + 'collections/268231-stickers/products/545306-3-deadmaus-stickr' },
  { name: 'MT Logo Stickr', type: 'Stickers', image: 'stk-mt', link: STORE + 'collections/268231-stickers/products/545320-3-mt-logo-stickr' },
  { name: 'MindBlown Stickr', type: 'Stickers', image: 'stk-mindblown', link: STORE + 'collections/268231-stickers/products/927285-2-5x3-5-mindblown-stickr' },
];
