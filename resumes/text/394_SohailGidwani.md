# Sohail Gidwani

**AI/ML Engineer & Full-Stack Developer**

[sohailgidwani15@gmail.com](mailto:sohailgidwani15@gmail.com) | <https://sohailgidwani.app> | Los Angeles, CA, US

- **GitHub**: [SohailGidwani](https://github.com/SohailGidwani)
- **LinkedIn**: [sohail-gidwani](https://linkedin.com/in/sohail-gidwani/)
- **ORCID**: [0009-0009-3348-3911](https://orcid.org/0009-0009-3348-3911)
- **Google Scholar**: [bb3RfPcAAAAJ](https://scholar.google.com/citations?user=bb3RfPcAAAAJ)

## Summary

AI/ML engineer and full-stack developer graduating with an M.S. in Computer Science from USC in May 2027. Builds production AI systems (RAG pipelines, multi-modal deep learning, LLM-powered applications) and pairs them with clean, user-facing frontends.

## Experience

### Student Worker - Research Assistant — Keck School of Medicine of USC (2025-10-01 – Present)

Multimodal deep learning for Alzheimer's disease classification and question answering using T1 MRI, DTI imaging, and clinical data; MEMOIR-VLM published in Frontiers in Computational Neuroscience.

- Architected multimodal pipeline (MEMOIR-VLM) across 2,363 ADNI subjects; 68.2% balanced accuracy on 3-class diagnosis, 91.3% on binary (CN vs Dementia), 78.7% zero-shot on external OASIS-3
- Designed missing-modality fusion via cross-attention with stochastic modality dropout; robust inference with any subset of T1, DTI, and clinical inputs (39.4% DTI coverage)
- Built end-to-end experimentation infrastructure: two-stage training (CLIP contrastive pre-training → multi-task fine-tuning), modality ablation across 7 combinations, paired-bootstrap significance testing
- Built a self-supervised 3D Vision Transformer (JEPA) pipeline over 16,024 T1 brain MRI scans from four cohorts; with 25% of the pre-training data the variational objective was generally stronger than a matched deterministic baseline, which led at full data. Second author, submitted to IEEE ISBI 2027
- Measured how classifier accuracy varies with training-set size: the uncertainty band was 7.1 to 14.4 times wider when the encoder was retrained from scratch than when it was frozen, and pretrained initialization avoided most of it. Second author, submitted to Frontiers in Applied Mathematics and Statistics

### Senior Software Engineer - I — Insaito, Inc. (2025-05-01 – 2025-07-31)

Built core infrastructure and product surfaces for an AI agent builder spanning open-source models, OAuth, MCP tools, backend services, and frontend workflows.

- Built backend and frontend workflows for configuring agents, connecting tools, and running Qwen 3 and Mistral Small 24B
- Implemented reusable OAuth and MCP foundations designed to support a catalog of 100+ third-party applications; 100+ describes platform capacity, not completed integrations

### Full Stack Software Developer — IIFL Finance Ltd. (2023-06-01 – 2025-05-31)

Built AI-powered internal tools and financial applications for a leading NBFC.

- Built internal RAG chatbot using Python, Flask, Qdrant, and Azure OpenAI; integrated with Zoho ticketing to automate employee support
- Engineered a Gold Loan Image Audit system using GroundingDINO and Swin Transformer; an internal post-launch study measured a 15% reduction in potential loan-fraud cases versus the prior review workflow
- Designed CapitalGenie with GPT-4o and internal APIs; an internal post-launch study measured 70% faster issue resolution than the previous support workflow

## Education

- **University of Southern California** — Master of Science Computer Science (2025-08-01 – 2027-05-31)
- **Thadomal Shahani Engineering College, University of Mumbai** — Bachelor of Engineering Computer Engineering (2019-08-01 – 2023-05-31)

## Skills

- **AI / Machine Learning**: PyTorch, TensorFlow, Keras, Scikit-learn, HuggingFace, LangChain, RAG Systems, LLMOps, MCP, OpenCV, NLTK, spaCy, Vector Databases
- **Programming Languages**: Python, TypeScript, JavaScript, Java, C++, SQL
- **Web Development**: React, Next.js, Node.js, Flask, FastAPI, Hono, Express, Tailwind CSS
- **Databases**: PostgreSQL, MongoDB, Qdrant, Redis, pgvector, MySQL, Elasticsearch
- **Cloud & DevOps**: AWS, Azure, Google Cloud, Cloudflare, Docker, Kubernetes, CI/CD

## Projects

### [Portage](https://sohailgidwani.app/projects/portage)

Autonomous code-migration agent (Flask → FastAPI): plans the target architecture (creating new modules, not just rewriting files), verifies in a network-off Docker sandbox, recovers under bounded budgets, and reports honestly. CLI + MCP interfaces over one engine.

- 10/10 green on the Flaskr + Watchlist K=5 reliability gates and 6/7 on a fresh full-corpus sweep; a frozen held-out set of three then-unseen repositories scored 0/9, published beside the development gates rather than behind them; all three later reached one strict autonomous development K1 green as development inputs, which is not held-out evidence; active development closed in October 2026
- Artifact-producing plans: a bounded architect call proposes new target-architecture modules, a deterministic contract compiler completes them, and frozen contracts bind every retry and resume
- LangGraph agent checkpointed to Postgres after every node; kill the worker mid-run and it resumes; job queue via FOR UPDATE SKIP LOCKED with heartbeat lease
- MCP tools (verify_patch_in_sandbox, repo_graph, blast_radius) for co-pilot agents like Claude Code and Cursor

### [Footnote](https://sohailgidwani.app/projects/footnote)

Even Realities G2 smart-glasses app, co-built with Kartik Pradip Shelar at LA Hacks 2026, that explains company jargon during meetings: what a word means and who to ask, one press to save a question, and follow-up emails sent only after the user approves them.

- Built the TypeScript glasses and phone app on the Even Hub SDK: gestures, chunked microphone audio, the phone screens and draft review
- Built the React digest page and fixed speech matching so spoken forms like "run book" and "HAL nine" match the glossary
- Extended the Fetch.ai agent in ASI:One with personalized meeting prep and a per-draft approval step, so no follow-up email goes out without the user's yes
- Deployed the backend, agent and digest to Railway and tested the whole flow on real G2 glasses

### [Looped Transformer Study](https://sohailgidwani.app/projects/looped-transformer)

USC CSCI 566 group project asking whether a looped Transformer learns to spend more loops on puzzles whose steps cannot be regrouped. The model memorized its training puzzles instead, so 13 controlled experiments located where it broke; the stopping question stays open.

- Led a team of four; designed the looped Transformer and ran every training and evaluation job on an M4 Pro
- Final model fit 99.0% / 97.8% of training puzzles (S3 / Latin) but 21.0% / 18.3% of new ones, against 17.3% / 17.0% for always answering the most common class
- Designed the diagnostic experiments: the query was ignored (391/400 answers unchanged), supplied node matching fixed one-edge lookup (800/800), and ordered labels were partly learnable for S3 only
- Approved each experiment's pass/fail criteria before it ran, and assembled a final report in which every number is generated from logged run files

### [Knowledge Hub](https://sohailgidwani.app/projects/knowledge-hub)

Document management with OCR, semantic search (pgvector), and RAG Q&A via local LLM (Ollama). Built for personal USC coursework management.

- OCR pipeline for handwritten notes and PDFs using Tesseract
- pgvector semantic search alongside full-text search
- RAG Q&A with Ollama (gemma3:1b) citing source passages
- Containerized with Docker; setup is docker-compose up

### [CoT Faithfulness Analysis](https://sohailgidwani.app/projects/cot-faithfulness)

NLP research project probing whether chain-of-thought reasoning in LLMs causally drives answers or is post-hoc rationalization.

- 4 experiments: SCR (step truncation), CFR (corruption), SBH (biased hints)
- Models: Llama 3.2 3B and Qwen 2.5 7B via Ollama
- Benchmarks: GSM8K (math) and ARC-Challenge (science)
- ~15K queries total; finds CoT is partially causal, partially decorative

### [Image Captioning](https://sohailgidwani.app/projects/image-captioning)

CNN feature extraction with LSTM and Transformer decoders for automatic image caption generation.

- VGG-16 feature extraction + LSTM and Transformer caption generators
- Compared recurrent and attention-based decoder architectures in the same end-to-end pipeline
- Deployed as Streamlit web app for live demo

### [ScribeGlobe](https://sohailgidwani.app/projects/scribeglobe)

Medium-style blogging platform built on Cloudflare Workers edge infrastructure.

- React + Vite frontend with full auth flow
- Hono API running on Cloudflare Workers (edge)
- PostgreSQL (Neon) for persistent storage

### [Tech Updates](https://sohailgidwani.app/projects/tech-updates)

AI-powered news aggregator with semantic deduplication using Azure OpenAI and Qdrant.

- Automated news ingestion pipeline from multiple RSS feeds
- Qdrant vector DB for semantic duplicate detection
- Azure OpenAI for article summarization and tagging

## Publications

- MEMOIR-VLM: A Multimodal Vision-Language Model for Alzheimer's Disease Classification and Question Answering — Frontiers in Computational Neuroscience — https://www.frontiersin.org/journals/computational-neuroscience/articles/10.3389/fncom.2026.1902258/full — 2026-10-01
- Variational JEPA for Dementia Staging From Brain MRI: A Low-Data Advantage — IEEE International Symposium on Biomedical Imaging (ISBI 2027), submitted, under review — Second author, with T. Chattopadhyay, S. I. Thomopoulos, H. Joshi, G. Venkatasubramanian, J. P. John and P. M. Thompson. 4-page paper, under review.
- How Much Does AI Model Performance Vary with Training Sample Size? A Study of Diagnostic Classifiers, Data Scaling Laws, and Confidence Cones — Frontiers in Applied Mathematics and Statistics, submitted, under review — Second author, with T. Chattopadhyay, K. Shelar, S. I. Thomopoulos and P. M. Thompson. Original Research, manuscript 2054250.

## Languages

- English — Fluent
- Hindi — Native speaker
- Sindhi — Native speaker
