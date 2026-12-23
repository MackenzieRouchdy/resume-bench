# Kaixiang (Lucas) Zhuang

[linkedin.com/in/lucaszhuang1210](https://linkedin.com/in/lucaszhuang1210) | [github.com/lucaszhuang1210](https://github.com/lucaszhuang1210)

## Education

### Carnegie Mellon University — M.S. in Software Engineering | Part-Time Program for Working Professionals (Aug. 2026 – Present)

### University of California, Irvine — B.S. in Computer Science; B.S. in Business Information Management (June 2026)

Intelligent Systems (AI) | GPA: 3.92

## Experience

### Founder & Software Engineer — Blux Inc. (AI4Science) (Apr. 2026 – Present)

Irvine, CA

- Founded Blux to reduce the manual coordination involved in biological research, building an AI platform that helps scientists organize research files, delegate tasks to agents, and oversee their execution.
- Worked with biological researchers to understand their day-to-day workflows, identify tasks suitable for automation, and turn their feedback into product requirements and development priorities.
- Architected and built the complete agent workflow, from file access and task execution to persistent memory and human approval; defined permissions and credential handling across the system.
- Unblocked deployment by fixing installation and integration issues in [ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw/pull/10936) and [Nixpkgs](https://github.com/NixOS/nixpkgs/pull/563820); iterated with maintainers through code review until both contributions were approved and merged upstream.

### Software Engineer Intern — Yahoo Finance (Jun. 2025 – Sep. 2025)

Mountain View, CA

- Built an AI financial-analysis service using AWS Bedrock and FastAPI, enabling retail investors to perform professional-style stock valuations and earnings analysis through natural-language questions.
- Designed PostgreSQL/JSONB storage and retrieval for 6,500+ public companies; reduced third-party API usage by 40% and request latency by 200 ms through Redis caching and bulk ingestion.
- Built asynchronous analysis workflows with AWS Lambda and SQS and implemented fallback paths for failed MCP calls, allowing multi-step valuations to continue when external data tools failed.
- Evaluated the service against professional analyst forecasts across the 30 largest public companies by market capitalization, achieving 68% agreement and assessing its ability to reproduce professional valuation judgments.
- Collaborated with frontend, backend, and DevOps teams to integrate and deploy the service, working with CI/CD workflows and infrastructure including Docker, Kubernetes (EKS), and Terraform.

### Software Engineer Intern — Irvine, CA (Jan. 2024 – Mar. 2024)

University of California, Irvine

- Led a team of three in building a distributed search system spanning web crawling, indexing, ranking, storage, and low-latency query serving.
- Architected an N-gram inverted index containing 1.88M MongoDB records, achieving sub-second search retrieval.
- Built a trap-aware crawler that indexed 370,000+ URLs across 55,000+ websites.

## Projects and Research

### Undergraduate Researcher — Irvine, CA (Sep. 2024 – Jun. 2026)

University of California, Irvine

- Built and benchmarked C++/Python multi-agent planners using Conflict-Based Search and imitation learning, reducing total planning time complexity from exponential to linear across thousands of agents.

### Fabflix.Life (Distributed E-Commerce Platform) [[Demo]](https://youtu.be/H_bPcKQV8mA?t=289) | Node.js, Express.js, AWS, Kubernetes, MySQL

- Built a distributed e-commerce platform with Node.js, Express.js, and MySQL, implementing REST APIs and secure transactional workflows.
- Increased throughput by 44% to 11,137 requests per minute in Apache JMeter load tests by deploying with Kubernetes (EKS), Elastic Load Balancing, and Auto Scaling.

## Technical Skills

- **Languages**: Python, Java, JavaScript, C++, C, SQL, Shell/Bash
**AI & Agents**: LLM Agents, LLM/Agent Evaluation, Error Analysis, RAG, MCP, LangChain, AWS Bedrock
**Backend & Data**: FastAPI, Node.js, Express.js, REST APIs, PostgreSQL, MySQL, MongoDB, Redis
**Cloud & Platform**: AWS Lambda, SQS, EKS, Docker, Kubernetes, Terraform, Nix/NixOS, systemd
