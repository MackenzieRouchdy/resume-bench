# Ishar Ghura

[isharghura.com](https://isharghura.com) | [linkedin.com/in/ishar-ghura](https://www.linkedin.com/in/ishar-ghura/) | [github.com/isharghura](https://github.com/isharghura)

## Education

### Carleton University — Bachelor of Computer Science (Honours), 3.50 (April 2027)

Ottawa, Canada

## Technical Skills

- **Languages**: Python, C, C++, SQL, Go, C#, Java, Bash, JavaScript, TypeScript
**Frameworks**: TensorFlow, PyTorch, vLLM, AWS, MLflow, Keras, PySpark, Flask, React, Express
**Tools**: Docker, Pandas, GitHub Actions, Kubernetes, Prometheus, Grafana, Supabase, Azure, SciPy, Linux, NumPy

## Experience

### ML Engineer Intern | Python, GCP, Vertex AI, LangSmith, Azure AI Foundry — Frizzle (YC S25) (May 2026 - Aug 2026)

Remote

- Engineered a **unified LLM inference engine** with asynchronous routing across **Vertex AI, Azure Foundry, AWS Bedrock, and OpenAI**, integrating dynamic **Pydantic-to-JSON schema parsers** for reliable structured outputs
- Built an **LLM-as-a-Judge** evaluation framework using **Gemini 2.5 Pro** to benchmark frontier models including **Claude, GPT, and Llama** for grading accuracy and latency, centralizing experiment tracking via **LangSmith**
- Developed a data quality pipeline using **Python validation** and programmatic LLM verification to curate real student math datasets, fine-tuning **Gemini 2.5 Flash Lite** on **Vertex AI** to optimize domain-specific grading accuracy

### Software Engineer Fellow | Apache Spark, Python, Docker, Kubernetes, GitHub Actions — G-Research x MLH (May 2026 - Aug 2026)

Remote

- Built a **Python-based E2E test orchestration tool** for a distributed job scheduler (Armada), automating cluster provisioning and Docker image validation, and replaced fragile shell scripts with a **robust Python CLI** integrated into GitHub Actions with real-time log streaming and structured error handling
- Solved a **multi-platform Docker image compatibility issue** by resolving manifest-list images to host-specific digests via the Docker/registry API, preventing kind load failures in containerd-backed environments
- Redesigned a **Spark-on-Kubernetes build system**, replacing imperative shell scripts with declarative Maven profiles and an Ant-based validator to support single-command builds across Scala 2.12/2.13 and Spark 3.3/3.5/4.1

### ML Engineer Intern | PyTorch, Hugging Face, NVIDIA Triton, vLLM, Kubernetes, MLflow — JSI Telecom (Jan 2026 - Apr 2026)

Ottawa, Canada

- Architected an **enterprise-grade ML benchmarking platform** evaluating **50+ AI models** (LLMs, Whisper, Florence-2) across **100+ language pairs** to inform model selection based on accuracy, latency, cost and content policy compliance for sensitive domain tasks (weapons identification, controlled substance classification)
- Engineered a unified asynchronous backend abstraction layer over **vLLM**, **NVIDIA Triton**, and **Agno**, deploying containerized pipelines via **Kubernetes Helm charts** with **INT8/FP16 quantization** for GPU optimization
- Implemented comprehensive evaluation pipelines integrating **12+ quality metrics** (BLEU, ROUGE, BERTScore, CER, WER) and an **LLM-as-Judge system**, centralizing experiment tracking in **Azure ML** and **MLflow**
- Built automated dataset pipelines supporting **Hugging Face Hub** streaming and **synthetic data generation** via back-translation, scaling to **100K+ samples** and reducing manual curation by **80%**

### AI Infra Engineer Intern (Stars Award) | Kubernetes, AWS, Helm, Docker, C# — JSI Telecom (Sep 2025 - Dec 2025)

Ottawa, Canada

- Designed and operated **CloudNativePG** on **Kubernetes (AWS)** to deliver highly available **PostgreSQL** for AI workloads, including replication, failover testing, and rolling upgrades
- Implemented backup, restore, and point-in-time recovery using **Barman Cloud Plugin** and **Helm**, enabling zero-downtime recovery and secure archiving to object storage for ML pipelines
- Established observability and security using **Prometheus**, **Grafana**, and RBAC, with automated secret rotation and hardened container images to protect AI data platforms

### Production Engineer Fellow | Python, Docker, Linux, Bash, MySQL, Flask, NGINX — Meta x MLH (Jun 2025 - Sep 2025)

Remote

- Selected as one of **44 from 4,000+** applicants for a **Meta x MLH** fellowship focused on system reliability
- Automated **CI/CD pipelines** via Bash, reducing manual deployment time by **90%** and increasing frequency by **30%**
- Optimized **NGINX** to handle **10k+ req/min**, ensuring **99.9% uptime** through custom rate limiting
- Deployed **Prometheus and Grafana** dashboards, cutting incident response times by **50%** via real-time monitoring

## Projects

### [Autonomous Inspection Robot](https://github.com/isharghura/autonomous-inspection-robot) | Raspberry Pi, OpenCV, Ollama, Python, Ubuntu (Apr 2026)

- Engineered an autonomous robot on **Raspberry Pi 4B** with vision and LLM-based crack and leak detection
- Built a local vision-LLM pipeline using **OpenCV** and **Ollama** (LLaVA-Phi3) for offline camera analysis and reporting
- Configured **Ubuntu 22.04** for **ROS 2**, SLAM mapping, and voice-command system integration
- Optimized **edge AI performance** for multimodal workloads on embedded robotic systems
