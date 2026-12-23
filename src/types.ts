export type Level =
  | "intern"
  | "new_grad"
  | "junior"
  | "mid"
  | "senior"
  | "staff_plus"
  | "manager";

export type Track =
  | "backend"
  | "frontend"
  | "fullstack"
  | "ml_ai"
  | "infra_devops"
  | "mobile"
  | "systems"
  | "data"
  | "security";

export const ALL_LEVELS: Level[] = [
  "intern",
  "new_grad",
  "junior",
  "mid",
  "senior",
  "staff_plus",
  "manager",
];

export const ALL_TRACKS: Track[] = [
  "backend",
  "fullstack",
  "infra_devops",
  "ml_ai",
  "frontend",
  "systems",
  "data",
  "mobile",
  "security",
];

export type Region = "north_america" | "other" | "unknown";

export interface CvEntry {
  id: string;
  owner: string;
  repo: string;
  source_path: string;
  source_url: string;
  raw_url: string;
  format: string;
  raw_file: string;
  text_file: string;
  char_count: number;
  sha256: string;
  detected_roles: string[];
  level: Level;
  tracks: Track[];
  years_experience: number;
  skills: string[];
  region: Region;
}

export interface Manifest {
  total: number;
  counts_by_format: Record<string, number>;
  counts_by_level: Record<Level, number>;
  counts_by_track: Record<Track, number>;
  counts_by_region: Partial<Record<Region, number>>;
  resumes: CvEntry[];
}

export interface ScreenConfig {
  cvMarkdown: string;
  jobDescription: string;
  levels?: Level[];
  tracks?: Track[];
  poolSize: number; // total CVs including user's CV
  topK: number; // how many CVs the recruiter shortlists
  trials: number; // number of independent shuffled cohorts
  model?: string;
  reasoningEffort?: "low" | "medium" | "high";
  includeFeedback: boolean;
}

export interface ShortlistItem {
  candidate_id: string; // e.g. "candidate_014.md"
  rank: number;
  score: number; // 1-100
  headline: string;
  strengths: string[];
  concerns: string[];
  isUser?: boolean;
  peerLevel?: Level;
  peerYears?: number;
}

export interface ScreeningVerdict {
  shortlist: ShortlistItem[];
  screening_strategy: string;
  total_candidates_reviewed: number;
}

export interface FeedbackEdit {
  section: string;
  change: string;
  why: string;
}

export interface FeedbackReport {
  verdict_summary: string;
  why_winners_stood_out: string[];
  gaps_in_your_cv: string[];
  concrete_edits: FeedbackEdit[];
}

export interface TrialResult {
  trial: number;
  poolSize: number;
  topK: number;
  userCandidateId: string;
  madeCut: boolean;
  userRank: number | null; // 1-indexed if shortlisted, else null
  userOpenedByAgent: boolean;
  commandsExecuted: number;
  durationMs: number;
  usage: {
    input_tokens: number;
    cached_input_tokens: number;
    output_tokens: number;
  } | null;
  verdict: ScreeningVerdict;
}

export interface BenchmarkResult {
  madeCutCount: number;
  trialsCount: number;
  passRate: number; // 0..1
  openedCount: number;
  averageRankWhenShortlisted: number | null;
  poolMatchedCount: number;
  trials: TrialResult[];
  feedback: FeedbackReport | null;
}

export type TraceEvent =
  | {
      type: "cohort_ready";
      trial: number;
      poolSize: number;
      matchedAvailable: number;
      levels: Level[];
      tracks: Track[];
    }
  | {
      type: "command_started";
      trial: number;
      id: string;
      command: string;
      timestamp: number;
    }
  | {
      type: "command_completed";
      trial: number;
      id: string;
      command: string;
      exitCode: number | null;
      outputPreview: string;
      timestamp: number;
    }
  | {
      type: "reasoning";
      trial: number;
      text: string;
      timestamp: number;
    }
  | {
      type: "trial_completed";
      trial: number;
      result: TrialResult;
    }
  | {
      type: "feedback_started";
    }
  | {
      type: "feedback_completed";
      feedback: FeedbackReport;
    }
  | {
      type: "done";
      result: BenchmarkResult;
    }
  | {
      type: "error";
      message: string;
    };
