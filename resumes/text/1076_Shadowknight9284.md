# Pranav Tikkawar

New Brunswick, NJ | [linkedin.com/in/pranav-tikkawar](https://www.linkedin.com/in/pranav-tikkawar/) | [github.com/Shadowknight9284](https://github.com/Shadowknight9284) | *Research interests: spatio-temporal statistics, stochastic processes on networks, statistics for energy systems.*

## Education

### Rutgers, The State University of New Jersey, Honors College — B.S. in Computer Science, Mathematics, Data Science, and Statistics; GPA: 3.82/4.00 (Expected May 2027)

New Brunswick, NJ

- **Graduate coursework:** Advanced Time Series Analysis (Prof. Han Xiao), Stochastic Processes, Advanced Spatial Statistics (Prof. Michael Stein), Advanced Simulation Methods for Finance.
- **In progress (Fall 2026):** Advanced Theory of Statistics I, Advanced Applied Statistics I, Mathematical Analysis.
- **Honors:** Rutgers Honors College Scholarship; Dean's List (all semesters); NSF REU (Summer 2025); Prize, Lucera Trading Systems Challenge, HackRU Fall 2026; Directed Reading Program (all three terms).
- **Skills:** Python, R, C++, SQL, C, MATLAB, Java, Git, Docker, Snowflake; Bayesian inference, Gaussian processes, spatial & time-series methods, PyMC, PyTorch.

## Publications & Manuscripts

- S. Sharma, **P. Tikkawar**, M. Ghazanfariharandi, and R. Mieth, "*enerdatasynth*: An Extensible Conditional Diffusion Framework for Synthetic Energy Resource Profiles," submitted to *IEEE PES General Meeting 2027*. Software: [github.com/ropes-lab/enerdatasynth](https://github.com/ropes-lab/enerdatasynth). Nov 2026.
- **P. Tikkawar**, A. Legkodimov, E. Park, A. E. Rocha Jayasinha, G. Cao, H. Zheng, Y. F. Khalil, and J. Zou, "Multi-Label Classification of Aircraft Safety and Reliability Reports via SafeAeroBERT with Low-Rank Adaptation," manuscript (NSF REU, WPI). 2025.
- **P. Tikkawar**, "History-Dependent Multistate Models of Cascading Failure," sole-author manuscript in preparation.

## Research Experience

### History-Dependent Multistate Models of Cascading Failure — Advisor: Prof. Michael LuValle, Department of Statistics, Rutgers University (Sep 2025 – Present)

New Brunswick, NJ

- Proposed and developed a graph-structured continuous-time Markov chain whose rates depend on each parent's most recent transition.
- Proved the enriched-state process is a time-homogeneous Markov chain; built an exact Gillespie simulator that avoids the joint state space.
- Studied identifiability and the existence of finite estimates under sparse data.
- Showed in simulation that a current-state model can return a precise but biased estimate when failure pathways differ; tested the estimators on a simulated 150-component network.
- Packaged the simulator and estimators as ctmc_network, a tested Python library whose examples are checked against analytical steady states.

### Honors Thesis: Cascading Failures in Power Grids — Advisors: Profs. Michael LuValle (Statistics) and Robert Mieth (Industrial & Systems Eng.) (Sep 2026 – May 2027)

New Brunswick, NJ

- Applied counterpart of the multistate-model research: taking the models from simulation to real power-grid data on coupled failures and load.
- Developing likelihood-based estimators (closed-form, Poisson regression, Firth, Bayesian) for the history-dependent models and fitting them to PJM load data this semester.
- Two-semester Interdisciplinary Honors Thesis co-advised across statistics and engineering, with a written thesis, oral defense, and public presentation (April 2027).

### Spatial Statistics of Offshore Wind — Advisor: Prof. Michael Stein, Department of Statistics, Rutgers University (Sep 2026 – Present)

New Brunswick, NJ

- Proposed and am leading a study of three-dimensional interpolation of hub-height wind off New Jersey using NREL NOW-23.
- Built a reproducible NOW-23 pipeline (2 km, 5-minute, 2015–2020); fitting Matérn and power-law kriging by REML under fixed-domain asymptotics.
- Developing a method to reconstruct rotor-layer (100–300 m) wind from a dense 100 m map plus sparse vertical profiles.

### Gaussian Processes on Compact Manifolds — Advisor: Prof. Michael Stein, Department of Statistics, Rutgers University (May 2026 – Sep 2026)

New Brunswick, NJ

- Worked out the theory for fitting GPs on compact manifolds (sphere, torus, lattices) via the SPDE form of Matérn fields.
- Proposed empirical Bayesian kriging on local subsets to specify the Matérn model; wrote the first theory and code.

### Diffusion Models for Offshore Wind Data — Advisor: Prof. Robert Mieth, Industrial & Systems Engineering, Rutgers University (May 2026 – Nov 2026)

New Brunswick, NJ

- Built a conditional denoising diffusion model generating synthetic 24-hour offshore wind profiles at 5-minute resolution.
- Compared four denoising networks (MLP, dilated CNN, two Transformers); the dilated CNN best reproduced observed autocorrelation.
- Led the wind-data component of a joint project with Sonakshi Sharma (PJM load data); helped write the paper in fall 2026.
- Built the wind module of enerdatasynth, the open-source package in Publication [1] (second author).

### Multi-Label Classification of Aviation Safety Reports — NSF REU, Worcester Polytechnic Institute; sponsored by Collins Aerospace (May 2025 – Oct 2025)

Worcester, MA

- Led a four-student team: proposed the direction, sourced the data, and managed tasks and sponsor meetings.
- Designed the model architecture, a LoRA-fine-tuned SafeAeroBERT (5-fold CV; micro-F1 0.80, subset accuracy 0.79), and shared the scraping and training on 184,368 NASA ASRS narratives (1988–2024); continued after the program to finish the manuscript as first author (see [2]).

### Mathematics Large Language Model Research — Advisor: Prof. Ayush Khaitan, Department of Mathematics, Rutgers University (Jul 2024 – Jan 2025)

New Brunswick, NJ

- Built a parsing pipeline that turned probability textbooks and arXiv LaTeX into synthetic logic problems.
- Built a second generator for simple math and logic questions to broaden the training set; fine-tuned a Llama 3 model on the combined data.

### Directed Reading Program (three terms) — New Brunswick, NJ (Jun 2024 – May 2026)

Department of Mathematics, Rutgers University

- Directed reading with graduate mentors Forrest Thurman and Dennis Hou on stochastic calculus, stationary time series, and RKHS; a symposium talk each term (see Presentations).

## Selected Projects

### Hierarchical Bayesian Model of NFL Team Strength — Course project, 16:958:587 Advanced Simulation Methods for Finance (graduate), solo (Nov 2025 – Dec 2025)

Rutgers University

- Modeled all 272 games of the 2024–25 NFL regular season with a hierarchical AR(1) model of weekly team ability; wrote a vectorized, team-blocked MCMC sampler.
- Compared static, independent weekly, and AR(1) models: home-field advantage about 2 points across all three; week-to-week persistence ≈ 0.75.
- Produced Wild Card win probabilities from 10,000 posterior-predictive simulations per game.

### Pharma Spatial: Promotion, Prescribing, and Disease Burden — Personal project; github.com/Shadowknight9284/pharma-spatial (Nov 2026 – Present)

- Asks where pharmaceutical companies promote, where their products sell, and how both line up with disease burden, using only public data (Medicare prescribing and payments, CDC health measures, Census).
- Built a PostGIS pipeline linking about 18 GB of records a year to the prescriber and county level, and an interactive D3 county map.
- Fit an additive Gaussian process with local and regional Matérn kernels to separate where a county is from what it looks like, checked by cross-validation against a linear baseline.

### QuoteGate: Fail-Safe Simulated Trading System — HackRU Fall 2026: prize winner, Lucera Trading Systems Challenge track (Oct 2026)

github.com/Shadowknight9284/quote-gate

- Two-person team; led ideation, system design and development, hardware setup, and strategy.
- Simulated quote aggregation and order routing that refuses stale prices, halts on unknown order outcomes, and reconciles every fill; 224 automated tests.
- Showed an order-book-imbalance signal is real (hit rate 0.633 vs. 0.502 under a null) but unprofitable after spread and fees across 30 seeded runs.

### Probabilistic Stock-Price Forecasting Pipeline — github.com/Shadowknight9284/Intro_DS_Final_Project (Nov 2025 – Dec 2025)

Course final project, CS 439 Introduction to Data Science

- Group project that I directed: proposed the approach, wrote most of the theory and the report, and implemented the fractional Brownian motion simulation and kernel density estimation.
- Four-stage pipeline: volatility and mean-reversion estimation, fractional Brownian motion path simulation, XGBoost trained on synthetic plus real data, and Monte Carlo with kernel density estimates for forecast intervals.

### Poker TrueSkill & Predictive Game Modeling — Personal project, in development (Sep 2026 – Present)

- Bayesian TrueSkill rating system for multiplayer card games, tested on synthetic data.
- Being adapted to rank entrants in the Rutgers Poker Club's poker-bot competition, which I organize.

### Private LLM & RAG Infrastructure — Personal homelab project (Jun 2025 – Present)

- Built a 4-GPU Proxmox inference server (68 GB VRAM) running vLLM and LangGraph agents for local retrieval.
- Runs my own agent orchestrator, a personal assistant that automates job tracking, applications, and daily planning, with a local voice-LLM interface.

## Industry Experience

### Advanced Analytics Intern — Sanofi (May 2026 – Aug 2026)

Morristown, NJ

- Built a Bayesian marketing mix model for a rare-disease product to estimate return on each marketing channel and guide reallocation of spend.
- Built a Gaussian process tool that flags ZIP codes over- or under-represented relative to their neighbors across indications in IQVIA syndicated data.
- Built Python/SQL pipelines from Snowflake to the marketing mix models and parallelized the team's model code.
- Side project: an LLM agent, used within the team, that converts natural-language requests into SQL.

### AI Researcher & Data Architect — Muni Health (Jul 2024 – Jan 2025)

Remote

- Pre-seed startup: built the data aggregation and cleaning layer from the ground up, connecting public health record sources.
- Built a prototype Llama 3 anomaly-detection agent for public health records.
- Trained and led four interns on the company's data, internal systems, normalization, and validation.

## Presentations

### Synthetic offshore wind profiles with diffusion models, ROPES Lab group meeting (Prof. Mieth) (Aug 2026)

### Reproducing Kernel Hilbert Spaces & Nonparametric Function Estimation, Rutgers DRP Symposium (May 2026)

### Multi-Label Classification of Aviation Safety Reports, NSF REU End-of-Program Symposium, WPI (Aug 2025)

### Wold Decomposition Theorem, Rutgers DRP Symposium (May 2025)

### Introduction to Stochastic Calculus and Its Applications in Finance, Rutgers DRP Symposium (Aug 2024)

## Teaching & Mentoring

### FIGS Peer Instructor (Instructor of Record) — Rutgers University, Exploring Data Science & Analytics (Sep 2026 – Dec 2026)

New Brunswick, NJ

- Selected competitively; designed and teach a full 10-week seminar (syllabus, slides, assignments, rubrics) for 14 first-year students, and advise them one-on-one.
- Completed 3 credits of pedagogy and curriculum-design training (Spring 2026).

### Computer Science Tutor, RU CATS — Rutgers University (Sep 2025 – May 2026)

New Brunswick, NJ

- Tutored CS 111 (Introduction to Computer Science) and CS 112 (Data Structures), about 5 hours a week.

### Honors College Peer Mentor — Rutgers University Honors College (Sep 2024 – May 2025)

New Brunswick, NJ

- Mentored and tutored about 5 students, around 6 hours a week, through sophomore year.

## Leadership & Service

### President (Sep 2026 – Present); Events Head (Sep 2024 – May 2026) — Rutgers Data Science Club (Sep 2024 – Present)

New Brunswick, NJ

- Grew the board from 7 to 17 members and membership from about 200 to 250; about 40 per meeting, 13 events per year.
- Created and led 20+ workshops on statistics, machine learning, and data science.
- Started the club's datathon (Fall 2025: built participant datasets from the Rutgers course-schedule and campus-bus APIs plus a synthetic demographic set) and "Data Detectives" (judging which claims a dataset can support).
- Built industry partnerships with companies including Bloomberg, LPL Financial, and Rockstar Games.

### Senior Director, Road to Quantitative Finance — Rutgers Quantitative Finance Club (Mar 2025 – Present)

New Brunswick, NJ

- Lead the freshman mentorship program (about 15 new students a year; 40 enrolled); logistics organizer for an intercollegiate algorithmic trading competition (20+ schools).

### Co-creator, RUDegrees.com — With Yash Nishikant (Aug 2024 – Present)

New Brunswick, NJ

- Built a degree-planning website used by 550+ Rutgers students, parsing degree requirements into a database.

### President — Rutgers Poker Club (Sep 2026 – Present)

New Brunswick, NJ

- Organize club tournaments and a poker-bot coding competition (Nov–Dec 2026); teach game theory, expected value, and decision-making under uncertainty.
