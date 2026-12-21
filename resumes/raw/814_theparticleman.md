## [View as PDF](https://drive.google.com/file/d/1OtUiZnqMI3Wi5aXnbKbVMAQ3PH-nRicL/view?usp=sharing) ![Resume QR Code](/images/resume-qr-code.png)

# Jonathan Turner

(801) 360-3510 · jonathan.m.turner@gmail.com

[mythicant.com](https://mythicant.com/) · [github.com/theparticleman](https://github.com/theparticleman) · [linkedin.com/in/jonathan-m-turner](https://www.linkedin.com/in/jonathan-m-turner/)

## Summary

Principal Engineer and software architect with 20+ years designing, building, and untangling complex SaaS and EdTech platforms, from user-facing applications through APIs, data, integrations, authentication, and cloud infrastructure. I learn how whole platforms fit together, map their dependencies and decisions so Product and Engineering can see the impact of a change before it is built, and turn product and UX needs into sustainable technical solutions.

I have partnered with product, UX, and engineering through discovery and solution design, including customer interviews and product analytics. I have also worked closely with curriculum designers at two EdTech companies, designed and taught university courses, advise Snow College's Software Engineering program, and speak frequently at conferences, explaining complex technical structure to technical and nontechnical audiences.

## Core Strengths

- **Platform understanding:** system mapping, dependency analysis, architecture diagrams, architectural decision records (ADRs), domain boundaries and ownership
- **Software craftsmanship and quality:** test-driven development (TDD), automated testing strategy, reducing regressions, maintainable design and refactoring, continuous integration and frequent low-risk deployments, pair and mob programming
- **Security and access:** authentication and single sign-on (SSO), authorization and permissions, API access control, vulnerability remediation, secure handling of learner and customer data
- **APIs, data, and integrations:** REST APIs, event-driven integration (Kafka), data migration, DynamoDB, SQL Server, Postgres, Snowflake
- **Cloud and delivery:** AWS, Azure, Terraform, Kubernetes, deployment pipelines, monitoring and observability (Datadog), incident response
- **Product collaboration:** customer interviews, product analytics (Pendo, Google Analytics), Linear, Kanbanize, Trello

## Experience

### JobNimbus — Principal Engineer, Platform Engineering (2026–Present)

*CRM and project management SaaS for roofing and home-service contractors*

- Led discovery, design, and delivery of a new Files platform service replacing a legacy system. Interviewed internal customers across frontend, Sales, and Core teams to learn how files were actually used, and turned the findings into an API contract reviewed with frontend engineers before implementation began
- Chose the data store (DynamoDB over Postgres), designed the data model, and migrated live production data with continuous sync, moving reads off the legacy store without disrupting existing users
- Designed authorization across services, including record-level permissions, scoped access rules, guest access, service and API key authentication, and expiring download links, with tests that keep existing permission behavior from regressing
- Integrated services through published domain events (Kafka) and drove a cross-service request-tracing standard implemented in shared libraries
- Retired unused API endpoints using usage research and deprecation notices, and led a cross-repository security scan and remediation effort
- Contributed to architecture reviews (payments, supplements, jobs API), the Architecture Community of Practice, and company-wide SDLC and quality strategy; improved monitoring and incident response; mentored and paired with newer engineers

### SamCart — Principal Engineer & Chief Architect (2022–2026)

*E-commerce and checkout SaaS for creators and online businesses*

- Partnered with product, engineering leadership, and operations to align technical investments with business priorities; participated in many customer interviews and used product analytics (Pendo, Google Analytics) to understand feature usage and inform decisions
- Served as chief architect for a multi-product SaaS platform, setting technical direction across backend services, infrastructure, data, and developer tooling
- Clarified domain boundaries, ownership, and service interfaces across a legacy-heavy platform, documented in architectural decision records so teams understood the impact of changes before building
- Established and facilitated a weekly Architecture Guild aligning senior engineers and tech leads on direction, tradeoffs, and long-term strategy
- Led modernization of core services and infrastructure, including long-outdated dependencies, containerized deployments on Kubernetes, safer rollouts, and hands-on refactoring in high-impact areas (auth, payments, messaging, data), and evaluation of third-party authentication providers
- Served as technical escalation point during incidents, led business incident reviews, and reduced repeat incidents through better monitoring, alerting, runbooks, and follow-through
- Strengthened automated testing in legacy areas and reduced flaky tests that blocked deployments; facilitated workshops, trainings, and book groups; interviewed senior candidates and mentored new engineers

### Emmersion — Senior Software Engineer (2020–2022)

*Language assessment platform*

- Worked across every layer of the production platform: frontend (Angular, TypeScript), backend (C#, .NET Core), database (Azure SQL Server), infrastructure, and CI/CD
- Participated in customer interviews and practiced lean product development to shape what the team built
- Helped split a legacy monolith into independently deployable repositories, moved hand-built Azure infrastructure to Terraform, and improved data access performance
- Practiced TDD and expanded automated test coverage as part of everyday development; helped define the hiring process; facilitated weekly product development guilds, book clubs, and coding dojos

### Pluralsight — Software Craftsman & Manager of Platform Engineering (2013–2020)

*Online technology learning platform*

- Helped evolve the learner-facing platform, including learner management and learner data, as engineering grew from 6 developers to 150+ engineers
- Helped lead the migration from a monolith to microservices communicating through synchronous HTTP APIs and asynchronous messaging, letting independent teams deploy on their own, supporting ~1,000 production deployments per month
- Led migration from an on-premises datacenter to AWS, and supported technical integration of multiple acquired companies
- Interviewed internal customers (product teams) and shaped the platform roadmap around their needs; served as primary liaison between platform engineering and the rest of the organization, and worked frequently with curriculum designers
- Managed the platform engineering team (hiring, 1:1s, performance, career development); contributed to major site redesigns and re-architectures; championed TDD, pair programming, and continuous delivery

### Imagine Learning — Senior Software Developer (2010–2013)

*K-12 language and literacy learning*

- Contributed across the full stack of a K-12 learning platform that managed student data, from SQL Server databases to rich client applications, working frequently with curriculum designers to bring learning content into the product
- Built data access, networking, reporting, and media systems for images, audio, animation, and streaming video
- Helped shorten release cycles from 12–18 months to 2 weeks, and advocated unit testing, TDD, CI, pair programming, and code reviews

### Earlier Experience

- **Caselle — Senior Software Developer & Architect (2008–2010):** Architecture team member; modernized the .NET stack, source control, and build systems, introduced unit testing, and supported the move from waterfall to Scrum
- **Neumont University — Instructor (2006–2007):** Taught OOP in C#, databases, .NET development, software methodologies, and design patterns; designed the curriculum for several courses and advised students
- **Aradyme — Software Developer (2005–2006):** Owned major components of large-scale government data conversions (voter registration, offender management)
- **BYU — Research Assistant (2003–2005):** Designed and user-tested interfaces for robot control; co-authored and presented a paper at ICRA 2004

## Education

- **M.S. Computer Science, Brigham Young University (2007).** Thesis: [Obstacle Avoidance and Path Traversal Using Interactive Machine Learning](https://scholarsarchive.byu.edu/etd/1006/)
- **B.S. Computer Science, Brigham Young University (2003)**

## Community, Teaching & Independent Software

- **Speaking:** Frequent speaker at industry conferences and user groups, including Agile Alliance, Agile XP, THAT Conference, OpenWest, Big Mountain Data & Dev, and JetBrains events, on architecture, TDD, CI/CD, mob programming, and software craftsmanship ([presentation videos](https://mythicant.com/blog/presentation-videos)); co-host a YouTube channel demonstrating pair programming, TDD, and refactoring
- **Community leadership:** Co-organizer of the [Utah Software Craftsmanship Group](https://utahsc.org) (since 2015) and the [Software Crafters Unconference](https://scunconf.com) (since 2023, now expanding to twice yearly)
- **Education:** Industry Advisory Board member for Snow College's Software Engineering program (since 2019), providing curriculum feedback; volunteer instructor for United Way–sponsored computing courses for adult learners
- **Independent software:** Built and released public applications, including an Android app with 200,000+ downloads and ~80,000 active installs at peak; ongoing portfolio of web apps, public APIs, developer tooling, and a custom MonoGame-based game engine
