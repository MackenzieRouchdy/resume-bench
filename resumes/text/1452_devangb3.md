# Devang Borkar

Davis, CA

## Skills

- **Languages:** Python, C#, Java, TypeScript/JavaScript, SQL, Go, C++
- **AI/ML:** LLMs, Multi-agent systems, LoRA fine-tuning, Prompt engineering, ReACT agents, tool-calling, RAG, embeddings, Harness Engineering, Synthetic Data Generation, Agentic Memory, FAISS
- **Frameworks:** PyTorch, HuggingFace Transformers, FastAPI, LangChain, React, MongoDB, Redis
- **Cloud/APIs:** CI/CD Pipelines, GCP, AWS, Docker, OpenAI/Anthropic/ Gemini APIs, OpenRouter
- **Coding Agents:** Claude Code, Codex CLI, Cursor IDE, OpenCode, Github Copilot

## Education

### University of California, Davis — Masters of Science in Computer Science (Sept 2024 - Aug 2026)

**Gpa:** GPA: 3.91/4.0

**Coursework:** Distributed Databases, Machine Learning, Data Structures and Algorithms, Vision Language Models

### Pune University, India — Bachelor of Engineering in Computer Engineering | Honors Track in AI/ML (Aug 2019 - June 2023)

**Gpa:** GPA: 4.0/4.0

## Experience

### Software Engineer — PilotCrew AI (Oct 2025 -- Present)

Davis, CA

- Developed end-to-end AI evaluation infrastructure for agentic systems, using Python APIs, MongoDB persistence, containerized execution, and observability for model-quality measurement.
- Built an automated prompt optimization pipeline that analyzes agentic traces and iteratively improve prompts, achieving a 6.63% performance lift for conversational agents on MultiChallenge benchmark.
- Engineered agent harnesses for execution, tool-use tracing, hidden-state management, deterministic grading, and failure analysis across coding, interactive tool-calling and deep research workflows.

- Agentic Eval Platform, https://pilotcrew.ai/autoeval/agentic-eval/about, Built an evaluation platform for testing and improving LLM and agent reliability across structured tasks, coding agents, RAG workflows, tool use, and iterative prompt-optimization loops., Python, MongoDB, LLM Evaluations, Prompt Optimization, OpenRouter, Observability, Built repeatable evaluation infrastructure with structured run tracking, artifact export, failure-mode reporting, and observability views for comparing prompt and system changes., Added runners for coding, RAG, interactive tool-use, deep-research, conversational, and goal-state evaluation workflows., Implemented usage and cost tracking plus regression guards such as prompt-acceptance gates, oracle gates, and gate-skip diagnostics.

### Software Engineer Intern — LearnHaus AI (Jun -- Aug 2025)

Sacramento, CA

- Built and deployed a full-stack multimodal coaching application in React and Python that orchestrated video, audio, transcript, and multi-provider model analysis through asynchronous workflows.
- Developed an LLM-as-Judge workflow for cross-provider response evaluation and deployed the services on GCP Cloud Run.

- Emotion-Aware Feedback System for Public Speaking, https://multimodal-svc-frontend-277660335430.us-central1.run.app/, Built a multimodal service that processes video, audio, and transcripts to deliver presentation coaching, emotional analysis, and structured feedback for public speaking improvement., Python, Hume AI, Multimodal AI, Async Processing, Data Visualization, Engineered a pipeline for processing video, audio, and text signals into coaching-oriented feedback., Integrated Hume AI for emotional analysis and built a visualization layer for actionable presentation insights., Designed LLM-judge style quality control so one model could evaluate another model's responses.

### Software Engineer — Hexaview Technologies (Aug 2022 -- Sept 2024)

Pune, India

- Shipped 30 production features for a Fortune 500 wealth-management platform, building C#/.NET and SQL services in a 30+ person cross-functional Agile team.
- Optimized a legacy backend serving 1M+ monthly requests and redesigned 50+ REST APIs to simplify contracts, service boundaries, and maintenance.

## Projects

### Process Reward Model for Compute-Constrained Reasoning

https://github.com/devangb3/Process-Reward-Models

**Url label:** GitHub

**Context:** Graduate Research

- Fine-tuned Qwen3-8B with LoRA on 563,181 labeled PRM800K steps, achieving 94.54% step-verification accuracy.
- At N=5, PRM-guided selection achieved 60.0% GSM8K accuracy vs. 50.8% self-consistency and matched N=64 self-consistency with 12.8x fewer generations.

### ResShare: Decentralized File Sharing Platform

https://github.com/ResilientApp/ResShareDeployable

**Url label:** GitHub

**Context:** Apache Foundation - ResilientDB

- Built a full-stack file-sharing platform using Flask and React, implementing REST APIs for user authentication, access control, file upload/download, folder hierarchy management and sharing workflows.
- Added a document indexing and RAG pipeline for files using text extraction, semantic chunking, embeddings, FAISS search, source-attributed responses, and per-user retrieval isolation.

### CausalFlow: Agentic Trace Debugging Framework

https://github.com/devangb3/CausalFlow

**Url label:** GitHub

**Context:** NeurIPS '26 submission

- Built a Python framework for causal attribution in multi-step LLM agent traces, identifying failure-inducing reasoning/tool steps and generating localized repair pairs that are useful as DPO post-training data.
- Evaluated across 3,000+ math, code generation, web QA, and medical browsing tasks; repaired 42.7% of failed agent outputs and improved post-repair accuracy by a median +16.9 % over baseline.
