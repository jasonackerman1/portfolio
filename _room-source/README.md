# How the loft is made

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
