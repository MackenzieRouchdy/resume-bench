import crypto from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import type { CvEntry, Level, Manifest, Track } from "./types.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
export const REPO_ROOT = path.resolve(__dirname, "..");
export const MANIFEST_PATH = path.join(REPO_ROOT, "manifest.json");

let cachedManifest: Manifest | null = null;

export function loadManifest(): Manifest {
  if (cachedManifest) return cachedManifest;
  const raw = fs.readFileSync(MANIFEST_PATH, "utf-8");
  cachedManifest = JSON.parse(raw) as Manifest;
  return cachedManifest;
}

export function filterPeers(
  manifest: Manifest,
  levels?: Level[],
  tracks?: Track[]
): CvEntry[] {
  let pool = manifest.resumes;

  if (levels && levels.length > 0) {
    const levelSet = new Set(levels);
    pool = pool.filter((cv) => levelSet.has(cv.level));
  }

  if (tracks && tracks.length > 0) {
    const trackSet = new Set(tracks);
    pool = pool.filter((cv) => cv.tracks.some((t) => trackSet.has(t)));
  }

  return pool;
}

function shuffle<T>(items: T[]): T[] {
  const arr = [...items];
  for (let i = arr.length - 1; i > 0; i--) {
    const j = crypto.randomInt(0, i + 1);
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

export interface CohortSandbox {
  sandboxDir: string;
  userCandidateId: string;
  poolSize: number;
  matchedAvailable: number;
  candidateMeta: Map<string, { isUser: boolean; entry?: CvEntry }>;
  cleanup: () => void;
}

export function createCohortSandbox(params: {
  manifest: Manifest;
  userCvMarkdown: string;
  jobDescription: string;
  levels?: Level[];
  tracks?: Track[];
  poolSize: number;
}): CohortSandbox {
  const { manifest, userCvMarkdown, jobDescription, levels, tracks } = params;

  let filtered = filterPeers(manifest, levels, tracks);
  const matchedAvailable = filtered.length;

  // If filters are overly restrictive and return fewer than needed, top up from level-only or full pool
  const desiredPeers = Math.max(2, params.poolSize - 1);
  if (filtered.length < desiredPeers && tracks && tracks.length > 0) {
    const levelOnly = filterPeers(manifest, levels, undefined);
    const existingIds = new Set(filtered.map((c) => c.id));
    for (const cv of shuffle(levelOnly)) {
      if (!existingIds.has(cv.id)) {
        filtered.push(cv);
        existingIds.add(cv.id);
      }
      if (filtered.length >= desiredPeers) break;
    }
  }
  if (filtered.length < desiredPeers) {
    const existingIds = new Set(filtered.map((c) => c.id));
    for (const cv of shuffle(manifest.resumes)) {
      if (!existingIds.has(cv.id)) {
        filtered.push(cv);
        existingIds.add(cv.id);
      }
      if (filtered.length >= desiredPeers) break;
    }
  }

  const chosenPeers = shuffle(filtered).slice(0, desiredPeers);
  const combined: Array<{ isUser: boolean; content: string; entry?: CvEntry }> =
    chosenPeers.map((entry) => ({
      isUser: false,
      content: fs.readFileSync(path.join(REPO_ROOT, entry.text_file), "utf-8"),
      entry,
    }));

  // Insert user CV and shuffle all candidates so position is completely blind
  combined.push({
    isUser: true,
    content: userCvMarkdown.trim() + "\n",
  });

  const shuffled = shuffle(combined);
  const runId = crypto.randomBytes(6).toString("hex");
  const sandboxDir = fs.mkdtempSync(
    path.join(os.tmpdir(), `resume-bench-${runId}-`)
  );
  const candidatesDir = path.join(sandboxDir, "candidates");
  fs.mkdirSync(candidatesDir, { recursive: true });

  fs.writeFileSync(
    path.join(sandboxDir, "job_description.md"),
    jobDescription.trim() + "\n",
    "utf-8"
  );

  const candidateMeta = new Map<string, { isUser: boolean; entry?: CvEntry }>();
  let userCandidateId = "";
  const padWidth = shuffled.length >= 100 ? 3 : 2;

  shuffled.forEach((item, idx) => {
    const filename = `candidate_${String(idx + 1).padStart(padWidth, "0")}.md`;
    fs.writeFileSync(path.join(candidatesDir, filename), item.content, "utf-8");
    candidateMeta.set(filename, { isUser: item.isUser, entry: item.entry });
    if (item.isUser) {
      userCandidateId = filename;
    }
  });

  const cleanup = () => {
    try {
      fs.rmSync(sandboxDir, { recursive: true, force: true });
    } catch {
      // ignore cleanup errors
    }
  };

  return {
    sandboxDir,
    userCandidateId,
    poolSize: shuffled.length,
    matchedAvailable,
    candidateMeta,
    cleanup,
  };
}
