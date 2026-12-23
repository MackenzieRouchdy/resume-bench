# Surya Atmuri

New York, NY | [surya.theuntab.com](https://surya.theuntab.com) | [linkedin.com/in/surya-atmuri](https://www.linkedin.com/in/surya-atmuri/) | [github.com/suryaatm21](https://github.com/suryaatm21) | US Citizen

## Education

### Georgia Institute of Technology - College of Computing — Bachelor's of Science in Computer Science (Faculty Honors), GPA: 3.8/4.0 (May 2027)

Atlanta, GA

- Coursework: Object Oriented Programming (OOP), Data Structures, Discrete Math, Design & Analysis of Algorithms, Computer Organization & Programming, Objects & Design, Database Systems, Artificial Intelligence, Machine Learning

## Professional Experience

### Microsoft – Core AI: Microsoft Foundry Team — Applied AI/ML Engineer Intern (Sep 2026 – Present)

Redmond, WA

- Supporting Core AI: Microsoft Foundry Team, enterprise platform for model serving and agent development on Azure
- First project: an Nx remote cache keying build artifacts by content hash, cutting org-wide recompute cost and latency

### NVIDIA — Security Software Engineer Intern (May 2026 – Aug 2026)

Santa Clara, CA

- Deployed an agent with NeMo Agent Toolkit and LangGraph whose supervisor routes specialists over docs, threads, and APIs, then a synthesizer reconciles that evidence into cited resolutions for a 3,775-member support channel
- Supported the FAQ specialist with a pipeline that rebuilds the corpus on doc drift and publishes each version as an API-pinned JFrog digest, retrieving with a 2:1 Nemotron-to-BM25 hybrid at 0.81 relevance set satisfaction@5
- Served the copilot API with a shared append-only Postgres event log behind queued Slack ingestion, using partial unique claim indexes, bounded retries, and a dead-letter path to scale to concurrent workers

### Georgia Tech Research Institute — Undergraduate Researcher (Jan 2025 – May 2026)

Atlanta, GA

- Extended LLM-Guided Evolution, a genetic programming architecture search that segments a reference PyTorch network into independently mutable blocks, then evolves variants over generations of LLM-driven crossover and mutation scored on accuracy against parameter count, discovering Pareto-optimal solutions for point cloud classification
- Ablated combinations of 4 retrieval backends (FAISS vector, PageIndex hierarchical, BM25 knowledge graph, run history) behind a shared interface, replaying a curated dataset of historical mutation prompts on a SLURM driver so paired tests identify the configuration best trading goodput and Pareto hypervolume against context cost
- Traced stalled throughput to static batching and KV cache fragmentation, both sizing work to the longest sequence in a batch, moving serving to vLLM for 3.6x throughput at above 95% cache use, then cutting generation from 700s to under 300s with speculative decoding against a 1B draft model, constrained to a JSON schema to keep mutations parseable

### Todd Agriscience — Software Engineer Intern (Jun 2025 – Sep 2025)

Los Angeles, CA

- Built a locale-aware auth layer in Next.js edge middleware by chaining i18n and stateless session checks, resolving Google OAuth and email sign-ins against a DynamoDB store to stamp tenant/role claims, securing 20 client dashboards
- Designed an S3-triggered ML pipeline that ingests raw soil uploads, orchestrates Lambda-hosted scikit-learn scoring in Step Functions with idempotent execution, and returns reviewed recommendations

### Acrotech Biopharma Inc. — Software Engineering Intern (Jun 2024 – Aug 2024)

East Windsor, NJ

- Built a SharePoint based intranet platform leveraging SPFx, TypeScript, Webpack, and Gulp driving employee engagement with upwards of 1,100 total visits and 217 visits in the final 30 days of term
- Configured CRUD workflows using Power Automate and JavaScript, improving backend synchronization efficiency and reducing manual input errors, contributing to a seamless experience for 17 unique users over 2 months
- Analyzed data queries using SQL in PowerBI's SQL Server and Excel's command line to model commercial patterns of 400+ health care professionals and compare tele-sales call activity to determine sales impact in weekly reports

## Projects

### CloudScribe AI | TypeScript, Next.js, Google Cloud Platform, Docker (Sep 2025 – Present)

- Deployed an event-driven GCP pipeline that turns lecture recordings into timestamped transcripts, using Pub/Sub-triggered Cloud Run FFmpeg workers, async Speech-to-Text, and transactional Firestore job state for retry-safe execution
- Designed a time-aligned study layer joining transcripts with OCR and Gemini descriptions of on-screen visuals to generate notes, index them for semantic search, and answer questions with timestamp citations

### [Telegram Job Tracker](https://github.com/suryaatm21/job-tracker) | Python, GitHub Actions, GitHub Contents API, Telegram API (Aug 2025 – Sep 2025)

- Shipped a job tracking notification service that monitors multiple listing sources, dedupes roles across them with TTL caching, and batches Telegram alerts to 350+ users with under 1% failure and sub-15s latency

### [Spotify Playlist Optimizer](https://github.com/suryaatm21/spotify-optimizer) | REST APIs, FastAPI, PostgreSQL, scikit-learn (Oct 2024 – Aug 2025)

- Designed a FastAPI backend with PostgreSQL and Spotify OAuth, batch processing tracks with average latency under 200ms, and integrated ReccoBeats API to fetch 95%+ of audio features with data imputation fallback
- Applied K-Means and DBSCAN clustering with PCA visualizations on audio features to reveal playlist-level patterns, enabling organization and filtering via CRUD operations through the Spotify Web API

### [Spoiler Alert - Web Development GT](https://github.com/suryaatm21/spoiler_alert) | JavaScript, Flask, React, SQLite (Sep 2024 – Dec 2024)

- Led frontend scrum development of the Fridge dashboard using React, Flask, and Gemini API to automate expiry and category inputs, reducing manual entry steps by 40% and cutting input time from 30s to under 10s per item

## Technical Skills

- **Languages**: Python, C, C++, Java, Bash, SQL
**AI/ML**: PyTorch, TensorFlow, Sklearn, LLMs, RAG, Fine tuning (LoRA, QLoRA), Quantization, Distillation
**Systems & Infra**: Distributed systems, concurrency, cloud (GCP, AWS), Docker, Kubernetes, CI/CD, Linux, Datadog
