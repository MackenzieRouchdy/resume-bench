# Karthikeya Sharma Maheswaran

[linkedin.com/in/karthikeyasharma16](https://www.linkedin.com/in/karthikeyasharma16/) [karthikeyasharma16.github.io](https://karthikeyasharma16.github.io)

## Education

### Georgia Institute of Technology — Master of Science in Electrical and Computer Engineering (08/2023 – 05/2025)

GPA: 3.77/4

### SRM Institute of Science and Technology — Bachelor of Technology in Electronics and Communication Engineering (07/2019 – 05/2023)

GPA: 9.83/10

## Technical Skills

- **Coding**: C/C++, CUDA C, *Scripting* (Python, Bash, TCL), *RTL* (Verilog, SystemVerilog), High-Level Synthesis
**Hardware Development Tools**: Vivado, Vitis HLS, Modelsim, Verdi, VCS, Questa Sim
**Agent frameworks**: Claude Code, Open Code
**Hardware Protocols**: AXI (AXI-MM, AXIS, AXI-Lite), QDMA, PCIe & CXL (basics), NVMe (basics)
**Libraries / Frameworks**: OpenMP, OpenMPI, NeMO Guardrails
**Coursework**: Advanced Computer Architecture, Hardware-Software Co-Design for ML Systems, Parallel Programming for FPGA, Advanced Programming Techniques, Machine Learning, VLSI Design, Microprocessors & Microcontrollers.
**Technical Concepts**: RTL design, Verification (i.e., UVM basics), CPU micro-architecture, Interconnection networks, ASIC & FPGA design flow, System Optimizations for distributed ML, DPU, NIC architecture, Compiler Design (basics)

## Work Experience

### Hardware Engineer — Bellevue, WA (07/2025 – Present)

MangoBoost, Inc.

### System Architecture & Implementation Team | Hardware Development (07/2025 – 08/2026)

- Core architect of the [Mango BoostX 400G DPU](https://www.mangoboost.io/products/boostx/overview) shell architecture *(patent filed)*, reused across RoCEv2 and NVMe-over-RDMA and extended for network virtualization.
- Owned the shell's DMA data-path IPs, AMD Versal Programmable NoC for routing, the host–card management channel IP, and the reset tree architecture.
- Reduced TNS by 49% through Vivado place-and-route strategy exploration and control/datapath pipelining, alongside resource optimization. Isolated RoCEv2 stalls to host NUMA topology by benchmarking the shell's DMA datapath.
- Built high-performance reference designs (e.g., DMA ring buffer, non-blocking parity filter) with cocotb Python BFMs, backed by robust GitHub CI covering synthesis, functional and performance tests.
- Coordinated production sign-off with DV and driver teams, contributing DV sanity tests and comprehensive design documentation, establishing a documentation template adopted as the team standard.
- Presented the BoostX DPU for [academic pre-release at FCCM'26.](https://drive.google.com/file/d/1b-T073HCLh9jJZc4-zHXGNjnOO0XvNGJ/view?usp=sharing)
- Built an end-to-end agentic development flow for the DPU with Mango Alice and Data Plane Studio, addressing 5 challenges that set agentic hardware design apart from software.

### AI Pods Group | Storage & AI Systems Architecture (09/2026 – Present)

- Co-developed NVMe-over-RDMA (NVMe-oF) IP for an NVMe-based HDD storage server, demonstrated at SC'26.
- Evaluated on-the-fly DPU processing for KV-cache compression and collective-communication acceleration.
- Led competitive analysis of rack-scale AI systems (e.g., NVIDIA DGX and STX, AMD Helios), mapping workload-driven design trends and DPU use cases (e.g., BlueField-4 KV-cache I/O) into a baseline reference rack for AI inference.
- Modeled 5-year TCO for [Mango Alphonso](https://www.mangoboost.io/products/alphonso) servers ($/GPU-hour, tokens/$) to identify which network datapath and AI infrastructure software (e.g., LLMBoost) optimizations improve TCO for LLM serving and agentic workloads.

## Research Experience

### Cryptonite: Scalable Accelerator Design for Cryptographic Primitives | [Paper](https://arxiv.org/abs/2505.14657) (01/2024 – 05/2025)

- Built an HLS design-space-exploration toolchain that compiles formally verified Fiat-Cryptography C into **hundreds of correct-by-design Pareto-optimal** elliptic-curve accelerators.
- Designed an **analytical pre-synthesis QoR estimator** for latency and DSP usage, achieving **89% lower resources** and **54% lower latency** than the straight-line baseline.

### APEX: Automated Platform for EXploring Collective Communication | [Code](https://github.com/davendramaharaj1/apex_tacos) (04/2024 – 12/2024)

- Built an execution-trace-driven DSE toolchain for collective communication across link bandwidth, latency and message size, showing 64% of ML workloads are bandwidth- and topology-dependent.
- Added network contention modeling on a 2D-mesh baseline, fixing a load-independent link-latency gap to expose localized bottlenecks under uneven collectives.
- Translated TACOS outputs to MSCCLang IR and Chakra traces, bypassing ASTRA-Sim's system layer to cut engineering effort 10×.

## Teaching Experience

### Graduate Teaching Assistant (CS 6340 : Software Analysis and Testing) — Atlanta, GA (08/2024 – 12/2024)

Dept. of Computer Science, Georgia Institute of Technology

- Delivered a class session for 35 students on SVF framework, including a live tutorial & debugging strategies.
- Conducted weekly office hours mentoring students on assignments and final project. Assisted in developing 21 test cases for the project and evaluated students' implementation strategies for technical rigor.

## Publications

  - H. Guo, B. D. Haile, **K. Sharma**, W. Hom, D. Gajula, S. Schwartz, B. M. Casper, C. Hao, and L. A. Beardslee, "Embedded system integration of a resonant MEMS gas sensor," IEEE Sensors Journal, early access, 2026, doi: 10.1109/JSEN.2026.3733603. *(Published Sept 18, 2026)*
  - Xu, H., Chen, W., Dixon, J. Z., Maharaj, D. S., **Sharma, K. M.**, Audier, X., Cicerone, M. T. Ultra-high Information-content Chemical Imaging with Broadband Coherent Anti-Stokes Raman and Two-photon Fluorescence Lifetime Microscopy. J. Vis. Exp. (224), e68845, doi:10.3791/68845 (2025). *(Published Oct 7, 2025)*
  - **K. S. Maheswaran**, C. Bossut, A. Wanna, Q. Zhang and C. Hao, "Cryptonite: Scalable Accelerator Design for Cryptographic Primitives and Algorithms," 2025 IEEE 36th International Conference on Application-specific Systems, Architectures and Processors (ASAP), Vancouver, BC, Canada, 2025, pp. 17-24, doi: 10.1109/ASAP65064.2025.00013. *(Published July 31, 2025)*
  - **K. S. M**, A. Rao, K. Kumar and T. R. Rao, "Terahertz Imaging for Aerospace Applications," 2023 International Conference on Wireless Communications Signal Processing and Networking (WiSPNET), Chennai, India, 2023, pp. 01-05, doi: 10.1109/WiSPNET57748.2023.10134245. *(Published May 30, 2023)*

## Conference Presentations

  - Represented MangoBoost at FCCM 2026 with a live Demo Night demonstration of the BoostX DPU and Data Plane Studio (DPS), covering host MMIO control, QDMA-based bulk data transfer with on-board processing, and a packet counter implemented in both RTL and HLS. [Link to Slides](https://drive.google.com/file/d/1b-T073HCLh9jJZc4-zHXGNjnOO0XvNGJ/view?usp=drive_link)

## Academic Projects

### Federated training and profiling of large-scale ML model | Python (03/2024 - 04/2024)

- Implemented single and distributed GPU training (2 GPUs) of a GPT-like (gpt2-large architecture) model on NVIDIA RTX 6000 server using Megatron-LM, utilizing tensor, data, and pipeline parallelism.
- Profiled training with TensorBoard showing tensor parallelism achieving 1.84× speedup over pipeline parallelism.

### Performance-Aware Accelerator Design for ML workloads | Python (02/2024 - 03/2024)

- Conducted DSE using Scale-Sim to optimize systolic array configurations for LeNet CNN, achieving 57% average mapping efficiency for operators while evaluating performance trade-offs across dataflow configurations.
- Developed a mapping strategy (mapping efficiency 84.375%) to mitigate faulty processing elements in a weight-stationary 3x3 systolic array, optimizing GEMM computation latency (54 cycles).

### MIPS CPU and CMP memory simulator | C++ (09/2023 - 12/2023)

- Developed a 5-stage (8-pipe) MIPS CPU simulator with Out-of-Order execution, GShare Branch Prediction, and optimized cache hierarchy, reducing CPI by 50% and latency by 10%.
- Engineered a dual-core simulator with L1, L2-shared caches (LRU & random eviction) and DRAM, optimized L2 utilization via SWP & DWP for a 0.85% performance gain.
