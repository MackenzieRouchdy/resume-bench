#import "@preview/basic-resume:0.2.9": *
#import "redefines.typ": *

#show: resume.with(
  author: "Ryan Hausmann",
  location: "Keyport, NJ",
  email: "[email redacted]",
  github: "github.com/ryanhaus",
  phone: "[redacted]",
  personal-site: "ryanha.us",
  accent-color: "#000000",
  font: "New Computer Modern",
  font-size: 10.5pt,
  paper: "us-letter",
  author-position: center,
  personal-info-position: center,
)



== Education

#edu(
  institution: "Rowan University",
  location: "Glassboro, NJ",
  dates: dates-helper(start-date: "Sep 2023", end-date: "May 2027 (expected)"),
  degree: "B.S. in Electrical & Computer Engineering",
  gpa: "4.0"
)
- Minor in Computer Science, President's Scholar of Excellence, John H. Martinson Honor's College, Baja SAE Team



== Work Experience

// summer 26
#work(
  title: "Optical Hardware Development Co-Op",
  location: "Murray Hill, NJ",
  company: "Nokia Bell Labs",
  dates: dates-helper(start-date: "May 2026", end-date: "Aug 2026"),
)
- Performed bring--up and initial integration tests on an upcoming product, discovered & helped debug several integration issues, and upgraded firmware as needed to fix issues.
- Assembled almost 40 units of the aforementioned product, managed inventory, and prepared the units for shipping.
- Utilized an AI tool (Cursor) to create automation software to mass-program EEPROMs and track inventory in Jira.
- Debugged and fixed a Xilinx UltraScale+ RFSoC ZCU208 development board that was not able to boot.
- Analyzed and improved documentation for a Distributed Acoustic Sensing (DAS) implementation in VHDL.

// summer 25
#work(
  title: "Optical Hardware Development Co-Op",
  location: "Murray Hill, NJ",
  company: "Nokia Bell Labs",
  dates: dates-helper(start-date: "May 2025", end-date: "Aug 2025"),
)
- Created and tested simulation models of a TCA9539 $I^2C$ I/O expander and an AT24C02 $I^2C$ EEPROM in SystemVerilog.
  Also wrote a controller module which generated $I^2C$ traffic and signals to interface with the models.
- Performed board bring--up and initial tests for fan controller boards and wrote test validation software in Python.
- Created and tested a Universal Program and Debug Interface (UPDI) programmer in SystemVerilog, which was able to flash a compiled program to a connected microcontroller on an Arty A7-100T board.

// summer 24
#work(
  title: "Optical Hardware Development Intern",
  location: "Murray Hill, NJ",
  company: "Nokia Bell Labs",
  dates: dates-helper(start-date: "Jun 2024", end-date: "Aug 2024"),
)
- Used LiteX to generate a Linux-capable RISC-V SoC on an FPGA and wrote Linux device drivers to interface with logic.
- Designed and built a temperature-controlled AC power cutoff device to prevent thermal runoff during tests.
- Designed a PCB and wrote software for a common redundant power supply (CRPS) data logging device.

== Projects

#project(
  name: "Software-Defined FM Receiver",
  dates: dates-helper(start-date: "Apr 2026", end-date: "May 2026"),
  url: "ryanha.us/projects/sdr-fm-receiver"
)
- Wrote software in C++ to interface with a USB SDR receiver dongle 
- Used digital signal processing techniques such as FIR filters and polar discriminators to filter out a particular channel and demodulate the incoming RF samples into playable audio.
- Used SDL and ImGui to create a simple GUI that allows a user to select which channel frequency will be played.

#project(
  name: "Baja SAE Data Acquisition System",
  dates: dates-helper(start-date: "Sep 2025", end-date: "present"),
  url: "ryanha.us/projects/rowan-baja-daq"
)
- Designed a custom PIC32--based PCB to connect various sensors around a Baja vehicle via CAN bus.
- Hand-assembled the PCBs, which contained components as small as 0402 and a QFN-48 component.
- Wrote software in C and created an automated compiler system with CMake that supports multiple target programs.

#project(
  name: "FPGA-based 3D Triangle Renderer",
  dates: "Jan 2025",
  url: "ryanha.us/projects/fpga-graphics"
)
- Wrote a simple triangle rasterizer and 3D renderer in SystemVerilog and used Verilator to simulate the video output.

== Skills

#grid(
  columns: (auto, 1fr),
  gutter: 8pt, 
  
  [*Hardware:*], [
    PCB design with KiCad, Altium, and Eagle.
    Experience with soldering and component rework. \
    Experience using oscilloscopes, logic and protocol analyzers, multimeters, function generators, etc.
  ],
  
  [*FPGA:*], [
    Design & verification with (System)Verilog using Vivado, Quartus, Verilator, LiteX, and more.
  ],
  
  [*Software:*], [
    Programming with C, C++, Python, Rust, JavaScript, Java, shell scripts, and MATLAB. \
    Experience with Linux (embedded & desktop), Git, Docker, etc.
  ],
  
  [*Design:*], [
    CAD with OnShape and Fusion 360.
    Experience with rapid prototyping using 3D printers.
  ],
)
