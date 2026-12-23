import { Codex } from "@openai/codex-sdk";
import type {
  BenchmarkResult,
  FeedbackReport,
  ScreenConfig,
  ScreeningVerdict,
  TraceEvent,
  TrialResult,
} from "./types.js";
import { createCohortSandbox, loadManifest } from "./manifest.js";

const SHORTLIST_SCHEMA = {
  type: "object",
  additionalProperties: false,
  properties: {
    screening_strategy: {
      type: "string",
      description:
        "Brief 1-2 sentence summary of how you screened the candidate pool.",
    },
    total_candidates_reviewed: {
      type: "integer",
      description: "Number of candidate files you directly inspected.",
    },
    shortlist: {
      type: "array",
      items: {
        type: "object",
        additionalProperties: false,
        properties: {
          candidate_id: {
            type: "string",
            description:
              "Exact filename of the candidate inside candidates/, e.g. candidate_014.md",
          },
          rank: { type: "integer" },
          score: { type: "integer" },
          headline: {
            type: "string",
            description:
              "Short 6-12 word summary of why this candidate stood out.",
          },
          strengths: {
            type: "array",
            items: { type: "string" },
          },
          concerns: {
            type: "array",
            items: { type: "string" },
          },
        },
        required: [
          "candidate_id",
          "rank",
          "score",
          "headline",
          "strengths",
          "concerns",
        ],
      },
    },
  },
  required: ["screening_strategy", "total_candidates_reviewed", "shortlist"],
};

const FEEDBACK_SCHEMA = {
  type: "object",
  additionalProperties: false,
  properties: {
    verdict_summary: {
      type: "string",
      description:
        "2-3 sentences summarizing how the user's CV compared against the shortlisted winners.",
    },
    why_winners_stood_out: {
      type: "array",
      items: { type: "string" },
      description:
        "3-5 anonymized signals that made the shortlisted candidates stand out (no personal names or emails).",
    },
    gaps_in_your_cv: {
      type: "array",
      items: { type: "string" },
      description:
        "3-5 specific gaps or weaker signals in the user's CV relative to this JD and peer pool.",
    },
    concrete_edits: {
      type: "array",
      items: {
        type: "object",
        additionalProperties: false,
        properties: {
          section: { type: "string" },
          change: { type: "string" },
          why: { type: "string" },
        },
        required: ["section", "change", "why"],
      },
    },
  },
  required: [
    "verdict_summary",
    "why_winners_stood_out",
    "gaps_in_your_cv",
    "concrete_edits",
  ],
};

function buildRecruiterPrompt(poolSize: number, topK: number): string {
  return `You are a senior technical recruiter and hiring manager screening ${poolSize} software engineering resumes in the \`candidates/\` directory for the role described in \`job_description.md\`.

Instructions:
1. First read \`job_description.md\` to extract the must-have skills, seniority bar, domain experience, and impact signals.
2. Screen the \`candidates/\` directory (files \`candidate_*.md\`) efficiently using shell search tools (\`rg\`, \`grep\`, \`ls\`, \`head\`, \`sed\`, \`cat\`) just like an AI recruiter working through a large applicant pool:
   - Narrow down promising candidates by relevant keywords, role signals, and experience level.
   - Read the strongest candidates thoroughly before making final decisions.
   - Do not guess filenames or invent details; base every evaluation strictly on what is written in the files.
3. Select the **Top ${topK}** standout candidates who should advance to an interview, ranked 1 (strongest) to ${topK}.
4. Use exact filenames like \`candidate_014.md\` for \`candidate_id\` (never include \`candidates/\` prefix).
5. Return your final answer strictly matching the requested JSON schema.`;
}

