const LEVEL_LABELS = {
  intern: "Intern",
  new_grad: "New grad",
  junior: "Junior",
  mid: "Mid",
  senior: "Senior",
  staff_plus: "Staff+",
  manager: "Manager",
};

const TRACK_LABELS = {
  backend: "Backend",
  fullstack: "Fullstack",
  infra_devops: "Infra / DevOps",
  ml_ai: "ML / AI",
  frontend: "Frontend",
  systems: "Systems",
  data: "Data",
  mobile: "Mobile",
  security: "Security",
};

const state = {
  selectedLevels: new Set(),
  selectedTracks: new Set(),
  uploadedPdfBase64: null,
  uploadedFilename: null,
  abortController: null,
  traceCount: 0,
  activeTab: "verdict",
};

const els = {
  poolTotal: document.getElementById("pool-total"),
  matchedCounter: document.getElementById("matched-counter"),
  levelChips: document.getElementById("level-chips"),
  trackChips: document.getElementById("track-chips"),
  form: document.getElementById("screen-form"),
  cvFile: document.getElementById("cv-file"),
  filePill: document.getElementById("file-pill"),
  fileName: document.getElementById("file-name"),
  clearFile: document.getElementById("clear-file"),
  cvText: document.getElementById("cv-text"),
  jdText: document.getElementById("jd-text"),
  poolSize: document.getElementById("pool-size"),
  topK: document.getElementById("top-k"),
  trials: document.getElementById("trials"),
  effort: document.getElementById("effort"),
  includeFeedback: document.getElementById("include-feedback"),
  runBtn: document.getElementById("run-btn"),
  stopBtn: document.getElementById("stop-btn"),
  formError: document.getElementById("form-error"),
  stateEmpty: document.getElementById("state-empty"),
  stateError: document.getElementById("state-error"),
  viewVerdict: document.getElementById("view-verdict"),
  viewTrace: document.getElementById("view-trace"),
  loadingBanner: document.getElementById("loading-banner"),
  loadingStatus: document.getElementById("loading-status"),
  summaryStrip: document.getElementById("summary-strip"),
  statPassRate: document.getElementById("stat-pass-rate"),
  statPassSub: document.getElementById("stat-pass-sub"),
  statOpened: document.getElementById("stat-opened"),
  statOpenedSub: document.getElementById("stat-opened-sub"),
  statRank: document.getElementById("stat-rank"),
  statRankSub: document.getElementById("stat-rank-sub"),
  shortlistBlock: document.getElementById("shortlist-block"),
  strategyMeta: document.getElementById("strategy-meta"),
  strategyText: document.getElementById("strategy-text"),
  shortlistTbody: document.getElementById("shortlist-tbody"),
  feedbackBlock: document.getElementById("feedback-block"),
  feedbackSummary: document.getElementById("feedback-summary"),
  feedbackWinners: document.getElementById("feedback-winners"),
  feedbackGaps: document.getElementById("feedback-gaps"),
  feedbackEdits: document.getElementById("feedback-edits"),
  traceList: document.getElementById("trace-list"),
  traceCount: document.getElementById("trace-count"),
  tabs: document.querySelectorAll(".tab"),
};

function syncUrlState() {
  const params = new URLSearchParams();
  if (state.selectedLevels.size) {
    params.set("levels", [...state.selectedLevels].join(","));
  }
  if (state.selectedTracks.size) {
    params.set("tracks", [...state.selectedTracks].join(","));
  }
  params.set("pool", els.poolSize.value);
  params.set("top", els.topK.value);
  const qs = params.toString();
  history.replaceState(null, "", qs ? `?${qs}` : location.pathname);
}

function hydrateUrlState() {
  const params = new URLSearchParams(location.search);
  const lvls = (params.get("levels") || "").split(",").filter(Boolean);
  const trks = (params.get("tracks") || "").split(",").filter(Boolean);
  lvls.forEach((l) => {
    if (LEVEL_LABELS[l]) state.selectedLevels.add(l);
  });
  trks.forEach((t) => {
    if (TRACK_LABELS[t]) state.selectedTracks.add(t);
  });
  if (params.get("pool")) els.poolSize.value = params.get("pool");
  if (params.get("top")) els.topK.value = params.get("top");
}

