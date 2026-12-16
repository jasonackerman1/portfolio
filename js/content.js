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

// Live screens that sit exactly on top of the screens in the picture.
// at: meters from where you stand (x right, y up from the floor, z behind you).
export const SCREENS = [
  { at: [3.826, 1.64, -1.33], size: [2.9, 1.63125], turn: -90, video: 'img/room/tv-loop.mp4' },
];

// Lights that shine on the floor. Their reflections slide as you move.
export const GLINTS = [
  { at: [0, 2.52, -3.4], color: [1, .62, .38] }, // JAYACK neon
  { at: [3.83, 1.64, -1.33], color: [1, 1.1, 1.3] }, // the big screen
  { at: [-3.95, 1.75, -0.15], color: [.45, .55, .8] }, // window
  { at: [3.7, 1.2, 1.86], color: [1, .7, .45] }, // sneaker wall
];

// The labels floating in the room. page: which page below it opens.
export const PINS = [
  { page: 'dashboards', label: 'Dashboards', at: [-0.93, 1.44, -3.0] },
  { page: 'branding', label: 'Branding and websites', at: [0, 1.53, -3.12] },
  { page: 'apps', label: 'Apps', at: [0.86, 1.59, -3.02] },
  { page: 'amg', label: 'Mercedes-Benz', at: [3.5, 0.28, -2.22] },
  { page: 'videos', label: 'Videos', at: [3.8, 0.86, -1.33] },
  { page: 'gallery', label: 'The Way I Am', at: [2.86, 1.42, -3.42] },
  { deck: true, label: 'Play a record', at: [-2.66, 1.36, 3.0] },
  { page: 'shop', label: 'Mindless Tees', at: [1.29, 0.56, 1.80] },
];

/* ---------- the record player ---------- */
// Albums and playlists on Spotify. To add one, open it in Spotify, choose Share,
// copy the link, and turn .../album/ABC into spotify:album:ABC (playlists work too).
// cover: the sleeve. bpm: how fast the shelf lights pulse.
const COVER = 'https://i.scdn.co/image/';
export const RECORDS = [
  { title: 'Lofi 90’s Hip Hop', artist: 'Skyler Lloyd', uri: 'spotify:playlist:0RO75eA9m1xzrRXcSR8TAx', cover: COVER + 'ab67706c0000d72c1826b8facc2546c0dc7ccef8', bpm: 90 },
  { title: 'The Infamous', artist: 'Mobb Deep', uri: 'spotify:album:1cCAb1vN8uUsdfEylVmTLs', cover: COVER + 'ab67616d00001e023789f564b75140c1fd2228cc', bpm: 93 },
  { title: 'Illmatic', artist: 'Nas', uri: 'spotify:album:3kEtdS2pH6hKcMU9Wioob1', cover: COVER + 'ab67616d00001e0271d840defb002ed3b180f7cd', bpm: 90 },
  { title: 'Raising Hell', artist: 'Run-D.M.C.', uri: 'spotify:album:4Cr9avXlgdIxL3gHfVZlAR', cover: COVER + 'ab67616d00001e027a08f983144a86115c4c0666', bpm: 100 },
  { title: 'All World', artist: 'LL Cool J', uri: 'spotify:album:75oGBjE0TVxgdiXhU6J20M', cover: COVER + 'ab67616d00001e0283dccc4e02f26dc082a8f814', bpm: 98 },
  { title: 'Legal Drug Money', artist: 'Lost Boyz', uri: 'spotify:album:6DciMZgZkLpqsjJUd5XgpF', cover: COVER + 'ab67616d00001e020e8ff2a0d62093254e884499', bpm: 92 },
  { title: 'Ready to Die', artist: 'The Notorious B.I.G.', uri: 'spotify:album:2HTbQ0RHwukKVXAlTmCZP2', cover: COVER + 'ab67616d00001e020f51e29700232d57fe8a0830', bpm: 92 },
  { title: 'Donuts', artist: 'J Dilla', uri: 'spotify:album:5fMlysqhFE0itGn4KezMBW', cover: COVER + 'ab67616d00001e0283bb78285449998bb974da45', bpm: 90 },
];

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
