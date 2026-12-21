# Joe Wiegert

[jrwiegs@gmail.com](mailto:jrwiegs@gmail.com) | <https://www.jrwportfolio.com/>

- **LinkedIn**: jrwiegs
- **GitHub**: jrwiegsDev

## Projects

### [DoPolitics](https://dopolitics.org) (2026)

Enter a street address and see everyone elected to hold power over it: your members of Congress, with how they vote, how often they show up and the bills behind their votes, and your state officials in all 50 states, from legislators to courts, utility commissions and elected boards. Live since November 2026 and updated every night from government data.

- Runs on Render from an infrastructure-as-code Blueprint: a Python and FastAPI web service, managed PostgreSQL with PostGIS for point-in-polygon district lookups, and seven cron jobs that load votes, bills, members and state offices, each state in its own transaction so one bad file never stops the rest.
- Every change goes through a pull request with required lint, type, test and browser-test checks in GitHub Actions: 1,700 tests against a real Postgres, including 72 Playwright browser tests, across 160+ merged pull requests.
- Plain-language bill summaries and descriptions of 439 state offices are drafted with the Claude API under a spending cap, only from official sources, with length rules enforced in code; I reviewed all 1,100+ by hand (about 45 hours) before launch.

### [State Officeholders](https://github.com/jrwiegsDev/state-officeholders) (2026)

A public-domain dataset of every elected state office in the US, 439 offices across all 50 states: how each is chosen, who holds it, and a quoted official source for every fact.

- Each state is a YAML file checked against strict Pydantic models and a generated JSON Schema, with 205 tests, lint and type checks in GitHub Actions CI.
- Built as a data contract for DoPolitics: every data change is load-tested against the app before merge, and DoPolitics checks each nightly load against a pinned version of the models, falling back to the pinned data for any state that fails.

### [Newsletter and Website API, Local Democratic Club](https://github.com/jrwiegsDev/otown-dems-newsletter) (2025-10 – 2026-09)

The idea behind this project was to replace the club's emails from a personal Gmail account, which exposed every recipient's address, with a private subscriber list, a newsletter pipeline, an event calendar and a weekly issue poll. Sunset in September 2026, when the club decided to focus on its social media presence and shut down the website.

- Built the Node.js and Express REST API, live WebSocket poll results, MongoDB data model, password-protected admin dashboard and SMTP email pipeline.
- In production for a year, the list grew to 179 subscribers, and it delivered 3,200+ emails in its last six months, with 26+ events and 42 weeks of poll results run through the dashboard.

## Experience

### QA Associate | Program Organizer — Relentless (2026-05 – 2026-11)

Program Organizer transitioned to QA work June 2026

- Brought into the engineering team's manual QA process 7 weeks into a program operations role. A logout gap I flagged in my first regression pass was accepted as a missing feature and shipped to staging two days later.
- Ran 8 regression passes, 15 pull request QA runs, 4 end-to-end manual test runs and 7 pre-release feature test runs on a TypeScript and Postgres web app, across per-PR preview, shared staging and production environments.
- Designed and ran the test plan for a new participant cash-incentive payment system based on provided criteria: 11 test accounts, each mapped to its expected payout. Every payout was correct, and totals reconciled in the admin console.
- Diagnosed defects at the HTTP layer with browser DevTools. Found a high-priority privacy defect by reading the raw server response behind a blank page. Documented HTTP 422 and 429 responses in a report that led to a fix, which I then verified.
- Wrote 4 new regression test cases, updated 5 more, and rewrote the 5 highest-priority cases into a structured format I proposed (purpose, setup, steps, pass/fail), which the CTO approved. Also set the team's standard for QA run cards: numbered steps with one check each, plus per-step notes.

### Software Engineer, previously Deputy Campaign Manager — Julie Fortier for Congress (IL-12) (2025-10 – 2026-08)

- Built the campaign website (React, Vite) and a volunteer signup and staff admin platform (React, Node.js, Express, MongoDB) with authentication and role-based access that coordinated 340+ volunteers.
- Directed volunteer operations, including team leads, large-scale outreach and merchandise logistics.

### Patient Case Auditor — ApexNetwork Physical Therapy (2023-11 – 2026-01)

- Validated large billing and patient-record datasets with over 99% accuracy.
- Identified workflow inefficiencies and introduced new processes that cut billing cycle time by 32%.

### Digital Organizing Intern — Relentless (2024-08 – 2024-11)

## Skills

- **Languages**: Python, SQL (PostgreSQL, PostGIS)
- **Backend**: FastAPI, Pydantic, psycopg, Alembic, REST API design, HTTP caching
- **Testing**: pytest, Playwright, test planning and design, regression and end-to-end testing, Chrome DevTools
- **DevOps**: GitHub Actions, Docker, Docker Compose, pre-commit, Dependabot, Render
- **AI**: Claude API (Messages, Batch), Claude Code with MCP
- **Also**: JavaScript, Node.js, Express, MongoDB, React, pandas, Excel, Tableau, Linear, Notion, Zendesk

## Education

### Southern Illinois University Edwardsville — BS (2019-05)

*Edwardsville, IL*

- Co-founder, SIUE Initiative to Create Awareness, Recognition, and Education (iCARE)
