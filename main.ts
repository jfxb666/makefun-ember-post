/**
 * SUNWAKE — The Last Sky Whale
 *
 * Entrypoint for the make.fun daily flight-game entry.
 * The game itself is a zero-dependency single-file HTML5 canvas game
 * in game/index.html (open it in any browser; no build step, offline).
 *
 * Rescue 12 light birds to wake the sky whale and reach the
 * lighthouse before the 72-second sunset ends.
 */

export const GAME = {
  title: "SUNWAKE — The Last Sky Whale",
  entry: "game/index.html",
  canvas: { width: 1280, height: 720 },
  courseUnits: 9000,
  birds: 12,
  timeLimitSeconds: 72,
  stormPenaltySeconds: 3,
  homeZoneUnits: 600, // no storms spawn in the final stretch
  wakeAtBirds: 8, // whale wakes: eye opens, speed bonus
  controls: {
    steer: "W/S, arrow keys, mouse, or touch drag",
    pause: "P",
    mute: "M or tap the sound button",
    start: "Enter, Space, click, or tap",
  },
  scoring: {
    birdBase: 100,
    birdComboStep: 25,
    nearMiss: 40,
    stormPenalty: 60,
    sunsetBonusPerSecond: 25,
  },
  grades: { "S+": 11, S: 9, A: 6, B: 3, C: 0 }, // by birds rescued
  // Revision 2: guide chevron appears when the next bird is
  // more than this many pixels above/below the plane.
  guideChevronThresholdPx: 90,
} as const;

export type GameConfig = typeof GAME;

/** Points for rescuing `birds` birds in one unbroken combo. */
export function comboScore(birds: number): number {
  let total = 0;
  for (let i = 1; i <= birds; i++)
    total += GAME.scoring.birdBase + (i - 1) * GAME.scoring.birdComboStep;
  return total;
}

/** Perfect-run ceiling before the sunset time bonus. */
export function maxBirdScore(): number {
  return comboScore(GAME.birds);
}

export default GAME;
