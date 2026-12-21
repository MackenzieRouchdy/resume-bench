# Parag Gupta

**DevOps Engineer / Site Reliability Engineer**

[gupta.parag@outlook.com](mailto:gupta.parag@outlook.com) | <https://paraggupta10.github.io/> | IN

- **GitHub**: [paraggupta10](https://github.com/paraggupta10)
- **LinkedIn**: [parag-gupta10](https://linkedin.com/in/parag-gupta10)

## Summary

Building resilient infrastructure and automation — from Kubernetes clusters to AI-augmented observability tooling.

## Experience

### Computer Scientist II / I — Adobe (2021-12-01 – Present)

- Built Lens, a Google ADK-based multi-agent assistant that replaces manual Cortex metrics, Splunk log, and MongoDB slow-query/cluster investigation with a single chat interface, using automatic query routing and cross-agent collaboration for AI-driven root cause analysis.
- Rolled out zero-code distributed tracing across a Java microservices platform on Kubernetes, and authored the onboarding runbook adopted org-wide as the standard integration pattern.
- Led tech stack consolidation across environments, achieving $376K in annual cloud savings.
- Developed modular Terraform components that automated multi-environment provisioning, cutting setup time from days to hours.

### Site Reliability Engineer — Media.net (2021-02-01 – 2021-12-01)

- Designed and deployed an on-premises Kubernetes cluster as a secure, multi-tenant CaaS platform, enabling teams to onboard quickly.
- Modernized infrastructure monitoring and implemented a service mesh to enable secure service discovery and simplify application deployment workflows.

### Senior Engineer DataOps — Tokopedia (2019-10-01 – 2021-02-01)

- Designed a secure hybrid cloud network (GCP + Alibaba) with Vault-based secrets management, granular access controls, and full-stack logging.
- Reduced GCP expenses by 30-40% through workload rightsizing, storage optimization, and VM lifecycle automation.

### Engineer DevOps — Paytm (2017-12-01 – 2019-10-01)

- Built and operated a 4,000-core OpenStack cluster for the payments QA environment, and deployed a 50TB Elasticsearch cluster to manage high-throughput user data.
- Automated infrastructure provisioning and config management using Salt and Ansible, reducing deployment errors by 85%.

### Engineer DevOps — TO THE NEW (2016-06-01 – 2017-12-01)

- Designed and containerized application architecture for GRAILS and Angular apps, implementing CI/CD pipelines with Jenkins and orchestrating deployments using Kubernetes.
- Built the highly-available Kubernetes cluster later documented in a published blog post, plus automated backups, DR pipelines, and centralized EFK logging.

## Education

- **UPTU** — B.Tech Information Technology (2012-08-01 – 2016-06-01)

## Skills

- **Cloud & Infrastructure**: AWS, GCP, Azure, Alibaba Cloud, OpenStack, KVM/QEMU/Libvirt, CentOS, Linux (Ubuntu/CentOS) administration, Networking/DNS/SSH/system hardening, etcd, Flannel, Vault, OpenVPN
- **Containers & Orchestration**: Kubernetes, Docker, Istio, API Gateway
- **Configuration Management & IaC**: Terraform, Ansible, Puppet, SaltStack
- **CI/CD & DevOps Automation**: Jenkins, ArgoCD, Airflow
- **Monitoring & Observability**: Prometheus/Grafana-style observability, New Relic, Splunk, ELK Stack, Jaeger, OpenTelemetry
- **Databases & Messaging**: MySQL, PostgreSQL, MongoDB, Aerospike, Redis, SQLite, Kafka
- **Languages & AI Tooling**: Python, Streamlit, OpenAI API, MCP

## Projects

### [AIOps Root Cause Analysis (Patent Pending)](https://paraggupta10.github.io/blog/filing-my-first-patent-application/)

AI-powered system that fuses metrics, logs, and traces into unified structures for intelligent root cause analysis with continuous learning capabilities.

### [Kubernetes HA Cluster](https://www.tothenew.com/blog/how-to-setup-kubernetes-master-ha-on-centos/)

3-master-node highly-available Kubernetes cluster on CentOS: etcd clustering, Flannel overlay networking, and leader-election for the control plane. Documented in a published blog post.

### [Infrastructure as Code](https://github.com/paraggupta10/terraform-mongodbatlas-indexes)

Published, public Terraform module that declaratively manages MongoDB collection indexes from a YAML file - filling a real gap left by the official Atlas provider - with unit tests, a live-database integration test, and CI on every push.

### [Distributed Tracing Platform Rollout](https://paraggupta10.github.io/blog/rolling-out-zero-code-distributed-tracing/)

Built the reference implementation and onboarding runbook for zero-code distributed tracing across a Java microservices platform, adopted org-wide as the standard integration pattern.

### [Cortex VM Analyzer](https://github.com/paraggupta10/cortex-vm-analyzer)

AI-based root cause analysis that compares an unhealthy VM's metrics -- down to the process level -- against a healthy peer to isolate a resource bottleneck, memory leak, or infra issue before app-level debugging.

### [Lens: Multi-Agent Monitoring Assistant](https://github.com/paraggupta10/lens)

Single natural-language interface replacing manual metrics/logs/database investigation across separate tools: coordinator-based routing and autonomous cross-agent collaboration, built on Google's Agent Development Kit (ADK) and not locked to one LLM provider.

### [Cloud Cost Optimization](https://paraggupta10.github.io/blog/cloud-cost-optimization-three-initiatives/)

Reserved-capacity planning for DynamoDB, traffic-aware rightsizing for Aerospike, and a unified multi-cloud cost dashboard -- three initiatives covered in a full write-up.
