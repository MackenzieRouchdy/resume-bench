# Muhamed Isabegovic

**Staff Engineer**

[info@muhamed.at](mailto:info@muhamed.at) | <https://muhamed.at> | Vienna, AT

- **LinkedIn**: [muhamed-isabegovic](https://linkedin.com/in/muhamed-isabegovic)
- **X**: [m_isabegovic](https://x.com/m_isabegovic)
- **GitHub**: [misabegovic](https://github.com/misabegovic)

## Summary

I make software and lead the teams that make it, and have for ten years. Lately that means AI features in hiring software and data pipelines with AI agents; before that, SaaS products in Ruby on Rails and trading systems in C++. I work with agents writing the code and engineers reviewing it, and I build open-source tools that keep that code reliable.

## Experience

### Staff Engineer and Founder — Isabegovic Muhamed e.U. (2024-01 – Present)

My own company. Since 2025 I have worked through it on B2B contracts as a staff engineer and technical lead. It also runs my product Usput.ba and RubyConf Austria, and it ran EuRuKo 2024 while I was at Meisterlabs. The work is grouped below.

### A data platform with AI agents, from proof of concept to production — Isabegovic Muhamed e.U.

As staff engineer, working inside a client's team through an engineering consultancy.

- Took over a proof-of-concept data platform with AI agents and, with my team, brought it to stable production, with observability for its pipelines and agents. Worked inside the client's team and helped set its technical direction.
- Built the data pipelines on Azure and Microsoft Fabric in a medallion architecture: PySpark notebooks combine the sources, and knowledge graphs in FalkorDB are built on the result.
- Built AI agents on OpenAI models in Microsoft Foundry that enrich and classify the data. They make fast, typed decisions through OpenAI's Decisions API and reach the graph and the data as tools through MCP servers.
- Introduced AI-native delivery in my team: agents write the code; engineers shape the work and review the result. Helped the client's engineers bring AI into their own development lifecycle.

### AI features in hiring software — Isabegovic Muhamed e.U.

As AI product developer for a large applicant tracking system, on Rails and Ember.js.

- Owned AI features from pitch and spec to rollout and measurement, working in Shape Up.
- Shipped a feature that requests missing information to all customers: it detects what an application is missing, drafts a short questionnaire for the candidate with an LLM, saves the answers to the application and re-runs screening.
- Rebuilt AI screening on the product's trigger system, so recruiters can screen at any stage and save criteria on job templates. Backfilled every company and rolled it out to all customers behind Flipper feature flags.
- Moved the prompts for the AI features into Langfuse, with datasets, LLM judges and live scoring of production traffic. Ran A/B experiments there between prompt and model versions and promoted the winners.
- Shipped a customer-requested feature that moves candidates automatically according to the screening outcome. Made screening wait for CV parsing, so no candidate is screened before their CV has been read.

### Consulting for an early-stage speech-to-text product — Isabegovic Muhamed e.U.

AI work, architecture review, and product vision with the founder.

### Technical lead through an acquisition — Isabegovic Muhamed e.U.

At a seed-stage AI startup in recruiting, acquired shortly after I joined.

- Led two teams, one on our Rails product and one on the acquirer's Node.js/TypeScript product, and owned delivery jointly with a product manager.
- Merged the two products after the acquisition: a single Vue.js frontend, one shared database for clients and login sessions, and common ATS integrations, with new functionality shipped behind Flipper flags.
- Co-built and maintained the event-driven system on Redis Pub/Sub that connects the two stacks and that new functionality is built on, with Google Cloud Tasks as a fallback and to manage workload.
- Built the data pipelines that import jobs, candidates and applications from 20+ applicant tracking systems, normalise them into one model and pass them on to the AI features. The AI features worked the same for every client, and adding a new ATS needed no new code elsewhere.
- Introduced spec-driven development: features are written up as specs and agreed first, then implemented with coding agents and reviewed by engineers.
- Owned DevOps and CI/CD on Google Cloud, including monitoring and observability for the parts my teams ran. Ran integration and background jobs on Google Cloud Functions, triggered by events, queues or a schedule.

### Founder and AI Engineer — Usput.ba

A travel guide to Bosnia and Herzegovina with thousands of visits a month, which I build and run alone on Rails and Hotwire, deployed with Kamal. It is where I first try AI features with real users, behind Flipper flags.

- Built retrieval-augmented generation (RAG) on pgvector: descriptions, audio-tour scripts and itineraries are written from records retrieved from a places API and the site's own database, not from the model's memory.
- Built the LLM layer on RubyLLM with schema-enforced structured output, layered retries, JSON repair and versioned prompts, configured for OpenAI, Anthropic and Google Gemini models.
- Wrote an MCP server in plain Ruby, with tests and a rule-based validator that catches invented details in the records the model creates.

### Conference organiser — EuRuKo 2024; founder of RubyConf Austria and GoatConf

- EuRuKo 2024, Sarajevo: 3 days, 3 tracks, 50 speakers from 25+ countries, 700 attendees.
- RubyConf Austria 2026, Vienna: 13 speakers and ~200 attendees, with workshops and a community day built around a treasure hunt app I wrote (hunt.rubyconf.at).
- Led EuRuKo 2024 and RubyConf Austria 2026 end to end, budget and sponsorships included, with a small volunteer team. GoatConf follows in Tuzla in June 2027.

### Senior Software Engineer — Meisterlabs (2021-11 – 2024-12)

Maker of MindMeister and MeisterTask. I worked on MindMeister and the accounts system, in Rails and React, with MySQL and Sidekiq.

- Proposed, designed and built a plans and permissions system shared by Accounts, MindMeister and MeisterTask. It replaced feature checks hardcoded across the apps, so the product team could set up plans and run billing experiments without developer time.
- Built MindMeister product features for three years, behind Flipper feature flags, and ran A/B experiments across markets: pricing and plans, paywalls and upgrade prompts, onboarding and sign-up, and new features before release.
- Maintained, monitored and expanded the Kubernetes setup for MindMeister: its dashboards, metrics and alerts, the Helm charts and deployment configuration, and new services and environments. Split backend and frontend deployments into separate pipelines, so the frontend went from weekly releases tied to the backend to daily ones.

### Engineering Manager — Experfy (2019-10 – 2021-07)

An ATS for tech and data-science hiring: three Ember.js apps on a Ruby on Rails monolith, with PostgreSQL on Kubernetes. I had joined as a junior engineer in 2016 and returned to lead engineering.

- Led the engineering team as it grew from about 12 to about 30 engineers across backend, frontend and DevOps, fully remote across seven time zones. I reported to the founders.
- Formed an architecture committee; its members became the tech leads I trusted to shape the work and lead delivery.
- Stayed hands-on: built core backend features and the recruiter and candidate dashboards, reviewed code, and worked on the API between the Ember.js apps and the Rails monolith, framework upgrades, database and performance, and on infrastructure and CI/CD with the DevOps engineer.
- Agreed priorities, timelines and trade-offs with the founders, product, design and sales, and ran sprint, roadmap and release planning, retrospectives and the rules for code review.
- Designed the hiring process and, for the engineers I hired, ran the technical interviews, made the decisions and onboarded them.

### C++ Software Engineer — Marvelsoft (2018-01 – 2019-09)

Fintech building real-time trading software.

- Built trading algorithms and worked on the traders' analytics platform, in C++ on a real-time actor-model system (C++ Actor Framework).
- Built a Python test environment that emulated markets and trading systems, to test algorithms without live markets.

### Junior Software Engineer — Experfy (2016 – 2017)

## Education

- **TU Wien (Vienna University of Technology)** — Master's studies, on hold Software Engineering & Internet Computing; Business Informatics (2022 – 2025)
- **IPI Akademija (International Business-Information Academy), Tuzla** — BSc Information Technology (2016 – 2019)

## Skills

- **Product and AI**: LLM features, AI agents, RAG, LLM evaluation, Structured outputs, Decision models, Prompt management, Langfuse, MCP, RubyLLM, OpenAI SDK, Microsoft Foundry, pgvector
- **Architecture and leadership**: Software architecture, Technical leadership, Spec-driven development, Event-driven architecture, Data modelling, Research and development
- **Data**: Data engineering, Knowledge graphs, Data integration, Medallion architecture, Microsoft Fabric, PySpark, FalkorDB
- **Backend**: Ruby on Rails, Ruby, Node.js, TypeScript, Go, Rust, Python, C++, PostgreSQL, MySQL, Redis, Sidekiq
- **Frontend**: Hotwire, JavaScript, Vue.js, Ember.js, React
- **Infrastructure and DevEx**: Google Cloud, Cloud Functions, Azure, Kubernetes, CI/CD, Kamal, Docker, Helm, Observability
- **Ways of working**: A/B experiments, Feature flags (Flipper), Shape Up, AI-native delivery, AI SDLC transformation

## Projects

### empty-shell

A starting repository for projects run with a coding agent: rules, checks and an empty wiki, with enola, tabula and taha inside.

### enola

Checks a codebase against its architecture rules in CI. I built its rule system and maintain four Ruby gems for Rails teams.

### tabula

A Rust tool that keeps a project's memory and decisions as plain files in git, and judges finished work against what was decided.

### taha

Runs a coding agent unattended within a set mandate and returns finished, checked work.

### enola-guides

Guides to enola for Rails, Ember.js, Python, TypeScript, Go and Rust, with a catalogue of 26 architecture laws. Ten releases since August 2026, on RubyGems, npm, PyPI and crates.io.

### treasure_hunt

A location-based treasure hunt for conferences, built on Rails 8.1 for RubyConf Austria 2026. MIT licence.

## Languages

- Bosnian — native
- English — C2 (full professional)
- German — B1 (limited working)
- Spanish — A2 (elementary)

## Volunteer

- BH Futures Foundation — Mentor and team lead, Human Potential & Learning — 2018-05 — 2021-09
- Zemlja Djece — Volunteer, "Stariji brat, starija sestra" — 2016-11 — 2017-07
