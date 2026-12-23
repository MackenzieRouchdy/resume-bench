# Yevhen Mishchenko

Software Engineer · AI / LLM Systems | Agoura Hills, CA | LinkedIn: yevhen-mishchenko-a51a20303 | GitHub: Draganoider

## Summary

- CS senior at CSUN who designs and ships LLM agent systems in production at Vitu, plus an LLM agent framework for Unity. Python and C#/.NET backends; also game development. US Permanent Resident.

## Experience

### Junior Software Engineer — Vitu (2026-05 – present)

Agoura Hills, CA (remote)

- Created the **AI Agent Service** (Python, FastAPI, Kubernetes): runs Claude Code and OpenAI Codex agents behind one API, with 7 agent types, sandboxed workspaces, an MCP tool, async callbacks and **1,000+ tests**. Main author (76% of commits).
- Built and deployed **Calculator Audit** across 5 services: an AI agent checks the fee/tax calculator against real DMV receipts and proposes fixes proven by replay. Compared Claude vs GPT over 114 runs; fixes raised exact matches **66.3% → 71.4%**.
- Built the rule-governance side of the **AI Document Audit Platform** (C#/.NET, PostgreSQL): auditor feedback in an AI chat becomes rule proposals that AI drafts, reviews and regression-tests before a person approves; the new agentic evaluator was judged right in 14 of 19 disputed cases.

### Team Lead — Vitu (2025-09 – 2026-05)

Agoura Hills, CA

- Led a team of 5 mapping document templates for every US state; built the team's **template editor** from scratch (Python, PyQt6, OpenCV) and extended the production extraction API.
- Authored 75% of the extraction template library: **~2,400 field templates** for 229 document types across **54 US jurisdictions**.

### Data Auditor — Vitu (2025-05 – 2025-09)

Agoura Hills, CA

- Checked the accuracy of automated data extraction from vehicle title and registration documents.

### Software Development Intern — Vitu (2022-06 – 2022-08)

Agoura Hills, CA

- Built and tested REST API clients in Python and C#, including OAuth token handling and error-path tests.

## Projects

### [Agenerela](https://github.com/agenerela/agenerela) (2026-09 – present)

Senior design project: Unity framework where an LLM drives game agents, picking only from developer-registered actions. Main author (~1,500 of 1,570+ commits) · C#, Unity 6, Ollama

- Schema-constrained actions plus a guard pipeline let a local 4B model reach **88% on 209 labelled prompts**. A/B runs showed a guarded 2B model beating an unguarded one twice its size.

### Self-hosted AI server (2026-11 – present)

Home GPU server: wrote the API gateway in front of Ollama, llama.cpp and ComfyUI (per-client keys, GPU job queue, leases, usage logs); serves a 35B model · Python, Docker, Ubuntu

### [Beatex](https://github.com/Draganoider/Beatex) (2026)

Turns any song into a rhythm-game beatmap with a local timing transformer on the GPU · Python, JavaScript

### [Code Alarm](https://github.com/Draganoider/code-alarm) (2026)

Rings your phone when Claude Code or Codex finishes or needs you · CLI, Claude Code plugin, Android app · TypeScript, Kotlin

## Education

### California State University, Northridge — BS — Computer Science (2025-08 – 2027-05)

Northridge, CA

### Moorpark College — AS-T — Computer Science (2023-08 – 2025-05)

Moorpark, CA

## Skills

- **AI / LLM:** LLM agent design, Claude Agent SDK, Claude Code, OpenAI Codex, MCP, evals and benchmarking, structured outputs, QLoRA fine-tuning, Ollama, llama.cpp, ComfyUI, OCR / computer vision (OpenCV)
- **Languages:** Python, C#, SQL, C++, TypeScript, Java, Kotlin, C
- **Backend and infra:** FastAPI, .NET 8 / ASP.NET MVC, EF Core, Flask, PostgreSQL, Docker, Kubernetes (GKE), Google Cloud, Jenkins, GitHub Actions, Prometheus, Grafana, pytest, xUnit
- **Game dev and languages:** Unity 6, Unreal Engine 5, Minecraft modding (Fabric) · Spoken: English, Ukrainian, Russian
