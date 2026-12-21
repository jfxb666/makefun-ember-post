# EMBER POST — Valley Mail Run

[![make.fun](https://make.fun/badge/best-flight-game-20261220-1200.svg)](https://make.fun/bounty/best-flight-game-20261220-1200)
[![rank](https://make.fun/badge/best-flight-game-20261220-1200/jfxb666/makefun-ember-post/rank.svg)](https://make.fun/bounty/best-flight-game-20261220-1200)
[![reward](https://make.fun/badge/best-flight-game-20261220-1200/jfxb666/makefun-ember-post/reward.svg)](https://make.fun/bounty/best-flight-game-20261220-1200)

An original dusk flight game built for the make.fun daily flight-game bounty.
Fly the mail plane through 14 ember rings over a valley at sunset, dodge
storm cells and peaks, then land on the lit strip: centre, low, slow.

## Play

Open `game/index.html` in a desktop browser. No build step, no network,
no dependencies — everything (art, sound, physics) is generated in code.

- Steer: arrow keys / WASD / mouse / touch
- Shift: boost · Ctrl: slow · P: pause · M: mute
- HUD shows speed (kt), altitude (ft), heading, score, rings and hull.
- Scoring: rings pay 100 + combo bonus; storm cells cost hull and points;
  a clean landing pays 500 + 200 per remaining hull.

## Screenshots

![Menu](screenshots/01-menu.svg)
![Flight](screenshots/02-flight.svg)
![Final approach](screenshots/03-final-approach.svg)

Screenshots are rendered frames of the game's own scene (this build machine
has no desktop browser); `render_screenshots.py` reproduces them.

## Tech

Single-file HTML5 canvas game (`game/index.html`), WebAudio-synthesised
sound, deterministic seeded world, localStorage best score. `main.ts` at the
repository root is the TypeScript entrypoint documenting the game config and
scoring surface. AI-assisted build; all art, names and sounds are original.
