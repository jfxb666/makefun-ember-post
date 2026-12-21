/**
 * EMBER POST — Valley Mail Run
 *
 * Entrypoint for the make.fun daily flight-game entry.
 * The game itself is a zero-dependency single-file HTML5 canvas game
 * in game/index.html (open it in any browser; no build step, offline).
 *
 * This module documents the game's public surface for tooling that
 * expects a TypeScript entrypoint at the repository root.
 */

export const GAME = {
  title: "EMBER POST — Valley Mail Run",
  entry: "game/index.html",
  canvas: { width: 1280, height: 720 },
  rings: 14,
  hull: 3,
  controls: {
    steer: "Arrow keys / WASD / mouse / touch",
    boost: "Shift",
    slow: "Ctrl",
    pause: "P",
    mute: "M",
    start: "Enter or click",
  },
  scoring: {
    ringBase: 100,
    ringComboStep: 40,
    ringComboCap: 400,
    stormPenalty: 150,
    landingBase: 500,
    landingPerHull: 200,
  },
  landing: {
    maxCentreOffset: 90,
    minDescent: 150,
    maxSpeedKt: 105,
  },
  // Revision 2: guide chevron appears when the next ring is
  // more than this many world units off the plane's nose.
  guideChevronThreshold: 70,
} as const;

export type GameConfig = typeof GAME;

/** Total points available from rings alone (base + combo ladder). */
export function maxRingScore(rings: number = GAME.rings): number {
  let total = 0;
  for (let i = 1; i <= rings; i++) {
    total += GAME.scoring.ringBase +
      Math.min(GAME.scoring.ringComboCap, (i - 1) * GAME.scoring.ringComboStep);
  }
  return total;
}

/** Perfect-run ceiling: every ring, full hull, clean landing. */
export function maxScore(): number {
  return maxRingScore() +
    GAME.scoring.landingBase +
    GAME.hull * GAME.scoring.landingPerHull;
}

export default GAME;
