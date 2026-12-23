# Massimo Caruso

[linkedin.com/in/massimocaruso](https://linkedin.com/in/massimocaruso) | [github.com/Extinctable](https://github.com/Extinctable)

## Education

**Concordia University** | **Montreal, Quebec**
*Bachelor of Engineering in Software Engineering, Minor in Computer Science* | *January 2023 - May 2027 (Expected)*

**Concordia University** | **Montreal, Quebec**
*Master of Applied Science in Computer Science* | *Beginning Fall 2027 (Expected)*

## Experience

[Lockheed Martin](https://www.lockheedmartin.com) | **Montreal, Quebec**
*Software Developer (VISTA Team), Intern* | *January 2027 – April 2027*

- Expected to assist in the development of 2D/3D real-time simulation modules
- Expected to perform extensive unit and acceptance testing

*Software Developer (CSC Team), Intern* | *May 2026 – December 2026*

- Automated data consolidation workflows using Python to pull, manipulate, and validate Excel datasets, establishing centralized error reporting to improve data quality.
- Enforced database integrity by developing DXL error-flagging logic in DOORS, successfully mitigating human error across data structures and exports.
- Managed and optimized database structures, using SQL to write complex queries, manage database objects including tables, views, and indexes, and ensure efficient data retrieval.
- Refactored and optimized existing database queries to enhance performance, reduce execution time, and improve overall system responsiveness.
- Designed and implemented a GUI allowing users to poll the system and format subsystem data from raw HTML to Excel, additionally integrating dynamic user-selection features.

[PayFacto - Payment Technology Solutions](https://www.payfacto.com) | **Montreal, Quebec**
*Software Tester, Intern* | *May 2025 – August 2025*

- Led and handled the data acquisition, cleaning, and preprocessing of raw data sets for over 1000 merchants, for the deployment of MEVWeb, a province-wide cloud-based SaaS platform mandated by Revenu Québec.
- Tested MEVWeb software builds and deployment packages, reporting bugs and verifying stability before production rollout.
- Participated in end-to-end deployment of MEVWeb software remotely and on-site, including planning, testing, and installation.

[AtHackCTF](https://www.athackctf.com) | **Montreal, Quebec**
*Challenge Designer and Developer, Permanent Part-time* | *Nov 2024 – March 2025*

- Designed a complex RFID-based Capture the Flag (CTF) challenge using a real ATM machine and MIFARE Classic cards for over 800 participants.
- Developed three flags requiring participants to:

  - Extract the card’s PIN from memory by reverse-engineering the RFID data.
  - Manipulate the card's balance data, allowing the participant to alter the funds stored on the card.
  - Modify the card's UID to impersonate an admin and escalate privileges within the system.

- Implemented an interactive ATM interface, including buttons for navigation and a printer to issue flags upon successful completion of challenges.
- Prepared over 600 MIFARE Classic cards by writing custom data to each card and ensuring proper labeling and formatting for participant use.

## Projects

[GitToCampus - Mobile Campus Navigation App](https://github.com/LamdaDev/GitToCampus) | *TypeScript, Android Studio, Expo Go, Jest, Maestro*

- Worked in an 11-person team to deliver the #1 ranked project among 30 groups, engineering a comprehensive mobile solution that synchronized Google Calendar OAuth with real-time transit data to automate door-to-door directions to specific classrooms.
- Developed a hybrid campus navigation system spanning Concordia’s SGW and Loyola campuses, combining walking, driving, public transit, and shuttle route planning in a single mobile experience.
- Implemented room-level indoor navigation across 5 major campus buildings with multi-floor map overlays, pathfinding, and accessibility-aware routing that supports elevator-preferred travel.
- Maintained 92.5% code coverage across a 14,578-line codebase by implementing 46 Jest test suites and 27 Maestro mobile acceptance flows to validate complex routing logic and API integrations.

[Market Predictability Model](https://github.com/Extinctable/COMP-433) | *Python, PyTorch, Pandas, NumPy, Matplotlib*

- Designed and implemented a PyTorch LSTM-based trading model to learn daily market leverage allocations on the Hull Tactical Market Prediction dataset, achieving an adjusted Sharpe score of 1.94, indicating strong risk-adjusted performance with nearly twice as much return per unit of risk.
- Led systematic hyperparameter optimization across sequence length, hidden dimensions, learning rate, and regularization, identifying an optimal configuration that produced a cumulative strategy return of 122.4% versus 116.7% for a market benchmark.
- Developed evaluation and visualization pipelines to analyze equity curves, drawdowns, and rolling risk metrics, observing an average rolling Sharpe of approximately 1.14 with a maximum drawdown of -25.2%.

[Embedded Wireless Access Control System](https://github.com/Extinctable/SOEN-422-Project) | *C++, ESP32, PlatformIO, MakeFile*

- Designed a two-node embedded access control system using ESP32 with BLE and LoRa, implementing servo-based lock actuation, tamper detection via analog sensing, and a deterministic finite state machine (armed, alarm, 2FA, disarmed) in C++ using PlatformIO.
- Implemented application-layer AES-128 encrypted alert messaging over LoRa and a BLE-based two-factor challenge–response protocol for local disarm, alongside an authenticated admin console with lockout policy and simulated biometric verification.
- Integrated multi-sensor inputs (potentiometer door position, IR motion, touch-based biometric) with encrypted wireless alerts, real-time console monitoring, and modular firmware architecture supporting offline simulation and incremental security hardening.

## Technical Skills

- **Languages**: (Proficient): Python, C, C++, SQL, Java, JavaScript, TypeScript, LaTeX, HTML/CSS; (Familiar): Clojure, Erlang, DXL
**Frameworks:**: React, Node.js, Express.js, Flask, Psycopg, Pytest, Arduino, TensorFlow, JUnit, Jest
**Developer Tools:**: Git, Jira, Confluence, Docker, PostgreSQL, Postman, VS Code, Eclipse, Jupyter NB, PlatformIO, SonarQube
**Libraries:**: Pandas, NumPy, Matplotlib, Scikit-learn, PyTorch
