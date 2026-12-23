# Evan Li

[linkedin.com/in/evanhly](https://www.linkedin.com/in/evanhly/) | [github.com/evanly-gh](https://github.com/evanly-gh) | [Portfolio Website](https://evanly-me.vercel.app/)

## Education

### University of Washington — B.S. Computer Science & B.S. Economics, Interdisciplinary Honors (Expected June 2027)

Seattle, WA

- GPA: 3.9 | Coursework: Deep Learning, Machine Learning, Natural Language Processing (NLP), Data Structures & Parallelism, Mobile AI Capstone

## Research & Experience

### AI Research Intern — Mobile Intelligence Lab, University of Washington | Advised by Prof. Shyam Gollakota & PhD student Wen Cheng (Spring 2026 – Present)

Seattle, WA

- Built **SLM Factory**, an **agentic LLM fine-tuning pipeline** (LangGraph) that automates a closed-loop **Parameter-Efficient Fine-Tuning (PEFT/LoRA)** search (task analysis, data curation, and model selection) over an 18-variant Qwen3.5 model pool under on-device **RAM and quantization constraints**.
- Fine-tuned quantized phone-sized models from near-zero baselines, raising **BC5CDR biomedical NER span-F1 from 0.03 to 0.86** and **GSM8K math from 0.67 to 0.83**, with **quantization-honest GGUF (4-bit) evaluation** on the real artifacts models run on-device.
- Engineered **durable multi-day training infrastructure** on **SLURM** (2× L40S GPUs, checkpoint/requeue, locked cost ledger) that produces a fully optimized fine-tuned model for about **$5 and one day of compute**; targeting **MLSys, MobiCom 2027, and MobiSys** submissions.

### Founding Developer, KleoKlaw (Mar 2026 – Present)

- **KleoKlaw** is a multi-tenant AI job-application platform that auto-submits tailored applications via an SMS chatbot.
- Led **full-stack development** on a **4-person founding team**, building the entire **applicant-tracking-system (ATS) automation engine** (**Python/FastAPI**, **Playwright**) that has submitted **1,000+ real job applications** across **150,000+ postings** for ~100 users.
- Built a **fault-tolerant PostgreSQL task queue** and per-user **encrypted credential vault** (PyNaCl), and fixed a bottleneck that had stalled processing at **166,000 backlogged jobs** (only ~80 had gone through), restoring job matching across 4 platforms (Greenhouse, Workday, Lever, Ashby).

## Projects

### Speculative Decoding on Qwen3.5 | PyTorch, vLLM, CUDA | Advised by Prof. Ranjay Krishna (Spring 2026)

- Accelerated **LLM inference** via **speculative decoding** to **2.88× decode throughput** (up to **2.95×** on MoE 35B-A3B) on the Qwen3.5 family, sweeping speculative depth (k=1–6) and batch size (1–16) on **2× L40S** GPUs via native **MTP self-speculation** (k=4 optimal).
- Discovered that speculative decoding roughly **doubles its speedup under thinking mode** (up to **5.9×** at batch 16 vs. 2.95× standard), driven by longer chain-of-thought outputs and KV-cache reuse, using an **inference-benchmarking harness** (**vLLM** + **Prometheus**); presented at the UW CSE end-of-year showcase.

### RL Post-Training of HRM-Text (RLVR) | PyTorch, HuggingFace, PEFT, RLVR (GRPO/DAPO) (Spring 2026)

- Applied **RL post-training with verifiable rewards (RLVR)** to a **1.1B double-recurrent PrefixLM**, raising **MATH pass@1 from 64.4% to 66.7%**; led the RL workstream (5-person team), hand-implementing **SFT + policy optimization (GRPO/DAPO)** on **2× H200** GPUs for a model unsupported by existing RL libraries.
- Owned all GPU training, scripts, and data curation; showed that difficulty-matched prompts yielded roughly **4× the useful learning signal**, and characterized RL's pass@1 to pass@k sharpening ceiling at 1B scale.

### RememberMe: CV Pipeline & Beauty Regressor | PyTorch, ResNet-50, FastAPI, pgvector (Sept 2025 – Present)

- As **Team Lead** (Husky Coding Project, UW RSO), trained a **ResNet-50** facial-attractiveness regressor on **SCUT-FBP5500** to **MAE ≤ 0.27, Pearson r ≈ 0.88** (near SOTA) with **distributed training** (PyTorch DDP, **4× RTX 6000**), and shipped a **6-model computer-vision pipeline** with **pgvector semantic search**; model published to Hugging Face.

## Technical Skills

- **Languages**: Python, TypeScript, JavaScript, Java, C/C++, SQL
**ML / AI**: PyTorch, Hugging Face Transformers, vLLM, PEFT/LoRA, RAG, scikit-learn, OpenCV, MediaPipe
**ML Techniques**: SFT, RL post-training (RLVR/GRPO/DAPO), speculative decoding, GGUF quantization, evals
**Infrastructure / MLOps**: SLURM, CUDA/GPU, Docker, CI/CD, FastAPI, Postgres/pgvector, llama.cpp, AWS, Git
**Agentic Tooling**: LangGraph, Cursor, Claude Code, Codex, GitHub Copilot, MCP

## Leadership & Awards

- **Chief Technical Officer**, SWECC (Software Engineering Career Club, UW), Spring 2026 – Present: lead the club's open-source software projects and technical infrastructure.
- **NCFCA National Championship** (national speech & debate league, 3,000+ students): **2nd place** in Lincoln-Douglas value debate and **2nd place** in Team Policy debate, 2023–2024.
- **SWECCATHON 2026**: Overall Winner & Real-World Application Track (solo); 2nd place, Bellevue College Hackathon 2024; DubHacks 2025 | Interdisciplinary Honors; Dean's List (Autumn 2025, Winter 2026, Spring 2026).
