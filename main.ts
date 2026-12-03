// THE WORLD IN ONE DAY — Thursday 3 December 2026 in one image.
//
// The poster beside this file (entry.png, 1024x1024) is the entry: a single page that sums up
// 3 December 2026 with 44 dated stories from 10 regions — 13 numbered panels with drawn scenes,
// status chips and a source on every story, a six-figure stat band, a UTC timeline of the day, a
// region tally that adds up to 44, a pin map of where it happened, and a date-check box.
//
// The poster was drawn entirely in code: build6.py writes candH.html, which a headless browser
// rendered to entry.png. This program's job at grade time is only to hand that picture over: it
// copies entry.png into the output directory and reports, on stderr, any gate limit the picture
// is past, so a local run shows a problem before a submission does.
//
// Run it the way the grader does (MAKEFUN_OUTPUT_DIR stands in for /output outside the grader):
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const picture = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

// The output directory is a mounted volume on the grading runner: create it if it is missing,
// never remove it, and clear nothing — the picture is simply written over any earlier copy.
mkdirSync(outDir, { recursive: true });
copyFileSync(picture, join(outDir, 'entry.png'));

const bytes = statSync(picture).size;
const MAX_BYTES = 1_048_576; // the gate takes a whole PNG or JPEG of at most 1 MiB
if (bytes > MAX_BYTES) {
  console.error(`main.ts: entry.png is ${bytes} bytes, past the ${MAX_BYTES}-byte picture cap`);
}

// The gate also caps the frame at 1024x1024. A PNG states its size in the IHDR chunk, which
// follows the 8-byte signature directly: width and height are big-endian uint32s at offsets
// 16 and 20. Anything that is not a PNG, or is past the cap, is named on stderr here.
import { readFileSync } from 'node:fs';
const head = readFileSync(picture).subarray(0, 24);
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = PNG_SIGNATURE.every((b, i) => head[i] === b);
if (!isPng) {
  console.error('main.ts: entry.png does not start with the PNG signature');
} else {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width > 1024 || height > 1024) {
    console.error(`main.ts: entry.png is ${width}x${height} pixels, past the 1024x1024 picture cap`);
  }
}
