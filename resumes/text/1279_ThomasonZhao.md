# Changyu (Thomason) Zhao

[blog.thomasonzhao.cn](http://blog.thomasonzhao.cn) | [changyu-zhao/](https://www.linkedin.com/in/changyu-zhao) | [ThomasonZhao](https://github.com/ThomasonZhao)

## Education

### Stanford University — M.S. in Computer Science (Computer and Network Security) (Sep. 2025 – Jun. 2027)

Stanford, California

- GPA: **4.0/4.0**

### University of Wisconsin-Madison — B.S. in Computer Science (Honors) and Mathematics (Sep. 2021 – May 2025)

Madison, Wisconsin

- GPA: **3.95/4.0**, David Dewitt Undergraduate Scholarship, Dean's List (all semesters)

## Experiences

### Tesla — Product Security Engineer Intern (Jun. 2026 – Sep. 2026)

Palo Alto, California

- Built a multi-agent vulnerability-research system across Tesla vehicle and energy firmware, running **600+ autonomous hunts** and 1300+ investigation trajectories, yielding **28+ human-confirmed vulnerabilities**, all remediated.
- Designed an evidence-gated evaluation pipeline that triaged **900+ vulnerability candidates** into **130+ high-priority findings**, gating claim escalation on reproducible PoCs, runtime evidence, provenance, and independent replay.
- Chained 4 vulnerabilities across 3 service boundaries to achieve **unauthorized root-level RCE** and privileged configuration tampering from the local network, affecting **8 energy-product families**; drove remediation and verified fixes across teams.
- Drove **production hardening** of vehicle connectivity systems, strengthening exploit mitigations and establishing a **Linux security baseline** restricting kernel interfaces, unprivileged capabilities, memory exposure, and kernel information leaks.

### UW-Madison MadS&P Lab — Research Assistant, Advisor: Prof. Patrick McDaniel (Sep. 2024 – Aug. 2025)

Madison, Wisconsin

- Designed and executed a systematic performance and CFG-fidelity evaluation of LibIHT against Intel Pin and DynamoRIO, demonstrating **>150× lower runtime overhead** than Pin while retaining **99%+ block/edge coverage**.
- Built **reproducible benchmarking infrastructure** across benign workloads and 10 anti-instrumentation PoCs, automating execution, CFG reconstruction, and ground-truth comparison; LibIHT remained **undetected across all 10 tests**.

### ASU SEFCOM Lab — Research Assistant, Advisor: Prof. Yan Shoshitaishvili and Ruoyu Wang (May. 2023 – Jul. 2023, May. 2024 – Sep. 2024)

Tempe, Arizona

- Built core **analysis and evaluation infrastructure** for Oxidizer, a Rust decompiler atop angr, extracting source-binary ground truth and type information from projects for high-fidelity decompilation and scalable cross-decompiler benchmarking.
- Built **LibHopper**, a symbolic-execution system to discover reusable attack primitives in complex library data structures, scaling analysis across OpenSSL, OpenSSH, libcurl, and libpng and cataloging results for downstream security research.

### Tencent Xuanwu Lab — Security Researcher Intern (Jul. 2023 – Aug. 2023)

Beijing, China

- Built **LibIHT**, a C/C++ hardware-assisted tracing runtime at the **CPU/OS boundary** that reconstructs control flow using Intel LBR/BTS, eliminating heavyweight dynamic binary instrumentation and debugger-mediated tracing.
- Ported the Linux prototype to Windows by implementing a **kernel driver** and refactoring the tracing stack into a shared hardware backend with OS-specific kernel abstractions, enabling a **single codebase** to support both platforms.
- Exposed the tracing runtime through direct IOCTL access, a **cross-platform user-space API**, and **GDB/WinDbg plugins**, supporting custom analysis pipelines and interactive control-flow replay between breakpoints.

## Projects

### Router automated vulnerability discovery | Firmware Security, Reverse Engineering (May 2022 – Aug.2022)

- Built an **IDA plugin** for static IoT firmware analysis, uncovering **7 unfixed CVEs** in the Tenda AC18 router.
- Performed dynamic analysis with **QEMU** rehosting and **GDB** to develop PoC exploits for identified vulnerabilities.

## Publications

- **Oxidizer: Toward Concise and High-fidelity Rust Decompilation** *2026 IEEE Symposium on Security and Privacy (IEEE S&P)*, May 2026
- **LibIHT: A Hardware-Based Approach to Efficient and Evasion-Resilient Dynamic Binary Analysis** *Proceedings of the 1st Workshop on Software Understanding and Reverse Engineering (SURE), ACM, CCS*, October 2025

### LIBIHT: A Cross-Platform Library for Accessing Intel Hardware Trace Features (Black Hat Arsenal, Aug. 2024)

## Competitions

### CTF Competitions (2021 – Present)

- **DEFCON CTF world finalist** from 2022 to 2026, ranked **12th, 7th, 4th, 5th, and 9th** respectively.
- Competed in **120+ CTF competitions**, expert in kernel and user-space exploitation and reverse engineering.

## Skills

- **Languages**: C/C++, Python, Rust, Go; x86/x64, ARM, MIPS Assembly
**AI/ML Systems**: PyTorch, vLLM, SGLang, CUDA, Triton, CUDA Graphs
**Systems**: Linux/Windows Kernel, Distributed Systems, QEMU, GDB, WinDbg
**Security**: angr, AFL++, Frida, IDA Pro, Ghidra
