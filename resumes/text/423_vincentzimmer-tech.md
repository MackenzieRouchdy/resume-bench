# Vincent Zimmer

**Full-Stack Software Engineer**

<https://vincentzimmer.tech>

- **GitHub**: [vincentzimmer-tech](https://github.com/vincentzimmer-tech)
- **LinkedIn**: [vincentzimmer-tech](https://www.linkedin.com/in/vincentzimmer-tech)

## Summary

I'm a full-stack software engineer who enjoys building things all the way through, from the interface someone actually clicks on to the backend quietly doing the work behind it. These days I'm the Lead Full-Stack Software Engineer on RxPulseSolutions's LTC Insight 360, a Next.js SaaS platform that helps 25 corporations, 150+ facilities, and 150+ users stay compliant and prepare for inspections. I own the React frontend, the GraphQL API, the serverless business logic on AWS, and the custom CLI tooling, and I find practical ways to use AI, like turning plans of correction that took one to two days into minutes. Before that I spent almost two years at Ecumen building a healthcare platform for tracking patient antibiotics and infections, and I graduated from Saint Cloud State University with a Bachelor of Science in Software Engineering. I'm always looking to learn something new and I care about building things that are genuinely useful to the people who use them.

## Experience

### Lead Full-Stack Software Engineer (Independent Contractor) — RxPulseSolutions (2023-12 – Present)

I own delivery of LTC Insight 360, a full-stack SaaS platform built with Next.js that helps 25 corporations, 150+ facilities, and 150+ users stay compliant and prepare for inspections. Facilities upload CMS citations directly, and each one runs through a custom parsing API, with AI stepping in when the parser reaches a format it can't handle. The platform also pulls in publicly available citations so users can spot trends in their area, and the reporting engine covers everything from simple filters for deficiencies and plans of correction to reports that roll data up across a corporation's facilities. Beyond citations, it helps teams track audits, mock surveys, training plans, and policies. My work spans the React frontend, the GraphQL API, serverless business logic, and CLI tooling.

- A DynamoDB data model spans corporations, facilities, audits, citations, mock surveys, training plans, and policies, with Cognito enforcing access controls across the platform
- SSR safe GraphQL clients, validated server actions, and IndexedDB caching serve almost all repeat data requests from the client cache and improve perceived page responsiveness
- AI workflows process 10 to 20 CMS citation PDFs each week. The parser succeeds without AI fallback about 90% of the time, and generated plans of correction reduce work that previously took one to two days to minutes before review
- AI generated training plans and presentations reduce work that previously took days or weeks to minutes, while reports that once took hours are available instantly
- A custom Node CLI handles DynamoDB attribute updates and cross table data transfers. Playwright tests cover user roles, subscriptions, main workflows, page loads, and error states, catching regressions before release
- Opt in Cognito SMS onboarding includes 10DLC registration and SNS text opt outs, providing an alternative when email restrictions block account setup. No delivery failures have been observed

### Full-Stack Software Engineer — Ecumen (2021-09 – 2023-03)

I built UI and backend features for a healthcare SaaS platform used across Ecumen facilities and licensed to other facilities, helping staff track patient antibiotics and infections.

- I delivered features such as visitor contact tracing from planning through testing and deployment, reducing manual coordination for facility staff
- I shipped one or two features per monthly release, tested core nurse infection reporting workflows, and manually deployed each HIPAA compliant facility site
- I built a map builder for facilities with 20 to 200 beds and multiple floors, cutting infection map setup from hours to minutes during onboarding and floor plan changes

### Intern Software Engineer — Ecumen (2021-06 – 2021-09)

## Education

- **Saint Cloud State University** — Bachelor of Science Software Engineering (2022-08)

## Skills

- **AI**: Claude, Copilot, Gemini, GitHub Copilot, Hugging Face, OpenAI, OpenRouter, Prompt Design, TensorFlow
- **API & Architecture**: AJAX, GraphQL API, Microservices, Object-Oriented Programming, OpenAPI, RESTful API, Scalability, Serverless Architecture, Software Architecture, System Design
- **Authentication & Security**: CORS, CSRF, JWT, MFA/TOTP, OAuth 2.0, OIDC, Rate Limiting, SAML, Secrets Management, SQL Injection, TLS/SSL, XSS Prevention
- **AWS**: Amplify, Amplify CLI, Amplify Hosting, API Gateway, Application Load Balancer (ALB), AppSync, Aurora, AWS SDK, Bedrock, Certificate Manager (ACM), CloudFormation, CloudFront, CloudTrail, CloudWatch, Cognito, DynamoDB, Elastic Cloud Compute (EC2), Elastic Container Registry (ECR), Elastic Container Service (ECS), ElastiCache, End User Messaging, Fargate, IAM Identity Center, Identity & Access Management (IAM), Key Management Service, Lambda, Parameter Store, Secrets Manager, Simple Email Service (SES), Simple Notification Service (SNS), Simple Storage Service (S3), Virtual Private Cloud (VPC), Web Application Firewall (WAF)
- **Cloud & Infrastructure**: CI/CD, Cloudflare Pages, Cloudflare Workers, Containerization, Docker, GitHub, Infrastructure as Code (IaC), Podman, Wrangler
- **Databases**: Drizzle ORM, DynamoDB, IndexedDB, MongoDB, MySQL, PostgreSQL, Redis, SQLite
- **Design**: Figma, Linearity Curve, Responsive Design, UI Design
- **Editors & IDEs**: Android Studio, Eclipse, IntelliJ, VSCode, Xcode, Zed
- **Frameworks**: Django, Express, Flask, Flutter, Framer Motion, Heroicons, Hono, JQuery, MaterialUI, MDX Editor, Next.js, Nivo Charts, React, React Context, React PDF Renderer, React Server Components, Server Actions, Server-Side Rendering (SSR), Single Page Application (SPA), State Management, Tailwind CSS, WordPress, Zod
- **Languages**: C++, CSS, Dart, HTML, Java, JavaScript, LaTeX, PHP, Python, SQL, TypeScript
- **Operating Systems & Platforms**: Android, iOS, Jira, Linux, MacOS, VMWare, Windows
- **Runtimes & Tooling**: Babel, Custom CLI Tooling, Cypress, ESLint, Integration Testing, Node.js, npm, OpenNext, PapaParse, Playwright, Pulumi, Serverless Stack Toolkit (SST), Turbopack, Vite, Webpack
- **Software Practices**: Agile/Scrum, Performance Optimization, Search Engine Optimization (SEO), UML

## Projects

### LTC Insight 360 Admin

A separate Next.js administration site for the LTC Insight 360 project at RxPulseSolutions, with its own deployment. It lets the client manage corporations, facilities, users, subscriptions, metadata, and deployment status across four AWS environments, including password resets without developer support.

- A middleware proxy and centralized access gate validate Cognito sessions and exchange ID tokens for scoped credentials before administrative calls. No cross environment access has been detected
- Infrastructure is managed with SST, AWS SSO, OpenNext, Lambda, and CloudFront across four product environments, with maintenance releases delivered every one to two months and straightforward rollbacks
- Cognito provides MFA, TOTP enrollment, and invite based account creation, making new account setup easier for users
- A status page retrieves fresh AppSync data on every page load and can trigger redeployments from the interface

### [Portfolio Website (Current)](https://github.com/vincentzimmer-tech/portfolio)

This website is built with Vite, React, and Tailwind CSS. It uses a custom React component library and a serverless backend to serve content and handle form submissions.

### [Portfolio Website (Previous Version)](https://github.com/vincentzimmer-tech/portfolio/tree/1c0d9aae96bdeeca238f514e3db3d037d0a15ff3)

A previous version of this website, built with Webpack and vanilla HTML, CSS, and JavaScript.

### Capstone at SCSU

I was part of an agile team that built a desktop and mobile website counting and classifying vehicles on a road and pulling road conditions from a webcam, for the Upper Great Plains Transportation Institute at NDSU.

- I took an active role in business events, helped refine stakeholder requirements and shape the context model, ran demos, and contributed to the software documentation
- I built the UI for user management, and labeled and classified images for the machine learning model
- We worked in two week agile sprints with near daily standups, biweekly status updates and demos with stakeholders, and biweekly class presentations

### [Emoji Translator](https://github.com/vincentzimmer-tech/Emoji-Translator)

Part of a team for a Human Computer Interaction course that built an Android app translating text into emojis, with an emphasis on the frontend.

### Netflix Recommender

Part of a team for a Data Mining course that built a website recommending Netflix titles based on how similar their descriptions were in a dataset.

### Undergraduate Applied Research at SCSU

Part of an agile team that built a mobile app letting users request lawn and snow services from a local provider, similar to Uber.

## Languages

- English — Native
