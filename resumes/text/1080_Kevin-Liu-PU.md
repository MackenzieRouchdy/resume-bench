# Zixian Liu

[kevin-liu-pu.github.io](https://kevin-liu-pu.github.io)

## Education

### Purdue University

West Lafayette, IN

B.S. in Computer Science; Minor in Mathematics | Aug. 2023–May 2027 (expected)
GPA: 3.94/4.0; Dean's List and Semester Honors in five semesters.

- Selected coursework: Data Structures, Systems Programming, Linear Algebra, Statistics; Fall 2026: Data Mining and Machine Learning, Analysis of Algorithms, Operating Systems, Numerical Methods.

## Manuscripts Under Review

[1] First-author manuscript on real-world robot learning and manipulation, under review at IEEE ICRA 2027. (Title omitted during double-anonymous review.)

## Research Experience

### Machine Learning and Robotics Research (Jan. 2026–present)

Purdue University | Advisor: Prof. Yung-Hsiang Lu

- Team lead since Summer 2026; coordinate five undergraduates across two research tracks in experiment planning and results analysis; participate in weekly graduate research meetings.

### Multimodal Robot Learning and Cross-String Adaptation (Aug. 2026–present)

- Developing a policy architecture that integrates multimodal observations, scores from a supervised human-preference model, and musical score requirements to generate bowing commands for a UR5e robotic cellist.
- Investigating reward design and evaluation using audio, force/torque, vision, and robot state, with independent listening studies to assess performance.
- Extending the bowing action space beyond speed and depth to bow angle and contact position; conducting experiments on transfer across strings and adaptation to string-specific contact conditions.

### Vision-Based Human–Multi-Robot Collaboration (May 2026–present)

- Developed a MediaPipe/OpenCV prototype to track hand movements and detect beats from downward gestures; built a metronome that updates tempo and click timing from detected beats in real time.
- Tested tempo changes, pauses, and tracking interruptions; developing a vision interface for a human conductor to coordinate a robotic cello and glockenspiel.

### Residual RL for Precise, Contact-Rich Manipulation [1] (Jan. 2026–Sep. 2026)

- Developed a four-stage residual SAC framework for a UR5e robotic cellist under contact drift, using a fixed reward classifier trained on human ratings of the robot's recordings.
- Designed held-out classifier evaluation and a blinded paired-listening study; policies achieved a 15% mean held-out classifier-score gain over the planner across five pieces.
- Built the real-robot training stack with RTDE control, audio capture, contact calibration, logging, force/torque-based limits, and watchdog restarts; wrote the first-author manuscript and a reproducibility audit.

### Thermal and Force Signals for Material and Tactile Property Recognition (Spring 2025)

Dalian University of Technology | Advisor: Prof. Bo Zhang

- Investigated whether thermal signals add predictive information beyond force and other nonthermal tactile signals across CLAMP, PHAC-2, and SENS3 public datasets.
- Identified group-level differences hidden by pooled CLAMP results; examined class support, sensor baselines, thermal changes, and normalization, then proposed complementary datasets to test task-dependent effects.
- Evaluated a three-class SENS3 pilot using 38 contact records: adding temperature change and heat flux increased macro recall from 38.3% with force alone to 95.1% on held-out surfaces.
- Tested stricter cross-participant transfer, obtaining 57.5% and 69.4% macro recall; distinguished held-out-surface performance from participant generalization and noted the confounding reduction in training data.

## Selected Projects

### Xinu Operating System (Aug. 2026–present)

- Implemented semaphore-based synchronization and independent interprocess communication with bounded message buffers and blocking send/receive operations; deployed and tested on ARM BeagleBone Black.
- Built a kernel-level semaphore checker to identify inconsistencies among semaphore counts, wait queues, and process states.

### Unix Shell (Jan. 2026–May 2026)

- Built a Unix shell in C/C++ with lex/yacc, supporting pipelines, input/output redirection, background jobs, subshells, and signal handling.
- Implemented variable and wildcard expansion and command history.

### Web Crawler and Search Engine (Aug. 2025–May 2026)

- Built a crawler and search engine with indexing, hash-table and AVL-tree data structures, and multi-keyword queries.
- Benchmarked query performance across data structures and maintained the system beyond the course project.

### Systematic Trend-Timing Strategy (Feb. 2026–Sep. 2026)

- Built a vectorized backtester over 100 years of daily data with next-open execution, transaction costs, and taxes.
- Evaluated 233 variants using preregistered walk-forward tests, block bootstrap, and multiple-testing correction; identified selection overfitting and reduced crisis drawdowns without excess returns.

## Industry Experience

### Guosen Securities Company Ltd.

Shenzhen, China

Quantitative Analyst Intern | Jun. 2022–Sep. 2022

- Developed a Dynamic Conditional Correlation (DCC) model in Python and R to project forward correlations of Russell 2000 stocks.
- Built Tableau and Power BI reports over more than three million daily data entries for the management team and external investors.

### Xiaowo Technology Co. Ltd. (a China Unicom subsidiary)

Shanghai, China

Software Engineer, Wobao Department | Mar. 2021–Dec. 2021

- Integrated SQL workflows with Python for daily data-warehouse updates and cross-department reporting.
- Implemented event-driven pipelines for high-frequency client data and optimized Django back-end modules for the client web portal.

### Huamei Frontier Logistics Company Ltd.

Dalian, China

Data Science Intern | Dec. 2020–Mar. 2021

- Improved internal logistics systems with PL/SQL pre-QA checks and validation; estimated the revenue impact of new distribution hubs using difference-in-differences analysis.

## Technical Skills

**Programming:** Python, C/C++, Java, R, MATLAB, SQL, LaTeX.
**Robot learning and ML:** PyTorch, SAC, PPO, residual reinforcement learning, learned reward models, audio feature extraction (librosa), held-out evaluation, blinded listening studies.
**Robotics and perception:** UR5e / ur_rtde, force/torque sensing, contact calibration, safety supervisors, MediaPipe, OpenCV.
**Systems and tools:** Linux, Git, lex/yacc, ffmpeg, Django, Tableau, Power BI.
