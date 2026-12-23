# Arpan Swaroop

[linkedin.com/in/arpan-swaroop](https://www.linkedin.com/in/arpan-swaroop-008b04256/) | [Personal Website](https://aswaroop976.github.io/) | [github.com/aswaroop976](https://github.com/aswaroop976)

## Education

### University of Illinois at Urbana Champaign — B.S. Computer Engineering, Grainger College of Engineering (Aug. 2021 – May 2025)

Urbana Champaign, IL

**Relevant Coursework:** Computer Organization and design, Computer Systems Engineering, Distributed systems, Database systems, Computer Security, Multimedia Signal Processing, Digital Signal Processing, Data structures and Algorithms

## Technical Skills

- **Languages**: Python, C/C++, System Verilog, Rust, x86 asm, RISC-V asm, Java, SQL(MySQL), JavaScript, HTML/CSS
**Technologies**: Cargo, Node.js, Express, Google Cloud Platform, Spring Framework, ROS, Synopsis VCS
**Operating systems**: freeRTOS, embedded Linux
**Developer Tools**: Git, Docker, Vim, Tmux

## Experience

### Embedded developer for ECTF design/attack competition — University of Illinois At Urbana Champaign (Jan 2024 – May 2024)

- Designed a secure embedded system for a medical infrastructure supply chain, used in medical devices(eg. infusion pumps)
- Led the build subteam to design a secure hardware abstraction layer for the MAX78000FTHR microcontroller, utilizing Rust
- Created a secure interface to interact with the True Random Number Generator (TRNG) and the I2C protocol
- Designed an intermediate layer between the I2C protocol and application layer, using the lightweight Ascon cipher and a three-way handshake to ensure confidentiality, integrity, authenticity, and replay-attack prevention.
- Built an automated attack platform to test and exploit vulnerabilities in competitors’ designs
- Designed a secure user authorization protocol for protecting attestation data against microarchitectural side-channel attacks
- University of Illinois achieved 2nd place out of 76 teams in intercollegiate design/attack competition

### Web Developer Intern — Avermatix LLC. (Jun 2024 – Aug 2024)

- Redesigned landing page to include more modern and minimal UI/UX using Figma
- Implemented these changes using HTML/CSS and Javascript on the frontend
- Created a custom form, and connected it to a REST API written in Java using the Spring Boot framework
- Architected the integration of a relational database, designing the schema, and writing custom queries to handle user data for 100s of users
- Wrote a comprehensive business report about the impact of generative AI on low-code app building services

### Research Assistant — Advanced Controls laboratory (Feb 2023 – Aug 2023)

- Implemented path planning algorithms in quad-copters, to allow for autonomous flight
- Developed these algorithms using Euclidean signed distance fields for fast and flexible local planning
- Implemented the rapidly exploring random trees algorithm for efficient path planning
- Utilized Robot Operating System(ROS) to integrate the depth sense cameras used for localization and planning
- Developed on the Nvidia Xavier nx platform

## Projects

### Out of Order RISC-V processor | System Verilog, Synopsis VCS

- Designed and tested an out of order processor using the explicit register renaming architecture
- Achieved third highest maximum frequency in class wide design competition with an Fmax of 630Mhz
- Acheived 0.4 IPC on the Coremark IM benchmark, with high instruction level parallelism
- Incorporated an instruction and data cache utilizing pipelined 4-way set associative caches
- Implemented integral components such as: Free list, reservation stations, register alias table, retirement register alias table, physical register file, mult/div functional unit, return order buffer, load store queue
- Incorporated dynamic branch prediction with a G-share branch predictor along with a Branch Target buffer
- Developed additional advanced features such as a split load store queue for out of order loads, as well as a next line prefetcher

### Unix Like 32-bit x86 Operating System | C, x86 asm

- Architected a minimalistic multitasking operating system for x86 hardware, prioritizing efficiency and reliability
- Devised an interrupt-driven, time-slice-based CPU scheduling algorithm to schedule process execution
- Supported virtual memory using paging data-structures
- Developed a custom filesystem that supports basic file operations, utilizing storage, and I/O principles
- Implemented device drivers for keyboard, Real Time Clock, Programmable Interrupt Controller, and Programmable Interval Timer
