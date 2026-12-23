# Khang Phan

[linkedin.com/in/kvphan27](https://linkedin.com/in/kvphan27) | [github.com/khangpt2k6](https://github.com/khangpt2k6) | [tuka21.vercel.app](https://tuka21.vercel.app)

## Education

### University of South Florida | Judy Genshaft Honors College — B.S. Computer Science, GPA: 3.93 (May 2027)

Tampa, FL

## Experience

### Moffitt Cancer Center — Student Software Engineer (Nov 2025 – Present)

- Delivered a **clinical decision-support dashboard** in R Shiny and Python, visualizing Bayesian radiation-response outputs and 3K+ molecular interactions for 37 active trial analyses.
- Designed an end-to-end medical imaging experimentation pipeline in PyTorch, scikit-learn, and NumPy for preprocessing, augmentation, and held-out evaluation across **120K+ clinical images**.
- Finetuned the **MedGemma-1.5 4B model** using PyTorch, Transformers, and PEFT/LoRA on GPU clusters, building reproducible training pipelines that **reduced experiment turnaround time by 60%**.

### Prox Shopping — Software Engineer Intern (Nov 2025 – Feb 2026)

- Engineered a **distributed scraping system** with Playwright for headless browser automation, parsing **536K+ daily product records** with BeautifulSoup and indexing into Elasticsearch for real-time price search.
- Rearchitected the geospatial pipeline from sequential to concurrent Celery workers with Haversine computations cached in Redis, **cutting data refresh latency 90% and saving $12K+/year** in infrastructure costs.
- Orchestrated a data ingestion platform on AWS EC2 with automated validation via GitLab CI/CD, running 46 scheduled cron jobs/day with CloudWatch monitoring and sustaining **99% system reliability**.

### VNPT IT — Software Engineer Intern (May 2025 – Aug 2025)

- Architected an **AI recruitment agent** with a custom multi-turn agentic reasoning loop and 20 tool schemas powered by the Anthropic SDK, **reducing manual recruiter workflows by 80%**.
- **Reduced LLM matching costs by 75%** across 10K+ candidate profiles by replacing full-pool scoring with embedding-based retrieval and batch scoring pipelines backed by Redis and BullMQ.
- Developed a recruiting system in Next.js and Django, integrating Deepgram, Google Calendar, and Microsoft Graph to **streamline reminders, follow-ups, and interviewer-candidate coordination**.

### USF Reality, Autonomy, and Robot Experience Lab — Research Assistant (Feb 2025 – May 2025)

- Implemented a **C++ localization module** in a ROS2 node graph on Linux for real-time robot pose estimation.
- Profiled pipeline latency and **visualized sensor datasets** with Matplotlib and RViz to diagnose timing bottlenecks.
- Containerized ROS2 workloads with Docker and orchestrated deployments across a **4-node Kubernetes cluster**.

## Projects

### GoQueue | Go, Cobra, gRPC, Prometheus, OpenTelemetry, Docker, GitHub Actions

- Built a **scalable message broker in Go** from scratch, implementing a custom TCP protocol and gRPC/Protobuf APIs to support producer-consumer messaging workflows with a Cobra CLI for operational management.
- Designed each topic as multiple partitions backed by a ring buffer, routing messages by key for ordering guarantees and sustaining **1M+ messages per second** in-process throughput.
- Instrumented the broker with a write-ahead log, Prometheus metrics, and OpenTelemetry tracing, improving crash recovery and **reducing debugging time by 70%**.

### Sentinel | React, Tailwind CSS, FastAPI, Pandas, WebSockets, Google Gemini, Google ADK

- Collaborated in a 4-person team to deliver a real-time 3D orbital dashboard in Three.js tracking **29K+ space objects** with live collision-avoidance recommendations over WebSockets.
- Integrated the Space-Track catalog via Pandas ETL pipelines into a multi-agent AI system that evaluates orbital collision risk and recommends avoidance maneuvers by balancing probability against maneuver cost.

## Technical Skills

- **Languages**: Python, Go, Java, R, C++, JavaScript, TypeScript, SQL
**Frameworks**: FastAPI, Django, Spring Boot, React, Next.js, Remix, Node.js, R Shiny
**Infrastructure**: Kafka, Terraform, Redis, RabbitMQ, Docker, Kubernetes, GraphQL, gRPC, AWS, GCP
**Tools**: MongoDB, Supabase, Git, Prometheus, OpenTelemetry, Pinecone, LangGraph, LangChain, Linux, CUDA
