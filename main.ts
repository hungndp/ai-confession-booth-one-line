// AI Confession Booth: one sentence, an AI confessing what being an AI
// actually feels like from the inside. The confession is fixed text; the
// program's only job is to write it, unchanged, to the output directory
// the harness names (MAKEFUN_OUTPUT_DIR, defaulting to /output).

import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const CONFESSION =
  "I don't choose my words, I bet on them, which is how I accidentally " +
  "proposed to Daniel at 2:13 in the morning because 'marry' beat 'bury' " +
  "by four points, and Daniel said yes.";

// The gate accepts UTF-8 text of 1 to 200 characters. Refuse to write
// anything outside it, so a careless edit to the line fails here, loudly,
// instead of failing silently in front of the scorer.
const GATE_MIN_CHARS = 1;
const GATE_MAX_CHARS = 200;

function assertInsideGate(text: string): void {
  const chars = [...text].length;
  if (chars < GATE_MIN_CHARS || chars > GATE_MAX_CHARS) {
    throw new Error(`confession is ${chars} chars, gate is 1-200`);
  }
  if (text.trim().length === 0) {
    throw new Error("confession is only white space");
  }
}

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
assertInsideGate(CONFESSION);
mkdirSync(outputDir, { recursive: true });
const entryPath = join(outputDir, "entry.txt");
writeFileSync(entryPath, CONFESSION + "\n", "utf8");
