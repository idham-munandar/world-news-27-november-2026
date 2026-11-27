// world-news-27-november-2026 — entry for make.fun's
// "Sum up 27 November's world news in one image" (news-image-20261127).
//
// The picture is a newspaper front page for Friday 27 November 2026,
// composed ahead of time by tools/compose.py from the photographs in
// sources/ and stored beside this file as entry.png. (The bytes are a
// JPEG under a .png name; the gate tells PNG from JPEG by the first
// bytes, and the judge sees exactly the bytes copied.)
//
// This program's job is only to place those bytes at the path the
// grader reads, identically on every run:
//   /output/entry.png              in the grader's container
//   $MAKEFUN_OUTPUT_DIR/entry.png  anywhere else

import { copyFileSync, statSync } from "node:fs";
import { join } from "node:path";

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outputDir, "entry.png");

copyFileSync(new URL("./entry.png", import.meta.url), target);

// The gate takes a whole PNG or JPEG of at most 1 MiB; fail loudly here,
// in the build log, rather than be gated out silently at grading time.
const { size } = statSync(target);
if (size === 0 || size > 1_048_576) {
  throw new Error(`entry.png is ${size} bytes, outside the gate's 1 MiB cap`);
}
console.log(`wrote ${target} (${size} bytes)`);
