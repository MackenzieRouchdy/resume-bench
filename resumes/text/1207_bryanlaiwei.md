# Bryan Wei

[bryanwei.com](https://bryanwei.com/)|[linkedin.com/in/bryanlaiwei](https://www.linkedin.com/in/bryanlaiwei/)|[github.com/bryanlaiwei](https://github.com/bryanlaiwei)

## Education

*Sep 2024 – Apr 2029*
**University of Waterloo**, *Bachelor of Computer Science, Honours Computer Science, Co-op*

## Experience

### Full Stack Developer — Workplace Safety and Insurance Board (Sep 2026 – Dec 2026)

Waterloo, ON

- Developed a **multi-domain LLM platform** that turns claims policy documents into decision rules **3x faster**, with semantic rule-conflict detection and lost-edit prevention via **ETag-guarded optimistic concurrency** in **Cosmos DB**
- Designed an **LLM agent** on **Azure OpenAI** that adjudicates claims against version-pinned policy rules **within 3 points** of inter-reviewer agreement, with **hallucinated-citation guardrails**
- Built a **Next.js and FastAPI wayfinding app** guiding **3,500+ employees** across **8 offices** during return-to-office surges, with multi-floor A* routing between QR checkpoints and concurrency-safe, idempotent writes in **PostgreSQL**
- Engineered a **multithreaded TypeScript test-data engine** that writes schema-configurable synthetic datasets to SQL files and Microsoft Fabric tables, cutting 1-million-row generation time by **65% (20s to 7s)**

### Software Developer — Waterloo Reality Labs (Sep 2026 – Present)

Waterloo, ON

- Developed a **few-shot Siamese network** using **PyTorch triplet loss** that recognizes new hand gestures from only 1–3 reference clips at up to **98% accuracy**, deployed via **ONNX** for in-engine inference in **Unity**
- Built a **real-time Python signal-processing pipeline** that rates hand-gesture effort on a normalized 0–1 scale from kinematic features (joint velocity, snap, movement time), achieving **93% ranking accuracy** across effort levels

### Software Developer — Traces (acquired by Vercel) (May 2026 – Aug 2026)

Toronto, ON

- Built core features for Traces, a **developer platform** used by **100+ organizations** to capture, share, and continue AI coding-agent sessions across tools and teams

- Implemented **TypeScript data ingestion adapters** for **14+ coding agents**, handling local session discovery, content parsing, and **schema normalization** across JSONL files, SQLite databases, and cloud-backed session stores

- Engineered a **subagent discovery pipeline** that links spawned subagents to parent sessions for **8+ agents** with **97% accuracy**, preserving lineage across local indexing, API surfaces, remote sync, and **Convex** storage

- Developed **token usage tracking** for **8+ agents** at **99% accuracy**, mapping agent-specific per-API-call and session-level usage into shared schemas, with CLI sync and persistence in **Convex** and **ClickHouse**

- Designed a **provider-neutral ingestion service** on Convex for cloud-agent session capture, spanning polling, webhook, and streaming interfaces, with **concurrent job processing** and **idempotent persistence**

## Projects

**StickDrift**https://github.com/bryanlaiwei/StickDrifthttps://www.youtube.com/watch?v=d01z2tL992U|*Python, TypeScript, React, three.js, FastAPI, PostgreSQL, PyTorch*

- Developed a **movement disorder monitoring platform** for seniors, where senior-oriented controller games capture joystick and accelerometer data to detect early signs of movement disorders with machine learning
- Trained a **PyTorch temporal convolutional network** on joystick and accelerometer time series to detect tremor, stroke, and Parkinson's movement patterns with **96% accuracy**, feeding pattern scores into a caregiver dashboard

**Contour**https://github.com/bryanlaiwei/Contourhttps://contourmaps.vercel.app|*TypeScript, React, Node.js, PostgreSQL, SQLite, OpenAI API*

- Built a **project visualization platform** that automatically transforms teammates' GitHub activity and coding-agent sessions into one interactive project map, piecing together work scattered across tools and devices
- Engineered **GitHub webhook** ingestion for PRs, reviews, and CI runs, plus a local collector that **incrementally syncs** coding-agent sessions via **SQLite** checkpoints, cutting re-uploads by **99%** and making rescans **3.6x faster**
- Designed an **asynchronous event-processing pipeline** on **pg-boss** that serializes processing per project, merging concurrent webhook and local-collector events into the live map organized by the **OpenAI API**, with **0% duplicates**

## Skills

**Languages**: Python, TypeScript, JavaScript, Java, C#, C++, C, SQL, Bash, PowerShell

**Frameworks:** React, Next.js, React Native, three.js, Node.js, Express, FastAPI, Spring Boot, PyTorch, REST APIs

**Tools & DBs:** Git, Linux, AWS, Azure, Unity, Bun, PostgreSQL, MySQL, SQLite, MongoDB, ClickHouse, Convex
