# Dmitry V

**Production Engineer, trading infrastructure**

[paskal.07@gmail.com](mailto:paskal.07@gmail.com) | +31645790406 | Amsterdam, NL

- **GitHub**: [paskal](https://github.com/paskal)
- **LinkedIn**: [Dmitry V](https://www.linkedin.com/in/verhoturov/)

## Summary

10+ years of reliability and infrastructure work: now trading infrastructure at a proprietary trading firm, before that hardware lifecycle at Meta, travel at Booking.com and real-time adtech at IPonWeb.

At Meta, drove fleet decommissioning across data centres serving billions of users (up to 12x faster end-to-end) and delivered the data-sanitisation flow enabling the first automated server-swap path for next-generation AI training hardware. At Booking.com, led reliability for the largest revenue-generating department and grew a team from 2 to 7 engineers. At IPonWeb, reduced company-wide daily alerts from 200 to under 10 for systems processing millions of transactions per minute.

Specialize in incident management process design, toil reduction, and making on-call sustainable. Comfortable operating in high-ambiguity environments where goals need to be discovered, not just executed.

Daily Claude Code user, mostly for non-coding problems: chasing the long tail of investigations and issues there was never time for.

Active open-source contributor with focus on simple, readable, easy-to-develop code, mostly Go.

## Experience

### Production Engineer, Infrastructure — Pinely (2026-09-01 – Present)

### Production Engineer — Meta (2024-07-08 – 2026-09-01)

Production Engineer on the infrastructure orchestration platform managing fleet lifecycle (servers, switches, racks) across data centres serving billions of users. Owned end-to-end a major hardware provisioning/unprovisioning workflow domain spanning multiple platform teams.

- Owned fleet decommissioning workflow end-to-end; authored an RFC unifying five separate implementations and drove rollout across 7+ partner teams. Cut faulty-switch-rack decommission time ~12x (≈2 days to under 4 hours), with ~6x median and ~3x tail-percentile latency improvements across the broader flow.
- Delivered the data-sanitisation flow enabling the first automated server-swap path for next-generation AI training hardware repair flows; saved multi-million USD annually by sanitising drives in place instead of destroying them.
- Extended the provisioning platform to support a new high-density compute chassis, enabling hardware repairs with 2 servers instead of 8 — a 75% efficiency gain for the repair workflow.
- Closed a data-safety gap by eliminating every known case of unverified media leaving the secure-erasure path across the decommissioning pipeline.
- Drove fleet-wide migration of the asset management control plane to a newer protocol across multiple platform teams, unblocking the AI workload provisioning pipeline.
- Implemented an abstraction layer in the workflow orchestration system (C++, Python, Go, PHP) letting AI hardware teams onboard new compute platforms without changes from the platform team.
- Designed coordination between two workflow systems that were stepping on each other during switch repair; eliminated ~1000 manual tickets per year.
- Set the multi-team unprovisioning reliability strategy and influenced a partner team's half-year roadmaps to align with it, coordinating change across 7+ infrastructure teams.
- Closed 10 site-wide incidents and 880+ on-call tasks in a single year as primary owner or contributor; tripled problem coverage by authoring new detector configurations while keeping on-call noise-to-signal ratio healthy (under 8% false positives and unactionables over rolling 90-day windows).
- Shipped ~50 changes across internal AI coding-agent integrations (terminal session manager, alert triage agent, on-call shift summarisation, inline diff review TUI); published an internal case study and mentored teammates on prompt and skill design.
- Mentored 4+ engineers through onboarding and helped seed a new infrastructure engineering team following an international relocation — creating onboarding materials, monitoring dashboards, and alerting strategy; conducted systems/troubleshooting and coding interview panels.

### Senior Site Reliability Engineer, ABU Reliability — Booking.com (2022-04-01 – 2024-06-01)

Led reliability for the Accommodations Business Unit, Booking.com's largest revenue-generating department handling core customer and partner-facing services.

- Grew SRE team from 2 to 7 engineers; established processes for incident response, on-call rotations, and cross-team collaboration.
- Ranked consistently in top 5 Puppet contributors company-wide through weekly improvements to infrastructure code.
- Conducted 100+ technical interviews in 2022; iterated on interview process based on candidate and panel feedback.
- Participated in on-call rotations at team, department, and company-wide levels for critical production systems.
- Drove engineering promotions process improvements; ran peer case review groups with dozens of participants.

### Senior Site Reliability Engineer, Private Cloud Adoption — Booking.com (2021-04-01 – 2022-03-31)

Technical Project Manager for migrating a major internal team to private cloud platform. Bridged vendor products with internal tooling.

- Owned project delivery end-to-end: stakeholder negotiations, Architecture Design Records, timeline management.
- Built trust with customer team through hands-on technical work, then transitioned project to permanent ownership.

### Site Reliability Engineer, Image Service and Email Infrastructure — Booking.com (2020-07-01 – 2021-03-31)

Owned reliability for image serving and transactional email delivery infrastructure.

- Reduced maintenance and toil from 90% to 60% of team time across three teams through automation.
- Led pet-to-cattle infrastructure migration; improved signal-to-noise ratio in alerting for multiple teams.

### Site Reliability Engineer, Cloud Security — Booking.com (2019-03-01 – 2020-06-30)

Designed and implemented security controls for cloud migration balancing compliance requirements with developer experience. Delivered SOx compliance measures while supporting hundreds of developers.

### Monitoring Team Lead — IPonWeb (acquired by Criteo) (2015-02-01 – 2019-02-28)

Built and led the monitoring function for a 300+ person adtech company processing millions of transactions per minute across AWS and GCP.

- Reduced daily company-wide incident alerts from 200 to 5-10 through better instrumentation and alert design.
- Established and led 8-person team across 3 cities; introduced ITIL-based incident management (still in use).
- Built incident management statistics and visualization systems; produced documentation and training videos.
- Final 6 months: transitioned to DevOps team, implemented Prometheus monitoring, shipped internal and open-source Helm charts.

### Senior System Engineer — Telecom Content Provider (2014-01-01 – 2015-01-31)

Client integration and support. Monitoring, application troubleshooting, network investigations. Automation with Bash, Perl, Python.

### System Administration — Earlier Roles (2009-04-01 – 2013-12-31)

System administration at SMBs; one year compulsory military service (2012-2013).

## Education

- **Synergy University** — Master's degree Information Security (2006-09-01 – 2012-06-01)

## Skills

- **Time Sync & Bare Metal**: PTP (IEEE 1588), linuxptp, chrony / NTP, GNSS receivers and grandmasters, PTP-capable NICs, hardware timestamping, Bare-metal Linux
- **Hardware & Fleet**: Fleet Lifecycle Automation, Decommissioning Workflows, Repair Orchestration, Hardware Provisioning
- **Languages & Tools**: Go (primary), Python, C++, PHP, Bash, TypeScript
- **Observability**: Incident Management, On-call Process Design, Alert Tuning, Detector Authoring
- **Infrastructure**: Kubernetes, Terraform, Puppet, Docker, Helm
- **Practices**: Site Reliability Engineering, Infrastructure as Code, Technical Project Management
- **Cloud**: AWS, GCP

## Interests

- Skydiving
- Fiction (English and Russian classics, sci-fi)
