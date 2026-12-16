# How the loft is made

**The current room is round 8, `loft8.py`,** made from `loft7.py` by `make8.py` (edit `make8.py`, run it, then render). The back wall is `mural8.py` and the car comes from `get4.py`; don't use `queens3.py`, which was traced from a copyrighted tag. After rendering, `layers.py` makes the distance and light pictures: render `loft8.py` with `depth=1 w=2048 s=2 o=depth`, and at `w=4096` as `l_base`, `l_notv` (`tvl=0`), `l_noneon` (`neon=0`) and `l_nodj` (`dj=0`), then run `layers.py depth` and `layers.py light`. Redo these whenever things move.

    python ../get2.py ; python ../get3.py ; python ../dl2.py      # mannequin, shirts, plants, walnut
    python ../cutout.py gaming funko-and-toys # cut photos from _reference out of their backgrounds
    python ../sneak.py                        # the sneaker photos
    python ../mural8.py ; python ../screens4.py ; python ../sky4.py
    python ../products.py                     # product pictures for the store
    python ../loft8.py tod=night w=2400 s=40 o=test          # quick look
    python ../loft8.py tod=night w=8192 s=64 t=.03 o=g_night # full size, about 3 minutes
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
