# SUNWAKE — The Last Sky Whale

[![make.fun](https://make.fun/badge/best-flight-game-20261220-1200.svg)](https://make.fun/bounty/best-flight-game-20261220-1200)
[![rank](https://make.fun/badge/best-flight-game-20261220-1200/jfxb666/makefun-ember-post/rank.svg)](https://make.fun/bounty/best-flight-game-20261220-1200)
[![reward](https://make.fun/badge/best-flight-game-20261220-1200/jfxb666/makefun-ember-post/reward.svg)](https://make.fun/bounty/best-flight-game-20261220-1200)

An original sunset flight game built for the make.fun daily flight-game
bounty. Pilot a paper plane with a lantern, rescue **12 light birds** to
wake the last sky whale sleeping in the clouds, and reach the lighthouse
before the **72-second sunset** runs out.

## Play

Open `game/index.html` in any browser. No build step, no network, no
dependencies — art, sound and physics are all generated in code.

- Steer: W/S, arrow keys, mouse, or touch drag
- P: pause · M: mute (or tap the ♪ button)
- Rescued birds join your flock and light the whale's markings; at 8
  birds the whale wakes, its eye opens, and you fly faster
- Storms steal 3 seconds and break your combo — skim past one for a
  **near-miss +40** bonus instead
- Combo scoring: each bird pays 100 + 25 per combo step, with a rising
  pentatonic chime; arriving early pays 25 per second of sunset left
- Grades from C to S+ based on birds rescued; best score is saved

## Screenshots

![Menu](screenshots/01-menu.svg)
![Flight](screenshots/02-flight.svg)
![Lighthouse](screenshots/03-final-approach.svg)

Screenshots are rendered frames of the game's own scene (this build
machine has no desktop browser); `render_screenshots.py` reproduces them.

## Tech

Single-file HTML5 canvas game (`game/index.html`, ~680 lines), fixed-step
120 Hz simulation, seeded deterministic course (identical for every
pilot), WebAudio-synthesised sound (wind, pentatonic combo chimes, whale
song), a sky palette that *is* the timer, aurora + shooting stars +
parallax clouds, a whale whose constellation markings light up per
rescued bird, mobile letterboxing with touch steering. `main.ts` at the
repository root is the TypeScript entrypoint documenting the game config
and scoring surface. AI-assisted build; all art, names and sounds are
original.
