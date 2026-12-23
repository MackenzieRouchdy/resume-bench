# Veer Mickey Shah

Dallas, TX | U.S. Citizen | [veermshah.com](https://www.veermshah.com) | [linkedin.com/in/veermickeyshah](https://linkedin.com/in/veermickeyshah) | [github.com/veermshah](https://github.com/veermshah)

## Education

### M.S. in Computer Science, Intelligent Systems — University of Texas at Dallas (Aug 2026 – May 2027)

GPA: 4.00

- **Coursework:** Machine Learning, Deep Learning, Artificial Intelligence, Database Design, Compiler Construction

### B.S. in Computer Science — University of Texas at Dallas (Aug 2023 – May 2026)

GPA: 3.89

- **Honors:** CS Honors, National Merit Finalist Scholarship, Magna Cum Laude. **Coursework:** Data Structures and Algorithms, Statistics/Probability, Linear Algebra, Operating Systems, Computer Architecture, Software Engineering

## Experience

### Software Engineering Intern — Capital One (Jun 2026 – Aug 2026)

Plano, TX

- Engineered a network-automation platform on **AWS ECS Fargate** running **Ansible** playbooks on **3,400+ devices** across 50+ sites to detect config drift: a **Python/Flask** service and **SQS** worker on **DynamoDB**, deployed to 2 regions via **CDK**.
- Built a **distributed scheduler** using **DynamoDB conditional writes** as an atomic lock, preventing duplicate playbook runs across concurrent workers in both regions, and added runtime versioning serving **127 playbooks** on demand from **Artifactory**.
- Led the **multi-region production launch**, implementing **KMS CMK encryption**, **DynamoDB global tables**, cross-region replication, and **least-privilege IAM**, while hardening endpoints against **SSRF**, path traversal, and log injection.
- Delivered observability and compliance hardening with structured **CloudWatch** logging using per-run correlation IDs, an immutable audit trail, point-in-time recovery, and an **SQS dead-letter queue**; contributed to a **280+ test suite**.

### Software Engineering Intern — Fidelity Investments (Jun 2025 – Dec 2025)

Westlake, TX

- Built a hybrid **semantic-lexical information retrieval** system using **AWS OpenSearch Serverless**, GPT-4o, FAISS, HNSW, and a Hugging Face reranker, boosting design speed for 500+ internal developers by 60%.
- Developed **3 AWS Lambda functions** in **Python**, automating data **ETL from RDS to S3** with complex **PostgreSQL** queries, embeddings with OpenAI, and hybrid search scoring, reducing manual search time by 80%.
- **Automated AWS infrastructure** with **CloudFormation** and **Jenkins**, cutting deployment from days to under 1 hour.

### Director — Richardson, TX (Dec 2025 – Dec 2026)

HackUTD, Association for Computing Machinery

- Led a **45-member team** running HackUTD, a top US student hackathon: **1,200+ hackers**, **15+ sponsors**, **50K+ prizes**.
- Won **10 hackathons** ([devpost.com/veermickey](https://devpost.com/veermickey)), including HackTX, PennApps, TAMUhack, HackSMU, HackUTA, HackFin, HackUPC, and RowdyHacks, shipping robotics, AI, and blockchain projects at weekend hackathons.

## Projects

### Lumvar: Programming Language for LLM Agents | Rust, Compilers, Static Analysis, MCP, vLLM

- Built a **compiler in Rust** (16K lines, 7 crates) for a language where LLM contexts are **linear types**, so KV-cache leaks, use-after-free, and ambiguous context edits become compile errors.
- Implemented **information-flow analysis** that labels every value trusted/untrusted and public/secret, rejecting any program where tool output could steer a privileged action or leak a secret, so **prompt injection** is caught before it runs.
- Wrote an **abstract interpreter** that proves upper bounds on peak **KV-cache** bytes and prefill/decode tokens at compile time; runs on Claude, OpenAI, **vLLM**, SGLang, and llama.cpp, with an **MCP server** and npm/PyPI releases.

### Cambrian: Self-Evolving DeFi Agent Swarm | Go, PostgreSQL, Redis, Solana, LLMs, Docker

- Built a **27K-line Go** swarm where each trading agent is a genome (strategy, chain, LLM prompt, model) run by concurrent monitor and **LLM strategist** loops on Solana and Base testnets, with **Thompson sampling** choosing which agents reproduce.
- Designed an epoch orchestrator that settles each agent's P&L net of its own LLM and RPC costs, kills losers, and breeds winners through **mutation and crossover**, screening offspring with an LLM quality check, adversarial bull/bear review, and a **backtest**.
- Runs on **PostgreSQL**, **Redis pub/sub**, a REST/WebSocket API, **AES-256-GCM** key encryption, and transaction allowlists.

### kaggle-agent: Autonomous ML Research Agent | Python, LightGBM, XGBoost, CatBoost, Optuna, PyTorch, SQLite

- Built an agent that downloads a **Kaggle** competition, profiles the data, picks a validation scheme, and has LLM or heuristic research agents propose experiments: **Optuna** tuning, feature engineering, and nested-CV **ensembles**.
- Designed a crash-safe **SQLite** experiment queue and scheduler daemon running 1 GPU and N CPU workers that resume from per-fold checkpoints, choosing each next experiment by **UCB** over improvement rate minus compute cost.
- Prevents **data leakage** with hashed frozen folds, out-of-fold target encoding, and a hidden holdout; submits only on approval.

## Technical Skills

- **Languages**: Python, Java, Go, TypeScript, JavaScript, C++, Rust, Swift, SQL
**Cloud & Infrastructure**: AWS (Lambda, ECS Fargate, DynamoDB, S3, RDS, SQS, EventBridge, API Gateway, OpenSearch, CDK, CloudFormation, KMS, IAM, CloudWatch), Docker, Jenkins, GitHub Actions, CI/CD, Ansible, Git, Linux
**Backend & Data**: PostgreSQL, Redis, Flask, FastAPI, Node.js, REST, WebSockets, MCP, Distributed Systems
**Web & Mobile**: React, Next.js, React Native, Expo, SwiftUI
**AI/ML**: PyTorch, Scikit-learn, Pandas, NumPy, Hugging Face, LLM Agents, RAG, FAISS, Vector Search, Fine-Tuning
**Certifications**: AWS Certified Cloud Practitioner; Stanford Advanced Learning Algorithms & Unsupervised Learning
