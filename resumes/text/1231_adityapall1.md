# Aditya Pall

[linkedin.com/in/adityapall](https://linkedin.com/in/adityapall) | [github.com/adityapall1](https://github.com/adityapall1) | [adityapall.me](https://adityapall.me) | St. Louis, MO | US Permanent Resident

## Education

### University of Wisconsin–Madison — B.S. in Computer Science & Data Science GPA: 3.95/4.0 (Expected May 2028)

Madison, WI

- **Relevant Coursework:** Data Structures & Algorithms, Programming I–III, Machine Organization & Programming (C), Computer Architecture (RISC-V Assembly), Linear Algebra, Discrete Mathematics, Data Science Modeling, Intro to Computer Engineering

## Technical Skills

- **Languages**: Python, Java, JavaScript/TypeScript, SQL (T-SQL), Go, C/C++, Swift, C#, RISC-V Assembly, Visual Basic, HTML/CSS
**Frameworks & Libraries**: FastAPI, Spring Boot, React, Next.js, Vue.js, SwiftUI, Electron, JavaFX, Tailwind CSS, Pydantic, Strands Agents SDK, Vercel AI SDK, NumPy, scikit-learn
**Data & Infrastructure**: PostgreSQL (pgvector), SQLite, MongoDB, Supabase, Redis/Valkey, LanceDB, FAISS, Docker, Kubernetes, AWS (ECS Fargate, RDS, ALB, Secrets Manager, CloudWatch), Akamai Cloud (LKE), Vercel, GitHub Actions, Git
**Concepts**: REST APIs, Model Context Protocol (MCP), CI/CD, hybrid semantic search / RAG, OAuth & JWT auth, agentic AI systems, Machine Learning, Linux/Bash, OOP, testing & debugging

## Professional Experience

### ZenZiee Corp — Software Engineer / iOS App Intern (May 2026 – Aug 2026)

Remote

- Led frontend feature development in **SwiftUI** for an **NSF-funded** mobile app (NSF iCAP program) aimed at reducing anxiety and strengthening friendships among teens, driving architecture decisions and code review across the iOS team
- Hardened the image-generation routes of the **Go** API on **ECS Fargate**, porting two Python subprocess calls natively into Go and replacing a shared fixed output file that let concurrent requests overwrite each other's images
- Cut the in-memory copies of each generated image (about 10 per request on the Stability path and 17 on DeepAI) by streaming provider responses into a single bounded buffer with io.LimitReader, removing the subprocess, disk, and redundant base64 round trips
- Integrated **AWS Secrets Manager** with the backend's ECS task definitions so secrets are injected into containers at launch
- Built mood-driven UI features, including dynamic profile avatars that reflect a user's selected mood and a multi-option style-selection flow, using asset catalogs, layered ZStack layouts, and gradient overlays
- Translated cross-functional product and business requirements into concrete SwiftUI implementations in coordination with the backend and AWS engineering teams
- Refactored and optimized existing frontend code structures, automating recurring processes to reduce engineering overhead
- Reduced **AWS** costs through frontend architecture decisions such as request batching, client-side caching, and lowering redundant API call volume
- Managed a feature-branch **Git** workflow across the team in Xcode and GitHub, handling branch isolation, code review, .gitignore hygiene, and clean commit history
- Aligned iOS work with backend, infrastructure, and product priorities in weekly cross-team coordination meetings

### Keystone Technologies — Data & Software Intern (May 2024 – Aug 2024)

St. Louis, MO

- Directed a team of 3 interns building and tuning synthetic data generation pipelines over large relational datasets
- Boosted query performance ~30% on 1M+ row datasets through **T-SQL** query and index optimization alongside **Quicksort** and **Merge Sort** benchmarks in **Visual Basic**
- Designed and tuned T-SQL queries, sorting routines, and indexing strategies to speed up analytical workloads
- Delegated tasks, reviewed intern code, and tracked progress to keep the team aligned on deliverables
- Documented pipeline logic and benchmarked performance improvements for handoff to full-time engineers

### High School Tutors — Math & Computer Science Tutor (July 2024 – Present)

Hybrid

- Deliver one-on-one and small-group tutoring in mathematics and computer science using custom lesson plans tailored to each student
- Break down algorithms, data structures, and math concepts for students at varying skill levels, often under time pressure
- Track individual student progress across sessions and adjust curricula to target weak areas

## Projects

### Recall | FastAPI, PostgreSQL/pgvector, AWS, Next.js, MCP, Docker — [tryrecall.net](https://tryrecall.net)

- Developed a multi-user personal knowledge base that serves saved notes to apps and AI agents, with hybrid retrieval fusing **pgvector** semantic search and Postgres full-text search via **Reciprocal Rank Fusion**
- Exposed one shared core through three surfaces: a REST API, a Streamable HTTP **Model Context Protocol** server for LLM agents (Claude Desktop, Cursor), and a Typer CLI, with the MCP and CLI paths authenticated by SHA-256-hashed personal access tokens
- Implemented multi-user authentication with Auth.js (GitHub and Google OAuth) and **EdDSA-signed JWTs**, enforcing per-user data isolation at the API layer
- Designed and deployed production **AWS** infrastructure spanning a custom VPC, ECS Fargate on ARM64/Graviton, RDS Postgres, an ALB with HTTPS via ACM, Secrets Manager, and CloudWatch
- Automated deployments with **GitHub Actions**, building ARM64 **Docker** images and rolling out SHA-pinned ECS task definitions through OIDC federation, removing long-lived cloud credentials from CI
- Cut ~$35/month in cloud spend through NAT-free networking and a self-hosted Valkey sidecar in place of managed ElastiCache
- Built the async backend on FastAPI with async SQLAlchemy and asyncpg, generating embeddings with Voyage AI and chunking notes for granular parent-note retrieval
- Shipped a Next.js frontend on Vercel with a public landing page at tryrecall.net

### Leash | Python, FastAPI, MCP, Strands Agents SDK, Kubernetes — [github.com/adityapall1/leash](https://github.com/adityapall1/leash)

- Created **Leash** with a team of 3 at Hack Midwest 2026, a payment-control layer that sits between AI shopping agents and a user's money and checks every purchase against a human-approved spending mandate before it goes through
- Owned the **Model Context Protocol** server that lets any agent plug into Leash, built on the official MCP Python SDK over stateless Streamable HTTP with the agent's bearer token forwarded to the backend unchanged
- Exposed four tools (propose_mandate, list_mandates, request_payment, check_status) as thin wrappers over single API routes, and left out any tool that could approve a purchase, raise a limit, or flip the kill switch so a hijacked agent can't grant itself permission
- Returned backend failures as structured error results instead of exceptions and kept every money argument in integer cents, so agents always get a response they can act on
- Contributed to the **FastAPI** backend behind the MCP tools, where each payment request is checked against its mandate by deterministic code with no LLM in the authorization path
- Helped deploy the services to **Kubernetes** on Akamai Cloud (LKE) alongside the team's infrastructure lead

### Quantitative Backtesting Engine — NBA Betting Strategies | Python, NumPy, SQLite

- Built an event-driven backtesting engine from scratch (no frameworks) to evaluate NBA spread, total, and moneyline strategies across 24,440 games and 19 seasons of historical odds (2008–2026), mirroring a systematic quant research pipeline with point-in-time data, out-of-sample validation, and probability-calibrated signals
- Stored 19 seasons of odds and results (137K odds snapshots, 513K player-game rows) in an append-only **SQLite** database read through exactly two functions, so no query can see a line or score from after the decision
- Engineered a **point-in-time** data store serving every price through a single as-of query over append-only snapshots, enforcing lookahead-bias prevention structurally by placing final scores behind a settlement-only interface the bet-decision code cannot reach
- Implemented **logistic-regression** (win probability) and **ridge-regression** (point margin and game total) models by hand in NumPy, converting point forecasts into cover and over probabilities through a hand-rolled normal CDF, and evaluated on **Brier score** and reliability curves rather than raw accuracy, since downstream bet sizing depends on calibrated probabilities
- Wrote a **devigging** module that strips sportsbook margin from both sides of a market to recover implied fair probability (analogous to removing the bid-ask spread for fair mid-price), placing bets only where model edge cleared a noise threshold
- Validated with expanding-window **walk-forward** across 17 test seasons, retraining at each step and refitting the edge threshold on prior seasons only, then touching the final holdout once after locking all parameters for a genuine out-of-sample record
- Reported a **falsifiable negative result**: on the single-shot holdout season both markets returned negative ROI with 90% bootstrap intervals entirely below zero (-5.64% on 923 spread bets, -8.61% on 954 totals), evidence that the NBA closing line is efficient against public box-score information
- Benchmarked the model **head-to-head against the closing line** on RMSE and log loss, then regressed realized outcomes on both forecasts with standard errors from **Newton's method**, isolating how much information the model added on top of the market price
- Bounded the value of information the model could never actually have by building a deliberately-lookahead **oracle feature**, establishing that perfect foreknowledge of nightly player availability would still fall 0.08 points short of the 0.74 needed to break even
- Built a full metrics suite by hand (ROI vs. break-even, closing line value, a Sharpe-like ratio, max drawdown, and **bootstrap confidence intervals**) plus a data-integrity guard layer (duplicate detection, snapshot checks, per-season sanity bounds) that surfaced a corrupted final score in the source feed
- Derived player-availability features from 513K player-game rows ingested from the NBA stats API, replacing a per-game scan with a **binary-search as-of lookup** that cut feature construction from 328s to 2.2s per season (150×)
- Vectorized a **bootstrap resampler** from 3.4 minutes to 9 seconds (23×) by recognizing both statistics as ratios of per-bet sums and drawing 10,000 resample indices in blocked NumPy passes, cutting full-run time from 7 minutes to 2
- Added capped **fractional Kelly** position sizing alongside flat staking, graded against the same trained model each season so sizing rules are compared on identical signals rather than across separate runs
- Extended the engine to live forward **paper trading** through the identical decision path as the backtest, writing live bookmaker prices into the same point-in-time store and asserting in tests that both paths produce identical ledgers
- Wrote an end-to-end **test suite over a synthetic fixture** with known team strengths, asserting as-of queries, devigging, settlement, Kelly caps, and a sign-convention check requiring the fixture's near-oracle line to beat the model
- Cross-checked the hand-written logistic regression against scikit-learn (mean absolute probability difference 0.0012, correlation 1.0000) and skipped Platt scaling after reliability curves showed no material miscalibration
- Tested the market itself for exploitable structural bias with no model involved, measuring **favorite-longshot bias** across underdog buckets with bootstrap intervals and finding it monotone in the textbook direction but consistently smaller than the sportsbook's commission

### BW Client Tracker | Next.js, TypeScript, Tailwind CSS, Zod, Vitest, SheetJS — Independent build

- Built a client staffing and hours tracker at the request of a team at Barry-Wehmiller Design Group (independent build, not an official BW product) to replace a spreadsheet workflow for spreading each client's monthly hour pool across engineers
- Derived every total (unassigned hours, per-person load, and over-cap flags) from the assignment records instead of storing them, so none of the numbers can drift out of sync after an edit
- Routed every read and write through a single data module with **Zod** validation, so the in-memory fixture store can be swapped for Supabase route handlers without changing a call site
- Encoded ownership and admin rules as pure permission functions tested with **Vitest**, and added Excel and CSV export through SheetJS

### Resume Tailoring Pipeline | Python, FastAPI, Pydantic, LaTeX, Gemini, Claude

- Built a local **FastAPI** app that tailors a one-page LaTeX resume to a job posting by selecting from a tagged YAML bullet bank, with **Pydantic** validating every selected bullet ID so the models can reword bullets but never invent them
- Chained a **multi-model pipeline** in which Gemini drafts the selection, a Groq-hosted model judges it against the posting, and Claude makes the final edit
- Added cover letter generation with a Python lint pass that catches banned phrasing and punctuation before the letter compiles

### AI File Explorer (Echo) | Electron, React, JavaScript, LanceDB, FlexSearch — [echoforfiles.com](https://echoforfiles.com)

- Built a desktop file explorer with **LLM-assisted** search and navigation backed by local vector databases, keeping all indexing on-device
- Implemented hybrid semantic + keyword search combining FlexSearch lexical indexing with LanceDB vector retrieval, using **BAAI/bge-base-en-v1.5** embeddings to disambiguate similar file and folder names
- Engineered a file-statistics dashboard with modern UI components that surfaces real-time analytics during file management
- Designed a modular architecture separating the UI, search indexing, and embedding pipelines for maintainability
- Streamlined UX flows to reduce clicks for common file operations

### Grocery Product-Matching Pipeline | Python, FAISS, TF-IDF, RRF, LLM adjudication

- Built a five-stage entity-matching pipeline (normalization, category blocking, hybrid candidate generation, deterministic scoring, LLM adjudication) to correlate products across two large, misaligned datasets
- Combined **FAISS** vector similarity with TF-IDF lexical scoring via **Reciprocal Rank Fusion** and BAAI/bge-small-en-v1.5 embeddings to generate high-recall candidates
- Applied deterministic weighted scoring with auto-accept, auto-reject, and gray-band triage to minimize manual review
- Adjudicated ambiguous matches with an LLM, producing **12,721 matches** for ~$0.41 in total compute

### Local Loop | React, JavaScript, Google Maps API, Tailwind CSS, Netlify

- Built a map-based campus community platform for UW–Madison with an interactive **Google Maps** interface for discovering and reporting campus activity
- Implemented quick post creation, filtered study-spot discovery, and real-time issue reporting
- Styled a responsive interface with Tailwind CSS and deployed the app on Netlify
- Presented the project to a panel of judges at the MadCoders end-of-year symposium

### European Rail Navigator | Java, Dijkstra's Algorithm, JavaFX — Academic (CS400)

- Built a European rail routing application that computes shortest paths with **Dijkstra's algorithm** over a graph backed by a custom hash-table map
- Implemented the backing data structures (DijkstraGraph and HashtableMap) from scratch and integrated them behind a JavaFX interface
- Deployed the finished application to the CS department web server
- Performed peer code review and wrote unit tests for teammates' components

## Leadership & Involvement

### MadCoders Executive Board — UW–Madison — Secretary (2026 – 2027)

Madison, WI

- Elected to the executive board of MadCoders, a ~150-member competitive coding organization at UW–Madison
- Own recordkeeping, internal communications, and member newsletters for the organization
- Coordinate event logistics and venue booking across regular meetings and events
- Set up and manage QR-code-based attendance tracking for events
- Presented Local Loop to a panel of judges at the club's end-of-year symposium as a general member

### Oct 2026 — 3rd Place, Corporate & Collegiate Division (Hack Midwest 2026)

Kansas City, MO

- Built Leash, a payment-control layer for AI shopping agents, with a team of 3 in 24 hours, owning the MCP server and helping with the Kubernetes deployment and FastAPI backend

### Claude Builder Club Hackathon — Participant (2026)

UW–Madison

- Designed "First Move," a campus connection tool, during a Builder Club hackathon
- Scoped, prototyped, and pitched the concept within the event timeframe

## Awards, Honors & Certifications

- **3rd Place, Hack Midwest 2026 (Kansas City)**, Corporate & Collegiate Division: built Leash, a payment-control layer for AI shopping agents, with a team of 3 in 24 hours
**Dean's List**, University of Wisconsin–Madison (Fall 2025, Spring 2026)
**Marjorie E. Chapman Memorial Scholarship**: awarded for academic achievement
**AP Scholar with Distinction**: sustained high performance across multiple AP examinations
**Model Context Protocol: Advanced Topics**, Anthropic (2026)
