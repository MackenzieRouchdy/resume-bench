# Jason Poage

https://jasonpoage.com

## Demographics

- **City:** Panama City
- **State:** FL

## Education

### University of Florida — Bachelor of Science (August 2026 – Expected 2028)

**Program:** Computer Science

**City:** Panama City

**State:** FL

### Gulf Coast State College — Associate of Science (June 2024 – May 2026)

**Program:** Software and Database Developer

**City:** Panama City

**State:** FL

### State College of Florida — Associate of Arts (May 2017)

**Program:** Business

**City:** Bradenton

**State:** FL

## Work history

### Medicare Tier 2 CSR — Maximus (October 2025 – Present)

**Profiles:** swe, systems, backend, fullstack, internal

- Managed advanced escalations requiring precise regulatory interpretation, structured decision trees, and strict compliance with CMS policy frameworks., swe, systems, backend, fullstack
- Handle advanced escalations including HICS complaints, mismarketing and misrepresentation cases, and suspected Original Medicare fraud referrals to Medicare Administrative Contractors., internal
- Process disenrollments and submit retroactive enrollment requests for beneficiaries affected by plan misrepresentation., internal
- Resolve complex inquiries involving denied claims, pharmacy and DME benefit disputes, and eligibility issues by applying Medicare Part A/B/D regulations., internal
- Perform authorizations and maintain strict compliance with HIPAA requirements governing PHI and PII disclosure., swe, systems, backend, fullstack, internal

### Medicare Claims CSR — Maximus (March 2025 – September 2025)

**Profiles:** swe, systems, backend, fullstack, internal

- Received transfers from senior CSRs for complex claims requiring additional regulatory expertise., swe, systems, backend, fullstack, internal
- Conducted three-way calls with pharmacies to investigate and resolve Medicare coverage issues for durable medical equipment and diabetic supplies including CGMs., internal
- Guided beneficiaries through the five-step appeals process for denied hospital and medical claims., internal
- Updated Medicare Secondary Payer records and escalated provider issues when Medicare assignment agreement violations were identified., internal

### Dual Nesting CSR (Temporary Assignment) — Maximus (August 2023 – December 2023)

**Profiles:** swe, systems, backend, fullstack, internal

- Selected as an in-person support resource for newly trained agents, demonstrating trust and expertise recognized by management., swe, systems, backend, fullstack
- Served as an in-person support resource for newly trained agents during their four-week nesting period following classroom training., internal
- Coached agents toward independent escalation routing; primary success metric was agent self-sufficiency rather than reliance on direct assistance., swe, systems, backend, fullstack, internal

### Dual Marketplace/Medicare CSR — Maximus (December 2022 – August 2023)

**Profiles:** internal

- Handled calls across both the Federal Marketplace and 1-800-MEDICARE programs, applying the applicable regulations and CMS database systems for each., internal
- Maintained HIPAA compliance for all interactions involving PHI and PII, including performing beneficiary authorizations., internal

### Marketplace I CSR — Maximus (August 2022 – December 2022)

**Profiles:** internal

- Assisted consumers with completing Federal Marketplace applications, assessing Premium Tax Credit eligibility, and selecting health plans., internal
- Identified and reported potential Marketplace fraud per program guidelines., internal

## Technical projects

### Neural Logic Lab (Capstone)

A high-performance research environment for transpiling Python logic into high-density bytecode (Hexascript IR) for LLM token-efficiency research and supervised fine-tuning dataset generation.

**Profiles:** swe, systems, backend, fullstack

**Featured:** swe, systems, backend, fullstack

**Technologies:** C++20, Python, Svelte 5, TypeScript, FastAPI, WebSockets, SQLAlchemy, Pybind11, Nix, Docker, LLVM

- Architected a modular 5-pass compiler (Lex/Parse, Interning, Linearization, Logic Squeeze, DCE) and custom Tier-0 Virtual Machine with Instruction Set Randomization (ISR) via entropy seeding., swe, systems, backend, fullstack
- Engineered a reactive Svelte 5 N-IDE with real-time WebSocket telemetry, side-by-side bytecode visualization, and dynamic CRUD forms auto-generated from Zod schemas., swe, fullstack
- Built a Python FastAPI gateway using Pybind11 bindings to the C++ core, eliminating subprocess overhead and enabling live compilation telemetry streaming., swe, backend, fullstack
- Established end-to-end type normalization across C++, Python, SQLite, and TypeScript via Pydantic, SQLAlchemy, and Zod, driving the frontend UI directly from shared API contracts., swe, backend, fullstack
- Utilized surgical JSON patching for persistent UI state and themed dashboard management., fullstack

### RootWars

A cyber-warfare RTS simulator built on a custom kernel architecture, featuring a Brainfuck-based bytecode compiler, hardware virtualization, and autonomous NPC agents with distinct AI behaviors.

**Profiles:** swe, systems

**Featured:** systems

**Technologies:** C++, Qt/QML, spdlog, GTest

