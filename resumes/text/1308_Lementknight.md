# Caleb Aguirre-Leon

[https://www.linkedin.com/in/caleb-aguirre-leon/](https://www.linkedin.com/in/caleb-aguirre-leon/) [https://github.com/lementknight](https://github.com/lementknight)

## EDUCATION:

### Syracuse University — B.S. in Computer Science, Minor Degree in Mathematics (December 2025)

Syracuse, New York

## PERSONAL SUMMARY:

- NYC-based data engineer with production-level experience supporting enterprise clients including Google and IBM, specializing in infrastructure modernization and data pipeline engineering

## SKILLS:

- **Languages:** Python, Go, SQL (T-SQL), Java, C, HTML, CSS, JavaScript, Latex, Markdown.
**Technologies:** AWS (S3, SQS), Snowflake, Apache Airflow, Microsoft SQL Server, Windows Remote Desktop Services, Poetry, Nox, Google Cloud Platform, Google Firebase, GitHub, GitHub Actions, Git, Bazel, Flask, Jinja, MySQL, Nginx, Prometheus, Grafana.

## RELEVANT WORK EXPERIENCE:

### Data Engineer, Attention Arc (LWDirect), Irvington, New York (March 2026 – Present)

- Replaced the undocumented legacy Nielsen ingest with a single concurrent Go pipeline, reverse-engineering a closed-source JAR fetcher and a Perl decoder and consolidating 5 Python loaders, verified byte-for-byte against legacy output; cut download from ~5 h to ~10 min (3× the files) and processing from ~1 h to ~8 min (261M records).
- Recovered the 24–41% of cable/broadcast weekly records and truncated values the legacy parser lost by tracking down Nielsen's specs via its RSS feed and building a decoder from them (28 layouts, 2,073 fields); added satellite and PocketPiece feeds.
- Introduced CI/CD on self-hosted GitHub Actions runners with Dagger-containerized format, lint, type, test, and coverage checks plus custom lint rules; packaged as Go/Python templates adopted by 8 repos in 2 weeks, cut CI runs from ~14 to ~4 min, and automated semver releases (~170 shipped).
- Leading the FileMaker-to-Postgres migration to retire hourly FileMaker-to-SQL Server syncs: built a resumable exporter covering 12 layouts that moves 8.4M rows in ~50 min (2.7× faster via one FileMaker session per worker); caught and repaired ~273K rows corrupted by an encoding bug.

### Site Reliability Engineering Intern, Google, New York, NY (May 2024 – August 2024)

- Replaced the global release freeze for Monarch, Google's planet-scale monitoring system, with per-subsystem freezes: mapped 30+ production binaries to 5 team-owned subsystems (config, ingestion, storage, query, alerting), so one team's SLO breach no longer blocks the other four (80% smaller blast radius).
- Built a Go/Bazel tool that auto-generates subsystem metadata tags for Monarch's production jobs, so release tooling scopes freezes per subsystem instead of engineers scoping them by hand, binary by binary; documented it for adoption across all 5 owning teams.

### Quantum Open-Source Software Intern, Qubit by Qubit and IBM Quantum, Manhattan, New York (June 2022 – August 2022)

- Contributed a Grover's search benchmark to IBM's open-source Red Queen quantum benchmarking suite, merged upstream after 16 reviews, and built a Click-based CLI, Pytest harness, and Sphinx docs site for running and documenting benchmarks.
- Reviewed 8 PRs from fellow contributors and a Qiskit core maintainer, requesting changes on 4 and approving 6 that merged upstream.

## LEADERSHIP/ACTIVITIES:

### Co-Sponsorship Chair, CuseHacks (Innovate Orange), Syracuse, New York (January 2024 – May 2025)

- Spearheaded fundraising efforts for CuseHacks' bi-annual hackathon, securing $7,500 through targeted corporate outreach and leveraging Notion to streamline agreement processes and deadline management.
- Led weekly planning meetings with 20 e-board members, overseeing logistics for bi-annual hackathons and weekly workshops, resulting in 80% increase in event attendance and 75% improvement in participant satisfaction scores.

### President, Syracuse University Dean's Advisory Panel, Syracuse, New York (August 2023 – May 2025)

- Led 9-member panel, managing 3 committees and executing weekly community outreach events, resulting in 40% increase in student engagement and implementation of 5 new initiatives to enhance engineering student experience.
- Gathered and presented student body concerns to the Dean of Engineering monthly, leading to the implementation of 2 new policies and 5 improvements in student organization resources, benefiting 90% of engineering students.
