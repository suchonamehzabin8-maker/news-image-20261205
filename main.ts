// Entry point for the 5 December 2026 news-image bounty.
// Copies the pre-rendered front-page PNG into the output directory and
// reports a small sanity check on stderr.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dest = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, dest);

const bytes = statSync(dest).size;
const head = readFileSync(dest).subarray(0, 24);
let width = 0;
let height = 0;
if (head.length >= 24 && head.subarray(12, 16).toString("ascii") === "IHDR") {
  width = head.readUInt32BE(16);
  height = head.readUInt32BE(20);
}
const problems: string[] = [];
if (bytes > 1048576) problems.push("over 1048576 bytes");
if (width > 1024 || height > 1024) problems.push("over 1024px");
const note = problems.length ? ` WARNING: ${problems.join(", ")}` : " ok";
console.error(`entry.png: ${bytes} bytes, ${width}x${height}px${note}`);
