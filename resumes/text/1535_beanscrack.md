# Jerry Wu

[LinkedIn](https://www.linkedin.com/in/jerry-wu-03210a30b/) | [github.com/beanscrack](https://github.com/beanscrack) | [Portfolio](https://website-beta-seven-81.vercel.app/) | **SYSTEMS SOFTWARE ENGINEERING | C++ / CUDA / COMPILERS**

## EXPERIENCE

**Software Engineering Intern** | *May 2026 – Aug 2026*
*Carta* | Waterloo, ON

- Cut CircleCI pipeline time 33% (18 to 12 minutes) by parallelizing Java builds, moving Error Prone checks off the critical path and tuning concurrency across 5 stages.
- Reduced median latency by 10% across 8 Django API endpoints by moving persistence, event processing and downstream requests to asynchronous Kafka consumers.
- Restored access-control state across 50+ services after refreshes using an idempotent Spring Boot/Quartz replay job; managed least-privilege AWS permissions with Terraform.
- Automated nightly sales-demo refreshes with PostgreSQL snapshots, AWS S3/KMS and Kubernetes CronJobs deployed via Helm, saving 2.5 hours/week while preserving record IDs and stable URLs.
**Software Engineering Intern, Fixed Income** | *May 2025 – Sep 2025*
*PengYang Asset Management* | Beijing, China

- Reduced portfolio backtesting to under 5 seconds using vectorized pandas and multithreading over 10 years of hourly data from thousands of Chinese equities.

## TECHNICAL SKILLS

**Languages:** C++, C, Python, Java, CUDA

**Systems:** LLVM/Clang, CMake, Linux, multithreading, memory management, profiling, x86

**Infrastructure:** Kubernetes, Docker, PostgreSQL, Kafka, AWS, CircleCI

## OPEN SOURCE

**LLVM / Clang — Compiler Contributions** | *Oct 2026*

- Developed an independent Clang semantic-analysis fix for C++ lambda init-captures ([PR #229953](https://github.com/llvm/llvm-project/pull/229953)); explicitly credited as parallel work in [merged PR #234793](https://github.com/llvm/llvm-project/pull/234793).
- Submitted LLVM TailCallElim memory-effects fix ([PR #235209, open](https://github.com/llvm/llvm-project/pull/235209)) with regression tests for byval copy-back and inlining.

## PROJECTS

[C++/CUDA LLM Inference Runtime](https://github.com/beanscrack/LLM-Inference-C-CUDA-) | *C++20, CUDA, NVFP4/FP8, CMake*

- Built a native C++20/CUDA runtime for Qwen3.6-27B-NVFP4 with hybrid Gated-DeltaNet/attention, chunked prefill and custom quantized linear kernels.
- Ran a 27B model on an RTX 5080 with 16 GB VRAM by keeping 44/64 layers resident and streaming 5.28 GB from pinned CPU memory using asynchronous prefetch.
- Compared all 64 layers against a NumPy reference; recorded matching final-logit argmax and 6.48 tokens/s in a 128-token greedy-decoding test.
[Static Arena Allocator](https://github.com/beanscrack/hft-static-arena-allocator) | *C++20, mmap, Benchmarking*

- Built an experimental C++20 allocator with 40 size classes, a 64 KiB static arena, free lists and mmap-backed fallbacks for latency-sensitive allocation.
- Measured 2.76x fixed-size and 3.10x mixed-size speedups over system new/delete in reproducible, single-threaded allocation microbenchmarks.

## EDUCATION

**University of Waterloo** | Waterloo, ON
Bachelor of Computer Science | Sep 2024 – Expected 2028
