# Yathin Reddy Duvuru

New York, NY | [LinkedIn](https://linkedin.com/in/duvuru-yathin-reddy) | [GitHub](https://github.com/Yahtze) | [Portfolio](https://yahtze.github.io/)

## Education

### New York University, Tandon School of Engineering — Master of Science in Computer Science (GPA - 3.95/4.0) (Sep 2025 - May 2027)

New York, NY

### SRM Institute of Science and Technology — Bachelor of Technology in Computer Science and Engineering (GPA - 9.49/10.0) (Sep 2021 - May 2025)

Chennai, India

## Technical Skills

- **Languages & Backend**: Python, C/C++, SQL, JavaScript, TypeScript, FastAPI, Flask, SQLAlchemy, PostgreSQL, MongoDB, Redis, Celery
**ML & Research**: PyTorch, PyTorch Lightning, TensorFlow, Hugging Face Transformers, Scikit-learn, OpenCV, XGBoost, LightGBM, Hydra, MLflow, Apache Spark
**Explainability**: SHAP, Captum, Transformer Explainability, GroundingDINO, SAM
**LLM Training & Inference**: Hugging Face Accelerate, TRL, PEFT/LoRA, GRPO, bitsandbytes, vLLM, vLLM KV Connectors, Triton Inference Server, Triton GPU Kernels, Nsight Systems, MLX, Speculative Decoding, KV Caching, FP8/BF16 Mixed Precision
**Generative AI & Agents**: LangChain, LangGraph, LangSmith, LlamaIndex, Nano-GraphRAG, Qdrant, ChromaDB, Ollama, Chainlit, Coding CLIs (Codex, Claude Code, OpenCode)
**Cloud & DevOps**: AWS (Lambda, API Gateway, DynamoDB, DAX), Docker, Kubernetes, Helm, Terraform, Ansible, ArgoCD, Prometheus, Grafana, Nginx, Linux, Git
**Data Analysis**: NumPy, Matplotlib, Seaborn

## Experience

### New York University, Center for Urban Science and Progress — TREx Research Fellow (June 2026 – Present)

Brooklyn, NY

- Created a **comparative evaluation pipeline** for a fine-tuned RemoteCLIP model (RoofNet), using **Transformer Explainability, GroundingDINO, and SAM** to perform **model attention analysis** on the hold-out set of 625 satellite images.
- Designed **preprocessing pipelines for external remote sensing datasets**, including class remapping and crop generation, to **benchmark frozen-weight transfer learning performance** of the RoofNet model.
- Migrated the GeoFlood Studio platform from Cesium Ion to a **self-hosted TiTiler/Nginx/GDAL architecture** on NYU on-prem infrastructure, cutting cloud dependencies and **increasing storage capacity 10×**.
- Added **Nginx reverse-proxy caching** for geospatial tiles so repeated requests skip TiTiler entirely, **reducing redundant processing and backend load by 80%**.
- Built a **k6 load-testing harness** for GeoFlood Studio's Nginx-to-TiTiler tile serving that replays concurrent **viewer sessions** using request shapes measured from browser captures, with an HTML report and a server resource sampler.
- Ran **10 to 100 concurrent-viewer tests** on the live server (about 47K requests at 100 viewers) with **zero failures** in measured windows, showing cache hits holding near 20 ms while cache misses and TiTiler CPU drove p95 from 582 ms to 1.16 s.
- Ported the coastal flood and damage simulators for the lower Manhattan adaptation study from NumPy to **batched float32 PyTorch**, running **9–44× faster (flood) and 12–76× faster (damage)** on an Apple GPU at 32 to 4,000 storms per call.
- Validated the float32 path against the original float64 models: **3.7e-6 m maximum flood-height error** and **zero damage-model decision flips across 384M comparisons**, with a float64 PyTorch reference matching to 1e-15.
- Cut **PPO** training time per update from 7.1 s to 0.375 s (**about 19×**) with batched environments, and sped up **PSO** plan scoring about 10× at default size (projected from per-plan timings).
- Trained a **PPO policy for adaptive seawall investment** in Lower Manhattan under five NPCC4 sea-level trajectories, a $1B budget, and noisy sea-level readings, reaching **$1.752B** mean present-value cost over 3 seeds against **$1.771B** for staged PSO on 200 held-out storm timelines (within seed noise); a sea-level-aware oracle PSO reaches $1.727B, so the policy captures $0.019B of the $0.044B gap.
- Compared Beta, Dirichlet, and total-split action parameterizations with date and division build gates, and ran multi-seed GPU training and PSO baselines on NYU's Torch cluster through submit, monitor, and fetch tooling.

### New York University RIT, AI Center of Excellence — Full Stack GenAI Developer (June 2026 – Present)

Brooklyn, NY

- Replaced the single hardcoded text embedding model on NYU's Pilot GenAI platform with a **provider-abstracted embedding service** and admin-selectable model registry, removing the global embedding function from the retrieval, chat, and worker paths so credentials stay scoped per model.
- Built **native multimodal retrieval** on Gemini embeddings, embedding images, video, and complex PDF visual content directly instead of storing text descriptions, including ordered visual-block extraction, temporal video retrieval, and enforced video size limits.
- Built a **durable RQ reindexing pipeline** for embedding model changes: database-resolved workers, idempotent chunk and vector writes, lineage-scoped index activation, progress and retry tracking, a **retrieval gate that blocks queries on partial indexes**, and automatic config rollback on failure.

### New York University, Stern School of Business — Graduate Assistant Developer (Mar 2026 – June 2026)

Brooklyn, NY

- Architected the migration of the CI Catalyzer platform to a **Multi-Agent LangGraph architecture**, **increasing task completion rates by 35%** through autonomous orchestration and fault isolation.
- Integrated **LangSmith** for full-stack observability and evaluation, identifying bottlenecks to **reduce sub-agent task-execution latency by 22%** improving user experience across complex tasks.
- Designed a **high-concurrency, tiered rate-limiting** infrastructure using **AWS API Gateway** and **Lambda**, leveraging **Amazon DAX** clusters to achieve **sub-millisecond lookup times (≤10ms)** with DynamoDB fallback.

### SRM Institute of Science and Technology — Undergraduate Researcher (Aug 2024 – May 2025)

Chennai, India

- Researched **PyTorch-based LSTM** networks for **time-series forecasting** in solar power, and integrated eXplainable AI (XAI) achieving a **40% reduction in training time** by guiding downstream feature selection.
- Optimized model architectures and engineered domain-specific features using **polynomial feature augmentation**, achieving a **10% RMSE reduction** over traditional statistical and regression baselines.
- Developed a **Genetic Algorithm** script for **automated hyperparameter optimization**, reducing RMSE by an **additional 4%** while minimizing manual tuning effort.
- Awarded the **Department Silver Medal** at SRM Research Day 2025.

## Projects

### Activation Harvesting for vLLM | vLLM, PyTorch, Triton, CUDA, Nsight Systems (Nov 2026 – Dec 2026)

- Built a **vLLM sink connector** that captures hidden states with one packed gather per step from the paged cache, adding **at most 0.20% overhead** over a no-op connector at 2M tokens (5 repetitions, Qwen2.5-0.5B on an RTX 6000 Ada) and matching the stock connector bitwise.
- Benchmarked **10M-token** activation capture, where the stock vLLM connector ran **22% faster** than a naive Hugging Face loop (93,317 vs 76,649 tokens/s), and used **Nsight Systems** traces to attribute idle GPU time to synchronous disk writes and the post-generate write drain.
- Wrote a fused **Triton FP8/INT8 gather-quantize kernel** reaching **86–88% of peak memory bandwidth**, **14× (FP8) and 28× (INT8) faster** than unfused PyTorch, with FP8 cosine similarity of 0.9999; switched INT8 to group scaling after per-token scaling fell to 0.9987 on outlier-heavy data.
- Built a pinned **ring buffer** feeding a shuffling **sharded disk sink** and traced its back-pressure to **fsync rather than disk bandwidth** (3.7–4.0 GB/s available vs 0.58 GB/s written); **O_DIRECT** writes recovered about 71% of the fsync gap, and at 10M tokens the sink added **1.02% overhead** (0.35% for FP8 shards) over a no-op connector with writes included.

### Speculative Decoding for Efficient LLM Inference | PyTorch, Hugging Face Transformers, CUDA (Jul 2026)

- Built a modular **speculative decoding** framework for the SmolLM family, implementing the original draft–verify algorithm with an exact accept/reject and residual-resampling rule, configurable top-k, top-p, and temperature sampling, and a **127-test** CPU suite.

### Full-Stack RAG Document QA System | FastAPI, React, Qdrant, Redis, Celery, PostgreSQL (Jun 2026)

- Engineered a **hybrid RAG pipeline** using **Reciprocal Rank Fusion (RRF) to fuse BM25 and semantic vector search**, dynamically filtering candidate documents down to the **top-k optimal context chunks** for **SSE answer streaming**.
- Developed an **asynchronous distributed ingestion engine** using Celery to handle parallel document processing, achieving a throughput of **100+ pages/minute** across text extraction, chunking, and **1,536-dim embedding** generation.
- Designed a **Redis HNSW semantic cache** utilizing a two-pass hydration strategy, cutting downstream LLM API costs by serving repetitive queries with a **sub-75ms response latency**.
- Implemented a stateful **multi-turn conversation engine** with strict per-session document scoping, ensuring isolated user context windows and zero cross-tenant data leakage during vector retrieval.

### Automated Recipe Normalization Engine | Triton, Kubernetes, Ansible, MLflow, HF Accelerate (May 2026)

- Fine-tuned **T5 (Small/Base/Large)** variants on a **150K recipe dataset**, achieving a **0.70 ROUGE-L score** in correcting text errors generated via a custom synthetic data corruption pipeline.
- Accelerated multi-GPU training by **approx. 2x** utilizing **FP8 precision over BF16** via the Hugging Face Accelerate library, tracking comprehensive metrics and artifacts seamlessly within **MLflow**.
- Provisioned a **5-node Kubernetes cluster** on Chameleon Cloud via **Ansible**, reducing infrastructure setup time **by 90% (to under 12 minutes)** through end-to-end configuration playbooks.
- Deployed models to production via **Triton Inference Server** to guarantee **sub-3s inference latency**, monitoring cluster health and performance with **Prometheus and Grafana**.

### GraphRAG-Based AI Tutor | Nano-GraphRAG, Qdrant, Chainlit, Ollama, Docker (Dec 2025)

- Implemented an end-to-end **Generative AI pipeline** for scraping, chunking, and indexing high-volume datasets using as feature embeddings in a Qdrant vector store.
- Built a **GraphRAG system** integrating **vector similarity search** with **knowledge graph traversal** (Nano-GraphRAG), enabling multi-hop reasoning and increasing answer relevance by **30%** over baseline.
- Developed an **automated graph construction** workflow using Qwen3-32B, **reducing manual schema design effort by 80%** while processing 255+ documents for downstream retrieval.

### Basketball Video Analytics Pipeline | Python, PyTorch, OpenCV, Roboflow, SAM2 (Nov 2025)

- Engineered a **Computer Vision** pipeline processing 100K+ frames, utilizing PyTorch and OpenCV for player and ball detection with **Roboflow** models.
- Improved pipeline performance by replacing SAM2-based segmentation with **ByteTrack tracking**, achieving a **27x speedup** (for a 20-minute clip) to resolve compute bottlenecks.
- Added a **local RAG-based QA system** over 10K+ tokens of game commentary using **Ollama** and **Qdrant** for context-aware gameplay insights.

## Publications

- Yathin Reddy D., Seshank M., Saranya P. *Photovoltaic Cell Power Forecasting Using LSTM with XAI Integration*. Springer LNNS, 2024. [doi:10.1007/978-981-96-7514-2_22](https://doi.org/10.1007/978-981-96-7514-2_22)

## Certifications

- **Stanford University**: Machine Learning Specialization | *Sept. 2024*
**AWS Academy Graduate**: Cloud Foundations | *June 2023*
**AWS Academy Graduate**: AWS Academy Machine Learning Foundations | *April 2023*
**Palo Alto Networks**: Cybersecurity Virtual Internship | *March 2023*
