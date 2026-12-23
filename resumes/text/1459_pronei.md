# pronei

## Education

### University of California, Santa Cruz — Master of Science in Computer Science

**Gpa:** GPA 3.89

**When:** Sep 2024 – Aug 2026

**Detail:** Advanced Computer Architecture, Distributed Systems, Advanced OS, Algorithms.

### PES University, Bengaluru — B.Tech in Electronics & Communication

**Gpa:** CGPA 9.01

**When:** Aug 2018 – Aug 2022

**Detail:** Control System Theory, Digital Communication, Robotics; TA for [UE19EC339](https://github.com/pronei/UE19EC339-Robotics).

## Experience

### Graduate Teaching Assistant

**Org:** University of California, Santa Cruz

**When:** Jan 2025 – Jun 2026

- Mentored student teams in CSE 115A/B/C on software projects sponsored by companies such as Nutanix and Keysight Technologies — requirements analysis, high-level system design, sprint planning.

### Software Engineer I (previously Intern)

**Org:** MakeMyTrip & Goibibo (NASDAQ: MMYT)

**When:** Jan 2022 – Jun 2024

- Part of India's largest online travel agency, overseeing A/B infrastructure and the discounting and persuasion engines.
- Designed a highly concurrent multi-org ConfigKey store for the A/B platform with a three-tier cache (in-process Caffeine, Aerospike, MySQL), serving 1–2 ms p99 at about 350K requests/second on two small ECS Fargate tasks.
- Implemented a [rate limiter](https://github.com/pronei/nogo) with throttling rules customizable per campaign and priority, for notifications across SMS, WhatsApp and email (roughly 10 million sent per day).
- Revamped loyalty programs ([MMTBLACK](https://tech.makemytrip.com/introducing-the-all-new-mmtblack-indias-ultimate-travel-loyalty-program-that-keeps-on-giving-83a20ebee850), [GoTribe](https://www.goibibo.com/loyalty/), [myPartner Hero](https://mypartner.makemytrip.com/agent/loyalty/hero/)) with configurable per-user aggregations, so newer programs can target any type of customer.
- Fixed widespread fraud in Refer&Earn (up to $50K) by constraining mobile numbers in the sign-up flow.
- Supported the legacy route-planning service before it was enhanced for [How2Go](https://www.makemytrip.com/how2go).

### Research Intern

**Org:** ARTPARK @ Indian Institute of Science

**When:** Jun 2021 – Dec 2021

- Built a log aggregator on Elastic alerting warehouse robot operators to environmental anomalies.
- Designed a ROS2 safety node integrated with warehouse cameras to stop robots on human proximity.

## Projects

### faults-lab (atropos · zeus-go · manteion)

**Stack:** Go, OpenTelemetry, gRPC, Kubernetes, k6, Vegeta

**Line:** Fault-injection research platform — an SDK that injects faults at service boundaries and freezes services into cached-response replay (cache-box) to isolate each one's contribution to tail latency under load.

### global upgrade safety & MSS

**Stack:** Go, OpenAPI, Protobuf

**Line:** Static analysis deciding whether simultaneous schema changes across a microservice mesh can co-deploy safely; computes the maximal safe subset in linear time (MAX-TRUE Horn-SAT).

### slug mcp

**Stack:** Rust, rmcp, Moka

**Line:** MCP server exposing UCSC campus services and Santa Cruz environmental telemetry as LLM tool calls.

### grepthink 2.0

**Stack:** React, TypeScript, FastAPI, PostgreSQL (Supabase)

**Line:** Team-project platform for UCSC's CSE 115 series, since adopted by Istinye University; as primary developer (100 merged PRs), re-modeled roles per class across institutions, cut the entry bundle 57% (416 to 179 kB) and removed up to 40% of database round trips on hot routes.

### zeroshot (open source)

**Stack:** Rust, TypeScript

**Line:** Added per-node harness and provider lanes to the multi-agent runtime ([PR #1197](https://github.com/the-open-engine/zeroshot/pull/1197)) — one agent graph can build with Codex while Claude and OpenRouter models review concurrently.

## Skills

- **languages:** Go, Rust, Java, Python, TypeScript, C/C++, SQL, JavaScript, Shell
- **frameworks:** OpenTelemetry, gRPC, Vert.x, Spring, Gin, FastAPI, React, k6, Vegeta
- **ai engineering:** MCP servers, LLM tool calling, multi-agent orchestration, Claude Code, Codex, OpenRouter
- **devops:** Docker, Kubernetes, Jaeger, Prometheus, Grafana, Jenkins, AWS (ECS Fargate, SQS), Git
- **data & queues:** MongoDB, MySQL, PostgreSQL, Aerospike, Redis, Kafka, RabbitMQ
- **expertise:** distributed systems, fault injection, tracing & observability, SDK design, scalable web services
