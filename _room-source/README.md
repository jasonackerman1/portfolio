# How the loft is made

**The current room is round 5, `loft5.py`,** made from `loft4.py` by `make5.py` (edit `make5.py`, run it, then render). The back wall is `queens2.py`. Run from `_work/` after the downloads below:

    python ../get2.py ; python ../dl2.py      # mannequin, shirts, plants, walnut
    python ../cutout.py gaming funko-and-toys # cut photos from _reference out of their backgrounds
    python ../sneak.py                        # the sneaker photos
    python ../queens2.py ; python ../screens4.py ; python ../sky4.py
    python ../products.py                     # product pictures for the store
    python ../loft5.py tod=night w=2400 s=40 o=test          # quick look
    python ../loft5.py tod=night w=8192 s=64 t=.03 o=g_night # full size, about 3 minutes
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
