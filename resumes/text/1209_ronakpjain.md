# Ronak Jain

U.S. Citizen | @ [ronakpjain.com](https://ronakpjain.com) | [github.com/ronakpjain](https://github.com/ronakpjain) | [linkedin.com/in/ronakpjain](https://www.linkedin.com/in/ronakpjain)

## Education

### Purdue University — B.S. in Electrical Engineering, GPA: 3.45/4.0 (May 2028)

West Lafayette, IN

- **Relevant Coursework:** Computer Design and Prototyping, Compilers and Translator Writing Systems,
ASIC Design Lab, Operating Systems, Microprocessor Systems and Interfacing

## Experience

### Software Engineering Intern — Tesla (May 2026 – August 2026)

Palo Alto, CA

- Designed and integrated PowerShare firmware for Tesla charging products, targeting Arm Cortex-A55 application cores running Buildroot-based embedded Linux and Arm Cortex-M33 microcontroller cores running FreeRTOS.
- Defined firmware component interfaces with Protocol Buffers and integrated gRPC services and CAN communication, connecting components across embedded Linux and FreeRTOS in the charging system's shared firmware codebase.
- Developed asynchronous Rust components with Tokio to coordinate concurrent charging operations, integrating those components with firmware services in the shared codebase used to support multiple charging hardware platforms.
- Automated firmware builds and test execution in CI/CD across multiple charging products, so changes to shared firmware could be built and tested consistently across hardware targets through the same monorepo workflow.
- Wrote unit tests and processor-in-the-loop tests for charging firmware, validating behavior on the target processor ahead of hardware deployment and cutting firmware validation setup time by 30% versus the prior workflow.

## Projects

### [Purdue Electric Racing](https://github.com/PurdueElectricRacing/monorepo) (September 2024 – Present)

- Built a CAN bootloader and DaqApp updater for six STM32G474 nodes. The bootloader checks image CRCs, vector tables, and metadata before booting and stays in recovery after interrupted updates or failed checks.
- Implemented STM32G4 flash, ADC, SPI, USB, and EXTI drivers with DMA transfers and on-target hardware tests.
- Extended CANpiler to generate STM32G4 FDCAN routing and acceptance filters for 11-bit and 29-bit CAN IDs.
- Integrated FIL into the firmware build to replay named CAN test scenarios across simulated STM32G474 nodes.
- Parallelized CMake builds and ran GoogleTest via CTest with sanitizers and coverage in GitHub Actions.
- Built a Yocto Linux 6.12 image for the Raspberry Pi CM5 with PREEMPT_RT, 1 kHz timers, GPIO pulse-per-second input, and SPI-to-CAN kernel drivers. Configured a QEMU target with virtual CAN to test SocketCAN offline.

### [FIL](https://github.com/ronakpjain/fil) (July 2026 – Present)

- Built a C++20 Cortex-M4F emulator that executes unmodified STM32G474 ELF firmware, decoding Thumb-16/32 instructions and modeling exception entry and return, NVIC priorities, SysTick, DMA, timers, and FDCAN.
- Implemented exact and bounded-skew scheduling for virtual CAN and CAN FD. JSONL traces record simulated timestamps and monotonic sequence numbers to reproduce frame ordering across boards.
- Implemented AArch64 and x86-64 JIT backends with optional profile-guided optimization and a checked execution path for unsupported instructions, preserving firmware behavior when switching between JIT and interpreter.
- Implemented the GDB remote serial protocol with breakpoints, watchpoints, flash programming, and semihosting.
- Built a raylib console that inspects GPIO and ADC state, decodes CAN frames with DBC files, and plots live signals.
- Validated emulator behavior with differential tests, sanitizers, and STM32G4 hardware tests over ST-Link.

### [Roco](https://github.com/ronakpjain/roco) (November 2026 – Present)

- Designed a dual-hart RV32IMA SoC in SystemVerilog for the Lattice ECP5 with five-stage pipelines, 2 KiB I-caches, coherent 4 KiB write-back D-caches, and a nine-master AXI4 crossbar with per-slave round-robin arbitration.
- Bridged both 48 MHz cores to a 96 MHz SDRAM controller with per-channel AXI handshakes and burst buffering.
- Implemented SPI flash boot with CRC-32 validation and automatic UART fallback for missing or corrupt images.
- Implemented Sv32 translation with hardware page-table walkers, TLBs, M/S/U privilege levels, and trap delegation.
- Wrote a C compiler, assembler, and linker in C++20 with counted-loop auto-vectorization for the Zve32x subset.
- Built a dual-hart supervisor kernel with Sv32 user isolation, a 2 MiB RAM filesystem, and an interactive shell. Added an in-guest C compiler and kernel linker to rebuild and warm-boot the kernel without an external toolchain.
- Developed a C11 model of both harts, SDRAM, and APB4 peripherals for differential testing against Verilator RTL.

## Technical Skills

- **Languages:** C, C++, Rust, Python, SystemVerilog
**Hardware:** RISC-V, Arm Cortex-M, STM32, FPGA design, CAN FD, SPI, USB
**Systems & Verification:** Embedded Linux, FreeRTOS, Yocto, Verilator, Yosys, GDB, GoogleTest
