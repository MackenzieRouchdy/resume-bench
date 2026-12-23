# George Zhang

[linkedin.com/in/iamgeorgezhang](https://linkedin.com/in/iamgeorgezhang) | [github.com/TheYellowDuck](https://github.com/TheYellowDuck) | [georgezhang.ca](https://georgezhang.ca) | Canadian & Hong Kong citizen · eligible for U.S. internships (J-1); TN-eligible post-graduation

## Education

### University of Waterloo — Bachelor of Computer Science (Honours, Co-op) — Artificial Intelligence Specialization (Sep 2024 – May 2029)

Waterloo, ON

- Relevant coursework: Data Structures & Algorithms, OOP (C++), Computer Organization, Logic & Computation, Optimization, Probability & Statistics.

## Experience

### Ford Motor Company — Software Developer Intern — IVI Phone Apps (May 2026 – Aug 2026)

Waterloo, ON

- Shipped features across three in-vehicle apps (Dialer, Settings, Messenger) on Android Automotive OS, Ford's infotainment platform, in a multi-module Java/Kotlin codebase; closed all 64 completed issues at a 100% completion rate.
- Spearheaded two automated DevOps workflows for the team's LLM log-analysis playbook — tag-differential/chunking updates and a direct Confluence sync — and coordinated cross-team on an in-progress MAU PowerBI dashboard.

### University of British Columbia — Undergraduate Research Assistant — Centre for Brain Health (Jun 2025 – Aug 2025)

Vancouver, BC

- Led development of two full-stack hand-rehabilitation apps within PIKA, an AI Parkinson's-care platform deployed at Vancouver Coastal Health.
- Built a real-time computer-vision pipeline (Python, OpenCV, MediaPipe) detecting 7 hand-exercise gestures at ~90% accuracy with under 100 ms latency, fully on-device to meet PIPEDA/GDPR requirements, plus activity-heatmap dashboards that cut clinician monitoring overhead by 30%.
- Work presented by the project lead at the 11th Singapore International Parkinson Disease & Movement Disorders Symposium.

## Projects

**Interactive Portfolio & Game Engine** | TypeScript, Next.js, React, Canvas, Redis | georgezhang.ca

- Built a personal site with two faces — a fast web portfolio (custom cursor + water-ripple canvas) and an explorable pixel-art "museum" on a custom HTML5 Canvas engine (60 fps loop, AABB collision, A* pathfinding, particles, procedural maps), with multiplayer "ghost trails" (Upstash Redis) and a daily GitHub Actions content pipeline.

**Code-Aware RAG System** | Python, tree-sitter, embeddings | github.com/TheYellowDuck/RAG-codebase

- Engineered a retrieval-augmented-generation system answering codebase questions with citation-backed answers, chunking on AST boundaries (tree-sitter) and fusing dense + BM25 retrieval (RRF) with a code graph and personalized PageRank.
- Treated each design choice as a measured ablation — the LLM reranker significantly improved ranking (MRR/NDCG, p < 0.001) while a cross-encoder was net-negative on code — with bootstrap CIs and significance tests; provider-agnostic (Anthropic/OpenAI/local).

**Limit Order Book & Matching Engine** | C++20 | github.com/TheYellowDuck/limit-order-book

- Architected a low-latency, lock-free matching engine with strict price-time priority and 9 order types (limit, market, IOC, FOK, stop, iceberg, pegged) on custom cache-optimized data structures.
- Engineered a wait-free runtime (SPSC ring buffer, single-writer matcher, seqlock market-data publishing) with deterministic journaling/replay; validated with differential, property-based, and fuzz testing under sanitizers.

**Autonomous LLM Web Agent** | Python, Playwright | github.com/TheYellowDuck/web-agent

- Designed a ReAct + reflection agent over a browser accessibility tree with a WebArena / Online-Mind2Web eval harness; showed the same agent scores 0.43 vs 0.61 by scorer alone, isolating measurement from real capability.

## Technical Skills

**Languages** | C++, Python, Java, Kotlin, TypeScript/JavaScript, SQL, C, HTML/CSS
**Frameworks** | React, Next.js, PyTorch, OpenCV, MediaPipe, NumPy, Pandas, Android SDK/Jetpack, Tailwind
**Tools** | Git, Linux, Docker, Gradle, GitHub Actions, Redis, Playwright, Android Studio, Confluence
**Concepts** | Data Structures & Algorithms, Concurrency, OOP, LLMs / RAG, Computer Vision, DevOps Automation

## Awards & Competitive Programming

- President's Scholarship of Distinction & Entrance Scholarship in Mathematics, University of Waterloo
- ICPC Local (Waterloo) — Rank 28 / ~100 · 470+ LeetCode & 220+ DMOJ solved (1,497 points)
- Canadian Computing Competition — Junior: perfect score, Senior: top quartile · AIME Qualifier · COMC Distinction
- RoboCup International Junior Maze Rescue 2023 (Captain) — 2nd Place Supergroup, 17th Individual
