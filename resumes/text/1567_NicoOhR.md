# Nico Ohayon

Mobile: "" LinkedIn: | linkedin.com/in/nico-ohayon-rozanes/ | GitHub: | github.com/NicoOhR | Portfolio: | nicoohr.github.io/Sicarii/index.html

## Education

### University of Texas at Dallas, Richardson | Mathematics (B.S.) and Data Science (B.S.) | Graduating May 2027

- Cumulative GPA: 3.45

## Experience

### Exolambda, Richardson

### Software Engineering Intern | May 2025 - Aug 2025

- Supported the bring-up and validation of custom embedded avionics platforms, including board-level diagnostics, firmware initialization, and integration of sensing and compute modules.
- Implemented data acquisition and preprocessing pipelines for onboard IMU, GPS, and environmental sensors, enabling downstream statistical analysis and control-loop tuning.
- Developed and profiled real-time control and signal-processing routines, emphasizing numerical stability, latency bounds, and deterministic behavior under flight-critical constraints.
- Contributed to the design of internal monitoring and testing procedures used to inspect system performance, analyze failure modes, and quantify reliability metrics across development iterations.
- Modernized build system tooling for embedded targets.
- Collaborated with cross-disciplinary engineers to prototype algorithms linking sensor fusion, state estimation, and fault detection, with a focus on quantitative validation using collected flight-test data.

## Research

### Ganglia Guardian | Dr. Gu

### Statistics and Bioinformatics Research | August 2025 - Current

- Collaborate with Dr. Gu and graduate researchers on quantitative methods for analyzing rodent behavioral data collected from high-frequency IMU sensors, with the objective of identifying early somatic indicators of neurodegenerative disease, inspired by Tang et al. (2024).
- Optimize and profile unsupervised clustering pipelines—primarily Affinity Propagation—focusing on numerical stability, convergence behavior, and large-scale similarity-matrix computation.
- Implement GPU-accelerated primitives for similarity computation, distance kernels, and iterative message-passing updates, achieving significant reductions in runtime for high-dimensional behavioral datasets.
- Develop preprocessing routines for IMU time-series, including filtering, windowing, and statistical feature extraction, improving downstream cluster separability and interpretability.
- Build documentation and experiment-tracking infrastructure enabling reproducible analyses, parameter sweeps, and quantitative comparisons across algorithmic variants.

### Undergraduate Research Scholar Award | Prof. Bereg

### Mathematics and Computer Science | Fall 2024

- Investigated transversals in Latin squares under the supervision of Prof. Bereg, focusing on computational verification of results from Wanless (2009).
- Designed and implemented efficient C++ algorithms for large combinatorial matrices, emphasizing pruning strategies, symmetry reduction, and high-performance enumeration.
- Conducted numerical experiments to explore conjectured patterns and structural invariants in high-order Latin squares.

### ACM Research Trade X | Prof. Smiley

### Statistics | https://github.com/ACM-TradeX/TradeX | Spring 2024

- Applied the PANDA algorithm (Glass et al.) to equity time series to identify strongly co-moving assets for potential statistical arbitrage.
- Built preprocessing pipelines for financial returns, computing covariance structures and regularized precision matrices for dependency inference.
- Evaluated asset-pair selection strategies through simulation and exploratory data analysis to assess robustness across varying market regimes.

## Projects

### NoTeC and WBSS | github.com/NicoOhR/DataAcquisition2.0

- Led the design and implementation of NoTeC, a modular embedded data-acquisition system for a student FSAE vehicle, using an STM32 (migrating from F4 to H7), C++ and CMSIS-RTOS, and abstracted hardware via interface layers to decouple sensors and platform.
- Implemented the successor to NoTeC, the Wheel Base Sensor System, based on the esp32 platform. Allowed for fine tuning of DAQ processes by partitioning the system into individual nodes allocated per wheel.

### Three Body Simulation (GV3B) | github.com/NicoOhR/GV3B

- Built a physics simulation of the classical three-body problem in Rust using Bevy + Rapier2D, including vector visualisations and a custom gravitational solver to explore dynamic stability and escape/collision conditions.
- Exposed the simulation via a gRPC service (using Tonic) so that external clients (e.g., a Python script) can configure initial conditions, query states, and conduct programmatic experiments for numerical research.

### FSAEStats | github.com/NicoOhR/FSAEStats

- Automated extraction of competition results from PDF-formatted reports (using Camelot) and transformed them into usable CSV/Apache Arrow formats for statistical modelling of race performance and team trends.
- Built a server backend in Rust using DuckDB + Apache Arrow for flexible, high-performance querying of race event data and exposed endpoints to deliver analysis-ready datasets to users.

## Skills

- **Languages** C/C++, Rust, Python, GoLang, LaTeX
- **Tools** : Linux, BusyBox, Yocto, Kafka, Docker, Git, CMake
- **Data/ML** : SQL, NumPy, pandas, scikit-learn, PyTorch, Matplotlib/Seaborn, DuckDB, Apache Arrow
- **Language** English, Spanish, Hebrew
