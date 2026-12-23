# yarikama

## SUMMARY

- Backend engineer who owned the API, data pipeline, and test infrastructure carrying a B2B platform from **3K to 20K** users and enterprise rollouts at **CTBC Bank**, **MSI**, and **HPE**. Optimized 140+ APIs (27.7% faster), scaled async pipelines from 3M to 20M+ text chunks, and cut production hotfixes by **90%**; built integration test infrastructure at **Google**. M.C.S. from Rice University with a 4.0 GPA.

## EDUCATION

### Rice University — M.C.S., Computer Science (GPA: 4.00/4.00) (Aug. 2025 – Dec. 2026)

Houston, TX

### National Yang Ming Chiao Tung University - Top 3 Taiwan University — B.S., Industrial Engineering and Management (GPA: 4.07/4.30, Two-Time Dean's List) (Sep. 2020 – Jun. 2024)

Hsinchu, Taiwan

## WORK EXPERIENCE

### Software Engineering Intern — [Google](https://about.google/) (Jun. 2026 – Aug. 2026)

Taipei, Taiwan

- **Integration Test Infrastructure:** Built hourly integration test infrastructure for user, device and home management, the **3** core services of Google Home's test platform; **2** teams use it across **200+** device types, and it caught a service-breaking failure **3 days** after launch
- **Protobuf-Driven Coverage:** Replaced **5+ hours** of hand-written Java per test case with a single protobuf by reusing the E2E test definitions, growing coverage from at most **15** hard-coded cases to **400+** suites for first-party and third-party devices
- **Agentic Failure Triage:** Built **2** **Gemini** agents with swappable models and eval gates on ticketing and test tools: one triages test runs, saving **20+ minutes** per issue, then hands off to one that reproduces failures on virtual devices, cutting reproduction time by **85%**

### Backend Engineer — [MaiAgent Co., Ltd.](https://docs.maiagent.ai/maiagent-user-guide/maiagent-user-guide-en/) - Award-Winning B2B Generative AI Startup (Dec. 2024 – Aug. 2025)

Taipei, Taiwan

- **API Optimization:** Optimized **140+** RESTful APIs through SQL query refactoring, connection pooling for Elasticsearch, Cohere and OpenAI, and Django caching; cut response time of 13 high-traffic APIs by **27.7%** overall and eliminated N+1 queries
- **CI/CD & Testing:** Built a **GitHub Actions** CI pipeline with pytest unit and E2E coverage, reaching **67%** code coverage from a **zero** baseline; reduced production hotfixes by **90%** initially and **50%** long term; managed database migrations in the CD pipeline

### Backend Engineer Intern — Taipei, Taiwan (Sep. 2024 – Dec. 2024)

[MaiAgent Co., Ltd.](https://docs.maiagent.ai/maiagent-user-guide/maiagent-user-guide-en/)

- **Data Pipeline:** Built an async indexing pipeline on **asyncio** and **Celery** that parsed **3.5× faster** and scaled **3M to 20M+** text chunks
- **Real-Time Communication:** Implemented a **WebSocket** notification system with **Redis** Pub/Sub for file parsing status; built event-driven architecture for agent state transitions, pushing render triggers to the frontend for live UI updates

## OPEN SOURCE

[vLLM (98K+ stars)](https://github.com/vllm-project/vllm/pulls?q=is:pr+is:merged+author:yarikama) and [Transformers (169K+ stars)](https://github.com/huggingface/transformers/pulls?q=is:pr+is:merged+author:yarikama) - 9 merged PRs: multimodal input fixes and GPU preprocessing across 10+ models
[LlamaIndex (53K+ stars)](https://github.com/run-llama/llama_index/pulls?q=is:pr+is:merged+author:yarikama) - 14 merged PRs across AWS Bedrock, Claude, Elasticsearch, Cohere, OpenAI and MCP client integrations

## PROJECTS

### Relational Database Engine | C++, B+ Tree, Query Optimization, TPC-H (Aug. 2025 – Dec. 2025)

- **Storage Engine:** Built a C++ storage layer: an **LRU** buffer manager with pinning, paged records, and a **B+ tree** index with range scans
- **Query Processing:** Implemented hash aggregation, a **sort-merge join** over external merge sort, and a cost-based optimizer that orders joins by cardinality; the engine completed **TPC-H** at scale factor 1

### [Self-Hosted Platform on Kubernetes (yarikama.com)](https://www.yarikama.com) | k3s, Argo CD, GitHub Actions, Prometheus, Grafana, Loki (Jan. 2026 – Present)

- **GitOps CI/CD:** Deployed a FastAPI/PostgreSQL/Redis backend to a self-managed k3s cluster: GitHub Actions runs **457** tests and pushes the image, then Argo CD rolls it out in about **5 minutes** with zero downtime
- **Observability:** Ran Prometheus, Grafana, Loki, Tempo and Alertmanager in-cluster, tracing requests across SQL, Redis and LLM calls with OpenTelemetry, with email alerts and a dead-man's-switch heartbeat

## AWARDS

[Presidential Hackathon Winner (2024, Top 5 Nationally)](https://english.president.gov.tw/News/6881) - Urban noise agent: structured-output LLM pipeline and tool calling
**23rd Golden Peak Award (2025)** - Outstanding Commercial Product, MaiAgent AI Platform

## SKILLS

- **Languages:** Python, Java, C/C++, TypeScript | **Backend:** Django, FastAPI, Express.js | **Frontend:** HTML, CSS, JavaScript, React
- **APIs:** RESTful, WebSocket, Redis Pub/Sub | **Databases:** PostgreSQL, MongoDB, Elasticsearch, Neo4j, Milvus | **Async:** asyncio, Celery
- **Testing:** pytest, JUnit, Vitest | **DevOps:** GitHub Actions, Docker, Kubernetes, git | **AWS:** EC2, S3, RDS