- Implemented a 3-pass Brainfuck compiler (tokenization, optimization, jump resolution) with peephole rewrites for OP_CLEAR and OP_MOVE_VAL patterns, and a MacroEngine supporting disk-based macro expansion., swe, systems
- Designed a hierarchical BaseKernel with 10+ subsystems (CronDaemon, Firewall, NetworkManager, OrganizationManager, etc.) and a 42-syscall dispatch table mapping CLI commands to a virtual process execution model., swe, systems
- Engineered autonomous BotKernel agents (Script Kiddie, Turtle, Sysadmin) with skill-based loadout shuffling, reaction timers, credit economies, and packet-based attack vectors., swe, systems
- Virtualized /proc and /sys filesystem nodes using runtime lambda generators, syncing VFS state to host storage for live telemetry and forensic inspection., systems

### Real-Time Telemetry Engine

A multi-source systems performance monitor with sub-second polling resolution and a pluggable output ecosystem supporting desktop widgets, status bars, and remote WebSocket streams.

**Profiles:** swe, systems, backend

**Featured:** systems

**Technologies:** C++20, CMake, Nix Flakes, WebSockets, Lua, sol2, nlohmann::json

- Architected a DataStreamProvider model using std::unique_ptr and a PIMPL pipeline pattern to isolate data acquisition (CPU, memory, disk, network, process) from presentation logic., swe, systems, backend
- Implemented jiffies-based delta polling for per-core CPU utilization and bytes-per-second network rates, with SSH-based remote collection via libssh., swe, systems
- Delivered structured output to multiple frontends simultaneously: Eww/Yuck desktop widgets, Waybar JSON tooltips, gtkmm widgets, and raw WebSocket/TCP streams., swe, systems, backend
- Managed build and dependency graph via Nix Flakes for deterministic library versions across development and deployment environments., systems

### Distributed Identity & Kerberos Pipeline

An idempotent automation pipeline for synchronizing a distributed OpenLDAP directory and Kerberos KDC from a central manifest, supporting full RBAC and SSO infrastructure.

**Profiles:** swe, systems, backend

**Featured:** systems

**Technologies:** Python, OpenLDAP, Kerberos, bonsai, pytest, Hypothesis

- Engineered an LDAPTask framework with idempotent ensure_entry/delete_entry operations, applying modifications only when live state diverges from the manifest., swe, systems, backend
- Implemented fine-grained ACLs securing Kerberos principal keys, and bootstrapped the KDC database within LDAP using kdb5_ldap_util., swe, systems
- Built an isolated slapd test harness that spawns and tears down ephemeral LDAP instances for CI/CD validation with full test purity., swe, systems, backend
- Developed an LDAPVisualizer with an integrated fuzzer generating 500+ iterations of malformed DN strings to verify recursive tree-parsing stability., swe, systems, backend

### Self-Hosted Infrastructure & Blog Engine

A fully self-hosted personal infrastructure spanning a Markdown-driven blog engine, centralized SSO identity stack, and hardened multi-node server environment.

**Profiles:** swe, systems, backend, fullstack

**Featured:** systems

**Technologies:** Node.js, Express.js, NGINX, OpenLDAP, Authelia, Kerberos, SSSD, OpenVPN, NixOS

- Engineered a Markdown-driven blog engine using Express.js and Handlebars, decoupling content from presentation and serving static-like delivery from a dynamic Node.js backend., swe, backend, fullstack
- Implemented centralized identity management via OpenLDAP and Authelia with MFA-backed SSO, integrating SSSD and Kerberos across heterogeneous Debian and NixOS nodes., swe, systems
- Administered self-hosted Git, NGINX reverse proxy, and Nextcloud under a unified domain with Let's Encrypt wildcard TLS and mTLS enforcement on sensitive subdomains., swe, systems
- Managed client-side environment reproducibility via NixOS Flakes with remote access hardened through OpenVPN and SSH gateways., systems

### Modular Pipeline Runner

A task-orchestration engine that replaces shell-based build scripts with zero-subprocess overhead for Python-native coordination across cross-language build and test pipelines.

**Profiles:** swe, systems, backend

**Featured:** backend

**Technologies:** Python, Nix Flakes, Bash, pytest, Hypothesis

- Designed a registry-based task hierarchy (SuiteTask/SuiteSubTask) with singleton initialization, dependency resolution, dry-run support, and staged execution lifecycle., swe, systems, backend
- Implemented sh() and sh_thread() shell helpers with real-time I/O streaming, ANSI stripping, and structured ShellOutput for consistent cross-language error handling., swe, systems, backend
- Validated task registry uniqueness, printer state, and bootstrap logic using property-based fuzzing via Hypothesis alongside standard pytest coverage., swe, backend

### Command Orchestration TUI

A terminal-based command browser and execution environment with a modular plugin architecture for workspace discovery, filtering, and multi-mode subprocess launching.

**Profiles:** systems, backend

**Technologies:** Python, prompt_toolkit, asyncio, Nix

