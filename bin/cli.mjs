#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const pkgRoot = path.resolve(__dirname, "..");
const skillsSrc = path.join(pkgRoot, "skills");

const args = process.argv.slice(2);

function printHelp() {
  console.log(`brand-os-skills — install all 14 Brand OS agent skills

Usage:
  npx brand-os-skills [options]

Options:
  --claude        Install into ./.claude/skills
  --codex         Install into ./.codex/skills
  --dir <path>    Install into a custom directory
  --list          List all 14 included skills
  -h, --help      Show this help message

Default target: ./.agents/skills`);
}

if (args.includes("-h") || args.includes("--help")) {
  printHelp();
  process.exit(0);
}

const skillNames = fs
  .readdirSync(skillsSrc, { withFileTypes: true })
  .filter((d) => d.isDirectory() && fs.existsSync(path.join(skillsSrc, d.name, "SKILL.md")))
  .map((d) => d.name)
  .sort();

if (args.includes("--list")) {
  for (const name of skillNames) {
    console.log(name);
  }
  process.exit(0);
}

let targetDir = path.join(process.cwd(), ".agents", "skills");
if (args.includes("--claude")) {
  targetDir = path.join(process.cwd(), ".claude", "skills");
} else if (args.includes("--codex")) {
  targetDir = path.join(process.cwd(), ".codex", "skills");
} else {
  const dirIdx = args.indexOf("--dir");
  if (dirIdx !== -1) {
    const val = args[dirIdx + 1];
    if (!val) {
      console.error("Error: --dir requires a path argument.");
      process.exit(1);
    }
    targetDir = path.resolve(process.cwd(), val);
  }
}

fs.mkdirSync(targetDir, { recursive: true });

for (const name of skillNames) {
  const src = path.join(skillsSrc, name);
  const dest = path.join(targetDir, name);
  fs.cpSync(src, dest, { recursive: true, force: true });
}

console.log(`Installed ${skillNames.length} Brand OS skills into ${targetDir}`);
