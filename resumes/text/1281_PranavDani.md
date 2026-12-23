# Pranav Dani

[linkedin.com/in/pranav-dani](https://linkedin.com/in/pranav-dani) | [github.com/PranavDani](https://github.com/PranavDani) | [pranavdani.com](https://pranavdani.com)

## Education

### SUNY – Stony Brook University — New York, USA (Aug 2023 – May 2025)

Master of Science, Computer Science

- Courses: Computer Architecture, OS, Distributed Systems, System Security, Theory of Databases, Analaysis of Algorithms
- Teaching Assistant: CSE 316: Fundamentals of Software Development

### University of Mumbai – Thadomal Shahani Engineering College — Mumbai, India (Aug 2019 – May 2023)

Bachelor of Engineering, Information Technology

## Technical Skills

- **Languages and Databases:** C, C++, Java, Python, Go, SystemVerilog; PostgreSQL, MySQL, MongoDB, Firebase
**Tools/Web/CI:** Unix/Linux, Docker, QEMU, GTKWave, Kubernetes, React.js, Node.js, Flask, HTML/CSS/JS

## Work Experience

### Compilers and Operating Systems Lab | Graduate Research Assistant | New York, US (May 2024 – Present)

- Engineered a CPU Energy Flamegraph tool using Linux perf_events, eBPF and [PowerAPI](https://powerapi.org/) to trace CPU call chains and monitor power consumption per cgroup, enhancing energy efficiency analysis for developers.
- Crafted a GPU Energy Flamegraph tool using Nsight Systems and nvidia-smi to monitor GPU power consumption per kernel, enhancing GPU power usage insights for optimization.

### Suven Consultants | Software Intern | Mumbai, India (Jun 2021 – Aug 2021)

- Devised a Home Inventory and Loan Management tool using Java and SQLite3; gained 150+ users in the first month.
- Implemented an advanced Printable interface with Java AWT and the Graphics Library to generate professional PDF reports in under 2 seconds per report—boosting document accessibility by 75% and processing over 150 reports weekly.

## Projects

### Computer Architecture – [RISC-V](https://riscv.org/wp-content/uploads/2017/05/riscv-spec-v2.2.pdf) Processor | SystemVerilog, GTKWave, C (Jun 2024 – Oct 2024)

- Designed a synthesizable multi-cycle RISC-V processor (RV64IM ISA) with branch prediction and stalls.
- Integrated 2 set-associative L1 caches, load/stores which uses [AXI4 protocol](https://developer.arm.com/documentation/ihi0022/latest) to communicate with the memory.

### Kernel Programming – File Systems | C, QEMU (Mar 2024 – May 2024)

- Implemented an asynchronous journaling protocol in xv6, reducing disk write() syscall latency by up to 94%.
- Added optimization for "small files" - allowing file data (< 52B) to be stored in the inode, reducing disk I/O by 29%.

### Distributed Systems – Key-Value Store with [Raft](https://raft.github.io/raft.pdf) Consensus | C++ (Aug 2023 – Dec 2023)

- Architected a persistent key-value store using Raft for leader election, replication, and snapshotting for fast recovery.
- Executed sharding with consistent hashing for efficient data distribution and automated partition rebalancing.
- Formulated a versioned key-value store that supports cross-shard transactions using 2-Phase Locking and 2-Phase Commit with Optimistic Concurrency Control.

### Unix Systems Programming Projects | C, C++, Python, Perl, Bash, QEMU (Jan 2023 – Present)

- **Locks:** RCU-based lock supporting concurrent readers and a single writer, ensuring atomic access to shared resources.
- Syscall – *ftruncate()*: Implemented as Unix system call for adjusting the file size—either increasing or decreasing it.
- **KV Store**: A multithreaded key-value store with distributed transactions, supporting multiple clients and persistence.
- **GPU Flamegraph**: A tool to visualize GPU (CUDA) kernel execution and power consumption through *NVML* and *nsys*.

### BackGen - GoLang Backend Generator | ICT4SD | [Springer](https://link.springer.com/chapter/10.1007/978-981-99-6568-7_34) (Jan 2023 – Aug 2023)

- Developed a GoLang backend generator that generates server code based on REST API spec, reducing dev time by 50%.
- Validated on a Todo application, tool generates nearly 48% of the code, significantly streamlining web app development.

### Web Projects | React.js, Node.js, Flask, PostgreSQL, Heroku, HTML, CSS, JS, SQL (Apr 2020 – May 2024)

- [Expense Tracker](https://github.com/PranavDani/Expense-Tracker) – Feature-rich Flask based web app hosted on Heroku for tracking expenses.
- [NYC Housing](https://github.com/raunaqpahwa/cse564) – Web app built with Node.js and D3 for visualizing NYC housing data and other parameters.
- [Short-Terms](https://github.com/PranavDani/short-terms) – Chrome extension for summarizing web pages using Natural Language Processing and Spacy (before GPT).

## Extracurricular Activity

### Our Tech Community (OTC) | [ourtech.community](https://ourtech.community) | Admin (May 2022 – Present)

- Hosted 500+ hours of weekly [OTC CatchUp](https://catchup.ourtech.community), organized two in-person [MeetUp](https://meetup.ourtech.community) events with 70+ attendees.
