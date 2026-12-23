# profetia

## Linshu Yang

[github.com/profetia](https://github.com/profetia)
[mpi.run](https://mpi.run)
[linkedin.com/in/ly4ng](https://www.linkedin.com/in/ly4ng)

## Education

**University of Illinois Urbana-Champaign** | 2025/08 - 2026/12 (Expected) \
Master of Computer Science | Champaign, IL, USA \
- GPA: 3.94/4.0, Courses: Advanced Performance Engineering, Parallel Computer Architecture, Machine Learning Systems, Compiler Design, etc.

**ShanghaiTech University** | 2021/09 – 2025/07 \
Bachelor of Engineering in Computer Science and Technology | Shanghai,
China \
- Concentration: Software and Systems, Major GPA 3.81/4.0, Overall GPA 3.6/4.0
- A/A+ Courses: Operating Systems, Computer Networks, Computer Aided Verification, Deep Learning, and 19 others.

## Work Experience

**Jump Trading** | 2026/06 – 2026/09 \
Software Engineer Intern | Shanghai, China

**Ubiquant**, HPC System Group | 2025/04 – 2025/08 \
HPC System Engineer Intern | Shanghai, China
- Repurposed Ubiloader, the in-house data-loading middleware, for large-model checkpoint I/O under a 10-day deadline by adding a write path and integrating it with the training framework; achieved up to 2× faster writes and 3× faster loads, deployed on a 1K-H800 Kubernetes cluster.
- Evaluated existing distributed storage solutions for KV cache workloads, including DeepSeek’s 3FS, GekkoFS, Valkey over RDMA, ByteDance's Infinistore, and Mooncake Store, identifying limitations in meeting our latency requirements.
- Prototyped a high-performance, multi-level distributed key-value store named Simm in C++; achieved up to 8× lower latency (<100 μs for 1 MB writes) and 18% higher throughput than ByteDance’s Infinistore and Mooncake Store.
- Integrated Simm with vLLM using LMCache as a storage backend for KV cache; achieved up to 2× lower TTFT and 25% higher output throughput over Infinistore and Mooncake Store on models up to 70B parameters.

**Tencent**, Keen Security Lab | 2024/04 – 2024/07\
System Software Engineer Intern | Shanghai, China
- Developed a probing tool using eBPF and kernel modules for the Linux sandbox, with kprobe/uprobe custom probe points capturing buffers and memory mappings; combined with downstream algorithms, matched competitor accuracy.
- Refactored existing sandbox software by decoupling and pipelining data collection and analysis, delivering up to 30% higher throughput; deployed on Tencent's internal malware analysis platforms with 10+ nodes.

**Deemos Technology** | 2023/01 – 2023/07\
Full-Stack Software Engineer Intern | Shanghai, China\
- Developed a full-stack web application for ChatAvatar, a text-to-3D model. Developed interactive frontend and integrated backend to support model generation, user interaction, and result visualization.

## Research Experience

**National Center for Supercomputing Applications**, Supercomputing System AI Lab | 2025/08 – 2026/05\
Research Intern, Advised by **Prof. Minjia Zhang** | Champaign, IL, USA
- **Characterization and Lessons from Scaling Trillion-Parameter LLM Training on AWS Trainium**
  - Analyzed AWS Trainium, an emerging AI accelerator, providing the first systematic characterization of dense and MoE training and analyzing compute performance, memory footprint, and collective communication behavior across model scales.
  - Developed a topology-aligned planner to solve the 3D parallel groups placement constraints imposed by Trainium's 2D torus topology, enabling previously unsupported parallel configurations (>50% of the solution space) to run with optimal NIC utilization.
  - Identified the optimal scale-out strategy for MoE training on Trainium and, together with the planner, demonstrated scalable training of up to 1T-parameter models with 2K chips, achieving up to 3.2× speedup over the baseline.

**Max Planck Institute for Informatics**, Network and Cloud System Group | 2024/09
– 2024/12\
Research Assistant, Advised by **Prof. Yiting Xia** | Saarbrücken, Germany\
- **OpenOptics: An Open Research Framework for Optical Data Center Networks** [github.com/mpi-ncs/openoptics](https://github.com/mpi-ncs/openoptics/)
  - Prototyped the traffic-aware workflow for OpenOptics, a framework for programmable optical data center networks, and built its backend on Tofino programmable switches in P4; implemented 4 types of traffic-aware scheduling algorithms in <50 lines of Python.

**ShanghaiTech University**, Wireless and Mobile System Lab | 2023/12 –
2024/08\
Research Intern, Advised by **Prof. Zhice Yang** | Shanghai, China\
- **Understanding Hybrid Scheduling in Asymmetric Processors**

  - Identified the performance bottlenecks of CFS when scheduling workloads under Kernel-based Virtual Machine (KVM), and proposed patches that improve its scheduling efficiency by 5%.

**ShanghaiTech University**, Human-Cyber-Physical System Lab | 2022/07 –
2023/06\
Research Intern, Advised by **Prof. Zhihao Jiang** | Shanghai, China\
- **Model-Checking-Based Diagnosis Assistance for Cardiac Ablation** [github.com/Jack0Chan/pyuppaal](https://github.com/Jack0Chan/pyuppaal)
  - Co-developed pyUPPAAL, a Python toolkit for UPPAAL, exposing the model checker via a Python API; packaged reusable verification tools and use cases.
  - Implemented a model-checking-based diagnosis program for cardiac ablation surgeries using the toolkit; optimized it to process cardiac signals in real time.

## Activities

**Open Source Contributions**
- **Member, The Rust Programming Language** | Since 2024/12
  - Triaged and fixed issues for Clippy, the Rust linter, including bug fixes and lint improvements. Contributed 450+ merged commits, reducing 1K+ false positives and negatives in regression tests.

**HPC Competitions**
- **Team Leader, ISC'24 Student Cluster Competition** | 2024/03 – 2024/04
  - Guided the team on MPI profiling and optimization, reducing communication time by 50%.
  - Individual 3rd place in Coding Challenge, OpenMP Track. Implemented code optimization and GPU offloading for this challenge using C++; achieved strong scaling within one CPU node and >200× speedup on one A100.

**Student Organizations**
- **Vice President, Geekpie Association** | 2022/08 – 2023/07
  - Developed the frontend of Coursebench, a popular course-rating website for ShanghaiTech University.
  - Organized events including Geekpie Games and Geekpie Linux Seminar, with 1k+ students participated.

## Skills

**Working Languages**: Chinese (Native), English (Advanced, TOEFL 112:
R30/L30/S24/W28)\
**Programming Languages**: Python, Modern C/C++, Rust, Go, TypeScript, Shell, P4, SQL\
**Tools and Frameworks**: OpenMP, MPI, CUDA, Linux Kernel, eBPF, LMCache, Megatron-LM, DeepSpeed, UPPAAL\
**DevOps Technologies**: Docker, Singularity, Kubernetes, Slurm, Intel VTune, Perf, GitLab, Postgres, Kestra

## Publications

- **Hybrid Parallelism in a World of Structured Fabrics: Efficiently Scaling Trillion-Parameter LLMs on 2K Trainium NeuronCores** \ **Linshu Yang*, Vinay Patel, George Karypis, Yongseok Koh, Yida Wang, Minjia Zhang* \ Under Review in **ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming (PPoPP) 2027**

- **pyUPPAAL: A Python Package for Risk Analysis of CPS** [doi.org/10.1145/3576841.3589611](https://dl.acm.org/doi/abs/10.1145/3576841.3589611) | \
*Guangyao Chen, **Linshu Yang**, Haochen Yang, Peilin He, Zhihao Jiang* | \
Published in **ACM/IEEE International Conference on Cyber-Physical Systems (ICCPS) 2023**

## Awards

- Second Class Prize (Rank 6/447), with Huawei Kunpeng Special Award, 2025 PKU HPCGame | 2025/01
- Individual 3rd place for Coding Challenge (OpenMP Track), Rank 9/29, ISC'24 Student Cluster Competition | 2024/04
- Second Class Prize (Rank 27/300+), ASC'24 Student Supercomputer Challenge | 2024/02

- Outstanding Student (Top 3%-7%), ShanghaiTech University | 2022/10
- Level 6 (= Second Class Prize in former NOIP), 1st place in the award group, 2019 CCF CSP-S | 2019/12

[year]/[month]
