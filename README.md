# Oceanfront residences tour

A photorealistic tour of an imagined 34-storey oceanfront tower. Turn the building, select an apartment, choose a room, then look around it in 360 degrees.

Two apartments can be explored:

- **Penthouse, floor 34:** walnut, marble and brass in bright daylight, about 135 m²
- **Shoreline, floor 12:** pale oak, sage green and terrazzo at golden hour, about 80 m²

## View the tour

```bash
python3 -m http.server 8000 --directory tour
```

Then open http://localhost:8000. The page needs a web server: opening `index.html` straight from the folder won't load the rooms.

## What's here

- `tour/`: the finished website. It is plain HTML and images, so any static web host can serve it.
- `scene/`: Python scripts that build the 3D scene in Blender.
  - `apt.py` and `rooms2.py`: the penthouse and its furniture
  - `apt2.py`: the Shoreline apartment and its furniture
  - `tower.py`: the skyscraper, coast and trees
  - `lib.py`: shared materials and shapes
  - `cloth.py`: cushion and bedding simulation, with results saved in `soft_*.blend`
  - `fetch.py`: downloads the models, textures and skies
  - `pack.py`: turns finished renders into the tour's images

## Rebuild the images

```bash
pip install bpy==5.2.6 pillow
```

```bash
scene/build.sh
```

This takes several hours on a 4-core processor.

## Credits

Many of the models, and the scanned textures and skies, are from [Poly Haven](https://polyhaven.com) (CC0). The building and apartments are an invented design, not a real property.