- Engineered an interactive TUI using prompt_toolkit with custom dialog logic, modal screens for command editing, and asyncio-driven non-blocking execution loops., swe, systems, backend
- Architected a plugin-based workspace engine supporting Python, Nix, Node.js, and Shell strategies with a filtering pipeline of regex, gitignore, and extension-based rules., swe, systems, backend
- Implemented a PTYManager for raw terminal forking and I/O streaming, with a CommandExecutor that auto-detects terminal emulators and handles PTY allocation for interactive processes., swe, systems
- Integrated a SafeHelpDiscovery layer providing multi-tier command introspection via man pages, Python AST inspection, and Firejail sandboxing., systems

### Multi-Environment Proxy Redirection Layer

A framework-agnostic HTTP proxy redirect system with a shared core logic layer and specialized adapters for both modern FastAPI and legacy CGI execution environments.

**Profiles:** backend, fullstack

**Featured:** backend

**Technologies:** Python, FastAPI, CGI

- Architected a ProxyRedirectBase orchestrator encapsulating redirect state transitions and health-check logic independently of the execution environment., swe, backend, fullstack
- Developed FastAPI and CGI subclass adapters that normalize divergent request/response models into a shared input contract without modifying core logic., swe, backend, fullstack
- Engineered dynamic 301/302 redirect responses with HTML meta-refresh bodies, standardized CGI headers, and custom 503 error templates for unreachable backends., swe, backend
- Integrated a contextual debug logger targeting both a rotating log file and stderr fallback for tracing redirect flows across complex routing paths., backend

### Infrastructure Health & Availability Pipeline

A dependency-aware service health monitor with automated restart recovery, SMTP failure alerting, and a mock-heavy test suite validating multi-point failure scenarios.

**Profiles:** swe, systems, backend

**Technologies:** Python, pytest, SMTP, systemd

- Engineered a sequential dependency chain (slapd → SSSD → Authelia → NGINX) ensuring root-cause isolation before checking dependent application layers., swe, systems, backend
- Implemented ServiceTask, PortTask, and ServicePortTask primitives combining systemctl status checks, TCP socket probes, and journalctl forensics on retry exhaustion., swe, systems, backend
- Built a pluggable SMTP notification engine using Python dataclasses for clean separation of operational config from the core diagnostic logic., swe, backend
- Validated retry loops, socket failure simulation, and pipeline composition using unittest with heavy patch/Mock coverage across multi-point failure scenarios., swe, backend

### Full-Stack Accounting & Budgeting Engine

A hierarchical budget and transaction management system built on recursive SQL logic and the double-entry accounting equation, currently being revived with a modernized backend and API-as-a-service architecture.

**Profiles:** swe, backend, fullstack

**Featured:** fullstack

**Technologies:** Node.js, Express.js, React, SQL, Puppeteer, Mocha

- Architected a recursive CTE-based budget model resolving complex parent-child hierarchies with dynamic property inheritance across nested budget categories., swe, backend, fullstack
- Enforced the double-entry accounting equation (Assets = Liabilities + Equity) at the data model level to guarantee structural financial integrity across all system nodes., swe, backend, fullstack
- Built automated bank data ingestion via Puppeteer request interception, and a RESTful API with dedicated endpoints for full transaction lifecycle management., swe, backend, fullstack
- Validated endpoint security and logic accuracy with a Mocha and Axios integration test suite covering GET/POST/DELETE cycles., swe, backend

### Lisp-Style Interpreter

A lightweight, deterministic state engine and internal DSL built to explore language design, recursive descent parsing, and manual memory management in C.

**Profiles:** systems

**Technologies:** C, AST Manipulation, Recursive Descent Parsing

- Implemented a recursive descent parser producing a structured AST for a Lisp-style grammar., swe, systems
- Managed all memory allocation and deallocation manually, enforcing strict ownership and deallocation discipline., systems
- Designed the interpreter as a deterministic state machine to explore minimal language runtime semantics., swe, systems

## Skills

- **Languages:** C++, C, Python, HTML, CSS, JavaScript, TypeScript, Bash, Nix, SQL, MySQL, PostgreSQL, Haskell, PHP, Lua, Git, SSH, TOML
- **Tools:** git, yarn, npm, tmux, zsh, fish, corepack, storybook, cmake, ninja, ollama, Uvicorn, Helm
- **Frameworks:** Svelte, React, Prompt Toolkit, Sequelize, SQLAlchemy, Knex.js, pypind11, FastApi, Pydantic, Zod, Node.js
- **Operating systems:** NixOS (Primary), Arch Linux, Debian, Fedora, Windows 10, Windows 11
- **Infrastructure and admin:** Kerberos, LDAP, SSSD, Raspberry Pi Hosting, Docker, Kubernetes, NGINX, Tailscale, Jenkins
- **Methodologies:** Agile Development, Test-Driven Development (TDD), Automated Fuzzing, 5-Pass Compiler Design, Systematic Debugging, Atomic Deployment
