# Cenhao(Claude) Li

**Software Engineer**

[cenhao.li@outlook.com](mailto:cenhao.li@outlook.com) | <https://cityboy-claude.github.io/>

- **LinkedIn**: [AlbertEinstein](https://twitter.com/AlbertEinstein)

## Summary

A motivated Software Engineer working on Autonomous Vehicle software systems. Passionate about advancing software infrastructure, distributed systems, and machine learning.

## Experience

### Software Engineer — Aurora Innovation (2024-09-09 – Present)

Built high-performance and secure software infrastructure for autonomous vehicle systems.

- <strong>Autonomy Frameworks</strong><ul><li>Developed core framework runs on the autonomous vehicle(AV) and cloud infrastructure in C++ and Python, enhancing platform scalability and system robustness.</li><li>Engineered a low-latency Pub/Sub middle-ware system for seamless synchronization between modular autonomy components, and leveraged gRPC to manage distributed compute nodes.</li></ul>
- <strong>Motion Planning Architecture</strong><ul><li>Developed robust data abstraction layers in C++ that integrated online map and sensor streams, utilizing protobuf to serialize data for downstream planning algorithms, optimizing end-to-end planner module latency.</li><li>Improved Planner Ranker's recall and throughput by transitioning to graph-based lane representation and strategy-free boundary, preserving broader map context while eliminating redundant computation and storage.</li></ul>

### Software Engineer — Hughes Network System (2023-07-10 – 2024-08-26)

Designed and implemented software for the low-latency LEO satellite user terminal system.

- Enhanced FPGA interfaces in C++ to interact with 10+ PCIe devices on the satellite user terminal, a real-time embedded system, conducted unit-test with CTest, resulting in a substantial increase in code coverage from 60% to 90%.
- Elevated hardware communication and monitoring concurrency by optimizing synchronization and memory mechanisms to achieve a 10ms responsiveness target for mobile features, a reduction from 100ms in stationary counterparts.
- Created 20+ REST APIs using ExpressCpp to access over 130 device statuses and passed tasks through ZeroMQ.

### Software Engineer Intern — WeRide.ai (2022-05-01 – 2022-08-01)

Worked on the Perception Infrastructure of the autonomous driving system.

- Integrated safety module of the perception infrastructure with C++ and Python to rightly detect and handle over 40 fault scenarios, reduce 17% of false alarms and record informatic fault history efficiently with limited hardware resources.
- Enabled 3 fault injections to trigger sensor input, intra-module, and system level failures on simulation machines, analyzed the error reports and system metrics using Grafana to validate the injection results.
- Developed diagnostic program monitoring GPU with NVML and recording delay accounting to triage 3-level failures.
- Extended Failure Mode and Effects Analysis (FMEA) scenarios from 14 to over 200 for the autonomous driving system.

### Software Engineer Intern — Intel Asia-Pacific R&D (2021-03-01 – 2021-05-01)

Tested and improved ML framework inference performance on Intel platform.

- Built out-of-box automation test scripts in Bash and Python to evaluate the installation and operation efficiency of six popular machine learning frameworks and products of Intel and Nvidia.
- Utilized Dockerfiles to build containers with suitable environments to facilitate the efficiency test as well as for 30+ deep learning workload running with 6 machine learning frameworks.
- Enabled the throughput of Keras workloads that under tf1.x in FP32 improve 12%-25% under intel-tf2.4 in BF16.

### Backend Software Engineer Intern — Tencent (2020-06-01 – 2020-07-01)

Developed backend service for WeChat.

- Created gRPC services in C++ to clean overdue records from large tables which kept inserting new records.
- Adopted crontab command and Bash scripts to simulate the million-class process of inserting records.
- Wrote multi-threading Bash scripts that called the cleaner service in parallel, saving an average of 70% of time.
- Reduce the lock impact of mass deletions by 40% by optimizing the queries and selecting InnoDB engine for MySQL.

## Education

- **Washington University in St. Louis** — Master of Science Computer Science (2021-09-01 – 2023-05-01)
- **South China University of Technology** — Bachelor of Science Computer Science (2017-09-01 – 2021-07-01)

## Skills

- **Programming Languages**: C++, Python, Java, JavaScript
- **Web Development**: Next.js, React.js, Django, REST API
- **Other Tools**: (No)SQL, Docker, Git, Linux, AWS, Grafana, Kafka

## Projects

### [Django REST API Project](https://github.com/CityBoy-Claude/Littlelemon-API-Django)

- Utilized Django REST Framework to develop REST APIs for DoorDash-like ordering web service following the MVC pattern.
- Improved API security by applying token-based authentication, authorization and throttling for 4 user groups with Djoser.
- Designed relational data model stored in the SQLite3 database and implemented serializers for each data table.

### [Web3 Chat Room](https://coterie-five.vercel.app/coterie/general)

- Devised UX & UI of a chat room platform on Figma for NFT collectors to communicate and display their NFTs.
- Refactored and cleaned the front-end structures and features in React.js and Tailwind CSS based on 3 rounds of user tests.
- Launched real-time online users and activity features for 70+ users in Node.js and Next.js with the NoSQL database Firestore.

## Certificates

- Data Infrastructure with Apache KafkaData Infrastructure with Apache Kafka — Skillsoft — https://skillsoft.digitalbadges.skillsoft.com/798db5e3-23e0-4949-b987-543d3a86c55d#gs.82j7us — fa-solid fa-location-dot
- Django Web Framework — Coursera — https://www.coursera.org/account/accomplishments/certificate/NAG9NFVGVVXM — fa-solid fa-tag
- Natural Language Processing with Classification and Vector Spaces — Coursera — https://www.coursera.org/account/accomplishments/verify/BZZ8HP52QS6D — fa-solid fa-envelope
