# Project status: Jason's portfolio loft

**Last updated: 2026-12-16**

A portfolio you look around in, inspired by wiscansinapparel.com. Not for landing a job: it's a place to show off high-end, fun web work. It will replace jayack.com (old WordPress site) when it's ready.

## Where it stands
**Round 10 is live (pushed 2026-12-16): https://jasonackerman1.github.io/portfolio/**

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
- **Music:** drop YouTube (ads, and its player has to stay visible). Use MP3s in the repo as separate tracks visitors can skip, from sources that allow it, not ripped. Then: music starts on entering, muffled through the door and clear once inside, and the shelf lights follow the real beat.
- **Videos** stay on Vimeo and must stay public. The originals are gone.

## Open questions for Jason
1. Does the door open at the right speed?
2. Which music source?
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
