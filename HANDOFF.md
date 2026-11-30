# HANDOFF: Tunnel Flip (Claude build day)

## Situation
- Claude build day, **1 hour total**, part of it already used on ideation. No code exists yet.
- Categories: Delight / Breakthrough / Everyday. This entry targets **Delight** (Breakthrough angle: a 3D game built in under an hour).
- Demo is live, likely on a projector. It must run **offline**.

## Decision
Build **Tunnel Flip**: a 3D endless tunnel runner in the browser.
- Real 3D with **three.js**, fixed camera looking down the tunnel (no free camera, so no control tuning).
- Obstacles rush towards the player. Player sits on the tunnel wall.
- Rejected for time: flight sim, highway driver, self-learning cars, bridge builder, dungeon.

## Immediate next step
**Build a very, very simple prototype first**, only to brainstorm on. Nothing else until it is playable.

Prototype scope (one agent, one file, minutes not tens of minutes):
- Tunnel made of rings moving towards the camera
- Player marker on the wall
- Left/Right arrows rotate the player around the wall
- Space flips the player to the opposite side
- One obstacle type (a block covering part of a ring), collision ends the run
- Speed increases over time, score = distance
- R to restart

Stop there and show it. Brainstorm with the user before adding anything.

## After the prototype: parallel agents
User wants **multiple subagents for speed; token cost does not matter**.
First agree a tiny shared contract (one `config` object, one `state` object, one `update(dt)` / `render()` loop) so agents do not collide. Then split:

| Agent | Owns |
|---|---|
| 1 | Obstacle types + level generator (narrower gaps, rotating obstacles) |
| 2 | Visuals: lighting, fog, colour theme per level, crash effect |
| 3 | HUD, score, saved high score, level banner, simple sound |
| 4 | Fallback: fake-3D version on 2D canvas (rings scaled by depth) in case WebGL fails on the demo machine |

Main agent integrates and playtests.

## Planned full feature set
- Controls: Left/Right rotate, Space flips
- Difficulty: speed climbs continuously, gaps narrow, rotating obstacles later
- Levels: every 30 seconds = new level, new colour theme, new obstacle type
- Polish: score, high score, crash effect, sound

## Constraints and gotchas
- **Offline**: no CDN at demo time. Vendor three.js locally.
- **ES modules do not load from `file://`** in Chrome. Either run a local server during development (`python3 -m http.server 8000`, in the foreground) or bundle everything into one HTML file for the final deliverable.
- Final deliverable: ideally a single self-contained `index.html`.
- Keep the prototype dependency-light; do not set up a framework.

## Time plan (scale to whatever is left)
1. First ~10 min: playable prototype
2. Middle: brainstorm, parallel agents, levels and difficulty ramp
3. Then: sound, score, high score, crash effect
4. **Last 10 min: stop building, rehearse the demo**

## User working style
- Hands-on, step by step
- Foreground terminal commands with visible progress
- Direct, action-oriented output; skip long explanations

## Prompt to paste into Claude Code
```
Read HANDOFF.md. Build the "very, very simple prototype" of Tunnel Flip exactly as scoped there:
one index.html, three.js vendored locally, served with a foreground python3 -m http.server 8000.
Do not add anything beyond the prototype scope. Tell me the URL when it is playable.
After I have played it, we brainstorm, then you fan out to parallel subagents using the agent split in HANDOFF.md.
```
