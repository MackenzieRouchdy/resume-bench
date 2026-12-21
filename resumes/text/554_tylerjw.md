# Tyler Weaver

[maybe@tylerjw.dev](mailto:maybe@tylerjw.dev) | +13039035681

- **GitHub**: tylerjw
- **LinkedIn**: tyler-weaver-b504626

## Summary

Systems engineer with 10+ years shipping performance-critical software in Rust and C++. I build and operate distributed infrastructure: microservices, data pipelines, and the tooling around them. I care about reliability, observability, and writing software that other engineers can reason about. Open source maintainer and contributor.

## Work Experience

### Principal Software Engineer — Distributed Archive Platform in Rust — SciTec (2024-04 – present)

- Microservices architecture using ZMQ and Protobuf for inter-service messaging, deployed via Helm and Kubernetes
- Designed and evolved database schemas in Yugabyte (Postgres-compatible distributed DB) for a multi-terabyte archive system, including indexing strategies and query optimization
- Built query planner analysis tooling to estimate migration complexity, preventing repeat of a production outage caused by an O(n^2) migration that consumed hundreds of GB of RAM
- Rewrote critical database migration to run in linear time with bounded memory, restoring production stability
- Designed and built a per-test database isolation harness for Rust integration tests against Postgres, enabling safe concurrent test execution
- Async Axum HTTP server for data ingestion and retrieval with transactional integrity guarantees
- Data pipeline for importing and normalizing binary formats (C structs, Protobuf) into structured storage
- ZMQ-based streaming playback system for time-ordered event data
- Observability infrastructure using Prometheus metrics and tracing with Perfetto for performance profiling
- GitLab CI pipelines for automated testing and releases

### Independent Software Engineer — Personal Projects (2025-01 – present)

- Built an event-sourced database for an options trading bot in Rust, implementing CQRS pattern with separate command and query models for trading state
- Developing an offline-first application with conflict resolution via upsert-based merge strategies (last-writer-wins), exploring practical tradeoffs of distributed data synchronization

### Staff Software Engineer — PickNik Robotics (2019-04 – 2024-02)

- Maintainer of [MoveIt](https://github.com/ros-planning/moveit2), a large-scale C++ motion planning framework with complex object graphs. Incremental modernization across multiple release cycles. ROS is a microservices framework with a publish-subscribe message bus
- Author of [generate_parameter_library](https://github.com/PickNikRobotics/generate_parameter_library), a schema-driven code generation tool: declarative YAML schemas compiled to type-safe C++ with validation
- Led software modernization across a multi-package codebase: API redesign, memory safety improvements, concurrency correctness, and static analysis integration
- Authored blog series on Rust/C++ interop: [Just the Basics](https://tylerjw.dev/posts/rust-cpp-interop/), [CMake](https://tylerjw.dev/posts/rust-cmake-interop-cmake/), [CXX](https://tylerjw.dev/posts/rust-cmake-interop-part-3-cxx/)
- Author of [RSL](https://github.com/picknikrobotics/RSL), a C++17 utility library for ROS
- Prepared and led training on C++, Rust, testing, debugging, and software design
- Technical lead for warehouse pick-and-place and fruit harvesting robot projects, including onsite integration, hardware drivers, CI/CD, and localization
- CI/CD systems for OSS and internal projects using GitHub Actions, GitLab, CircleCI
- Packaging and deployment using Conda, Conan, Debian packages, and containers
- [Maintainer and contributor to many OSS libraries in ROS](https://github.com/search?q=author%3Atylerjw+org%3Aros-planning+org%3Aros+org%3Aros2+org%3APickNikRobotics+org%3Amoveit+org%3Agazebosim+org%3Aros-controls&type=pullrequests)

### Firmware Engineer — Indiegogo funded project (2020-05 – 2020-08)

- [Thermal sensor for motorsports](https://www.indiegogo.com/projects/tirex-advanced-thermal-sensor-for-motorsports/)
- Firmware for a microcontroller, math library compiled and tested on host
- CAN bus messaging to data-logger
- Optimized for code-space to fit on low-cost target

### Software Engineer III — LGS Innovations (2014-04 – 2019-03)

- TS/SCI with polygraph
- Optimized C++ polyphase resampler and FIR filter for ARM NEON, memory-aligned data layout and vectorized I/O for real-time signal processing
- Interface library for new SDR using Protobuf messaging and VRT over Ethernet
- P25 scanner library: Goertzel algorithm tuned for quick reject, FSW timing and frequency recovery, Viterbi, RS, BCH, and CRC decoding
- MPT1327 scanner library: IPP-optimized FM demod, feedback timing recovery for MSK
- Adversarial research on 802.11b physical layer using an SDR
- Library for detecting oddly configured cellular basestations
- Ported Matlab library for unknown signal analysis into C++

### Satellite Communication Systems Operator-Maintainer — Colorado Army National Guard (2008-10 – 2014-11)

- Afghanistan deployment 2013

## Speaking

### C++/Rust Interop: Using Bridges in Practice (2024-09)

- [CppCon 2024](https://tylerjw.dev/posts/20240920-cppcon-cpp-rust-interop/) — Practical patterns for bridging Rust and C++ codebases using FFI and cxx

### Two talks at ROSCon 2023 (2023-10)

- Presented on generate_parameter_library and ROS development workflows

## Education

### DeVry University — BS (2014)

- Stereo vision system for Colorado Robotics Challenge
- GPA: 3.96/4.0

## Skills

- **Languages**: Rust, C++20/17/14, C, Python, Bash
- **Infrastructure**: Kubernetes, Helm, Docker, Microservices, ZMQ, Protobuf, Axum, Tokio
- **Data Systems**: Yugabyte, PostgreSQL, Event Sourcing, CQRS, Schema Design, Query Optimization, Migration Strategies
- **Observability & Debugging**: Prometheus, Perfetto, GDB, Valgrind, ASan, TSan, MemSan
- **CI/CD**: GitHub Actions, GitLab-CI, Jenkins, SonarCloud, Docker, pre-commit
- **Testing**: Integration test harness design, Catch2, Gtest, Clippy, Clang-Tidy
