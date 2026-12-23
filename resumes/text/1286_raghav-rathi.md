# Raghav Rathi

[LinkedIn](https://linkedin.com/in/raghav-rathi-463812173) | [GitHub](https://github.com/raghav-rathi)

## Professional Summary

I have experience shipping production AI and trading systems for 3+ years, from a blockchain AI startup to a university research lab. Day to day I lead the UF model stack as Machine Learning Engineer II: a research agent over 10,000+ technical documents, GPU inference, hybrid search, and evaluation that has to be right before a breeder acts on it. Before that I was CTO at Cult.trade, where I shipped the reputation engine and live WebSocket trading UI that now serve 40K+ users, ranked over 50,000 traders, and helped secure $300K.

## Education

### University of Florida (May 2023 - May 2025)

Master's, Computer Science

- Courses: Computer Networks, Software Engineering, Advanced Data Structures, Distributed Operating System Principles, Mathematics for Machine Learning

### Bennett University - Greater Noida, India (June 2018 - June 2022)

Bachelor's, Computer Science

- Courses: Operating Systems, Data Structures, Analysis Of Algorithms, Artificial Intelligence, Machine Learning, Networking, Databases

## Technical Skills

- **AI systems:** LLM evaluation, RAG, agent runtimes, tool calling, hybrid search, reranking, cross-encoders, GPU inference, vision pipelines, LangChain, Transformers
- **Languages:** Python, TypeScript, JavaScript, SQL, Solidity, HTML, CSS, R, Rust
- **Frameworks and data:** React.js, Next.js, Node.js, Django, Flask, WebSockets, Socket.io, REST APIs, PostgreSQL, DuckDB, TimescaleDB, MySQL, Snowflake, DialogFlow
- **Infrastructure:** AWS (Lambda, RDS, CloudWatch, CloudFormation, Serverless), Azure, Docker, Kubernetes, CI/CD, GitHub Actions, GCP, GPU and self-hosted inference

## Professional Experience

### IFAS, University of Florida — Machine Learning Engineer II (July 2025 - Present)

Gainesville, FL

- Lead applied AI engineering for the lab's model stack. Generation and field-image inference run on university GPUs; retrieval and reranking stay on lab hardware, where hybrid search with a local cross-encoder measured better. Moving generation off commercial APIs was projected to cut 5-year total cost of ownership by about 60% while keeping unpublished genotypes, rover frames, and harvest tables on institutional infrastructure.
- Architect and deploy a production research agent over 10,000+ technical documents (methods, field SOPs, internal reports) with a tool-calling runtime for multi-step queries against phenotype rows, weather days, and plant maps. Natural-language access returns a plant instance or fails closed. It does not invent a bush from a filename.
- Replaced about 20 colliding rule-based routers with one deterministic intent arbiter so a yield question cannot silently hit the weather tool or a genotype lookup. That removed a class of wrong-tool failures the model itself could not detect.
- Benchmark 14 LLMs across 26 task-specific evaluations and 5 capability dimensions; identified the top performer at 88% multi-tool orchestration and caught hallucination modes that fabricated plant IDs or swapped neighboring bushes before anything reached the Thursday phenotype file.
- Build and maintain a 24-case regression suite that gates every model, retrieval, and vision-pipeline change, including backend swaps of the local generator and the tiled berry detector, and mentor engineers on evaluation methodology.
- Harden the breeding data foundation by migrating 50,000+ records into DuckDB, auditing 1.4M+ cells with zero mismatches, and surfacing 2,000+ hidden ID conflicts (rover file labels, aliases, two planting years of the same genotype) before migration lock-in. Rows that cannot join a plant instance fail ingest.

### Zeno Labs (Cult.trade, Blockchain AI Startup) — Cofounder/CTO, Full-Stack (June 2023 - May 2025)

Remote

- Reputation Scoring Engine: Built an AI reputation-gated token launchpad on Cult.trade, deriving wallet reputation scores by engineering features from on-chain credit history and social signals; applied time-series analysis to rank over 50,000 traders and gate upcoming token participation, helping secure $300K in angel funding.
- Designed and implemented WebSocket driven live price tickers, trade activity streams, and instant reputation score updates; optimized React component re-render cycles and memoization strategies to maintain sub-100ms UI responsiveness under high frequency on-chain event throughput.
- Implemented an automated monitoring and alerting system for transactional trade data, proactively detecting ~95% of potential data integrity and performance issues before impacting production environments.
- Led frontend optimization across the platform. Code splitting, lazy loading, and state management refactoring, significantly reducing initial load times while sustaining ~$300K/month in trading volume via a 1% swap fee.
- Managed and optimized PostgreSQL infrastructure, improving query response times from ~2s to sub-second. Led migration of ~500 GB of historical trade data from on-premises Oracle to AWS RDS PostgreSQL with zero data loss.

### National Informatics Centre, New Delhi — SDE-1 (June 2022 - May 2023)

New Delhi, India

- NLP Voice System: Implemented multilingual voice control system for government portal using DialogFlow and GCP Speech APIs, enabling 10M+ farmers to navigate via voice commands with 95% entity recognition accuracy.
- Full-Stack Development: Built React.js frontend with Socket.io for real-time communication and Node.js backend for API integration, supporting 8 regional Indian languages and handling concurrent voice processing requests.

## Projects & Outside Experience

**Qwen3-TTS Integration, Hugging Face Transformers / Unsloth**

- Owned end-to-end Qwen3-TTS integration from architecture to release: modular multimodal and audio processing components with configurable model abstractions.
- Implemented speech tokenizers with dual-rate encoding, checkpoint conversion/porting, and unit/integration testing, collaborating with the Audio ML team.

**Optimized Transformer Self-Attention Mechanism for Long Sentence Translations**

- Implemented LSeQT5 model with dual-attention mechanism (Local + Transient Global) achieving 18% BERT F1 score improvement for sequences up to 512 tokens.
- Modified the standard Transformer architecture by introducing sparse attention patterns and adaptive context windows, reducing the quadratic complexity of self-attention while preserving long-range dependencies.
- Developed novel positional encoding scheme that better captures relative positions in long sequences, addressing the diminishing gradient problem in vanilla Transformers for translation tasks.

## Honors and Awards

- Helped build Cult Trade platform that now serves 40K daily active users and processes millions in trading volume
- Second Runner-Up in National Hackathon jointly organized by Manipal University and MHRD Rajasthan, Dec 2019