function switchTab(tabName) {
  state.activeTab = tabName;
  els.tabs.forEach((btn) => {
    const active = btn.dataset.tab === tabName;
    btn.classList.toggle("is-active", active);
    btn.setAttribute("aria-selected", String(active));
  });
  if (!els.stateEmpty.hidden) return;
  els.viewVerdict.hidden = tabName !== "verdict";
  els.viewTrace.hidden = tabName !== "trace";
}

els.tabs.forEach((btn) => {
  btn.addEventListener("click", () => switchTab(btn.dataset.tab));
});

async function refreshMatchedCount() {
  const params = new URLSearchParams();
  if (state.selectedLevels.size) {
    params.set("levels", [...state.selectedLevels].join(","));
  }
  if (state.selectedTracks.size) {
    params.set("tracks", [...state.selectedTracks].join(","));
  }
  try {
    const res = await fetch(`/api/cohort-count?${params.toString()}`);
    if (!res.ok) return;
    const data = await res.json();
    els.matchedCounter.textContent = `${data.matched} peers match`;
  } catch {
    // ignore transient fetch errors
  }
}

function buildChipRow(container, labelsMap, countsMap, selectedSet) {
  container.innerHTML = "";
  for (const [key, label] of Object.entries(labelsMap)) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "filter-chip";
    btn.setAttribute("aria-pressed", String(selectedSet.has(key)));
    const count = countsMap[key] ?? 0;
    btn.innerHTML = `<span>${label}</span><span class="filter-chip__count measured">${count}</span>`;
    btn.addEventListener("click", () => {
      if (selectedSet.has(key)) {
        selectedSet.delete(key);
        btn.setAttribute("aria-pressed", "false");
      } else {
        selectedSet.add(key);
        btn.setAttribute("aria-pressed", "true");
      }
      syncUrlState();
      refreshMatchedCount();
    });
    container.appendChild(btn);
  }
}

async function initStats() {
  hydrateUrlState();
  try {
    const res = await fetch("/api/stats");
    if (!res.ok) throw new Error("Failed to load pool stats");
    const data = await res.json();
    els.poolTotal.textContent = String(data.total);
    buildChipRow(els.levelChips, LEVEL_LABELS, data.counts_by_level, state.selectedLevels);
    buildChipRow(els.trackChips, TRACK_LABELS, data.counts_by_track, state.selectedTracks);
    refreshMatchedCount();
  } catch (err) {
    els.formError.textContent = "Could not load manifest stats from local server.";
    els.formError.hidden = false;
  }
}

els.poolSize.addEventListener("change", syncUrlState);
els.topK.addEventListener("change", syncUrlState);

// File upload handler (reads text directly or base64 for PDF)
els.cvFile.addEventListener("change", async () => {
  const file = els.cvFile.files?.[0];
  if (!file) return;
  els.formError.hidden = true;
  if (file.name.toLowerCase().endsWith(".pdf")) {
    const buf = await file.arrayBuffer();
    const bytes = new Uint8Array(buf);
    let binary = "";
    for (let i = 0; i < bytes.length; i++) {
      binary += String.fromCharCode(bytes[i]);
    }
    state.uploadedPdfBase64 = btoa(binary);
    state.uploadedFilename = file.name;
    els.cvText.value = "";
  } else {
    state.uploadedPdfBase64 = null;
    state.uploadedFilename = file.name;
    els.cvText.value = await file.text();
  }
  els.fileName.textContent = file.name;
  els.filePill.hidden = false;
});

els.clearFile.addEventListener("click", () => {
  els.cvFile.value = "";
  state.uploadedPdfBase64 = null;
  state.uploadedFilename = null;
  els.filePill.hidden = true;
});

function appendTrace(kind, meta, body, variant = "") {
  state.traceCount += 1;
  els.traceCount.textContent = String(state.traceCount);
  const li = document.createElement("li");
  li.className = `trail__item ${variant ? `trail__item--${variant}` : ""}`;

  const metaDiv = document.createElement("div");
  metaDiv.className = "trail__meta measured";
  const kindSpan = document.createElement("span");
  kindSpan.className = "trail__kind";
  kindSpan.textContent = kind;
  const infoSpan = document.createElement("span");
  infoSpan.textContent = meta;
  metaDiv.append(kindSpan, infoSpan);

  const bodyEl = document.createElement("div");
  bodyEl.className = variant === "cmd" ? "trail__cmd measured" : "trail__note";
  bodyEl.textContent = body;

  li.append(metaDiv, bodyEl);
  els.traceList.appendChild(li);
  li.scrollIntoView({ block: "nearest" });
}

