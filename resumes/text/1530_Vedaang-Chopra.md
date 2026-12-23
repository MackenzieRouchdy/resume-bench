# Vedaang Chopra

Atlanta, GA | [LinkedIn](https://linkedin.com/in/vedaang-chopra) | [GitHub](https://github.com/Vedaang-Chopra) | [Website](https://vedaangchopra.live/)

**SUMMARY:** Research engineer moving from 5 years of production ML at **Fortinet** (classical ML, data pipelines, backend, inference optimization, LLM agents) into **AI research** on **verifiers**, **post-training**, **foundation models** and **agent harnesses**. At Georgia Tech I build execution-grounded verifiers and agent harnesses for LLM code generation, and train vision-language models.

## Research Experience

### Georgia Institute of Technology – [CORE Robotics Lab @ Siemens](https://github.com/Vedaang-Chopra/CAD_Code_Generation) — Graduate Research Assistant | Advisor: Dr. Matthew Gombolay (Jan 2026 – Present)

Atlanta, GA

- Frozen LLMs often write CadQuery programs that run but build the wrong part. Built a **LangGraph agent harness** that runs each program in a sandbox and scores it with ~40 **geometric verifiers** (IoU, Chamfer, topology) to drive repair.
- Raised mean **3D IoU from 0.823 to 0.916** (expert prompts) and **0.569 to 0.699** (non-expert) over one-shot generation, n=200 each, and beat self-debugging by **+0.05 IoU** (bootstrap 95% CI above 0), with repair scored against ground truth.
- Located which construction step broke the geometry by designing a **Feature Tree + B-Rep** trace of every CAD operation, cutting ambiguous failure evidence from **22.9% to 3.2%** across 507 events, so repair can target the faulty step.
- Found in a 36-run A/B/C ablation that richer feedback alone did not raise repair success (4/12 per arm); now building a step-level **process verifier** that catches **60/60** injected faults and blames the right step 53/60 times on fixtures.

## Research Projects

### [SHASTRA](https://github.com/gatech-sysml/shastra) – Agent Memory & Workflow Reuse | Prof. Alexey Tumanov (team project) (Jan 2026 – Present)

- Agents re-plan long tasks even when a similar workflow already ran. Built a **PostgreSQL/pgvector** pipeline that turns traces from 7 agent benchmarks (GAIA, OpenHands, TRAIL) into **365K typed trajectories and 656K events**.
- Built workflow-similarity diagnostics (SentenceTransformer embeddings, Hungarian graph matching) and co-built an event-sourced **agent orchestrator**; workflow retrieval and reuse are the next research step.

### [CERBERUS](https://github.com/Vedaang-Chopra/CERBERUS) – Vision-Language Alignment & Post-Training (Aug – Dec 2025)

- Built compact image-text embeddings by training a frozen-backbone aligner (CLIP ViT-L/14 + MPNet, attention pooling, **InfoNCE**, **Matryoshka** prefixes): **77.7% Recall@5** on PixMo, ~74% at 512-d, after a Perceiver ablation failed.
- Post-trained **Qwen2.5-7B** into a vision-conditioned decoder with a learned projection and **LoRA** (rank 64, 55M trainable params); 7,500-step QA **SFT** cut train loss from 0.74 to 0.10, with held-out evaluation pending.

### [ARTEMIS](https://github.com/Vedaang-Chopra/ARTEMIS) – Cost-Aware Vision-Language Model Routing (Aug – Dec 2025)

- No single VLM is best and cheapest per query. Audited a **67.7K-query** corpus over 5 VLMs, caught a ground-truth leak and 3,909 cross-split duplicates, and measured **+16.33 pts** oracle headroom over the best single model.
- Trained a **PyTorch outcome router** (DistilBERT + metadata + model embeddings) that scores correctness and cost; it has not yet beaten a 56.4% per-task lookup baseline on test, which is the next target.

## Industry Experience

### Fortinet Technologies Inc. (AIOps R&D) — Machine Learning Engineer I & II (Feb 2021 – Jul 2025)

Bengaluru, India

- Cut mean network-incident resolution time by ~70% by taking my 5th-place Fortinet Hackathon 2023 entry to production in FortiAIOps: an **agentic RAG** system that plans tool calls over telemetry and verifies root causes via **function calling**.
- Raised telemetry ingestion from **50 to 2,000 events/sec** by rewriting the OpenSearch pipeline in **Go** with async I/O.
- Automated SLA forecasting and anomaly detection across 4 device categories with **60+ classifiers** and scheduled evaluation and retraining; the unsupervised anomaly-detection method became a filed patent.
- Cut edge inference latency by ~40% by serving models with **ONNX Runtime** on CPU-only appliances, and shipped data-science models into Python and Go backend services with FastAPI and Docker.

## Publications & Patent

- **Publication:** ML + Memory Forensics for IoT Cybersecurity – IEEE ICAIA, 2026.
- [Patent (Filed): US20240121629A1](https://patents.google.com/patent/US20240121629A1/en) – Unsupervised anomaly detection for wireless SLA optimization.

## Education

### Georgia Institute of Technology — M.S. in Computer Science (Machine Learning), GPA: 3.8/4.0 (Aug 2024 – Dec 2026)

Atlanta, GA

- *Coursework:* Deep Learning, Deep RL, Large & Vision Language Models, Agentic AI, Systems for AI, ML Security

### Maharaja Surajmal Institute of Technology — B.Tech. in Information Technology, CGPA: 8.8/10.0 (Aug 2016 – Aug 2020)

New Delhi, India

## Technical Skills

- **Post-Training:** SFT, RLHF, DPO, GRPO, PPO, Reward Modeling, PEFT/LoRA, TRL, Accelerate, DeepSpeed, FSDP, DDP
**Foundation Models:** PyTorch, Hugging Face Transformers, LLMs, VLMs, CLIP, Matryoshka Embeddings, KV Caching
**Verifiers & Evaluation:** Process Verifiers, Execution-Grounded Eval, LLM-as-Judge, Eval Harnesses, Geometric Verification
**Research Methods:** Ablation Studies, Controlled Experiments, Pre-Registered Gates, Paired Bootstrap CIs, Statistical Analysis
**Agents & Inference:** LangGraph, Agentic RAG, Tool Calling, Structured Outputs, Model Routing, vLLM, ONNX Runtime
**ML Security:** Adversarial Training, PGD, Backdoor Detection, Membership Inference, Data Poisoning, Token Attribution
**Classical ML & Data:** scikit-learn, Anomaly Detection, Forecasting, NumPy, Pandas, OpenSearch, PostgreSQL/pgvector
**Systems:** Python, Go, C/C++, SQL, FastAPI, Pydantic, Docker, Linux, Git, Slurm (A100/H100/H200), Azure, W&B, pytest
