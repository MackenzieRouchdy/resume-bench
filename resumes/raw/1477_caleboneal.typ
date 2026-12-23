#set document(author: "Caleb O'Neal", title: "Caleb O'Neal")

#set text(
  font: "Carlito",
  size: 11pt,
  lang: "en",
  ligatures: false,
)

#set page(
  margin: 0.5in,
  paper: "us-letter",
)

#show heading.where(level: 1): it => {
  set align(left)
  set text(weight: 700, size: 20pt)
  pad(it.body)
}

#show heading.where(level: 2): it => [
  #pad(top: 0pt, bottom: -10pt, [#smallcaps(it.body)])
  #line(length: 100%, stroke: 1pt)
]

= Caleb O'Neal

Arlington, VA
| [phone redacted]
| #link("mailto:[email redacted]")[[email redacted]]
| #link("https://github.com/caleboneal")[github.com/caleboneal]
| #link("https://caleboneal.dev")[caleboneal.dev]

== Education

*Bachelor of Science in Computer Engineering* University of Virginia #h(1fr) Expected May 2028 \
Relevant Coursework: Digital Logic Design, Embedded Systems, Signals & Systems, #h(1fr) _Cumulative
  GPA: 3.94/4.00_ \
#h(2em) Reinforcement Learning & LLMs, VLSI Design, & Computer System & Organization

*A.S. in Computer Science* Northern Virginia Community College #h(1fr) June 2025

== Projects

*Apparition — Bare-Metal Linux Terminal Emulator* #h(1fr) October 2026 #sym.dash.en Present
- Built a display-server-free terminal emulator in Zig for Raspberry Pi 4B using `libghostty-vt`
  and Linux DRM/KMS
- Implemented double-buffered DRM page flipping into `XRGB8888` framebuffers to eliminate screen
  tearing
- Integrated FreeType for UTF-8 glyph rasterization/blitting and `libinput` for raw keyboard event
  handling

*DIY OS Kernel* #h(1fr) October 2026 #sym.dash.en Present
- Developed a bare-metal x86_64 OS microkernel in Zig with automated QEMU/OVMF testing
- Explored deterministic simulation testing (DST) architectures to isolate hardware dependencies
  behind a minimal HAL

*Audio Frequency-Analyzer PCB* #h(1fr) September 2026 #sym.dash.en December 2026
- Designed, assembled, and debugged an analog audio filter PCB featuring high-pass/low-pass filter
  stages driving peak-detector LED indicators using a triangle wave oscillator to generate a PWM
  signal
- Verified frequency response and isolated hardware faults using SPICE simulations and oscilloscope
  measurements

*FIRST Robotics Competition Team*, _Team Captain, Programming Lead_ #h(1fr) August 2022 #sym.dash.en.en May 2025
- Led a 50-member robotics team (\$50,000 annual budget), reorganizing team structure to support
  rapid team growth
- Developed Java autonomous and teleoperated controls using PID controllers and a Kalman filter
  fusing computer vision, IMU, and rotary encoder data, reaching a peak autonomous ranking of 27th
  of \~3,300 teams

*NASA App Development Challenge* #h(1fr) October 2023 #sym.dash.en May 2024
- Built a 3D Python simulation of NASA Artemis III lunar surface navigation and relay
  communications; selected to present a poster at PyCon US 2024

== Work Experience

*Teaching Assistant* #h(1fr) January 2025 #sym.dash.en May 2025 \
Arlington Career Center #h(1fr) _Arlington, VA_
- Instructed 15 students in a college-level statistics course covering statistical analysis and
  real-world data interpretation
- Evaluated assignments and research posters, critiquing students' analysis of relationships in
  real-world datasets and work on topics including ANOVA tests, regression analysis, and data
  visualization

*Software Engineering Intern* #h(1fr) June 2024 #sym.dash.en August 2024 \
United States Government #h(1fr) _Virginia_
- Implemented a redesign of a department website to guide agency management to enterprise
  architecture data using HTML, CSS, and JavaScript
  visualization tools
- Migrated the 20+ Git repositories between Git hosts, enabling new CI/CD features including
  automated testing and deployment and the ability to work remotely on non-classified code

== Skills
- *Languages*: C, C++, Zig, Rust, Python, Java, MATLAB, Julia, JavaScript, Bash
- *Systems & Embedded*: Linux (DRM/KMS, `libinput`), UEFI, Arduino, UART, I2C, PID/Kalman Filtering,
  DSP, SPICE, Oscilloscopes, Debuggers
- *Tools*: Git, CI/CD, QEMU, KiCad, Nix/NixOS, React, Soldering
