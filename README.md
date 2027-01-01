# Oceanfront residences

An animated 3D website for an imagined 34-storey oceanfront tower in a tropical resort bay, with palm beaches, lagoon pools, overwater villas and forested peaks all round it. Scrolling flies the camera over the sea and around the building, walks through two homes, and ends as the lights come on at night. A full 360-degree tour is included.

Two apartments can be explored:

- **Penthouse, floor 34:** walnut, marble and brass in bright daylight, about 135 m²
- **Shoreline, floor 12:** pale oak, sage green and terrazzo at golden hour, about 80 m²

## Put it online

Everything a visitor needs is in the `website/` folder. It is plain HTML, JavaScript and images with no build step, so any static host will serve it: upload the **contents** of `website/` as the site's root folder. On Vercel, `vercel.json` also tells browsers to keep the pictures, so return visits load at once. If you change any picture, raise the `?v=` number in `index.html`, `site.js` and `tour/index.html`.

Before you do, open `website/config.js` to set the site's name, and the email address and phone number for viewing requests. The "Arrange a viewing" form stays hidden until an email address is filled in.

## Try it on your computer

```bash
python3 -m http.server 8000 --directory website
```

Then open http://localhost:8000. The site needs a web server: opening `index.html` straight from the folder won't load the rooms.

## What's here

- `website/`: the finished site
  - `index.html`, `style.css`, `site.js`: the scrolling site
  - `frames.js`: plays the rendered frames as one smooth movement, drawing the views in between
  - `load.js`: downloads and prepares pictures in the background so scrolling stays smooth
  - `mesh.js`: turns each room picture into a 3D space the camera can move through
  - `config.js`: name and contact details
  - `tour/`: the 360-degree tour
  - `film/`, `rooms/`, `images/`: rendered frames, room depth and stills
- `scene/`: Python scripts that build the 3D scene in Blender.
  - `apt.py` and `rooms2.py`: the penthouse and its furniture
  - `apt2.py`: the Shoreline apartment and its furniture
  - `tower.py`: the skyscraper
  - `resort.py`: the bay around it: beach, pools, palms, villas, yachts, islands and mountains
  - `outside.py` and `window.py`: the resort as seen from each home, placed in its windows
  - `lib.py`: shared materials and shapes
  - `cloth.py`: cushion and bedding simulation, with results saved in `soft_*.blend`
  - `fetch.py`: downloads the models, textures and skies
  - `film.py`: the flight to the tower and the evening shot
  - `flow.py`: measures distances in each film frame, for `frames.js`
  - `depth.py`: measures the distance to every surface in a room
  - `stills.py`: the facade and the material close-ups
  - `pack.py`: turns finished renders into the website's images

## Rebuild the images

```bash
pip install bpy==5.2.6 pillow numpy
```

```bash
scene/build.sh
```

This takes several hours on a 4-core processor.

## Credits

Many of the models, and the scanned textures and skies, are from [Poly Haven](https://polyhaven.com) (CC0). The building and apartments are an invented design, not a real property.
