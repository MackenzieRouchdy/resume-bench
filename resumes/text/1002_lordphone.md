# Mountain View, CA

## Education

### Carnegie Mellon University — M.S. in Software Engineering | GPA: 4.0 / 4.0 (Expected May 2027)

Selected Coursework: Machine Learning, Large Language Model Systems, Distributed Systems, Data Science for Software Engineering

### University of Wisconsin–Madison — B.S. in Computer Science & B.S. in Computer Engineering | GPA: 3.72 / 4.0 (May 2024)

Selected Coursework: Large Language Models in Practice, Operating Systems, Algorithms

## Work Experience

### NewsBreak — Software Engineering Intern (May – August 2026)

Mountain View, CA

- Built an LLM search API over hybrid retrieval (substring + Mongo text + bge vector, fused by RRF) that degrades to the surviving legs; deterministic RAG first, a capped tool-calling agent on follow-ups, and server-resolved citations streamed over SSE.
- Made deterministic entity resolution the query rewriter (0.4 ms per resolve), getting 20/20 real logged queries right that used to return nothing; rejected embeddings with measurements.
- Designed an ingest → embed → LLM-score → dedupe → push pipeline that alerts only when an article beats its topic's 7-day score percentile; ran 11 days in production shadow, cutting filler alerts from 34% to 4%.
- Shipped [SportsBreak](https://apps.apple.com/app/id6762649287) as sole backend author and primary iOS engineer; built the Python FastAPI / MongoDB service from its first commit to 89 REST endpoints, with ~1,450 offline tests gating every merge in CI.
- Stood up production AWS EKS (Docker, Helm, Jenkins) on day 3 with HPA and Prometheus / Grafana; root-caused a 65% failure rate in another team's LLM pipeline via Langfuse traces as an unbounded reasoning loop hitting a 16,384-token ceiling.
- Cut a feed from 25–30 client requests to one backend call, and fixed a cache that never hit because it was keyed per user (13.2 MB each) by sharing one 10.9 MB copy as the pod neared its memory limit.

### Haddee Education — Engineering Lead (June – September 2025)

San Diego, CA

- Led an 8-intern team through Agile sprints to take a React, Next.js, FastAPI, and Supabase web app from 0→1 and ship it on GCP App Engine; led PR reviews and mentored interns on Git workflows and testing.
- Designed and reviewed the database schemas and REST API structure for LangChain LLM features: resume parsing, improvement suggestions, and AI job matching.

### ZenAI — MiraclePlus (Formerly YC China) F23 — Full Stack Developer (September – December 2023)

Beijing, China

- Sole engineer on a VC-backed startup's LLM mock-interview web app (React, Next.js, Supabase, PostgreSQL); worked with recruiters and clients on requirements until three 200–500-person companies signed.

### Control & Learning Group — Carnegie Mellon University — Graduate Researcher (February – June 2026)

- Mapped natural-language instructions to formal safety specs with multi-turn LLMs and implemented Bayesian estimators for real-time road-friction adaptation (LuGre tire models).

## Skills

**Languages** | Python, Java, Go, JavaScript, TypeScript, C, SQL, Bash
**ML & LLMs** | PyTorch, CUDA, NumPy, RAG, hybrid retrieval, bge embeddings, LLM tool calling / agents
**Cloud & MLOps** | AWS, Kubernetes (EKS), Docker, Linux, CI/CD, GCP Vertex AI, Prometheus, Grafana
**Backend & Data** | REST APIs, FastAPI, MongoDB, PostgreSQL, Redis Streams, pytest, React, Next.js
**Certifications** | AWS Certified Solutions Architect – Associate, AWS Certified Cloud Practitioner

## Projects

- **my-av:** Built a PyTorch CNN-GRU that predicts steering and speed from 1 s video, with a data pipeline over 33 hours of Comma2k19; trained on local CUDA and GCP Vertex AI with streaming inference.
- **Operating Systems (UW–Madison):** Implemented a pthread-based quicksort in C and contributed xv6 system-call entry points and a clone wrapper with pointer-argument validation.
