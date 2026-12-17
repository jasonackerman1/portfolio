# How the loft is made

**The current room is round 12, `loft12.py`,** made from `loft11.py` by `make12.py` (edit `make12.py`, run it, then render). It prints `ARCADE`, the corners of the cabinet's screen, for `CABINET` in `js/content.js`. The store is `store9.py`, the back wall and skate deck are `graffiti9.py` (photos in `_work/graf/`), and the newest models come from `get5.py`. Don't use `queens3.py`, which was traced from a copyrighted tag. After rendering, render again at `w=4096` as `l_base`, `l_notv` (`tvl=0`), `l_noneon` (`neon=0`) and `l_nodj` (`dj=0`), then run `layers.py light`. Redo these whenever things move. `_work/run13.sh` does all of it in about 20 minutes. (`layers.py depth` is no longer used.)

The alley is `doors10.py` with `door=1` (its tags come from `alleyart.py`, signs from `doorart.py`, props from `dl3.py` and `dl4.py`). `_work/run10.sh` renders it for all four times of day and `alleyweb.py` makes the web pictures. If the camera or door moves, copy the doorway numbers it prints into `ALLEY` in `js/content.js`.

The hidden extras need a few more pictures, made by `secretart.py`: masks of what you can see of the sky and the graffiti wall (`mask=sky` and `mask=wall`), and the neon corner with the sign off (`neon=0` with `border=`). The exact commands: `tod=night w=8192 s=12 mask=sky border=.18,.38,.33,.61 o=k_sky` and `tod=night w=8192 s=12 mask=wall back=1 border=.355,.355,.645,.66 o=k_wall`. Redo them if the window, couch, wall, mannequins or racks move.

    python ../get2.py ; python ../get3.py ; python ../dl2.py      # mannequin, shirts, plants, walnut
    python ../cutout.py gaming funko-and-toys # cut photos from _reference out of their backgrounds
    python ../sneak.py                        # the sneaker photos
    python ../graffiti9.py ; python ../screens4.py ; python ../sky4.py
    python ../products.py                     # product pictures for the store
    python ../loft12.py tod=night w=2400 s=40 o=test          # quick look
    python ../loft12.py tod=night w=8192 s=64 t=.03 o=g_night # full size, about 3 minutes
    python ../post3.py night out/g_night.png                 # glow, then both web sizes

`wear.py` is the clothing. Shirt designs come from `_reference` (Illustrator files, exported to `_work/design/` with `pdftocairo`). A few small photo crops (posters, controllers, pennants) were made by hand in `_work/cut/`, so keep that folder.

## Round 3 (the bright loft)

The loft is a 3D scene described in Python and rendered with Blender's engine into four 360° pictures: morning, day, sunset, and night.

Everything runs from `_work/`, which is not in git (about 3 GB of downloads). With Python 3.13:

    pip install bpy==5.3.1 pillow opencv-python-headless objaverse
    python ../dl.py         # furniture, plants, surfaces (Poly Haven)
    python ../get.py        # sneakers, turntables, games (Objaverse, see model-credits.json)
    python ../lines.py    # line drawings for the blueprints
    python ../posters.py  # blueprints, posters, pennants, skylines
    python ../mural.py    # wall graffiti and TV screens
    python ../loft.py tod=sunset w=2400 s=40 o=test            # quick look, under a minute
    python ../loft.py tod=sunset w=8192 s=56 t=.035 o=f_sunset # full size, 10 to 20 minutes
    python ../post3.py sunset out/f_sunset.png                 # glow, then both web sizes
    python ../closeups.py # photos for the personal stops

- `loft.py` is the room. It borrows helper functions from `build.py`, `props.py` and `more.py`, the first (night garage) version.
- The four lighting setups are the `T=dict(...)` block near the top of `loft.py`.
- If a screen or a stop moves, update `js/content.js` too.
- New models need a credit line in `credits.html`.

## The buzzer voice
`voice.py` makes `sfx/buzzer-1.mp3` to `-6.mp3`, one for each line in `BUZZER` in `js/content.js` (keep the two lists in the same order). It uses the open Kokoro voice (Apache 2.0). The model and its Python setup are in `_work/voice/`; run it from there with `env/bin/python ../../voice.py`. `_work/voice/hear.py`, run from the repo root, transcribes the results to check they can be understood.

## The design book
`pencil.py` is the pencil (wobbly lines, shading, guides) and `sketchbook.py` draws the 22 pages in `img/sketchbook/` from the finished work: logos from jayack.com, AMG Visualizer and video frames, and the shirt art in `img/sketch/`. Run it from `_work/sk` with `../env/bin/python ../../sketchbook.py`, plus page names to redo only some. Sources and fonts are in `_work/sk/`. Page order and captions: `DESIGNS` in `js/content.js`.
