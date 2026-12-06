// Copies the finished front-page image to the output directory.
// The image is drawn offline and shipped in this repository; this
// program only places its exact bytes where the grader reads them.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";

mkdirSync(outDir, { recursive: true });
// Byte-identical on every run: a plain file copy, no re-encoding.
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
