# Broderick Rains

Saline, MI | [LinkedIn](https://www.linkedin.com/in/broderick-rains-5a289528a) | [https://bbrains27.github.io/](https://bbrains27.github.io/)

## Education

### University of Michigan – Ann Arbor, MI — GPA: 3.8 / 4.0 (Aug 2023 – May 2027)

Bachelor of Science, Computer Science

- Relevant Coursework: Data Structures and Algorithms, Distributed Systems, Operating Systems, Web Systems, Database Management Systems, Networking, Computer Organization, Theory of Computation

## Experience

### Amazon — Junior Software Development Engineer (Jun 2025 – Present)

Detroit, MI

- Develop the control plane and Apache Flink engine for ~20,000 streaming ETL pipelines, processing billions of records daily from S3, SQS, and Kinesis into internal data lakes, enabling near-real-time analysis.
- Rearchitected failed record notifications into an event-driven flow using S3, SQS, Lambda, and DynamoDB, eliminating 100% of metric inflation from Flink replays while capturing metadata to drive operational insights.
- Consolidated all pipeline-specific destinations into regional, CDK-managed S3 buckets through a publisher worker Lambda and SQS architecture, reducing operational complexity and simplifying policy management.
- Improved failed-record debugging and recovery with S3 Object Lambda Access Points for on-demand decoding, optimized S3 pagination, and redrive scripts across source types; integrated tooling into an agentic workflow using context, API skills, and SOPs to automate triage and redrive, cutting recovery time by 50%.
- Restored and optimized the Flink engine CI/CD pipeline by adding integration tests, versioning sources and sinks, refining CloudWatch alarms, and cutting beta-to-prod deployment time by 60%.

### BASF — Software Engineering Intern (May 2024 – Jun 2025)

Wyandotte, MI

- Built and deployed 3 Python Dash applications using Redis caching and Docker containers, enabling hundreds of engineers and sales representatives to analyze molding and rheology data and simulate material modifications.
- Developed a FastAPI-based RESTful service that proxied technical data sheet queries to Dataverse, supporting programmatic access to thousands of polyurethane system records.
- Built a Power Apps interface to manage polyurethane system records and technical data sheets.

### University of Michigan UROP — Research Assistant (Aug 2023 – Apr 2024)

Ann Arbor, MI

- Assessed functional diversity database reliability in R by cleaning biodiversity data, optimizing Gower dissimilarity matrices, performing Mantel tests, and mapping IUCN data to EPM grids.
- Presented research at the U-M UROP Spring Symposium, earning a Blue Ribbon for research and presentation.

## Projects

### [Distributed Key-Value Store](https://bbrains27.github.io/projects/distributed-key-value-store.html) — Go

- Built a fault-tolerant distributed key-value store in Go using replicated state machines and concurrent Paxos consensus instances, sharding and replicating data across groups while implementing shard reconfiguration, log garbage collection, and shard transfer protocols to preserve linearizability during failures.

### [Pipelined Processor](https://bbrains27.github.io/projects/pipelined-processor.html) — C

- Built a 5-stage pipelined processor simulator for the University of Michigan's LC2K ISA, handling data and control hazards, register forwarding, and branch prediction for assembly instructions.

### Multiprocessor Thread Library — C++

- Implemented a multiprocessor user-level threading library in C++ with preemptive scheduling, context switching, FIFO scheduling, mutexes, and condition variables.
- Coordinated concurrent execution using atomic spinlocks, timer interrupts, and inter-processor interrupts; managed thread stacks and lifetimes with safe resource cleanup.

### [Search Engine](https://bbrains27.github.io/projects/search-engine.html) — Python, Bash, HTML/CSS

- Engineered a scalable search engine by implementing an inverted index of 30,000+ Wikipedia pages using a pipeline of MapReduce programs, a RESTful API, and a UI to return the top 10 search results for a query.

## Technical Skills

- **Languages**: C/C++, Python, Java, Go, JavaScript/TypeScript, HTML/CSS, SQL, R, Bash
**Technologies**: AWS CDK, Apache Flink, Flask, Dash, React, Redis, Docker, JUnit, Cypress, SQLite, Oracle
**Developer Tools**: Git, AWS, CI/CD, Kiro IDE/CLI, Claude
