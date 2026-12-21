# Duvan Mauricio González Escobar

Software Engineer · Networks and Transport · FCAPS · Backend in 24/7 production · Santander, Cantabria · Remote (Spain)

[dugonzal@protonmail.com](mailto:dugonzal@protonmail.com) | [github.com/dugonzal](https://github.com/dugonzal)

## Profile

Two years in 24/7 production with telecom operators' NMS: **Java (Spring Boot)** and **C++** core services, **Kafka** and **PostgreSQL** underneath. **SNMP v1/v2/v3** with my own drivers that model any device, **MPLS rings** and carrier circuits, operations on the equipment (**SET**, SSH with drift detection and rollback) across all five **FCAPS** areas. Multivendor cybersecurity aligned with **NIST** (CVEs, CPEs, CWEs) on **VULCANO** (INCIBE/NextGenerationEU).

## Experience

### Software Engineer — CIC Consulting Informático (Mar 2024 – Apr 2026)

Santander, Cantabria · NMS for telecom operators

#### Netwin v9 · NMS + Cybersecurity (May 2025 – Apr 2026)

- Built and maintained the monitoring services in **Java (Spring Boot)** and C++: per-device OID polling, transport over **Kafka** and persistence in **PostgreSQL**; build with **Maven** and deployment on **Tomcat** over **Linux**.
- Built **asset auto-discovery** (SNMP traps, inventory integration) and the C/C++ drivers that build the **full model of any device** over **SNMP v1/v2/v3** in seconds.
- Resolved **production incidents** in Java and C++: log analysis, functional and technical diagnosis, maintenance on Linux with follow-up until closure.
- Contributed to **VULCANO (INCIBE/NextGenerationEU)**: multivendor management of critical devices and vulnerability remediation (CVEs/CPEs/CWEs) aligned with **NIST**.
- Version control with **Git**, **CI/CD (GitLab, Jenkins)**, quality with **SonarQube** and containerisation with **Docker**.

#### SGRwin v8 · NMS in 24/7 production (Mar 2024 – May 2025)

- Kept an operator network running with **thousands of events per minute** arriving as SNMP traps, on an NMS in continuous service: diagnosed and fixed **memory leaks in distributed C++** under real load, critical for service continuity.
- Improved the performance of the **MPLS network management modules** (operator rings and circuits) and of the **remote SSH operations** on network equipment in production.
- Fixed faults in **alarm drivers** and **polling** modules, and corrected startup faults and **core (SET) operations** that were blocking service commissioning.
- Sustained and extended legacy **C/C++** code in a system of high operational criticality.

## Projects and demos

- **SnmpLab** (C#/.NET · private repository, available on request): my own **SNMP v1/v2/v3 (USM)** driver and network simulator, covering the five **FCAPS** areas: alarms, history that survives a restart, SSH configuration with drift and rollback, accounting in closed windows and a notification channel. **120,000 polls with 0 failures at ~38,300 req/s**, interoperability with net-snmp and **207 automated tests passing**.
- **18-node network lab** (OSPF, MPLS/LDP) with a live NMS: **237 checks with 0 failures (18/18 devices, 22/22 links)** verified at the protocol level and captures decoded with tcpdump/tshark. **Published in the open** ([github.com/dugonzal/mpls-lab](https://github.com/dugonzal/mpls-lab)).
- **woody_woodpacker** (public, **joint project** with Aingeru Álvarez: [project repo](https://github.com/AingeruAlvarezSanchez/woody-woodpacker) · [my fork](https://github.com/dugonzal/woody-woodpacker)): ELF64 packer in C + x86-64 assembly with ChaCha20 and PIE/ASLR support. My part: the self-decrypting stub, the ChaCha20 keystream and the runtime `.text` decryption; verified with gdb/objdump/strace.

The detail of each demo, with the evidence behind it, is on the [Evidence](/en/pruebas/) page.

## Skills

- **Networks and transport:** **SNMP v1/v2/v3 (USM)** with my own driver · **MPLS** (operator rings and circuits) · **SDH/PDH** in network management · **SSH** to network equipment · **TCP/UDP** · HTTP · capture and decoding (tcpdump, tshark)
- **FCAPS and operations:** Fault (alarms with hysteresis and correlation) · configuration (over SSH, with drift and rollback) · accounting (closed windows) · performance (polling and KPIs) · security (NIST, CVEs/CPEs/CWEs) · 24/7 production on-call
- **Languages:** Java · C++ · C · C#/.NET · x86-64 asm
- **Backend and data:** Java (**Spring Boot**, Spring Framework) · **REST APIs** · microservices · Kafka (event-driven) · PostgreSQL (relational databases) · Maven · Git
- **Systems:** Linux · **Apache Tomcat**
- **CI/CD and platform:** GitLab · Jenkins · SonarQube · Docker · Kubernetes (k3s/k3d) · Terraform · Ansible · Helm
- **Other:** MapStruct · Liquibase · Keycloak · SOAP · Oracle · Eclipse IDE

## Education

The school gave me the foundations: **C, systems, networks and low level**. What sustains the work today is what I learned by building a **complete NMS across FCAPS** —fault, configuration, accounting, performance and security— on my own 18-node lab network: a management system is not understood by reading about it, it is understood by having to make it work.

### Software Engineering (RNCP Level 6 · EU degree) — Level 7 in progress — École 42 Urduliz (2025 – Present)

level 14/17 · Kubernetes, Terraform, Ansible, Helm · reproducible CI/CD

### Software Engineering Common Core — École 42 Urduliz (2022 – 2024)

C, systems, networks and low level: Minishell, Webserver, Inception (Docker), C++ Piscine

## Languages

**Spanish** native · **English** technical and code reading · basic conversation
