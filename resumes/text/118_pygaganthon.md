# Gagandeep Singh Jossan

Seattle, WA | gagan1994508@gmail.com | (214) 984-6527 | [linkedin.com/in/gagansingh508](https://linkedin.com/in/gagansingh508)

## Summary

Backend software engineer with 6+ years of software development experience building high-throughput, event-driven systems in Java, Spring Boot, Kafka and AWS, plus 2 years as a product manager. Own the database and transaction pipeline for a loyalty platform handling about 10M transactions a day.

## Skills

- **Programming Languages:** Java (17/21), Python, SQL
- **Frameworks:** Spring Boot, Spring Data JPA, Resilience4j, Gradle
- **Databases & Search:** PostgreSQL, Amazon Aurora, Amazon DynamoDB, MongoDB, Elasticsearch
- **Messaging & Streaming:** Apache Kafka (Confluent, Avro), Apache Flink, Amazon Simple Queue Service (SQS)
- **Cloud Services:** Amazon Web Services (AWS): RDS, S3, Lambda, Step Functions, API Gateway, Glue, Secrets Manager, CloudWatch, CloudTrail
- **DevOps & Observability:** Docker, Kubernetes, Terraform, Argo Rollouts, GitHub Actions, GitLab continuous integration and continuous delivery (CI/CD), New Relic, Splunk
- **AI Tools:** Claude, GitHub Copilot, Gemini, LLM APIs, generative AI, prompt engineering
- **Practices:** Agile/Scrum, unit testing, code review, mentoring, cross-functional collaboration

## Professional Experience

### Software Engineer II — Nordstrom (July 2022 - Present)

Seattle, WA

- Own the Kafka transaction pipeline and Aurora PostgreSQL database for a loyalty platform processing about 10M transactions a day across 350+ stores; domain lead for both across all loyalty squads
- Cut loyalty profile lookup latency 20x (p95 200ms to under 10ms) across about 9M daily calls by designing a DynamoDB cache with write-through updates, conditional writes and drift detection; led the rollout with the vendor team, including feature flags, observability and drift alerts (New Relic, Splunk)
- Led the design of dual-topic routing for 20+ Kafka event types, enabling zero-downtime migration and instant rollback via feature flags
- Led the design of asynchronous event publishing on a bounded thread pool sized for 5x peak load, so bursts never block application programming interface (API) responses or drop events: failed events go to S3 for replay and to a dead letter queue (DLQ) for alerting
- Restored correct points and spend for about 840K customer returns (about $100M) by leading automated deduplication across three systems
- Restored service during a P1 cascade failure in the lookup service (connection-pool hot-spotting, missing timeouts) by diagnosing the root cause and shipping graceful-degradation fixes under active incident pressure
- Hardened the service after the incident with circuit breakers, timeouts, 2.5x more database connection capacity, liveness probes decoupled from the business-traffic executor, and thread pools right-sized from TPS analysis
- Cut production rollback time from 40-50 to about 7 minutes by building a rollback pipeline and canary releases (Argo Rollouts), and wrote the deployment and testing standards the team now follows
- Secured service APIs for 50+ consuming teams by rolling out authentication on AWS API Gateway, and Kafka streams with OAuth (SASL, Okta)
- Cut storage cost 5x by moving historical data to S3, plus pagination across PostgreSQL and S3 that keeps the client API unchanged

### Software Engineer I — Nordstrom (April 2021 - July 2022)

Seattle, WA

- Built a POC in Apache Flink that predicts in real time which customers will watch a salesperson's video; adopted as an internal reference implementation
- Migrated five experimentation services to Kubernetes and onboarded seven to enterprise reliability standards
- Led the design review for a real-time insights platform and built its serverless data pipelines (AWS Glue, Step Functions, Lambda) with retries and error handling

### Full Stack Developer — Talent Pathway (September 2020 - March 2021)

Dallas, TX

- Built REST APIs for audit logging of user activity in an applicant tracking system, with 85% unit test coverage (JUnit)

### Software Engineer Intern — Copart Inc (May 2019 - January 2020)

Dallas, TX

- Built auction creation and scheduling features for an online vehicle auction platform in Spring Boot

### Product Manager — Loylty Rewardz (July 2016 - July 2018)

Mumbai, India

- Served as business architect for two Indian national bank loyalty programs with a cumulative base of 56 million members, covering partner and strategic alliance tie-ups and alternate reward channels
- Built loyalty programs for vendors and banks, integrating redemption APIs and payment processing systems
- Acted as focal point across internal teams and external client, technical, and business stakeholders, gathering requirements, planning tasks, and executing projects on schedule
- Authored product requirement documents (including PRDs for onboarding major clients to loyalty programs), functional specifications, use cases, wireframes, and system, business, and operational process documentation
- Drove end-to-end launches across software engineering, QA, and mobile app teams from requirements through UAT and go-live, covering bank loyalty programs, partner retail programs, and a merchant application

## Education

### Master of Science in Computer Science — University of Texas at Dallas (May 2020)

Dallas, TX | GPA: 3.8/4.0

### Bachelor of Technology in Electrical Engineering — Indian Institute of Technology Kanpur (May 2016)

Kanpur, India
