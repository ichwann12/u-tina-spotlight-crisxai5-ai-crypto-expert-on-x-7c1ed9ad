import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Reads post.txt next to this script and writes it, unchanged, to the
// output directory given by MAKEFUN_OUTPUT_DIR (or MAKEFUN_BOT_DIR).
// Stdlib only, no network, no wall clock — fully deterministic.
const here = dirname(fileURLToPath(import.meta.url));
const post = readFileSync(join(here, "post.txt"), "utf8").trimEnd();

const outDir =
  process.env.MAKEFUN_OUTPUT_DIR ??
  process.env.MAKEFUN_BOT_DIR ??
  join(here, "output");
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "post.txt"), post + "\n", "utf8");
console.log(`Wrote post.txt (${post.length} chars) to ${outDir}`);