function buildFeedbackPrompt(
  userCandidateId: string,
  topIds: string[],
  madeCut: boolean,
  userRank: number | null
): string {
  const winnersList = topIds.map((id) => `candidates/${id}`).join(", ");
  const outcome = madeCut
    ? `The user's CV (\`candidates/${userCandidateId}\`) MADE THE CUT at rank #${userRank}.`
    : `The user's CV (\`candidates/${userCandidateId}\`) DID NOT MAKE THE TOP SHORTLIST.`;

  return `You are a technical hiring advisor giving candid, actionable comparative feedback.

Context:
- Job description: \`job_description.md\`
- User's CV: \`candidates/${userCandidateId}\`
- Shortlisted winning CVs from this pool: ${winnersList}
- Outcome: ${outcome}

Instructions:
1. Read \`job_description.md\`, \`candidates/${userCandidateId}\`, and the shortlisted winning CVs (${winnersList}).
2. Compare the user's CV directly against the winning peers for this specific job description.
3. **PRIVACY RULE**: Never mention any competitor's real name, email, phone number, GitHub handle, or personal website in your output. Refer to them anonymously as "top shortlisted peers" or "Candidate #1 / #2".
4. Give concrete, evidence-backed feedback: what signals the winners had, where the user's CV fell short (or how to strengthen it even further), and 3-5 specific edits to make the CV stand out for this JD.
5. Return JSON strictly matching the requested schema.`;
}

function normalizeCandidateId(raw: string): string {
  const base = raw.trim().split("/").pop() ?? raw.trim();
  return base.endsWith(".md") ? base : `${base}.md`;
}

/**
 * Whether a command looked inside a CV: it named the file, or it printed
 * several of the CV's lines (as `cat candidates/*` does). A filename in the
 * output alone does not count, since `ls` prints every filename.
 */
export function commandOpenedCv(
  command: string,
  output: string,
  filename: string,
  cvMarkdown: string
): boolean {
  if (command.includes(filename)) return true;
  const lines = new Set(
    cvMarkdown
      .split("\n")
      .map((line) => line.trim())
      .filter((line) => line.length >= 40)
  );
  let seen = 0;
  for (const line of lines) if (output.includes(line)) seen += 1;
  return lines.size > 0 && seen >= Math.min(3, lines.size);
}

