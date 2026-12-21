# Julio Gutierrez

**Staff Software Engineer**

[cv@julioguti.dev](mailto:cv@julioguti.dev) | <https://julioguti.dev> | Austin, Texas, US

- **GitHub**: [bubuntux](https://github.com/bubuntux)
- **LinkedIn**: [julio-guti](https://www.linkedin.com/in/julio-guti)
- **Docker**: [bubuntux](https://hub.docker.com/u/bubuntux)

## Summary

Staff Software Engineer with over 15 years of experience in designing and building scalable and reliable systems. Proficient in a wide range of technologies including Java, Python, and AWS. Passionate about mentorship and leveraging AI to solve complex problems. When not at the keyboard, I am a proud father of three, a board game enthusiast, and an avid self-hoster.

## Experience

### Staff Software Engineer — Indeed (2021-10-11 – Present)

Staff engineer on a model-serving platform team, building and operating the self-hosted small language model inference stack and leading cost, reliability, and migration initiatives across partner teams.

- Designed and delivered the company's first self-hosted SLM inference platform end-to-end, taking it from architecture review through production across multiple use cases in Matching, AI Sourcing, Trust & Safety, and Recruit JP at 3–4x lower latency than external APIs: vLLM-based, drop-in OpenAI Chat Completions API, LoRA adapter serving, FP8 quantization, schema-constrained structured outputs, per-use-case isolation, and KEDA autoscaling.
- Migrated production workloads off external LLM vendors onto the platform, saving over $7M annually: cut a 60M request/day generation workload's cost by 87% (~$5.8M/year, including ~$30k/month from FP8 quantization alone), p99 latency from 6.6s to 1.6s, and 5xx errors ~130x at quality parity, and cut a fine-tuned ranking model's serving cost by 93% (~$1.34M/year) ramped to 100% of traffic.
- Delivered inline query embeddings on the live job-search path at ~20ms p95, a latency budget third-party embedding APIs (~500ms p90) could not meet.
- Productionized fine-tuned SLM rerankers at flat online latency, shipping a 44% NDCG@10 gain (63% fewer bad results) on search and driving +33.8% Jobseeker GoodMatch, -27.3% Employer BadMatch, and +5.7% apply rate on AI Sourcing while optimizing serving to cut ~$17k/month and free ~16 GPUs.
- Architected self-service SLM onboarding by integrating the inference platform into the internal model API and standardizing single-LoRA and off-the-shelf model deployment pipelines with the training platform team, eliminating manual GitOps edits and platform-team handoffs.
- Led the platform's full lifecycle from an accepted architecture design review through production deployment, standing up 2 new repositories, service-to-service authentication, and 3 Production Readiness Reviews that standardized onboarding for new use cases.
- Adopted genai-bench for inference benchmarking and contributed a bug fix back to the open source project.
- Kept the ranking rollout healthy through A/B testing, resolving production issues in real time, implementing warmup orchestration to cut cold-start latency, and tuning KEDA downscaling to absorb cron-driven traffic spikes.
- Contributed key design input to the LLM proxy integration, shaping the routing layer through which client teams consume the inference platform.
- Spearheaded cost-saving initiatives delivering over $3.6M in annual savings, including sunsetting a legacy email alerts product (~$1.7M/year), cutting the team's AWS account costs (~$1.44M/year), smoothing weekly email-send traffic spikes (~$360k/year), and removing unused data builders (~$180k/year).
- Traced a GPU cost-attribution bug misreporting spend across every GPU deployment in the company, driving the cross-team investigation and proposing the fix.
- Managed platform-wide GPU capacity during supply crunches, delivering the capacity modeling used to raise AWS EC2 GPU quotas, partnering with Cloud Economics and Finance to validate ~$592k/month in gross SLM savings, and flagging ~$194k/month in uncovered g7e instance spend.
- Led the migration of bidding models onto the shared model-serving platform as the single point of contact for the initiative, establishing SLO monitoring and shadow testing for safe rollout, and consolidated bidding onto a global cluster, simplifying deployments and improving CPU utilization.
- Built the custom cache integration in the index service with shadow traffic and Datadog monitoring to unblock Homepage and SERP multi-target model rollouts, establishing the integration template reused by subsequent migrations.
- Resolved training/serving feature skew across index and bidding services for the Japan bidding model rollout, and built dataset validation tooling to verify the migration of SERP training datasets to the Unified Data Store.
- Drove the creation of comprehensive monitoring dashboards and SLOs for critical services, enhancing system observability and reliability.
- Owned and resolved an 11-month availability failure in a business-critical data pipeline, coordinating 3 engineers and an intern across 5 partner teams, migrating 3 of its indexes to AWS, and restoring the model refresh cadence to daily.
- Built the data-comparison tooling that validated those AWS index migrations within a 1% deviation, adopted by every team performing the migration.
- Led the migration of SERP second-phase scoring off the index service onto the shared model-serving platform, from design through implementation, across three partner teams.
- Led the handover of an entire product area to a new team, writing the transition documentation, running knowledge-sharing sessions, and onboarding their engineers into the on-call rotation.
- Identified and drove company-wide storage savings, including disabling versioning on outbox S3 buckets (2.2PB reclaimed, ~$29k/month) and applying lifecycle policies to analytics buckets.
- Pioneered research into Java 21 with Generational ZGC, documenting the findings and a benchmarking plan for adoption across the platform's services.
- Stepped up as team lead, mentored and onboarded numerous engineers and an intern, and supported the growth of 4+ engineers through regular 1:1s.
- Co-created a new pair programming interview, building the questions and defining the scoring signals, removing 2 interviews from each candidate's loop.
- Set the team's AI-assisted engineering practice, building an internal Claude Code plugin marketplace used by teammates and running demos and knowledge-sharing sessions on a spec-driven, agent-assisted workflow that other engineers adopted as their own.
- Corrected the team's testing strategy: wrote the proposal that became a team objective and guided a QA engineer in raising unit test coverage on a core service from under 10% to over 90%.
- Presented the team's technical direction and business impact to senior engineering leadership, and authored the runbooks, load-testing tools, and wiki documentation the team onboards from.
- Acted as a key technical partner and point of contact for numerous cross-functional teams, unblocking critical initiatives and ensuring successful project delivery.
- Improved developer productivity by enabling caching and incremental builds on a Gradle task used in every Java build company-wide, cutting time spent on it by 30%.

### Senior Software Engineer — Natera (2020-10-11 – 2021-10-11)

Developed and maintained Java-based invoicing systems and client communication platforms

- Engineered a serverless application empowering patients and clinics to manage communication preferences
- Enhanced application performance by implementing query optimization, pagination, and data caching strategies
- Spearheaded the migration to a newer, more secure version of Spring Boot, mitigating security vulnerabilities

### Lead Software Engineer — Switchfly (2017-02-01 – 2020-10-01)

As a Lead Software Engineer on a travel platform, I focused on integrating and optimizing third-party connections to expand market reach and enhance system capabilities.

- Led a team of four developers, providing technical guidance and overseeing project execution to success
- Expanded market reach by integrating with external hotel, car, insurance, and flight systems in multiple countries
- Architected and implemented a new system design to accelerate the integration of third-party APIs

### Software Engineer — Nearsoft (2011-08-01 – 2017-02-01)

Contributed to a variety of software development projects, focusing on technology migrations, CI/CD optimization, and platform enhancements

- Participated in multiple technology migrations including SVN to Git, Maven to Gradle, and Java 7 to Java 8
- Optimized the development feedback loop by parallelizing CI/CD pipelines using Jenkins
- Contributed to the development and enhancement of a travel platform system

### Software Engineer — FEMSA (2011-03-01 – 2011-07-01)

Contributed to the development and migration of Point of Sale (POS) applications for a major retail chain

- Developed and maintained a Point of Sale (POS) application for OXXO, the biggest chain store in Mexico
- Participated in the migration of the POS system from Fortran to Java, ensuring seamless transition and improved performance
- Contributed to the migration of build systems from Ant to Maven, enhancing project management and build automation

### Software Engineer — S&C Constructores de Sistemas (2010-01-01 – 2011-02-01)

Contributed to IT outsourcing projects, focusing on e-invoice systems and platform consolidation

- Established a new business line by building an e-invoice system that integrated with a CMS and regulatory entities
- Implemented a proper branching strategy that consolidated different client implementations into one platform
- Contributed to the development and maintenance of a Content Management System (CMS)

### Game developer — Playful Interactive (2010-08 – 2010-11)

Main developer for a mobile platforming game

- Led the development of a mobile platforming game, overseeing all technical aspects from conception to implementation
- Utilized Unity 3D, C#, and JavaScript to build core game mechanics, user interfaces, and interactive elements
- Contributed to a dynamic and engaging gaming experience for mobile users

### Software Engineer (Internship) — Expert Sistemas Computacionales (2009-02 – 2009-07)

Contributed to a patient and human resource management system, focusing on bug fixes and performance optimization

- Fixed critical bugs in a Java-based patient and human resource management system
- Optimized PostgreSQL database connections for improved system performance and responsiveness
- Gained experience in enterprise application development, database interaction, and performance tuning

### Software Engineer (Internship) — Marcatel International (2008-08 – 2009-01)

Designed and implemented an inventory system to manage equipment and maintenance schedules

- Developed a comprehensive inventory system using .NET C# to track equipment, streamlining maintenance planning and record-keeping
- Enabled efficient scheduling of preventive maintenance by providing clear visibility into equipment status and service requirements
- Contributed to improving operational efficiency by ensuring timely maintenance and reducing equipment downtime

### Software Engineer (Internship) — Block Networks (2008-05 – 2008-07)

Contributed to the development and quality assurance of point-of-sale systems

- Resolved critical bugs in point-of-sale applications using C# and .NET, improving system stability and user experience
- Developed and implemented automated test scripts to ensure software quality and accelerate the testing cycle
- Gained practical experience in software development lifecycle, debugging, and quality assurance processes

## Education

- **Facultad de Ciencias Físico Matemáticas, UANL** — Bachelor of Science Computer Science (2005-03-01 – 2009-12-01)

## Skills

- **Java**: Java SE, Java EE, Spring, Spring Boot, Kotlin, Scala
- **Python**: PyTorch, TensorFlow
- **Rust**: actix-web, SeaORM, serde, Tokio
- **Go**: Generics, Containers
- **JavaScript**: React, Node.js, jQuery, CoffeeScript, TypeScript
- **Web Development**: HTML, CSS, Microservices, REST
- **Cloud & DevOps**: AWS, CI/CD, Docker, Git, Jenkins, Kubernetes, KEDA, Linux, Terraform, GitHub, Bash, Datadog
- **Databases**: SQL, PostgreSQL, MySQL, DynamoDB, Couchbase, MongoDB, Hadoop
- **AI/ML**: SLM, LLM, vLLM, LoRA, Triton, Generative AI, CNN, DNN, FP8 Quantization, GPU Serving, Fine-tuning, Embeddings
- **AI Tooling**: Claude Code, Gemini, Agentic Coding Workflows, Spec-Driven Development, MCP
- **.NET**: C#
- **Game Development**: Unity
- **Mobile Development**: Android, Java
- **Nix**: NixOS, Flakes, flake-parts, Home Manager, sops

## Projects

### [den](https://github.com/bubuntux/den)

Personal multi-host NixOS configuration managed as a Nix flake

- Declarative config for a dev laptop, a family machine and a NAS: Home Manager, encrypted secrets, CI-checked builds
- Assembles every host from auto-discovered flake-parts modules using the dendritic pattern

### [NordVPN container](https://github.com/bubuntux/nordvpn)

Official NordVPN client in a Docker container; it makes routing traffic through the NordVPN network easy and secure with an integrated iptables kill switch

- 18M+ downloads
- 800+ stars
- 200+ forks

### [Nordlynx container](https://github.com/bubuntux/nordlynx)

NordLynx is a technology built around the WireGuard® VPN protocol, making routing traffic through the NordVPN network easy and secure

- 225k+ downloads
- 250+ stars
- 50+ forks

### [JUPR](https://github.com/bubuntux/whatsapp_to_dupr)

A WhatsApp bot that scans group chats, parses pickleball match results and exports them to DUPR, the universal pickleball rating platform

- Implemented a WhatsApp bot that scans messages in group chats, parses matches and exports them to DUPR

### [Poker Engine](https://github.com/bubuntux/poker-engine)

A Java engine that runs Texas hold 'em hands, evaluating and ranking players' hands to resolve a showdown

- 35+ stars
- 28+ forks

### Rocks

1st place winner at Unearthed Denver 2017

- Designed a system to filter out low-quality minerals using machine learning and a tomato-sorting-like machine
- Trained a convolutional neural network to classify minerals

### Bitcoin Payment Connector

Enabled a travel platform to accept Bitcoin payments

- People's Choice Award winner
- Integration with Coinbase and TestNet

### [Boardless Games](https://github.com/bubuntux/boardless-games-meteor)

A multiplayer framework to play board games on phones

- Supported games: Love Letter and The Resistance
- 2nd place winner
- Rewrote the original hackathon build on Meteor

### [Element-web container](https://github.com/bubuntux/element-web)

Element (formerly Vector/Riot) is a web client for Matrix, an open network for secure, decentralized communication

- 3.6M+ downloads across the riot-web and element-web images

### [Protorrent](https://github.com/bubuntux/protorrent)

Proton VPN + qBittorrent container

- Pre-configured to prevent IP leaks
- 2.8k+ downloads

### [Somechat](https://github.com/bubuntux/somechat)

A chat program that connects to multiple chat networks

- Support for Whatsapp and Facebook

### [Easy workflow generator](https://github.com/bubuntux/easyworkflowgenerator)

A jQuery plugin to generate flow charts

### [Jaturalquimia](https://code.google.com/archive/p/jaturalquimia)

A Naturalquimia clone for Android

- [Gameplay demo on YouTube](https://www.youtube.com/watch?v=q7Wfw8XhEAM)

## Certificates

- Oracle Certified Professional, Java EE 5 Web Component Developer — 2013-11-19 — https://www.credly.com/badges/7a58ac90-8119-485d-bd8a-83f0d3e6c69f — Oracle
- Oracle Certified Professional, Java SE 6 Programmer — 2011-03-23 — https://www.credly.com/badges/35fd49cb-90a9-42bd-981f-f64ff37f2655 — Oracle
- Certified SAFe® 4 Agile Software Engineer — 2019-10-22 — https://www.credly.com/badges/0840fede-90d5-4af9-8dd6-4a4bd41f072a — SAFe by Scaled Agile, Inc
- Spring 5.0 and Spring Boot 2.0 New Features — 2020-03-12 — https://www.linkedin.com/learning/certificates/4e6d727e9810872c4ac81b0afbec96019841248b30afcd76366d3d9ab394260d — LinkedIn
- Spring: Design Patterns — 2020-03-02 — https://www.linkedin.com/learning/certificates/06f3e5cf12a330fb5988f790c0a2ceb3acc14602f254064169b45066d199d49f — LinkedIn
- Docker for Developers — 2020-02-05 — https://www.linkedin.com/learning/certificates/43d293727d1d3109a1fcdd4ef520e6af17ed854024e40196275c48e6b287ec39 — LinkedIn
- Docker for Java Developers — 2020-02-06 — https://www.linkedin.com/learning/certificates/bd30b667330a74592e804c7575ea92700e9dd5d184a58bdedcb355a3bdf87db0 — LinkedIn
- Git Intermediate Techniques — 2020-02-20 — https://www.linkedin.com/learning/certificates/bb6e0b92b61d885c3343d1da3209efe352584d34e9cf34acab51f4ac4f4503a0 — LinkedIn
- Git for Teams — 2020-02-21 — https://www.linkedin.com/learning/certificates/ce2e4c08aedc48fc7e91846627281d6b74aeb909a22a17e7bbd3a6b1119d520c — LinkedIn
- Kubernetes: Microservices — 2020-02-25 — https://www.linkedin.com/learning/certificates/7e39d5ffd6fc570855515664df23ec24e7b18a88081e8bdb26fd924da356a6d6 — LinkedIn
- Learning Terraform — 2020-02-15 — https://www.linkedin.com/learning/certificates/600cd18c5f54d29ba89fbf279d300107cea6440f6bcf80a2207dcd2defb5a89d — LinkedIn
- Microservices Foundations — 2020-02-04 — https://www.linkedin.com/learning/certificates/87d8ee2ef7b4a38a99988f8b52a41f7345c59f5645ba69822e18c5252bcb7776 — LinkedIn
- Spring Boot Essential Training — 2020-02-26 — https://www.linkedin.com/learning/certificates/c62fc3f52e481b3244ea3fb8cd856c6e596192bda0aec395ba28ab8599776f40 — LinkedIn
- Succeeding in DevOps — 2020-02-14 — https://www.linkedin.com/learning/certificates/3eb5ab3ce0a933c265bfbe45c2a4e1a0c5bdd4bfbac5e3e0e1128ce68869c494 — LinkedIn

## Publications

- SLM infra at Indeed (talk) — Indeed, Austin — 2026-07 — Presented the serving side of Indeed's small language model stack: platform capabilities, production cost and latency case studies, and guidance on when fine-tuning and self-hosting pay off over a third-party API.
- SLM at Indeed (talk) — SciCon, Indeed's internal science conference — 2025-12 — Introduced self-hosted small language model inference at Indeed and the first production use cases running on it.

## Languages

- English — Full Professional
- Spanish — Native speaker

## Volunteer

- genai-bench — Benchmarking tool for LLM serving — Contributor — https://github.com/sgl-project/genai-bench
- BlueBuild — The BlueBuild project creates accessible tools for you to create, configure & build custom images of atomic Fedora distributions. — Contributor — https://github.com/blue-build
- NixOS — Declarative builds and deployments — Contributor — https://github.com/NixOS
- Universal Blue — Custom Operating System Images — Contributor — https://github.com/ublue-os
- Distrobox — Use any Linux distribution inside your terminal — Contributor — https://github.com/89luca89/distrobox
- Gluetun — VPN client in a thin Docker container for multiple VPN providers, written in Go — Contributor — https://github.com/qdm12/gluetun
- Datafaker — Library generates fake data — Contributor — https://github.com/datafaker-net/datafaker
- vim-numbertoggle — Toggles between hybrid and absolute line numbers automatically — Contributor — https://github.com/jeffkreeftmeijer/vim-numbertoggle
- intl-tel-input — JavaScript plugin for entering and validating international telephone numbers — Contributor — https://github.com/jackocnr/intl-tel-input
- Antergos/Cnchi — Graphical Installer for Antergos Linux — Contributor — https://github.com/Antergos/Cnchi
- PlayN — PlayN is a cross-platform Java game development library written in Java — Contributor — https://github.com/threerings/playn
- ScribeJava — Simple OAuth client Java lib — https://github.com/scribejava/scribejava — Contributor
- TestNG — Contributor — TestNG is a testing framework inspired from JUnit and NUnit but introducing some new functionalities that make it more powerful and easier to use. — https://github.com/testng-team/testng
- Emesene — Contributor — https://github.com/emesene/emesene — Emesene is an instant messenger capable of connecting to various networks.

## Interests

- Boardgames
- Self-host
- Pickleball