function renderTrialResult(trial) {
  els.shortlistBlock.hidden = false;
  els.strategyMeta.textContent = `Trial ${trial.trial} / ${trial.poolSize} CVs / ${(trial.durationMs / 1000).toFixed(1)}s`;
  els.strategyText.textContent = trial.verdict.screening_strategy || "";

  els.shortlistTbody.innerHTML = "";
  for (const item of trial.verdict.shortlist) {
    const tr = document.createElement("tr");
    if (item.isUser) tr.className = "row--user";

    const tdRank = document.createElement("td");
    tdRank.className = "measured";
    tdRank.textContent = `#${item.rank}`;

    const tdCand = document.createElement("td");
    const idSpan = document.createElement("span");
    idSpan.className = "measured";
    idSpan.textContent = item.candidate_id;
    tdCand.appendChild(idSpan);
    if (item.isUser) {
      const badge = document.createElement("span");
      badge.className = "chip chip--accent";
      badge.style.marginLeft = "8px";
      badge.textContent = "Your CV";
      tdCand.appendChild(badge);
    } else if (item.peerLevel) {
      const peerTag = document.createElement("span");
      peerTag.className = "chip";
      peerTag.style.marginLeft = "8px";
      peerTag.textContent = `${LEVEL_LABELS[item.peerLevel] || item.peerLevel} (${item.peerYears ?? "?"}y)`;
      tdCand.appendChild(peerTag);
    }

    const tdScore = document.createElement("td");
    tdScore.className = "measured";
    tdScore.textContent = `${item.score}/100`;

    const tdHeadline = document.createElement("td");
    tdHeadline.textContent = item.headline;

    tr.append(tdRank, tdCand, tdScore, tdHeadline);
    els.shortlistTbody.appendChild(tr);
  }
}

function renderSummary(result) {
  els.summaryStrip.hidden = false;
  const pct = Math.round(result.passRate * 100);
  els.statPassRate.textContent = `${pct}%`;
  els.statPassSub.textContent = `${result.madeCutCount}/${result.trialsCount} trials shortlisted`;

  els.statOpened.textContent = `${result.openedCount}/${result.trialsCount}`;
  els.statOpenedSub.textContent =
    result.openedCount > 0 ? "Recruiter inspected your CV" : "Filtered before opening";

  const bestRank = result.trials
    .map((t) => t.userRank)
    .filter((r) => r !== null)
    .sort((a, b) => a - b)[0];
  els.statRank.textContent = bestRank != null ? `#${bestRank}` : "Cut";
  const last = result.trials[result.trials.length - 1];
  els.statRankSub.textContent = last ? `Top ${last.topK} of ${last.poolSize}` : "";
}

function renderFeedback(fb) {
  els.feedbackBlock.hidden = false;
  els.feedbackSummary.textContent = fb.verdict_summary;

  els.feedbackWinners.innerHTML = "";
  for (const w of fb.why_winners_stood_out || []) {
    const li = document.createElement("li");
    li.textContent = w;
    els.feedbackWinners.appendChild(li);
  }

  els.feedbackGaps.innerHTML = "";
  for (const g of fb.gaps_in_your_cv || []) {
    const li = document.createElement("li");
    li.textContent = g;
    els.feedbackGaps.appendChild(li);
  }

  els.feedbackEdits.innerHTML = "";
  for (const edit of fb.concrete_edits || []) {
    const tr = document.createElement("tr");
    const tdSec = document.createElement("td");
    tdSec.textContent = edit.section;
    const tdChange = document.createElement("td");
    tdChange.textContent = edit.change;
    const tdWhy = document.createElement("td");
    tdWhy.textContent = edit.why;
    tr.append(tdSec, tdChange, tdWhy);
    els.feedbackEdits.appendChild(tr);
  }
}

function setRunning(running) {
  els.runBtn.disabled = running;
  els.runBtn.textContent = running ? "Screening..." : "Run recruiter screen";
  els.stopBtn.hidden = !running;
  els.loadingBanner.hidden = !running;
}

els.stopBtn.addEventListener("click", () => {
  state.abortController?.abort();
});

