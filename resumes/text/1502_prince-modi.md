# Prince Modi

https://princemodi.me | https://github.com/prince-modi

## Education

### University of California, San Diego — MS Computer Science | GPA: 3.88/4.00 (Sept 2025 - Jun 2027)

- Relevant coursework: Distributed Systems, Deep Learning Systems, LLM System Optimization

### Ganpat University, India — B. Tech. Computer Engineering | GPA: 3.96/4.00 (Aug 2018 - Jul 2022)

- Relevant coursework: Operating Systems, Cloud Computing
- Academic scholarship; 2nd rank among 60+ students

## Experience

### Graduate Student Researcher, LLM Inference Systems — Picasso Lab, University of California, San Diego (Jun 2026 - Present)

- Built a trace-driven simulator, with attention costs fitted to measurements on H100s, that compares 40 combinations of data, tensor, context and expert parallelism; on agentic traces the fastest layout kept changing during a run, while on chat traces one layout stayed fastest.
- Reproduced FlashMoE under skewed expert routing, showing that tokens exceeding a GPU’s fixed expert capacity are dropped.
- Developing agentic workloads and baselines to evaluate a design that reduces synchronization barriers at the dispatch and combine steps of MoE layers.

### Project Associate, Distributed Systems — Indian Institute of Science (IISc), Bangalore (Jan 2023 - Nov 2024)

**Role detail:** Full-time through Apr 2024; volunteer research collaborator through Nov 2024

**Subheading:** Flotilla: Distributed Federated Learning Framework

- Architected a Python/AsyncIO training framework for 1,000+ worker nodes, with synchronous and asynchronous aggregation through a pluggable event-driven state machine.
- Designed a Redis-backed parameter server with stateless workers, reducing per-round overhead to 1.7% at 1,000+ nodes versus 54.9% for an open-source baseline.
- Built gRPC and MQTT worker discovery, heartbeat-based liveness detection, incremental checkpointing, and hot failover; a standby server recovered a session within 820 ms.
- Validated training across NVIDIA Jetson GPUs and ARM edge devices using CNN, LSTM, and ALBERT models; tolerated about 40% worker dropout with negligible accuracy impact.
- Deployed Flotilla across a containerized cluster of 1,000+ concurrent clients and contributed architecture and scalability analysis published at HiPC 2023 and JPDC 2025.

### Software Engineering Intern — Sterlite Technologies Limited, Ahmedabad (Jan 2022 - Aug 2022)

- Refactored Docker images on Linux CI/CD pipelines, reducing image size by 35% and build time by 50%.
- Integrated Liquibase to track MongoDB schema changes across environments.

## Teaching

### Teaching Assistant, CSE 123: Computer Networks | Prof. Alex Snoeren — University of California, San Diego (Sept 2026 - Dec 2026)

### Teaching Assistant, Data Engineering at Scale | Prof. Yogesh Simmhan — Indian Institute of Science (IISc), Bangalore (Aug 2023 - Dec 2023)

## Publications

### Flotilla: A Scalable, Modular and Resilient Federated Learning Framework for Heterogeneous Resources

https://arxiv.org/pdf/2507.02295

**Authors:** Roopkatha B., Prince Modi, Jinal Vyas, Abhijit S. Chundru, Tejas C., Harsha Varun Marisetty, Manik Gupta, Yogesh Simmhan

**Venue:** Journal of Parallel and Distributed Computing (JPDC 2025)

**Code url:** https://github.com/dream-lab/flotilla

## Posters

### Autointerp Simulation Scores Track Token Naming, Not Explanation Truth

https://princemodi.me/uploads/neurips_interpscience_2026.pdf

**Authors:** Ayush Satish Govind, Prince Modi, Ishit Gulati

**Venue:** NeurIPS 2026 Workshop on InterpScience

### Recovering Internal Command Interfaces from Applications for Direct Agent Invocation

https://princemodi.me/uploads/sosp_2026.pdf

**Authors:** Prince Modi, Varad Kottawar, Ayush Govind

**Venue:** 32nd ACM SIGOPS Symposium on Operating Systems Principles (SOSP 2026), Poster Session

### Towards a Modular Federated Learning Framework on Edge Devices

https://princemodi.me/uploads/hipcsrs_2023_fedml.pdf

**Authors:** Roopkatha B., Prince Modi, Harsha Varun Marisetty, Manik Gupta, Yogesh Simmhan

**Venue:** 30th IEEE International Conference on High Performance Computing, Data, and Analytics (HiPC 2023)

**Code url:** https://github.com/dream-lab/flotilla

### Towards Perception-based Collision Avoidance for UAVs when Guiding the Visually Impaired

https://arxiv.org/abs/2506.14857

**Authors:** Suman Raj, Swapnil Padhi, Ruchi Bhoot, Prince Modi, Yogesh Simmhan

**Venue:** IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS 2023), Late-Breaking Results

## Projects

### Distributed Container Snapshotting (Jun 2026)

**Stack:** Python, Podman, CRIU

**Post url:** https://princemodi.me/post/chandy-lamport/

**Code url:** https://github.com/nathanparekh/dead-nodes-tell-no-tales

- Built Chandy-Lamport snapshots of live containers using CRIU/Podman checkpoints across nodes.
- Implemented a transparent reliable-UDP sidecar with sequencing and retransmission; tested multi-host snapshot and restore on a counter app whose shared value stayed consistent under concurrent traffic, delay, and packet loss.

### GPU Kernel Performance and Portability (Feb 2026)

**Stack:** Helion, Triton, Gluon, CuTe

**Post url:** https://princemodi.me/post/flash-attention-dsl/

**Code url:** https://github.com/prince-modi/gpu-kernel-dev

- Implemented FlashAttention-2 and RMSNorm in Helion, Triton, Gluon, and CuTe; benchmarked throughput and utilization across four NVIDIA GPU generations.
- Profiled kernels with Nsight Compute and compared portability, finding A100-tuned Triton/Gluon configurations lost memory throughput on T4.

### System Performance Characterization (Dec 2025)

**Stack:** C, Linux (Armbian)

**Post url:** https://princemodi.me/post/system-measurement/

- Benchmarked CPU, OS, memory, network, and filesystem performance on Rockchip RK3588S.
- Used ARMv8 cycle counters for nanosecond-scale scheduling and syscall measurements, accounting for timing overhead.

## Development

- 6.824: Distributed Computer Systems, MIT OpenCourseWare (Aug 2021)
- Algorithms: Design and Analysis I and II, Stanford University / edX (Jun 2021)
- The Bits and Bytes of Computer Networking, Google / Coursera (Jan 2021)

## Service

### 23rd IEEE/ACM CCGrid, Senior Student Volunteer (May 2023)

**Text:** Co-organized a 300+ participant conference, coordinated three poster sessions, and assisted keynote speakers.

### IISc Open Day, Student Volunteer (Mar 2023)

**Text:** Coordinated DREAM: Lab project presentation sessions.

## Skills

- Languages: Python, C, Go, Java, Bash/Shell
- ML/LLM: PyTorch, Hugging Face, SGLang, NCCL, Triton
- Systems and cloud: Linux/Unix, Docker/Podman, CI/CD, AWS EC2, Cloudflare Tunnels
- Distributed systems and data: gRPC, Protocol Buffers, MQTT, REST APIs, Redis, PostgreSQL, MongoDB, Git
