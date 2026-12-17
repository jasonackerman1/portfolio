# Project status: Jason's portfolio loft

**Last updated: 2026-12-16**

A portfolio you look around in, inspired by wiscansinapparel.com. Not for landing a job: it's a place to show off high-end, fun web work. It will replace jayack.com (old WordPress site) when it's ready.

## Where it stands
**Round 12 plus the talking buzzer is live (pushed 2026-12-16): https://jasonackerman1.github.io/portfolio/**

**Buzzer voice:** the alley buzzer answers in a deep villain voice, six lines in order, with the words on screen. It's the open Kokoro AI voice (Apache 2.0), pitched down and run through a fake intercom. Lines: `BUZZER` in `js/content.js`; recordings: `sfx/`; made by `_room-source/voice.py` (steps in its README).

Round 12 over round 11: **12 hidden things to find**, with a counter that appears after the first one. Finding all 12 turns the neon sign gold.
- In the room: turntables, DeadMaus arcade (now with cheese), Bat-Signal (click Batman by the old TV), TR-808 drum machine (coffee table), spray cans (tag the wall; saved only in that visitor's browser), Zapper or old TV (Pigeon Patrol), old Mac, design book, Mets banner (home run fireworks), neon sign switch.
- In the alley: the buzzer. Anywhere: the Konami code, or five taps on the logo, for party mode.
- The Bat-Signal and fireworks switch the room to night for a moment, then back.


Round 11 over round 10:
- The door opens slower: light leaks out, it gives an inch, sticks, then swings heavily. About 7 seconds, with Skip.
- Shirt logos sit higher (`LOGO_DROP` in `wear.py`), in the room and in the shop pictures. The shop's cap and deck pictures were redone too.
- **DeadMaus, an original arcade game** (`js/arcade.js`): the cabinet runs its demo and opens `#arcade` to play. Not a ROM: owning a cartridge doesn't cover putting the game on a public site.
- Pegboard: every controller is a real 3D model now (the Game Boy Advance is his photo on a solid body).
- The "Play a record" label is gone. Hovering over the turntables lights the shelf and shows the hand. Play music in the header still works.
- **Music:** OMA's own YouTube video (`MIX`) with Jason's 33-song list, which jumps to each song (`js/tube.js`). On the live site YouTube showed an ad on almost every start and some skips; the player says so, keeps the chosen song, and always goes silent when closed. Doesn't start on entry on the public site.

Round 10 over round 9:
- **Entrance:** a grungy alley door (no branding outside, Jason's call) replaces the title screen. Click it and it swings open on the live loft, about 3 seconds, with Skip. Matches the visitor's time of day; the bulb flickers at night and sunset. His name shows for a few seconds once inside. Code in `js/alley.js`, pictures in `img/alley/`.
- **Graffiti:** Jason's own QUEENS piece, made in ChatGPT (`_reference/graffiti/queens-chatgpt.png`), is the back wall (`loft10.py`). The subway sign came down because it covered the DeadMaus logo.

Round 9 over round 8:
- Back wall: real 5Pointz (Queens) graffiti from an openly licensed photo. Six options are in `_reference/graffiti-wall-options.jpg`; B is in the room. Swap with `wall=120|66|67|62|68|96` (A to F) in `loft9.py`, then re-render.
- Store rebuilt after Jason's T-Pain screenshot (`store9.py`): two fully dressed mannequins with the DeadMaus cap, two low racks of mixed shirts, and a table with his skate deck and the cap (black only, the one he sells).
- Desk: no figures, sticky notes or speaker; an open sketchbook. Batman and Spider-Man are by the old TV, the Batmobile is on the coffee table.
- The view no longer shifts with the mouse. That shift bent the wood slats. You only turn, so lines stay straight.
- Music: eight lofi hip-hop mixes through YouTube's player (`RECORDS` in `js/content.js`). Full length, no sign-in, ads possible. Many "90s hip-hop but it's lofi" remix videos block other sites. YouTube wants the player visible, so closing it leaves a small one in the corner.

## Next
- **Full music version, ready but not published.** On Jason's computer the mix plays from 33 MP3s (`_room-source/split.py` -> `audio/`, 121 MB, git-ignored): starts on entry, muffled through the door, lights on the real beat, no ads. It needs OMA's permission, and the covers need to be cleared; OMA's site terms don't allow it. **Jason asked OMA on 2026-12-16; waiting for a reply** (contact@support.omaband.com, Instagram @oma.uk). If yes: set `OWN_MUSIC` to true, take `audio` out of `.gitignore`, push. Licensed boom bap beats are the fallback.
- **Videos** stay on Vimeo and must stay public. The originals are gone.

## Open questions for Jason
- Contact info for the old Mac: it only links to jayack.com and the shop for now. Plan: a short, fun résumé (who he is, what he does, highlights, LinkedIn, maybe a personal email). Waiting on his LinkedIn link plus the text or a PDF of the profile. No phone, home address or work email.
- Real sketches to scan for the book (it shows his shirt designs now)?
1. Is the slower door right?
2. Did OMA say yes?
3. Remove the old (c) QUEENS tag from the public GitHub history (rounds 5 and 6)?

## Ideas for later
- An elevator to more floors.

## Shop links (checked 2026-12-16)
Jason's Storenvy shop is open. Society6 closed his store, so those designs are shown with no buy link.

| Design | Link |
|---|---|
| DeadMaus Tee | https://mindlesstees.storenvy.com/products/340597-deadmaus-tee |
| SplatMaus Tee | https://mindlesstees.storenvy.com/products/352791-splatmaus-tee |
| DeadMeat Tee | https://mindlesstees.storenvy.com/products/352777-deadmeat-tee |
| MindBlown Tee | https://mindlesstees.storenvy.com/products/844556-mindblown-tee |
| SelfMade Tee | https://mindlesstees.storenvy.com/products/340929-selfmade-tee |
| FlexFit DeadMaus Hat | https://mindlesstees.storenvy.com/collections/268230-hats/products/352786-flexfit-deadmaus-hat |
| DeadFamilie Sk8Deck | https://mindlesstees.storenvy.com/collections/268229-skateboards/products/352773-deadfamilie-sk8deck |
| DeadMaus Stickr | https://mindlesstees.storenvy.com/collections/268231-stickers/products/545306-3-deadmaus-stickr |
| MT Logo Stickr | https://mindlesstees.storenvy.com/collections/268231-stickers/products/545320-3-mt-logo-stickr |
| MindBlown Stickr | https://mindlesstees.storenvy.com/collections/268231-stickers/products/927285-2-5x3-5-mindblown-stickr |
| Hater, Meet the Villains, MT logo, Think | Show only, no link |

## Would make it better
- Bigger originals of The Way I Am collages (the site's copies are 517 pixels wide) and the AMG Visualizer screens (also the original video files; four of the seven are only 640 pixels wide on Vimeo).
- A bigger copy of the hip-hop names graphic (ours is 315 pixels wide, enlarged and sharpened).
- The `mercedes` reference folder is empty.

## Keep in mind
- Storm's public app files include kids' names, so it isn't linked. No real employer data on the dashboards.
- Do long builds in `_room-source/_work/`, never the temp folder. See `_room-source/README.md`.
- The walls show real posters, team art and toys Jason supplied. They are other people's work, so there is some copyright risk on a public site (Jason knows).
