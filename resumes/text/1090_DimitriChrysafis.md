# Dimitri Chrysafis

Madison, WI • | [github.com/DimitriChrysafis](https://github.com/DimitriChrysafis) • [linkedin.com/in/dimitri-c-b720a4368](https://www.linkedin.com/in/dimitri-c-b720a4368/) • [dimitrichrysafis.github.io](https://dimitrichrysafis.github.io/)

## Education

**University of Wisconsin–Madison** | Expected May 2027
B.S. Computer Science | GPA: 3.6/4.0
*Coursework:* Algorithms, Computer Vision, Data Management for Data Science, Mobile Systems, Optimization

## Technical Skills

**Languages:** Python, C, C++, Rust, TypeScript/JavaScript, Swift, Kotlin, Go, SQL
**ML & Inference:** MLX, PyTorch, llama.cpp, Apple Accelerate
**Systems & GPU:** LLDB, Metal, WebGPU/WGSL, SwiftUI

## Projects

**Qwen3.8-Flash-Next NVMe Inference Engine** [[GitHub]](https://github.com/DimitriChrysafis/qwen3.8-flash-next) | Aug 2026 – Present

- Built an inference engine that runs the **180B-parameter** Qwen3.8-Flash-Next MoE on a 36 GB Mac by streaming 4-bit experts from NVMe through an adaptive cache, sustaining 1.33 tok/s decode
- Porting the runtime to C: a threaded expert reader, Q4 and BF16 GEMM on Accelerate, gated DeltaNet and MoE layers, and a tokenizer and chat template byte-identical to Hugging Face

**Interactive 3D Fluid Simulator (MLS-MPM)** [[Demo]](https://dimitrichrysafis.github.io/media/post10/index.html) [[GitHub]](https://github.com/DimitriChrysafis/3d-Volumetric-Fluid-Simulator) | Sep 2025–Aug 2026

- Wrote a real-time 3D fluid simulator in WebGPU that runs **400,000 particles at 75+ fps** in the browser on an M3 Max, with all particle and grid state resident on the GPU across six compute kernels per substep
- Split particle-to-grid into two passes: one scatters mass and momentum as fixed-point integer atomics to get around WGSL's lack of float atomics, the next reads grid density back to apply pressure and viscosity stress
- Coupled a moving piston to the fluid by blending its wall velocity into nearby grid cells

**spackle: Local Coding Agent** [[GitHub]](https://github.com/DimitriChrysafis/spackle) | Aug 2026 – Present

- Caught gpt-4o-mini faking bug fixes by editing or deleting tests in **20 of 126** runs with a grader that diffs every protected file against the original, which cut its score from 40% to 19%
- Rust coding agent that reads, edits, and tests its way to a fix with a local Qwen3.8-27B on llama.cpp. Paths are sandboxed to the repo, edits are refused on unread files, and risky commands need approval
- The local 27B solves 90% of a 21-repo benchmark that never names the bug, close to gpt-5-mini's 95%

**Learned Expert Prefetching for MoE Inference** [[GitHub]](https://github.com/DimitriChrysafis/moe-prefetch) | Oct 2026 – Present

- Traced routing and hidden states for all 48 MoE layers over 30 prompts, then trained low-rank per-layer heads that pick the next layer's experts with 67% top-10 recall, three times the engine's heuristic
- Hooked the predictors into the engine's read path with pin-until-used caching, raising prefetch hit rate from under 1% to **55%** and cutting median expert wait 65% with bit-identical outputs on 8 held-out prompts
- A trace-driven cache simulator, backed by ablations on the real model, showed why pinning matters: without it the cache evicts prefetched experts before use and hit rate falls to 8%

**Zwift Shifter (macOS Virtual Gear Shifter)** [[GitHub]](https://github.com/DimitriChrysafis/ZwiftShifter) [[Blog]](https://dimitrichrysafis.github.io/#post/post12.md) | Aug 2026

- Reverse-engineered the Zwift Click v2 Bluetooth protocol from Zwift's logs and LLDB, isolating the **2 bits** in its 32-bit button map that shift gears up and down
- Shipped a SwiftUI app that injects a dylib into Zwift, which feeds button packets to its Bluetooth bridge with 80 ms press and release timing so each click is exactly one shift

## Additional

**Ironman Wisconsin finisher** (Sep 2026): trained ~20 hours/week for 8 months alongside a full CS course load
