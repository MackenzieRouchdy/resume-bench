# vdkarthikeya

**Dhana Karthikeya-0.14em Ventrapragada** | [linkedin.com/in/vdkarthikeya](https://www.linkedin.com/in/vdkarthikeya/) | [github.com/vdkarthikeya](https://github.com/vdkarthikeya) | [vdkarthikeya.github.io](https://vdkarthikeya.github.io)

## Education

### University of California, Berkeley — B.A. in Data Science, Conc. in Applied Mathematics | GPA: 3.85/4.00 (Expected Dec 2027)

Berkeley, CA

- Relevant Coursework: Foundations of Data Science, Principles & Techniques of Data Science, Probability for Data Science, Introduction to Machine Learning, Data Engineering, Optimization Models in Engineering

## Experience

### IDX Exchange — Data Science Intern (Jun 2026 - Aug 2026)

Remote

- Developed a machine learning model that predicts California home sale prices, typically within 8.6% of the actual price, using 71K single-family sales cleaned from 143K raw records.
- Benchmarked four model types and selected a tuned XGBoost (R2 of 0.88), finding that deeper trees improved accuracy more than a lower learning rate.
- Resolved a data leakage bug that had invalidated early results, and nearly halved a simpler model's error (from 29% to 15%) by engineering a school district feature.
- Found weak spots by price band: luxury homes (13% error vs. 6.5% mid-priced) and low-sales towns.

### Guang Labs — Engineering Intern (May 2026 - Aug 2026)

Remote

- Engineered a service for an AI video startup that classifies videos and images by type (sports, gaming, talking) using Gemini, retrying uncertain or malformed responses on different clips, up to 10 attempts.
- Built an asynchronous submit-and-poll API that processes long videos in the background, so users get a job ID right away instead of waiting.
- Stored each label, confidence score, and reasoning in a PostgreSQL table for auditing, backed by 86 tests.
- Developed an in-app notification bell with 6 notification types that alerts users when their video finishes processing or fails.

### UC Berkeley College of Computing, Data Science, and Society — Berkeley, CA (Spring 2027)

Undergraduate Course Staff, DATA C8

- Course staff (UCS1) for Spring 2027 under Professors John DeNero and Ramesh Sridharan.

### UC Berkeley Electrical Engineering and Computer Sciences — Berkeley, CA (Jun 2026 - Aug 2026)

Undergraduate Course Staff, CS 61A

- Taught 4 weekly exam-prep sections in Python, Scheme, and SQL, reinforcing data structures like linked lists, trees, lists, and dictionaries, held office hours, and helped write midterm and final questions.

## Projects

- 0 | **Climate Change Hypothesis Testing** | *Python, NumPy, Matplotlib* | [GitHub](https://github.com/vdkarthikeya/climate-analysis)0> HEADING-SCALED0 **Climate Change Hypothesis Testing** | *Python, NumPy, Matplotlib* | [GitHub](https://github.com/vdkarthikeya/climate-analysis)

  - Ran an A/B test (permutation test, 5,000 simulations) to check whether drought years were truly drier than other years, rejecting chance at the 5% level (p = 0.026).
  - Built 99% bootstrap confidence intervals (5,000 resamples) for monthly max temperatures, finding 9 of 12 months significantly hotter in 2019-2021 than in 1900-1960.
  - Flagged the multiple-testing risk of running 12 tests at once at a 1% cutoff.

- 0 | **LLM Arena Leaderboard** | *Python, scikit-learn, pandas, Plotly*0> HEADING-SCALED0 **LLM Arena Leaderboard** | *Python, scikit-learn, pandas, Plotly*

  - Ranked the top 20 LLMs from about 26K human-preference battles by fitting a Bradley-Terry model (logistic regression) and comparing it to raw win rates on held-out battles.
  - Bootstrapped 200 resamples for confidence intervals on each model's rank, and grouped prompts into topics with LSA and K-Means to compare leaderboards by topic.

## Technical Skills

- **Languages**: Python, SQL, Java, TypeScript
**Statistics & ML**: A/B Testing, Hypothesis Testing, Bootstrapping, scikit-learn, XGBoost, PyTorch, Cross-Validation
**Data**: pandas, NumPy, Matplotlib, seaborn, PostgreSQL (query plans, indexing), Plotly, Feature Engineering, Jupyter
**Engineering**: FastAPI, React, Supabase, Claude API, REST APIs, AWS S3, pytest, Git