export async function runBenchmark(
  config: ScreenConfig,
  onEvent: (event: TraceEvent) => void,
  signal?: AbortSignal
): Promise<BenchmarkResult> {
  const manifest = loadManifest();
  const codex = new Codex();
  const trials: TrialResult[] = [];
  let feedback: FeedbackReport | null = null;
  let lastMatchedAvailable = 0;

  const totalTrials = Math.max(1, Math.min(5, config.trials));

  for (let t = 1; t <= totalTrials; t++) {
    if (signal?.aborted) {
      throw new Error("Benchmark aborted by client.");
    }

    const sandbox = createCohortSandbox({
      manifest,
      userCvMarkdown: config.cvMarkdown,
      jobDescription: config.jobDescription,
      levels: config.levels,
      tracks: config.tracks,
      poolSize: config.poolSize,
    });
    lastMatchedAvailable = sandbox.matchedAvailable;

    try {
      onEvent({
        type: "cohort_ready",
        trial: t,
        poolSize: sandbox.poolSize,
        matchedAvailable: sandbox.matchedAvailable,
        levels: config.levels ?? [],
        tracks: config.tracks ?? [],
      });

      const thread = codex.startThread({
        workingDirectory: sandbox.sandboxDir,
        sandboxMode: "read-only",
        skipGitRepoCheck: true,
        approvalPolicy: "never",
        networkAccessEnabled: false,
        webSearchMode: "disabled",
        ...(config.model ? { model: config.model } : {}),
        ...(config.reasoningEffort
          ? { modelReasoningEffort: config.reasoningEffort }
          : {}),
      });

      const startMs = Date.now();
      const { events } = await thread.runStreamed(
        buildRecruiterPrompt(sandbox.poolSize, config.topK),
        {
          outputSchema: SHORTLIST_SCHEMA,
          signal,
        }
      );

      let finalText = "";
      let usage: TrialResult["usage"] = null;
      let commandsExecuted = 0;
      let userOpenedByAgent = false;

      for await (const ev of events) {
        if (ev.type === "item.started") {
          if (ev.item.type === "command_execution") {
            onEvent({
              type: "command_started",
              trial: t,
              id: ev.item.id,
              command: ev.item.command,
              timestamp: Date.now(),
            });
          }
        } else if (ev.type === "item.completed") {
          if (ev.item.type === "command_execution") {
            commandsExecuted += 1;
            const out = ev.item.aggregated_output ?? "";
            if (
              commandOpenedCv(
                ev.item.command,
                out,
                sandbox.userCandidateId,
                config.cvMarkdown
              )
            ) {
              userOpenedByAgent = true;
            }
            onEvent({
              type: "command_completed",
              trial: t,
              id: ev.item.id,
              command: ev.item.command,
              exitCode: ev.item.exit_code ?? null,
              outputPreview: out.slice(0, 400),
              timestamp: Date.now(),
            });
          } else if (ev.item.type === "reasoning") {
            if (ev.item.text.trim()) {
              onEvent({
                type: "reasoning",
                trial: t,
                text: ev.item.text.trim(),
                timestamp: Date.now(),
              });
            }
          } else if (ev.item.type === "agent_message") {
            finalText = ev.item.text;
          }
        } else if (ev.type === "turn.completed") {
          usage = {
            input_tokens: ev.usage.input_tokens,
            cached_input_tokens: ev.usage.cached_input_tokens,
            output_tokens: ev.usage.output_tokens,
          };
        } else if (ev.type === "turn.failed") {
          throw new Error(ev.error.message || "Codex screening turn failed.");
        } else if (ev.type === "error") {
          throw new Error(ev.message || "Codex stream error.");
        }
      }

      if (!finalText) {
        throw new Error("Codex completed without returning a shortlist JSON.");
      }

      const parsed = JSON.parse(finalText) as ScreeningVerdict;
      const enrichedShortlist = (parsed.shortlist ?? []).map((item, idx) => {
        const cid = normalizeCandidateId(item.candidate_id);
        const meta = sandbox.candidateMeta.get(cid);
        return {
          ...item,
          candidate_id: cid,
          rank: item.rank || idx + 1,
          isUser: meta?.isUser ?? false,
          peerLevel: meta?.entry?.level,
          peerYears: meta?.entry?.years_experience,
        };
      });

      const userMatch = enrichedShortlist.find((item) => item.isUser);
      const madeCut = Boolean(userMatch);
      const userRank = userMatch ? userMatch.rank : null;

      const trialResult: TrialResult = {
        trial: t,
        poolSize: sandbox.poolSize,
        topK: config.topK,
        userCandidateId: sandbox.userCandidateId,
        madeCut,
        userRank,
        userOpenedByAgent: userOpenedByAgent || madeCut,
        commandsExecuted,
        durationMs: Date.now() - startMs,
        usage,
        verdict: {
          ...parsed,
          shortlist: enrichedShortlist,
        },
      };

      trials.push(trialResult);
      onEvent({
        type: "trial_completed",
        trial: t,
        result: trialResult,
      });

      // Run comparative feedback on the final trial while its sandbox is still alive
      if (config.includeFeedback && t === totalTrials && !signal?.aborted) {
        onEvent({ type: "feedback_started" });
        const topIds = enrichedShortlist
          .filter((i) => !i.isUser)
          .slice(0, 3)
          .map((i) => i.candidate_id);

        const fbThread = codex.startThread({
          workingDirectory: sandbox.sandboxDir,
          sandboxMode: "read-only",
          skipGitRepoCheck: true,
          approvalPolicy: "never",
          networkAccessEnabled: false,
          webSearchMode: "disabled",
          ...(config.model ? { model: config.model } : {}),
          modelReasoningEffort: "low",
        });

        const fbTurn = await fbThread.run(
          buildFeedbackPrompt(
            sandbox.userCandidateId,
            topIds,
            madeCut,
            userRank
          ),
          {
            outputSchema: FEEDBACK_SCHEMA,
            signal,
          }
        );

        if (fbTurn.finalResponse) {
          feedback = JSON.parse(fbTurn.finalResponse) as FeedbackReport;
          onEvent({ type: "feedback_completed", feedback });
        }
      }
    } finally {
      sandbox.cleanup();
    }
  }

  const madeCutCount = trials.filter((t) => t.madeCut).length;
  const openedCount = trials.filter((t) => t.userOpenedByAgent).length;
  const ranks = trials
    .map((t) => t.userRank)
    .filter((r): r is number => r !== null);
  const averageRankWhenShortlisted =
    ranks.length > 0
      ? Number((ranks.reduce((a, b) => a + b, 0) / ranks.length).toFixed(1))
      : null;

  const result: BenchmarkResult = {
    madeCutCount,
    trialsCount: trials.length,
    passRate: trials.length > 0 ? madeCutCount / trials.length : 0,
    openedCount,
    averageRankWhenShortlisted,
    poolMatchedCount: lastMatchedAvailable,
    trials,
    feedback,
  };

  onEvent({ type: "done", result });
  return result;
}
