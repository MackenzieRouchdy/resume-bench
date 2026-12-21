# Kevin Brey

**Software Architect** | [kevinbrey.com](https://kevinbrey.com) | [LinkedIn](https://linkedin.com/in/breyk) | [GitHub](https://github.com/manbearwiz)

## Experience

### **Breakthrough Fuel** | _Senior Software Engineer_ | Feb 2026 – Present

**Tech:** React, TypeScript, Node.js, GraphQL, GCP, Bitbucket Pipelines

- Modernizing a large production React codebase while continuing to deliver full-stack product work across GraphQL schemas, resolvers, foundation services, and UI.
- Migrating legacy react-app-rewired, Webpack, and Jest tooling to Vite and Vitest for faster, more modern local development.
- Decomposing the UI monolith into TypeScript project references, enabling faster incremental typechecking with `tsgo`.
- Cut CI pipeline times from >20 minutes to <5 minutes, tightening developer and AI agent feedback loops.
- Implemented PR preview deployments via Cloud Build, providing shareable environments to streamline stakeholder reviews.

### **KBX** | _Frontend Platform Architect_ | Mar 2021 – Feb 2026

**Tech:** Angular, TypeScript, RxJS, Angular Material, single-spa, Storybook, Webpack, Vite, Datadog, GitHub Actions, Docker, AWS (CloudFront, S3, ECS, OpenSearch)

- Led the frontend platform strategy for a large-scale Transportation Management System (TMS), reducing cross-team dependencies and accelerating delivery cycles.
- Architected a unified, framework-agnostic platform using single-spa, native ES modules, and Vite, enabling 10+ product teams to develop and deploy independently.
- Drove incremental framework migrations and library upgrades across 70+ microfrontends using jscodeshift codemods and Angular Schematics, programmatically resolving breaking changes and reducing manual work for product teams.
- Built and maintained shared AuthN/AuthZ, feature flag, and notification modules, lowering the implementation burden for product engineers.
- Authored compiler diagnostics and lint rules that detected architectural anti-patterns and enforced frontend standards across teams.
- Established client-side performance SLIs/SLOs and Datadog observability across an environment of 500+ production microservices, catching Core Web Vitals regressions before production.
- Partnered with UX to build a reusable design system and component library in Storybook, backed by automated visual regression tests.
- Led the Frontend Community of Practice, mentoring senior engineers on RxJS, testing, and client-side performance.
- Migrated CI/CD from Azure Pipelines to GitHub Actions, improving security posture, reducing pipeline complexity, and tightening feedback loops.
- Established AI-assisted workflows and prompts that helped product engineers use LLMs to ship code faster.

### **Beacon Technologies** | _Full-Stack Software Engineer (Consultant)_ | Feb 2019 – Mar 2021 | Appleton, WI

**[KBX Logistics – Visibility](https://kbxtrack.kbxt.cloud/)** • _Full Stack (Angular, RxJS, Elasticsearch, C#, ASP.NET Core, AWS)_

- Developed a real-time freight tracking and supply chain visibility platform serving global logistics operations.
- Designed a scheduled ingestion pipeline to bypass legacy bottlenecks, flattening complex data from "black-box" stored procedures into Elasticsearch.
- Reduced query times from timeouts to milliseconds, enabling sub-second search, paging, and filtering across years of logistics data.
- Delivered previously unattainable visibility into freight movement, giving the business new actionable insights into logistics operations.

### **Omni Resources** | _Software Engineer (Consultant)_ | Jun 2015 – Feb 2019 | Appleton, WI

_Solutions consultant adapting to various tech stacks and team environments across multiple high-impact projects:_

**[Homesite – Quote Refresh](https://autoinsurance1.progressivedirect.com/0/UQA/Quote/AddressEntryPrefillEdit)** • _Frontend (React, Redux, Material-UI, Storybook, Webpack, Swagger Hub, create-react-app)_

- Developed a responsive web application for quoting and purchasing home and renters insurance.
- Designed a single codebase supporting multiple brands with distinct workflows.

**Bankers' Bank – FireSafe** • _Full Stack (Angular, TypeScript, RxJS, Bootstrap 4, Swagger)_

- Developed a document ingestion and search platform for financial record management.
- Created an interface to extract key data from text and PDFs.
- Leveraged Apache Lucene for efficient search and filtering.

**AbbVie – Safety Hub** • _Frontend (Angular, TypeScript, RxJS, Angular Material, Swagger)_

- Delivered a proof-of-concept analytics dashboard for pharmaceutical adverse event data.
- Designed custom interactive visualizations using Angular directives on SVG elements.

**Renaissance – AWS Migration** • _DevOps (C#, AWS (ECS, EC2, RDS), Docker, Terraform, Packer, Linux, Redis, Jenkins)_

- Led migration of Windows services to containerized Linux microservices on AWS, improving reliability, scalability, and cost efficiency.
- Designed and implemented infrastructure as code using Terraform and Packer for repeatable, auditable deployments.
- Built POCs to integrate MongoDB, Redis, Kafka, and RabbitMQ with early ASP.NET Core versions, addressing compatibility gaps.
- Automated CI/CD pipelines with Jenkins to deploy containerized microservices with zero-downtime releases.

**[The Utech Group – illumyx](https://survey.illumyx.com/login)** • _Full Stack (AngularJS, Bootstrap, D3, C#, ASP.NET Core, Azure)_

- Developed a survey and analytics platform that provides insights into corporate culture.
- Built tools for survey distribution, data analysis, and visualization.

**[Miller Welding – Insight Core](https://insight.millerwelds.com/)** • _Full Stack (Knockout, Highcharts, C#, ASP.NET Core, Azure)_

- Enhanced dashboards displaying real-time telemetry data from connected welders.

### **[Mercury Marine – CDS G3](https://service.mercurymarine.com/)** | _Software Developer Intern_ | May 2013 – Dec 2013 | Oshkosh, WI

**Tech:** C#, WPF, .NET, Microsoft SQL Server, C, VMware

- Enhanced a desktop application for configuring and diagnosing engine and vessel control systems.
- Created a CI/CD build server using VMware and JetBrains TeamCity to automate regression testing.
- Debugged applications communicating with embedded systems via CAN bus.

### **[UW Platteville – Economics Research](https://scholar.google.com/citations?user=1ipdzgEAAAAJ&hl=en)** | _Research Software Developer_ | Mar 2011 – May 2013

**Tech:** C++

- Sole developer for an economics research project analyzing the impact of R&D spending.
- Created a console app to generate weighted network models to predict sectoral economic growth based on innovation investment data from IMF and World Bank.

> _More detailed list of employers & projects on [LinkedIn](https://linkedin.com/in/breyk)_

---

## Open Source Contributions

Contributed to major open-source ecosystems to improve developer experience, remove blockers, and modernize tooling.

- **[angular/angular](https://github.com/angular/angular):** Added compiler diagnostics to detect missing imports, helping standalone component migrations.
- **[microsoft/TypeScript](https://github.com/microsoft/TypeScript):** Corrected compiler documentation to address undocumented conditional default values.
- **[tsconfig/bases](https://github.com/tsconfig/bases):** Removed `checkJs` from the `strictest` config so `allowJs` is no longer enabled implicitly.
- **[mui/material-ui](https://github.com/mui/material-ui):** Fixed the `path-imports` codemod by preventing the insertion of unused and broken import paths.
- **[react-resizable](https://github.com/react-grid-layout/react-resizable):** Corrected the resize logic for elements with a locked aspect ratio.
- **[ReactiveX/rxjs](https://github.com/ReactiveX/rxjs):** Fixed type inference in the `partition` operator to preserve type safety.
- **[storybookjs/storybook](https://github.com/storybookjs/storybook):** Resolved Angular-specific bugs in v7 to unblock visual regression testing tools.
- **[compodoc/compodoc](https://github.com/compodoc/compodoc):** Fixed tests so a release could ship with support for signal-based inputs in downstream Storybook.
- **[vitejs/vite](https://github.com/vitejs/vite):** Modernized TypeScript documentation to align with current best practices.

> _Additional contributions on [GitHub](https://github.com/manbearwiz)_

## Education

**B.S. in Software Engineering (ABET Accredited)**
University of Wisconsin–Platteville, 2015

## Technical Skills

### Frontend

- **Languages:** TypeScript, JavaScript, Sass/SCSS
- **Frameworks:** Angular, React, Redux, D3, single-spa
- **Components & Styling:** Tailwind CSS, Angular Material, Material-UI, Bootstrap
- **Tools:** Webpack, Vite, Storybook, create-react-app, esbuild, ESLint, Prettier, Biome, jscodeshift
- **Testing:** Jasmine, Jest, Playwright, Karma, Vitest

### Backend

- **Languages:** C#, Python, Node.js, Java
- **Frameworks:** ASP.NET Core, Express, GraphQL, Starlette

### Data & Search

- **Databases:** PostgreSQL, SQL Server, Redis, MongoDB, MySQL, SQLite
- **Search:** OpenSearch, Elasticsearch, Apache Lucene, MongoDB Atlas Search, MarkLogic

### Infrastructure & DevOps

- **Infrastructure as Code:** Terraform, Packer, CloudFormation
- **Containerization & Orchestration:** Docker, Kubernetes
- **CI/CD:** GitHub Actions, Jenkins, Azure Pipelines, TeamCity, Travis CI
- **Source Control:** Git, GitHub, Bitbucket, Azure DevOps, Apache Subversion

### Observability

- **Datadog:** Dashboards, APM, RUM, SLOs

### Cloud Platforms

- **AWS:** EC2, ECS, Lambda, RDS, S3, CloudFront, ElastiCache, OpenSearch, IAM
- **Azure:** App Services, Functions, Blob Storage, CDN, SQL Database
