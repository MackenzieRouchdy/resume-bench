# Dalton Luce

_zero_new:N ł_tmpa_int _set:Nn ł_tmpa_int 0 _set:Nn ł_tmpb_int _count:n, [LinkedIn](https://www.linkedin.com/in/dalton-luce/), [GitHub](https://github.com/da-luce), [www.daltonluce.com](https://daltonluce.com/)

_map_inline:nn, [LinkedIn](https://www.linkedin.com/in/dalton-luce/), [GitHub](https://github.com/da-luce), [www.daltonluce.com](https://daltonluce.com/) _incr:N ł_tmpa_int #0.5em _compare:nNnT ł_tmpa_int < ł_tmpb_int

_zero_new:N ł_tmpa_int _set:Nn ł_tmpa_int 0 _set:Nn ł_tmpb_int _count:n Greater Boston, MA, [LinkedIn](https://www.linkedin.com/in/dalton-luce/), [GitHub](https://github.com/da-luce), [www.daltonluce.com](https://daltonluce.com/),

_map_inline:nn Greater Boston, MA, [LinkedIn](https://www.linkedin.com/in/dalton-luce/), [GitHub](https://github.com/da-luce), [www.daltonluce.com](https://daltonluce.com/), _incr:N ł_tmpa_int #1em _compare:nNnT ł_tmpa_int < ł_tmpb_int

## Education

### Cornell University — Bachelor of Science in Electrical and Computer Engineering, Minor in CS, summa cum laude (December 2025)

Ithaca, NY

### Master of Engineering in Computer Science (Expected December 2026)

- 4.053 GPA, Dean's List all semesters
- **Honors:** Tau Beta Pi Engineering Honor Society, IEEE-HKN Honor Society
- **Leadership:** 2024-2025 Cornell Autonomous Bicycle Software Lead, 2025 Academic Team Lead for IEEE at Cornell Executive Board, Cornell Outdoor Education Student Athletic Instructor, 2024-2025 Cornell Club Swim Vice President
- **Relevant coursework:** Embedded Systems, Functional Programming, OOP and Data Structures, Digital Logic and Computer Organization, Computer Architecture, Computer Networks, Signals and Systems, Data Science, Differential Equations, Linear Algebra

## Experience

**Databricks** | Bellevue, WA

### Software Engineering Intern (May–Aug 2026)

- Owned and shipped AWS SQS Streaming Connector, cutting a customer's compute cost 20x, benchmarked at 10B+ messages/day
- Architected a shared engine for SQS and Pub/Sub, isolating queue logic to a thin connector layer to cut maintenance to one core
- Cut new-connector development 16x, building a full Azure Queue Storage connector in 1 week versus the standard 16-week cycle
- Guaranteed exactly-once ingestion via durable Parquet staging and RocksDB deduplication, surviving crashes with zero data loss
- Productionized the connector via live benchmarking, data-driven throughput defaults, and a chaos harness for zero-loss recovery

**Amazon Web Services** | Santa Monica, CA

### Software Development Engineer, Intern (May–Aug 2025)

- Designed and implemented Java-based testing framework to automate critical MSK-Replicator API tests, saving 16+ dev hours per week
- Cut slow, error-prone two-week test setup to minutes with the framework, eliminating CI/CD blocks from shared interim environment
- Enabled local testing of 10+ Step Function workflows with 270+ serverless Lambdas, validating Kubernetes–API integrations
- Built Svelte/Tailwind/Vite frontend to visualize local Step Function executions, accelerating feedback and debugging
- Designed and prototyped additional solution stacks to support local testing, leveraging LocalStack, Terraform, CloudFormation, and SAM

**Raytheon** | Woburn & Marlborough, MA

### Software Engineer, Intern (Jun–Aug 2024)

- Developed Perl tooling with Git and Docker to drive DevSecOps pipeline migration to GitLab, Jira, supporting over 1,000 developers
- Built NTP (Network Time Protocol) monitoring script to detect timing discrepancies across 300+ Linux systems
- Jira admin: Groovy scripting with ScriptRunner and Jira API to implement custom validations and checks across key workflow stages
- Jenkins admin: updated and debugged CI/CD pipelines for infrastructure stability, code validation, deployments, and resource scaling

### Software Engineer, Intern (Jun–Aug 2023)

- Enhanced system diagnostics of X-Band Radar software (1M+ lines of code) by resolving low-level messaging and queuing issues
- Gained proficiency in Ada, ClearCase version control, and Jenkins to correct radar functionality, validate using radar simulations

**Cornell Autonomous Bicycle Project Team** | Ithaca, NY

### Software Lead (May 2024–May 2025)

- Define technical goals, project architecture, and allocate tasks for team of eight
- Collaborate with cross-functional teams, including hardware and mechanical subteams, to define data formats and integrate software
- Define team Docker and ROS infrastructure, streamlining development and integration with kinematic, optical, and LiDAR sensors
- Automate CI/CD pipelines to test, format, and execute code using GitHub Actions

### Navigation Developer (Oct 2022–May 2024)

- Contributed to repository with 25K+ lines of source code
- Implemented optical flow and computer vision techniques to predict vehicle and pedestrian motion using OpenCV
- Developed bicycle dynamics algorithims using NumPy to significantly reduce path finding search space
- Collaborated with team of 10 to create Q-Learning collision avoidance algorithm

## Software Projects

**Astroterm**

- Developed a [command line application](https://github.com/da-luce/astroterm) to display real-time planetary and stellar positions
- Achieved 2K+ stars and multiple contributors on GitHub; featured on multiple online [articles](https://www.linuxlinks.com/astroterm-terminal-based-star-map/) [and](https://github.com/toolleeo/awesome-cli-apps-in-a-csv?tab=readme-ov-file#graphics) [blogs](https://terminaltrove.com/astroterm/)
- Designed and implemented C code to parse and display the [Yale Bright Star Catalog](https://tdc-www.harvard.edu/catalogs/bsc5.html), enabling real-time celestial data visualization
- Created robust GitHub Actions workflow to automate code formatting, linting, coverage analysis, and release packaging
- Packaged and distributed for major Linux distributions and repositories, including [Fedora](https://packages.fedoraproject.org/pkgs/astroterm/astroterm/index.html), [Nix](https://search.nixos.org/packages?channel=unstable&show=astroterm&from=0&size=50&sort=relevance&type=packages&query=astroterm), and [Homebrew](https://formulae.brew.sh/formula/astroterm#default)

## Technical Skills

- **Languages**: Python, C, C++, Java, Verliog, Groovy, OCaml, Ada, JavaScript/TypeScript/HTML/CSS, Bash
- **Tech Stacks**: Node.js, ROS, Svelte, AWS (Lambda, DynamoDB, S3, CloudWatch, IAM, Step Functions, MSK)
- **Developer Tools**: Git, Docker, Terraform, Jenkins, Grafana, ClearCase, GitHub Actions, GitLab CI/CD
