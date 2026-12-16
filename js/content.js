// Everything a visitor reads lives here. Edit this file to change the words,
// swap pictures, or add a stop. The room and the plain list both use it.

const pics = (name, n, alt) =>
  Array.from({ length: n }, (_, i) => ({ src: `img/work/${name}${i + 1}.webp`, alt: `${alt}, image ${i + 1} of ${n}` }));

// The loft, rendered at four times of day. Phones get the smaller copy.
// Visitors see the one that matches their own clock and can switch.
export const TIMES = [
  { id: 'morning', label: 'Morning' },
  { id: 'day', label: 'Day' },
  { id: 'sunset', label: 'Sunset' },
  { id: 'night', label: 'Night' },
];
export const roomPicture = (time, small) => `img/room/loft-${time}-${small ? '4k' : '8k'}.webp`;

// Screens in the room that change pictures. They sit exactly on top of the
// screens in the 360° picture. turn and tilt are in degrees.
export const SCREENS = [
  { at: [5.0745, 1.7442, -4.3848], size: [1.78, 1.006], turn: -49.2, tilt: -6, seconds: 4, crop: [.141, .134, .722, .726], images: [3, 1, 2, 4, 5].map((n) => `img/work/amg${n}.webp`) },
];

// at: what the view turns to, in meters from where you stand.
//     x = right, y = up from the floor, z = behind you.
// pin: where the label floats. personal: true gives it a green dot.
export const STOPS = [
  {
    id: 'screen', label: 'Motion and eLearning', at: [0, 1.7, -5.4], pin: [0, 2.12, -5.5], zoom: 46,
    title: 'Motion and eLearning',
    text: [
      'An animation reel from my years at Torque Creative, the in-house agency for Mercedes-Benz, plus courses I designed at All Things Media. Each course was built in Captivate with interactive assessments.',
    ],
    videos: [
      { id: '117699160', title: 'Animation reel' },
      { id: '126293422', title: 'Customer Service Introduction: Create Lasting Memories' },
      { id: '126329875', title: 'Automatic Transmission: Principles of Operation' },
      { id: '126304789', title: '2016 Mercedes-Maybach S600' },
      { id: '126304791', title: '2015 C-Class Competitive Mobile Learning' },
      { id: '126304793', title: '2015 GLA-Class Competitive Mobile Learning' },
    ],
    images: pics('el', 8, 'eLearning course screen'),
  },
  {
    id: 'clients', label: 'Branding and websites', at: [3.35, 2.3, -5.9], pin: [3.35, 1.5, -5.9], zoom: 40,
    title: 'Branding and websites',
    text: ['Logos, websites, and everything in between for small businesses and one very good teacher.'],
    images: [],
    more: [
      { title: 'Vicky\u2019s Cake Bar', text: 'The full identity for a new bakery: brand, logo, website, business cards, signs, flyers, staff shirts, and a mini-commercial.', images: pics('vcb', 5, 'Vicky\u2019s Cake Bar piece') },
      { title: 'Silver Sky Photography', text: 'Brand, logo, website, and business cards for a new photography company in 2009, then a full site redesign in 2013.', images: pics('sky', 6, 'Silver Sky Photography piece') },
      { title: 'Phancy Screens', text: 'A redrawn logo, a new website, and their social media.', images: pics('phancy', 5, 'Phancy Screens piece') },
      { title: 'ACKademic', text: 'A logo and website for a middle school special education teacher, with features that helped students keep learning.', images: pics('ack', 6, 'ACKademic piece') },
      { title: 'Digital Media', text: 'A website design for a design firm. The firm voted on several designs and picked mine.', images: pics('dm', 5, 'Digital Media website') },
      { title: 'Trixmatic Designs', text: 'The site for my previous design company, designed and programmed by me. It includes work for LEGO.', images: pics('trix', 5, 'Trixmatic Designs website') },
    ],
  },
  {
    id: 'amg', label: 'AMG Visualizer', at: [5.1, 1.5, -4.4], pin: [5.1, 2.5, -4.4], zoom: 46,
    title: 'Mercedes-Benz AMG Visualizer',
    text: ['I designed the AMG version of a touchscreen that let people customize any car, right in the dealership. It ran in dealerships across the country.'],
    videos: [{ id: '126338789', title: 'AMG Visualizer demo' }],
    images: pics('amg', 7, 'AMG Visualizer screen'),
    more: [{ title: 'Print work for Mercedes-Benz', text: 'Trade show materials, dealership signage, and mailers.', images: pics('mb', 7, 'Mercedes-Benz print piece') }],
  },
  {
    id: 'gallery', label: 'The Way I Am', at: [6.95, 2.55, 1.0], pin: [6.95, 1.5, 1.0], zoom: 46,
    title: 'The Way I Am',
    text: ['A collage series that tells the story of my life.'],
    images: [
      ['[bus]pass', 1], ['[not]forgotten', 2], ['[college]life', 3], ['[hiphop]music', 4], ['[play]time', 5],
    ].map(([caption, i]) => ({ src: `img/work/way${i}.webp`, alt: `Collage titled ${caption}`, caption })),
  },
  {
    id: 'tees', label: 'Mindless Tees', at: [2.2, 2.2, 5.9], pin: [3.1, .35, 5.0], zoom: 62,
    title: 'Mindless Tees',
    text: ['I created the brand, the logo, the website, and a dozen shirt designs.'],
    images: pics('tees', 8, 'Mindless Tees brand piece'),
    more: [{ title: 'Niagara University', text: 'Apparel for the theater department.', images: pics('nu', 3, 'Niagara University shirt') }],
  },
  {
    id: 'apps', label: 'Apps', at: [-5.9, 1.6, 5.6], pin: [-5.9, .5, 5.4], zoom: 36,
    title: 'Apps I built for baseball',
    text: [
      'Heads Up teaches young players what to do before the ball gets to them, with animated plays, a cast of characters, and a coach who talks them through it.',
      'Storm plays walk-up songs at travel ball games, and keeps working with no signal at the field.',
    ],
    images: [
      { src: 'img/room/headsup-logo.webp', alt: 'Heads Up logo', plain: true },
      { src: 'img/room/storm-wordmark.png', alt: 'Storm logo', plain: true },
    ],
  },
  {
    id: 'data', label: 'Dashboards', at: [-6.05, 2.1, -5.9], pin: [-6.05, 3.8, -5.9], zoom: 38,
    title: 'Dashboards',
    text: [
      'I build reporting dashboards that turn raw spreadsheets into something a sales leader can read in a minute: who is certified, who is falling behind, and what changed this week.',
      'Every number on these screens is made up. The real ones stay at work.',
    ],
    images: pics('dash', 3, 'Sample dashboard with made-up numbers'),
  },
  {
    id: 'games', label: 'The game wall', personal: true, at: [-3.98, 2.2, -5.9], pin: [-3.98, 1.22, -5.9], zoom: 38,
    title: 'The game wall',
    text: ['There is a real pegboard like this in my office. Old-school Nintendo is my thing: the NES, the Super Nintendo, a DS, and a Game Boy lookalike that plays about 5,000 games.'],
    images: [{ src: 'img/work/me-games.webp', alt: 'Pegboard hung with retro game controllers and handhelds' }],
  },
  {
    id: 'jordans', label: 'The Jordans', personal: true, at: [6.9, 1.85, 4.35], pin: [6.9, .62, 3.2], zoom: 38,
    title: 'The Jordans',
    text: ['I have 10 to 12 pairs, mostly 1s and 4s. Some favorites: the Chicago 1, the Backboard 1, the Royal 1, the White Cement 4, and the While You Were Sleeping 4.'],
    images: [{ src: 'img/work/me-jordans.webp', alt: 'Lit shelves of Air Jordan sneakers' }],
  },
  {
    id: 'queens', label: 'Made in Queens', personal: true, at: [-3.8, 1.95, 5.7], pin: [-3.6, 1.45, 5.7], zoom: 46,
    title: 'Made in Queens',
    text: [
      'I grew up in Queens on LL Cool J, Run-DMC, Mobb Deep, and Lost Boyz. Biggie and Eminem never leave the rotation. Late 90s and early 2000s hip-hop runs through a lot of what I make.',
      'Also: the Knicks, the Mets, pizza, burgers, funny movies, and thrillers.',
    ],
    images: [{ src: 'img/work/me-queens.webp', alt: 'Two turntables, a wall of records, and a Queens subway sign' }, { src: 'img/work/me-rap.webp', alt: 'Yellow print listing Biggie, Eminem, Mobb Deep, Run-DMC, LL Cool J, and Lost Boyz' }, { src: 'img/work/me-gone.webp', alt: 'Gone in 60 Seconds print with a red stopwatch dial' }],
  },
  {
    id: 'prints', label: 'How it\u2019s built', personal: true, at: [6.95, 2.45, -2.5], pin: [6.95, 1.68, -2.5], zoom: 38,
    title: 'How it\u2019s built',
    text: ['I like things that are vintage, technical, and beautiful at the same time. The Batmobile, the first Macintosh, and an 8-bit controller taken apart down to the screws.'],
    images: [{ src: 'img/work/me-bat.webp', alt: 'Blueprint of the Batmobile' }, { src: 'img/work/me-mac.webp', alt: 'Blueprint of the 1984 Macintosh' }, { src: 'img/work/me-controller.webp', alt: 'Exploded view of an 8-bit game controller' }],
  },
];

export const ABOUT = {
  name: 'Jason Ackerman',
  line: 'Designer, animator, and builder of things people learn from.',
};