els.form.addEventListener("submit", async (e) => {
  e.preventDefault();
  els.formError.hidden = true;
  els.stateError.hidden = true;

  const cvText = els.cvText.value.trim();
  const jobDescription = els.jdText.value.trim();
  if (!cvText && !state.uploadedPdfBase64) {
    els.formError.textContent = "Paste your CV or upload a PDF/Markdown/TXT file first.";
    els.formError.hidden = false;
    return;
  }
  if (jobDescription.length < 40) {
    els.formError.textContent = "Paste a job description (at least 40 characters).";
    els.formError.hidden = false;
    return;
  }

  // Reset UI for new run
  els.stateEmpty.hidden = true;
  els.viewVerdict.hidden = false;
  els.viewTrace.hidden = true;
  switchTab("trace");
  els.summaryStrip.hidden = true;
  els.shortlistBlock.hidden = true;
  els.feedbackBlock.hidden = true;
  els.traceList.innerHTML = "";
  state.traceCount = 0;
  els.traceCount.textContent = "0";
  els.loadingStatus.textContent = "Preparing blind cohort sandbox...";

  state.abortController = new AbortController();
  setRunning(true);

  try {
    const response = await fetch("/api/screen", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      signal: state.abortController.signal,
      body: JSON.stringify({
        cvText: cvText || undefined,
        cvBase64: state.uploadedPdfBase64 || undefined,
        cvFilename: state.uploadedFilename || undefined,
        jobDescription,
        levels: [...state.selectedLevels],
        tracks: [...state.selectedTracks],
        poolSize: Number(els.poolSize.value) || 40,
        topK: Number(els.topK.value) || 5,
        trials: Number(els.trials.value) || 1,
        reasoningEffort: els.effort.value,
        includeFeedback: els.includeFeedback.checked,
      }),
    });

    if (!response.ok) {
      const errBody = await response.json().catch(() => ({}));
      throw new Error(errBody.error || `Server error (${response.status})`);
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let buffer = "";

    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      const parts = buffer.split("\n\n");
      buffer = parts.pop() || "";

      for (const chunk of parts) {
        const line = chunk.trim();
        if (!line.startsWith("data:")) continue;
        const ev = JSON.parse(line.slice(5).trim());

        switch (ev.type) {
          case "cohort_ready":
            els.loadingStatus.textContent = `Trial ${ev.trial}: Codex screening ${ev.poolSize} blind CVs...`;
            appendTrace(
              "Cohort",
              `trial ${ev.trial} (${ev.matchedAvailable} matching peers)`,
              `Shuffled your CV blindly into ${ev.poolSize} candidates in a read-only sandbox.`
            );
            break;
          case "command_started":
            els.loadingStatus.textContent = `Trial ${ev.trial}: ${ev.command.slice(0, 80)}`;
            appendTrace("Command", `trial ${ev.trial}`, ev.command, "cmd");
            break;
          case "reasoning":
            appendTrace("Reasoning", `trial ${ev.trial}`, ev.text);
            break;
          case "trial_completed": {
            const r = ev.result;
            const status = r.madeCut
              ? `Shortlisted at #${r.userRank}/${r.topK}`
              : `Cut (outside top ${r.topK})`;
            appendTrace(
              "Trial verdict",
              `trial ${ev.trial} / hidden id ${r.userCandidateId}`,
              `${status}. Recruiter opened your CV: ${r.userOpenedByAgent ? "yes" : "no"}.`,
              "user"
            );
            renderTrialResult(r);
            break;
          }
          case "feedback_started":
            els.loadingStatus.textContent = "Generating comparative feedback against winning peers...";
            appendTrace("Feedback", "post-run", "Comparing your CV against anonymized shortlisted peers...");
            break;
          case "feedback_completed":
            renderFeedback(ev.feedback);
            break;
          case "done":
            renderSummary(ev.result);
            switchTab("verdict");
            break;
          case "error":
            throw new Error(ev.message);
        }
      }
    }
  } catch (err) {
    if (err.name === "AbortError") {
      appendTrace("Stopped", "client", "Run stopped by user.");
    } else {
      els.stateError.textContent = err.message || "Screening failed.";
      els.stateError.hidden = false;
    }
  } finally {
    setRunning(false);
    state.abortController = null;
  }
});

initStats();
