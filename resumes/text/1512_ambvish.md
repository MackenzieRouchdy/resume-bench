# ambvish

## Education

### Iowa State University — B.S. in Computer Engineering, Minor in Artificial Intelligence (Aug 2026 – Expected 2028)

Ames, IA

### BITS Pilani, Hyderabad Campus — B.E. (Hons.) Computer Science, first two years (2+2 transfer to Iowa State) (Jul 2024 – May 2026)

Hyderabad, India

## Experience

### Undergraduate Research Assistant (Oct 2026 – Present)

Ames, IA

**Org:** AI Institute for Resilient Agriculture (AIIRA)

**Note:** NSF & USDA-Funded

- Building <strong>vision-language models (VLMs)</strong> and AI systems that guide a robotic arm to harvest saffron, at a <strong>$20M</strong> national AI institute partnered with Carnegie Mellon and NYU.
- Also building a sensor gantry for crops; the work is aimed at publication.

### Founding Engineer (Apr 2026 – Oct 2026)

Bengaluru, India

**Org:** Hivemind

**Note:** AI Portfolio Intelligence

- Built the core AI behind Iris, a portfolio-intelligence platform that reads filings, news and the supply-chain map behind an investor’s holdings overnight, and surfaces the few events that actually reach their portfolio.
- Engineered a knowledge graph linking <strong>11,000+ companies</strong> through <strong>27,000+ relationships</strong> (supply chains, ownership, policy, earnings and macro events) so Iris can trace hidden risk back to each holding.
- Built Python pipelines ingesting <strong>1.2M+ data points/day</strong> from 96+ sources to feed daily briefs.
- Built LLM research agents on retrieval-augmented generation (RAG) with traceable output: every claim in a brief links to its source.

### Software Engineering Intern (May 2026 – Jul 2026)

Bengaluru, India

**Org:** ApexFlo Labs

- Shipped two AI products from scratch: Hermathena, an LLM-powered IT help desk, and a privacy-first, real-time healthcare safety monitor.
- Hermathena replaces static ticket forms with a natural-language LLM assistant that classifies and routes requests through SLA tracking to closure, validating every model output, on an append-only, event-sourced FastAPI/PostgreSQL backend and a React/TypeScript app with server-enforced permissions across 4 roles.
- The safety monitor detects falls, people down and loitering on one shared backbone at <strong>18.6 FPS on a laptop CPU</strong> (no GPU); its skeleton-based ST-GCN fall detector scored F1 0.78 on the URFD dataset, and the ONNX export kept 100% prediction agreement for edge devices.

### Project Engineer (freelance) (May 2026 – Jun 2026)

Remote

**Org:** Indian Council of Medical Research (ICMR)

**Note:** PRISM · Team project

- Built PRISM with a team: a full-stack clinical decision-support app for a project with ICMR, India’s apex biomedical research body, helping Medical Officers manage high-risk pregnancies.
- Guides doctors through guideline-based workflows across five stages (risk assessment, diagnosis, treatment planning, monitoring and referral), with a typed, reusable rules engine that explains every risk score and role-based access, on React, TypeScript and Supabase.

### Student Research Assistant, DRDO-Funded Project (Jan 2026 – May 2026)

Hyderabad, India

**Org:** BITS Pilani, Hyderabad

**Note:** Computer Vision Surveillance

- Selected for a defense project funded by DRDO’s Aeronautics Research & Development Board, recognizing human activity from surveillance video in real time.
- Built real-time person detection and tracking with YOLOv11, and trained a temporal convolutional network on NTU RGB+D 3D-skeleton data (<strong>10K+ sequences, 24 actions</strong>) on NVIDIA Tesla T4 GPUs.
- Integrated both modules into one end-to-end activity-recognition system.

### Software Engineering Intern (Oct 2025 – Feb 2026)

Remote

**Org:** Uzox

**Note:** 15M Lifetime Users

- Built production backend for one of Discord’s largest music bots, serving <strong>200K+ MAU</strong> and <strong>3M+ streams/week</strong>.
- Developed RESTful Node.js/Express microservices on Docker and Kubernetes, with service discovery.
- Built a WebSocket sharding layer with caching and load balancing that kept real-time latency <strong>under 50 ms</strong> at peak traffic.

## Research

### HAD-Stack: A Hamiltonian Stackelberg Game for Robust Fraud Detection

**Venue:** IEEE DSAA 2026

- Co-authored (under review) a fraud detector trained as an attacker-vs-defender game with physics-inspired controls.
- Reached <strong>0.9948 AUC</strong> on 26,393 real UPI payments and <strong>halved false alarms</strong> versus a Transformer baseline.

## Projects

### PRISM: Maternal-Health Clinical Decision Support

**Stack:** React, TypeScript, Supabase

- Built a full-stack clinical app for an Indian Council of Medical Research (ICMR) project, guiding doctors through high-risk pregnancy care with a rules engine that explains every risk score.

### Multimodal Agricultural Intelligence Platform

**Stack:** Python, LLMs, RAG

- Built a multilingual AI farming assistant that indexes agricultural documents for semantic retrieval (RAG) and combines answers with live weather data for context-aware advice.

### Smart Hospital Edge AI on FPGA

**Stack:** Verilog, Zynq-7020

- Trained a 1D CNN on MIT-BIH ECG data, quantized it to INT8 (<strong>4x</strong> smaller) with a custom PyTorch pipeline, and ran it in Verilog on a Zynq-7020 FPGA at 100 MHz.

## Skills

- **Languages:** Python, C++, C, Java, JavaScript, TypeScript, Go, Rust, SQL, Verilog
- **Frameworks/Data:** Node.js, Express, FastAPI, React, PostgreSQL, MongoDB, Supabase, REST APIs, WebSockets
- **AI Systems:** LLMs, RAG, agentic AI, knowledge graphs, VLMs, PyTorch, TensorFlow, OpenCV, ONNX, adversarial ML
- **Cloud/Infra:** AWS, Google Cloud, Docker, Kubernetes, CI/CD, Prometheus, Grafana, Git, Linux, CUDA
