# The Loft

Jason Ackerman's portfolio as a Brooklyn loft you look around in. Plain HTML, CSS and JavaScript, no build step.

- `js/content.js`: all the words, pictures, store products and room labels. Start here.
- `js/studio.js`: looking around, labels, the TV, time-of-day fades.
- `js/main.js`: the full-screen pages, the TV channels, the store, and picking the time of day from the visitor's clock.
- `js/alley.js`: the opening screen. An alley picture with a hole where the door is, over the live loft. Pictures are in `img/alley/`.
- Hidden things: the list, positions, hints, buzzer lines, Mac text and design book pages are in `content.js` (`SECRETS`, `FINDS`, `BUZZER`, `MAC`, `DESIGNS`). `js/secrets.js` counts finds and makes the click sounds; `js/layers.js` draws the Bat-Signal, fireworks and spray paint; `js/drums.js`, `js/pigeons.js` and `js/desk.js` are the drum machine, the light gun game, and the Mac and book.
- `js/arcade.js`: DeadMaus, the arcade game. The cabinet runs its demo; `#arcade` is the playable page.
- `js/sound.js`: the record player for our own tracks (`audio/`, hosted with OMA's permission). `js/tube.js`: the same list played from OMA's YouTube video. `OWN_MUSIC` in `content.js` picks which.
- `img/shop/`: product pictures. `img/room/tv-loop.mp4`: what the TV in the room plays.
- `img/room/loft-*.webp`: the room at four times of day (8K for computers, 4K for phones).
- `credits.html`: required credit for the photos and 3D models. Keep it linked.
- `js/vendor/`: Three.js 0.187.
- `_room-source/`: how the room is made. Not needed on the live site.

To see another time of day, add `?time=morning`, `day`, `sunset` or `night` to the address.

**Preview:** run `python3 _room-source/serve.py`, then open http://localhost:8123

**Before launch:** remove the `noindex` line in `index.html`.

**Before every push, run `python3 stamp.py`.** It puts a version on the scripts and styles so browsers can't mix old files with new ones (that once made the design book look empty).
