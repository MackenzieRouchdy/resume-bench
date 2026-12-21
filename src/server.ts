import fs from "node:fs";
import http from "node:http";
import path from "node:path";
import { runBenchmark } from "./codex-runner.js";
import { parseCvBuffer } from "./cv-parser.js";
import { filterPeers, loadManifest, REPO_ROOT } from "./manifest.js";
import {
  ALL_LEVELS,
  ALL_TRACKS,
  type Level,
  type ScreenConfig,
  type Track,
  type TraceEvent,
} from "./types.js";

const WEB_DIR = path.join(REPO_ROOT, "web");
const PORT = Number(process.env.PORT || 3131);

const MIME_TYPES: Record<string, string> = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
};

function sendJson(
  res: http.ServerResponse,
  status: number,
  body: unknown
): void {
  res.writeHead(status, { "Content-Type": "application/json; charset=utf-8" });
  res.end(JSON.stringify(body));
}

function readJsonBody(req: http.IncomingMessage): Promise<Record<string, unknown>> {
  return new Promise((resolve, reject) => {
    const chunks: Buffer[] = [];
    let total = 0;
    const MAX_BYTES = 12 * 1024 * 1024; // 12 MB for PDF uploads
    req.on("data", (chunk: Buffer) => {
      total += chunk.length;
      if (total > MAX_BYTES) {
        reject(new Error("Request payload too large (max 12 MB)."));
        req.destroy();
        return;
      }
      chunks.push(chunk);
    });
    req.on("end", () => {
      try {
        const raw = Buffer.concat(chunks).toString("utf-8");
        resolve(raw ? (JSON.parse(raw) as Record<string, unknown>) : {});
      } catch {
        reject(new Error("Invalid JSON request body."));
      }
    });
    req.on("error", reject);
  });
}

function serveStatic(res: http.ServerResponse, urlPath: string): void {
  const cleanPath = urlPath === "/" ? "/index.html" : urlPath.split("?")[0];
  const resolved = path.resolve(WEB_DIR, "." + cleanPath);
  if (!resolved.startsWith(WEB_DIR) || !fs.existsSync(resolved)) {
    res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("Not found");
    return;
  }
  const ext = path.extname(resolved).toLowerCase();
  res.writeHead(200, {
    "Content-Type": MIME_TYPES[ext] || "application/octet-stream",
    "Cache-Control": "no-cache",
  });
  fs.createReadStream(resolved).pipe(res);
}

const server = http.createServer(async (req, res) => {
  const method = req.method || "GET";
  const urlObj = new URL(req.url || "/", `http://localhost:${PORT}`);
  const pathname = urlObj.pathname;

  if (method === "GET" && pathname === "/api/stats") {
    const m = loadManifest();
    sendJson(res, 200, {
      total: m.total,
      counts_by_level: m.counts_by_level,
      counts_by_track: m.counts_by_track,
      counts_by_format: m.counts_by_format,
    });
    return;
  }

  if (method === "GET" && pathname === "/api/cohort-count") {
    const m = loadManifest();
    const levelsParam = urlObj.searchParams.get("levels") || "";
    const tracksParam = urlObj.searchParams.get("tracks") || "";
    const levels = levelsParam
      .split(",")
      .map((s) => s.trim())
      .filter((s): s is Level => ALL_LEVELS.includes(s as Level));
    const tracks = tracksParam
      .split(",")
      .map((s) => s.trim())
      .filter((s): s is Track => ALL_TRACKS.includes(s as Track));
    const matched = filterPeers(m, levels, tracks).length;
    sendJson(res, 200, { matched, total: m.total });
    return;
  }

  if (method === "POST" && pathname === "/api/screen") {
    let body: Record<string, unknown>;
    try {
      body = await readJsonBody(req);
    } catch (err) {
      sendJson(res, 400, {
        error: err instanceof Error ? err.message : "Bad request",
      });
      return;
    }

    let cvMarkdown = typeof body.cvText === "string" ? body.cvText.trim() : "";
    if (!cvMarkdown && typeof body.cvBase64 === "string") {
      try {
        const buf = Buffer.from(body.cvBase64, "base64");
        const filename =
          typeof body.cvFilename === "string" ? body.cvFilename : "cv.pdf";
        cvMarkdown = await parseCvBuffer(buf, filename);
      } catch (err) {
        sendJson(res, 400, {
          error:
            err instanceof Error ? err.message : "Failed to parse uploaded CV.",
        });
        return;
      }
    }

    const jobDescription =
      typeof body.jobDescription === "string"
        ? body.jobDescription.trim()
        : "";

    if (!cvMarkdown || cvMarkdown.length < 80) {
      sendJson(res, 400, {
        error: "Please provide a CV (paste text or upload a .pdf/.md/.txt file).",
      });
      return;
    }
    if (!jobDescription || jobDescription.length < 40) {
      sendJson(res, 400, {
        error: "Please paste a job description (at least 40 characters).",
      });
      return;
    }

    const levels = Array.isArray(body.levels)
      ? body.levels.filter((x): x is Level => ALL_LEVELS.includes(x as Level))
      : [];
    const tracks = Array.isArray(body.tracks)
      ? body.tracks.filter((x): x is Track => ALL_TRACKS.includes(x as Track))
      : [];
    const poolSize = Math.max(
      5,
      Math.min(150, Number(body.poolSize) || 40)
    );
    const topK = Math.max(
      1,
      Math.min(poolSize - 1, Number(body.topK) || 5)
    );
    const trials = Math.max(1, Math.min(5, Number(body.trials) || 1));
    const reasoningEffort =
      body.reasoningEffort === "medium" || body.reasoningEffort === "high"
        ? body.reasoningEffort
        : "low";
    const includeFeedback = body.includeFeedback !== false;
    const model =
      typeof body.model === "string" && body.model.trim()
        ? body.model.trim()
        : undefined;

    const config: ScreenConfig = {
      cvMarkdown,
      jobDescription,
      levels,
      tracks,
      poolSize,
      topK,
      trials,
      model,
      reasoningEffort,
      includeFeedback,
    };

    res.writeHead(200, {
      "Content-Type": "text/event-stream; charset=utf-8",
      "Cache-Control": "no-cache, no-transform",
      Connection: "keep-alive",
    });

    const controller = new AbortController();
    req.on("close", () => {
      controller.abort();
    });

    const writeEvent = (ev: TraceEvent) => {
      if (!res.writableEnded) {
        res.write(`data: ${JSON.stringify(ev)}\n\n`);
      }
    };

    try {
      await runBenchmark(config, writeEvent, controller.signal);
    } catch (err) {
      writeEvent({
        type: "error",
        message:
          err instanceof Error ? err.message : "Unexpected error during screening.",
      });
    } finally {
      if (!res.writableEnded) {
        res.end();
      }
    }
    return;
  }

  if (method === "GET") {
    serveStatic(res, pathname);
    return;
  }

  sendJson(res, 405, { error: "Method not allowed" });
});

server.listen(PORT, "127.0.0.1", () => {
  const m = loadManifest();
  console.log(
    `resume-bench web UI running at http://127.0.0.1:${PORT} (${m.total} CVs loaded)`
  );
});
