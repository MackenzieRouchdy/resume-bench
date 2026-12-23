# Mannan Shukla

Sunnyvale, CA · U.S. Citizen · [mannan.dev](https://mannan.dev/)

[[phone redacted]](tel:[phone redacted]· [[email redacted]](mailto:[email redacted]) · [linkedin.com/in/mannanshukla](https://linkedin.com/in/mannanshukla) · [github.com/mannanshukla](https://github.com/mannanshukla)

## Experience

### Founder & Engineer [Jul 2026 - Present]{.date}

**spawnpoint** · San Francisco, CA · [getspawnpoint.com](https://getspawnpoint.com)

Built a hosting platform that lets developers deploy apps from Claude Code or Codex and share private links.

- Wrote a Go MCP server with 41 tools for deploying apps, provisioning databases and inspecting logs.
- Built a 35-task eval suite to tune prompts, cutting Qwen 3.5 4B file input errors from 13 to 4 in 7 paired runs.
- Shipped scheduled jobs and app transfers after a consultant requested nightly exports and client handoffs.
- Added route-level access controls so Auth0-protected apps could receive third-party webhooks.
- Reconciled Stripe webhooks with live subscriptions to prevent stale events from restoring canceled plans.
- Cut median deploy time for a 4 MB app from [93 to 72 seconds](https://getspawnpoint.com/blog/the-machine-makes-the-first-move/) by bundling its files into one download.
- Moved deployment state from memory to PostgreSQL so rollouts survive control plane restarts.

### Software Engineer [Jul 2025 - Jul 2026]{.date}

**Voltage Park / Lightning AI** · San Francisco, CA and Redmond, WA

Built software for the fleet and inference platforms and served on call for production NVIDIA H100 clusters.

- Wrote Kubernetes controllers in Go to recover GPU inference replicas by replaying DynamoDB events.
- Cut vLLM rollouts from 10-30 minutes to seconds with a Go sidecar that reloaded model weights in place.
- Released the VP Cloud Python SDK so developers could manage GPU fleets and trigger node remediation.
- Built a client-side S3 load balancer with lock-free request tracking and failover across VAST nodes.
- Provisioned and operated multi-tenant Kubernetes clusters with Terraform, Helm and Argo CD.
- Resolved GPU scheduling and storage incidents and traced DNS failures through Cilium and CoreDNS.
- Automated Slurm node drains and repair tickets for ECC errors, PCIe faults, overheating and NCCL stalls.

## Projects

### Bring Your Own Model

- Built a Kubernetes-native inference platform using NVIDIA Dynamo and vLLM to serve Hugging Face models.
- Implemented a Go operator for GPU memory admission, model replacement and automatic rollback.

## Technical Skills

**Languages** Go, Python, TypeScript, Bash\
**Backend & APIs** Node.js, PostgreSQL, DynamoDB, OpenAPI, OAuth 2.1, Auth0, Stripe, Model Context Protocol\
**Platform** Linux, AWS (EC2, S3, RDS), Kubernetes, Docker, Helm, Terraform, Argo CD, GitHub Actions\
**GPU systems** Slurm, NVIDIA GPU Operator, CUDA, NCCL, NVIDIA Dynamo, vLLM, PyTorch, Hugging Face\
**Site reliability** Prometheus, Grafana, DCGM, CloudWatch, Cilium, CoreDNS, WireGuard, incident response

## Education

### Rutgers University - New Brunswick [May 2025]{.date}

Bachelor of Science in Computer Science, cum laude · President, Student Linux User Group ([SLUG](https://ruslug.org/))
