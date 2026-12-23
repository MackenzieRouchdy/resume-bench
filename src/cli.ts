#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { parseArgs } from "node:util";
import { runBenchmark } from "./codex-runner.js";
import { loadCvFile } from "./cv-parser.js";
import { loadManifest } from "./manifest.js";
import {
  ALL_LEVELS,
  ALL_TRACKS,
  type Level,
  type ScreenConfig,
  type Track,
} from "./types.js";

function printHelp(): void {
  console.log(`resume-bench — Test whether your CV makes the cut against 1,704 real public CVs

Commands:
  npm run cli -- stats
      Show CV pool counts by seniority level and engineering track.

  npm run cli -- run --cv <path> --jd <path> [options]
      Run an AI recruiter simulation powered by @openai/codex-sdk.

Options:
  --cv <path>           Path to your CV (.pdf, .md, or .txt) [required]
  --jd <path>           Path to the job description (.md or .txt) [required]
  --level <list>        Comma-separated levels (${ALL_LEVELS.join(", ")})
  --track <list>        Comma-separated tracks (${ALL_TRACKS.join(", ")})
  --pool <n>            Total CVs in cohort including yours (default: 40)
  --top <k>             Shortlist size (default: 5)
  --trials <n>          Number of shuffled trials 1..5 (default: 1)
  --model <name>        Optional Codex model override
  --effort <level>      Reasoning effort: low | medium | high (default: low)
  --no-feedback         Skip comparative feedback pass
  --json                Emit final BenchmarkResult as JSON
  -h, --help            Show this help message
`);
}

function parseList<T extends string>(
  raw: string | undefined,
  allowed: readonly T[],
  label: string
): T[] {
  if (!raw) return [];
  const items = raw
    .split(",")
    .map((s) => s.trim().toLowerCase())
    .filter(Boolean);
  for (const item of items) {
    if (!allowed.includes(item as T)) {
      throw new Error(
        `Invalid ${label} "${item}". Allowed: ${allowed.join(", ")}`
      );
    }
  }
  return items as T[];
}

async function main(): Promise<void> {
  const args = process.argv.slice(2);
  const subcommand = args[0];

  if (!subcommand || subcommand === "-h" || subcommand === "--help") {
    printHelp();
    return;
  }

  if (subcommand === "stats") {
    const m = loadManifest();
    console.log(`Total CVs: ${m.total}\n`);
    console.log("By seniority level:");
    for (const lvl of ALL_LEVELS) {
      console.log(`  ${lvl.padEnd(12)} ${m.counts_by_level[lvl] ?? 0}`);
    }
    console.log("\nBy track (multi-label):");
    for (const tr of ALL_TRACKS) {
      console.log(`  ${tr.padEnd(14)} ${m.counts_by_track[tr] ?? 0}`);
    }
    return;
  }

  const runArgs = subcommand === "run" ? args.slice(1) : args;
  const { values } = parseArgs({
    args: runArgs,
    options: {
      cv: { type: "string" },
      jd: { type: "string" },
      level: { type: "string" },
      track: { type: "string" },
      pool: { type: "string", default: "40" },
      top: { type: "string", default: "5" },
      trials: { type: "string", default: "1" },
      model: { type: "string" },
      effort: { type: "string", default: "low" },
      "no-feedback": { type: "boolean", default: false },
      json: { type: "boolean", default: false },
      help: { type: "boolean", short: "h", default: false },
    },
  });

  if (values.help) {
    printHelp();
    return;
  }

  if (!values.cv || !values.jd) {
    console.error("Error: --cv and --jd are required.\n");
    printHelp();
    process.exit(1);
  }

  const cvMarkdown = await loadCvFile(values.cv);
  const jdPath = path.resolve(values.jd);
  if (!fs.existsSync(jdPath)) {
    throw new Error(`Job description file not found: ${jdPath}`);
  }
  const jobDescription = fs.readFileSync(jdPath, "utf-8").trim();

  const levels = parseList<Level>(values.level, ALL_LEVELS, "level");
  const tracks = parseList<Track>(values.track, ALL_TRACKS, "track");
  const poolSize = Math.max(5, Math.min(200, Number(values.pool) || 40));
  const topK = Math.max(1, Math.min(poolSize - 1, Number(values.top) || 5));
  const trials = Math.max(1, Math.min(5, Number(values.trials) || 1));
  const effort = (values.effort || "low") as "low" | "medium" | "high";

  const config: ScreenConfig = {
    cvMarkdown,
    jobDescription,
    levels,
    tracks,
    poolSize,
    topK,
    trials,
    model: values.model,
    reasoningEffort: effort,
    includeFeedback: !values["no-feedback"],
  };

  const jsonMode = Boolean(values.json);

  const result = await runBenchmark(config, (ev) => {
    if (jsonMode) return;
    switch (ev.type) {
      case "cohort_ready":
        console.log(
          `\n[Trial ${ev.trial}/${trials}] Cohort ready: ${ev.poolSize} CVs (${ev.matchedAvailable} matching peers in pool)`
        );
        break;
      case "command_started":
        console.log(`  $ ${ev.command}`);
        break;
      case "reasoning":
        console.log(`  [thought] ${ev.text.replace(/\s+/g, " ").slice(0, 180)}`);
        break;
      case "trial_completed": {
        const r = ev.result;
        const status = r.madeCut
          ? `SHORTLISTED (#${r.userRank}/${r.topK})`
          : `CUT (outside top ${r.topK})`;
        console.log(
          `\n[Trial ${ev.trial} Result] ${status} | hidden id: ${r.userCandidateId} | opened: ${r.userOpenedByAgent ? "yes" : "no"} | ${(r.durationMs / 1000).toFixed(1)}s`
        );
        for (const item of r.verdict.shortlist) {
          const marker = item.isUser ? "  <-- YOUR CV" : "";
          console.log(
            `  #${item.rank} [${item.score}/100] ${item.candidate_id} — ${item.headline}${marker}`
          );
        }
        break;
      }
      case "feedback_started":
        console.log("\n[Feedback] Comparing your CV against winning peers...");
        break;
      case "feedback_completed": {
        const fb = ev.feedback;
        console.log(`\nVerdict: ${fb.verdict_summary}\n`);
        console.log("Why winners stood out:");
        for (const w of fb.why_winners_stood_out) console.log(`  - ${w}`);
        console.log("\nGaps in your CV:");
        for (const g of fb.gaps_in_your_cv) console.log(`  - ${g}`);
        console.log("\nConcrete edits:");
        for (const e of fb.concrete_edits) {
          console.log(`  - [${e.section}] ${e.change} (${e.why})`);
        }
        break;
      }
      default:
        break;
    }
  });

  if (jsonMode) {
    console.log(JSON.stringify(result, null, 2));
  } else {
    const pct = Math.round(result.passRate * 100);
    console.log(
      `\n=== Summary: ${result.madeCutCount}/${result.trialsCount} trials shortlisted (${pct}% pass rate) ===`
    );
  }
}

main().catch((err) => {
  console.error("Error:", err instanceof Error ? err.message : String(err));
  process.exit(1);
});
