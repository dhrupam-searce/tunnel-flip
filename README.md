# Tunnel Flip

A 3D endless tunnel runner in the browser, built with three.js at a Claude build day.
Ride the tunnel wall, rotate around it, flip across it, and dodge blocks that slide, swing and fall.

## What is here

| Folder | What it is |
|---|---|
| `tunnel-flip/` | The game: Solo and Same keyboard (one runs, one drops blocks with keys 1-8). |
| `tunnel-flip-multi/` | The same game plus **Two devices**: a friend drops blocks from their own screen over the local network. |
| `HANDOFF.md` | The original brief the build started from. |

## Play

**Single file, no setup:** open `tunnel-flip/dist/tunnel-flip.html` in a browser. It works offline.

**Two devices:** needs Python 3, no packages.

```bash
cd tunnel-flip-multi
python3 server.py
```

Then follow `tunnel-flip-multi/README.md`.

## Controls

- Left / Right: rotate around the wall (the tunnel spins the other way)
- Space: flip to the opposite side
- R: restart, M: menu, B: toggle the glow effect on slow machines
- Dropper (friend modes): keys 1-8

## Develop

Edit `tunnel-flip/index.html`. It loads three.js from `vendor/`, so it also opens straight from disk.
Run `python3 build.py` in `tunnel-flip/` to regenerate the single-file build in `dist/`.

three.js r128 and its post-processing examples are vendored under the MIT licence (`vendor/THREE-LICENSE`).
