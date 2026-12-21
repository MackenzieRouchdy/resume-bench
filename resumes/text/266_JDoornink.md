# Josef Doornink

**Senior SRE/Platform Engineer**

[jdoorarg@gmail.com](mailto:jdoorarg@gmail.com) | 1.503.927.0358 | <https://jdoornink.github.io/>

- **LinkedIn**: [josefdoornink](https://www.linkedin.com/in/josefdoornink/)
- **GitHub**: [JDoornink](https://github.com/JDoornink)

## Summary

Senior SRE/Platform Engineer with 10+ years of experience building reliable cloud infrastructure, Kubernetes platforms, observability systems, and deployment automation, now specializing in AI/ML systems. Currently developing telemetry and evaluation infrastructure for a production agentic platform using OpenTelemetry, New Relic, and Langfuse. CKS/CKA certified, with an earlier decade in FDA-cleared medical hardware that produced 10 peer-reviewed publications and two U.S. patents and shaped a rigorous approach to reliability in complex systems.

## Experience

### Lead Site Reliability Engineer — Trimble (Jan 2019 – Present)

- Leading the observability and evaluation architecture for a production .NET-based AI financial assistant, instrumenting agent workflows with OpenTelemetry and integrating New Relic and Langfuse to provide performance, reliability, and quality metrics across a 25+ engineer organization.
- Architected and operated AKS production environments supporting 30+ microservices, 14K+ daily requests, and a 99.9% uptime SLA for an HRIS product generating $8.3M+ in ARR and 43% YoY growth.
- Implemented New Relic distributed tracing and service-level monitoring, improving visibility across distributed systems and reducing mean time to resolution by 50%.
- Automated infrastructure and operational workflows using Python and Go, eliminating 80+ hours of monthly manual work and increasing deployment velocity by 3x.
- Built an Azure DevOps release orchestration workflow for 15+ microservices across five to seven environments, simplifying version selection, coordinating multi-service deployments, and providing a consistent rollback mechanism.
- Led Kubernetes capacity planning and scaling strategies that supported a 200% increase in production traffic without compromising platform reliability.
- Managed 100+ Azure cloud resources through Terraform and implemented Kubernetes security controls supporting SOC 2 compliance.

### Software Developer II — Trimble (Oct 2018 – Jan 2019)

- Developed .NET and Angular SaaS applications and helped migrate legacy on-premises products to Azure, contributing to Trimble’s transition toward cloud-based delivery.

### Software Developer I — Trimble (Mar 2018 – Oct 2018)

- Built and optimized RESTful APIs for multi-tenant applications serving thousands of users, with a focus on performance, scalability, and tenant isolation.

### Software Developer I — Onfulfillment (Mar 2014 – Mar 2018)

B2B marketing technology and global fulfillment company

- Engineered a multi-tenant B2B e-commerce and fulfillment platform using .NET, C#, and SQL Server, integrating third-party SaaS APIs to support customer ordering and fulfillment workflows.
- Led the migration of a legacy codebase to a greenfield platform, improving application response times by 40% as measured through New Relic APM while increasing scalability and maintainability.

### Biomechanical Research Engineer II — Legacy Biomechanics Research Lab (Feb 2007 – Jan 2013)

- Led testing and product development for a multimillion-dollar NIH-funded research program advancing bone-fixation technologies and FDA-regulated medical devices.
- Designed and executed biomechanical testing that contributed to 10 peer-reviewed publications and two U.S. patents.

### Quality Assurance Associate — Google (Sep 2006 – Nov 2007)

- Evaluated search-result relevance and digital advertising layouts, providing quality insights to distributed web development teams to improve accuracy and user experience.

## Education

- **University of California, Davis**
- **California State University, Chico**

## Skills

- **AI Safety & Agent Infrastructure**: MCP Servers, OPA Gatekeeper, Human-in-the-Loop Gating, Agentic Workflows, LLM-Powered RCA, Eval Infrastructure, Drift Detection
- **GPU Infrastructure & LLM Serving**: vLLM, GPU Sizing & Capacity Planning, KV Cache Tuning, Model Quantization (AWQ), KEDA / HPA Autoscaling, Inference Load Testing, GPU Node Pools (AKS)
- **MLOps & Distributed Training**: LLM Model Serving, ML Pipelines, Distributed Training Systems, Azure Machine Learning, Vertex AI, Model Finetuning Systems
- **Observability & Reliability**: New Relic, Azure Monitor, Distributed Tracing, CI/CD Pipelines, GitHub Actions, Performance Profiling, Incident Response, Prometheus, Grafana, Azure DevOps, Langfuse
- **Core Technologies**: Kubernetes (AKS), Docker, Terraform, Azure, AWS, GCP, Kafka, Python, Go/Golang, Bash, C#, SQL, Helm, YAML

## Projects

### Reason Benefit AI Corporation, Lead MLOps Engineer

- Architected and built an AKS-based ML training and inference platform for an early-stage AI company, establishing the foundational cloud architecture required to move toward production.
- Designed Azure resource-management patterns for distributed model training, balancing infrastructure cost, workload reliability, and research iteration speed.
- Built automated training pipelines, validation checks, and reliability safeguards from the ground up, translating evolving research requirements into repeatable infrastructure that allowed the team to experiment faster.

### [vLLM on Kubernetes: GPU Sizing & Autoscaling](https://github.com/JDoornink/vLLM_on_K8s)

- Deployed Qwen2.5-7B-Instruct-AWQ with vLLM across Azure A10 GPU nodes, creating a reproducible Kubernetes environment for cloud-based LLM inference.
- Implemented event-driven autoscaling with KEDA and workload monitoring through Prometheus and Grafana, identifying and resolving scaling flaps caused by an unsuitable autoscaling signal.
- Published a three-part Dev.to guide covering GPU selection based on model weights and KV-cache requirements, inference deployment, and reliable autoscaling.

### [K8gentS, Guardrailed Kubernetes RCA Agent](https://github.com/JDoornink/K8gentS)

- Built an agentic Kubernetes root-cause analysis tool that uses Gemini to diagnose cluster failures and recommend remediation actions.
- Added code-enforced safety controls through confidence thresholds, human approval gates, RBAC, and OPA Gatekeeper policies, creating clear boundaries around AI-generated actions.
- Exposed diagnostic capabilities through an MCP server and published the project on the official MCP Registry, with documented failure modes and confidence-calibration tradeoffs.

### [OmniSight-Core, Agent-Driven ML Reliability](https://github.com/JDoornink/OmniSight-Core)

- Built a multimodal semantic video search engine using CLIP embeddings and Qdrant, enabling natural-language queries such as “find a red truck at night.”
- Instrumented model and system health using Prometheus and Evidently AI to detect performance degradation and embedding drift.
- Integrated an LLM-based reliability agent that interprets monitoring signals and triggers retraining workflows through GitHub Actions, extending the guardrailed automation approach developed in K8gentS.

### [Agent-Lint-CLI, Security Analysis for AI Agents](https://github.com/JDoornink/agent-lint)

- Built and published a Python CLI that validates MCP servers and scans AI-agent implementations for security vulnerabilities.
- Added configurable security levels and threshold-based failure conditions, enabling automated security enforcement within CI/CD pipelines.
- Generated SARIF-compatible results for integration with existing code-scanning and security tools; released publicly on PyPI as Agent-Lint-CLI.

## Publications

- Far cortical locking can reduce stiffness of locked plating constructs while retaining construct strength — M Bottlang, J Doornink, DC Fitzpatrick, SM Madey — The Journal of Bone and Joint Surgery (JBJS) — 2009
- A nonlocking end screw can decrease fracture risk caused by locked plating in the osteoporotic diaphysis — M Bottlang, J Doornink, GD Byrd, DC Fitzpatrick, SM Madey — The Journal of Bone and Joint Surgery (JBJS) — 2009
- Relative stability of conventional and locked plating fixation in a model of the osteoporotic femoral diaphysis — DC Fitzpatrick, J Doornink, SM Madey, M Bottlang — Clinical Biomechanics — 2009
- Far cortical locking can improve healing of fractures stabilized with locking plates — M Bottlang, M Lesser, J Koerber, J Doornink, B von Rechenberg, P Augat, DC Fitzpatrick, SM Madey, JL Marsh — The Journal of Bone and Joint Surgery (JBJS) — 2010
- Effects of construct stiffness on healing of fractures stabilized with locking plates — M Bottlang, J Doornink, TJ Lujan, DC Fitzpatrick, JL Marsh, P Augat, B von Rechenberg, M Lesser, SM Madey — The Journal of Bone and Joint Surgery (JBJS) — 2010
- Effects of hybrid plating with locked and nonlocked screws on the strength of locked plating constructs in the osteoporotic diaphysis — J Doornink, DC Fitzpatrick, S Boldhaus, SM Madey, M Bottlang — Journal of Trauma and Acute Care Surgery — 2010
- Far cortical locking enables flexible fixation with periarticular locking plates — J Doornink, DC Fitzpatrick, SM Madey, M Bottlang — Journal of Orthopaedic Trauma — 2011
- Biplanar fixation of a locking plate in the diaphysis improves construct strength — PJ Denard, J Doornink, D Phelan, SM Madey, DC Fitzpatrick, M Bottlang — Clinical Biomechanics — 2011
- Rapid cVEMP and oVEMP responses elicited by a novel head striker and recording device — PA Wackym, JA Ratigan, JD Birck, SH Johnson, J Doornink, M Bottlang, SK Gardiner, FO Black — Otology & Neurotology — 2012
- Dynamic fixation of distal femur fractures using far cortical locking screws: a prospective observational study — M Bottlang, DC Fitzpatrick, D Sheerin, E Kubiak, R Gellman, C Vande Zandschulp, J Doornink, K Earley, SM Madey — Journal of Orthopaedic Trauma — 2014
