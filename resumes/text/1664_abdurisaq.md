# Abdurisaq Heban

[linkedin.com/in/abdurisaq-heban](https://www.linkedin.com/in/abdurisaq-heban/) | [github.com/abdurisaq](https://github.com/abdurisaq) | [abdurisaq.github.io](https://abdurisaq.github.io)

## Education

### Simon Fraser University — Bachelor of Science in Computer Science (2022 – Expected Dec. 2027)

Burnaby, BC

## Projects

### LocalTether (Input/File Sharing) | C++17, Asio, OpenSSL, libevdev | [Demo](https://youtu.be/0U6Gs4i0kbI) | [GitHub](https://github.com/abdurisaq/LocalTether)

- Built a Windows/Linux desktop app to share keyboard/mouse input and files from one host to multiple receivers.
- Bridged Windows Raw Input and Linux evdev/uinput via an isolated helper process for Wayland compatibility.
- Implemented asynchronous TCP networking with TLS, length-prefixed framing, and per-client routing.
- Created a synchronized file-sharing workspace with push-based directory snapshots and client uploads/downloads.

### Private Converter (Local File Utility) | Python, FastAPI, React, SQLite, Docker | [GitHub](https://github.com/abdurisaq/PrivateConvert)

- Developed a privacy-first local file-conversion service supporting 50+ image, video, audio, and PDF formats without third-party uploads.
- Designed reusable multi-step pipelines with versioned JSON definitions, supporting up to 20 steps across 13 operation types.
- Added schema-driven parameter validation and input/output compatibility checks to prevent invalid conversions.
- Offloaded long-running conversions to background workers; added automated tests and Docker packaging.

### Versatile Training DLL (Rocket League) | C++20, BakkesMod SDK, Dear ImGui | [Demo](https://www.youtube.com/watch?v=9eDVzMzTQ7c) | [GitHub](https://github.com/abdurisaq/VersatileTraining)

- Expanded Rocket League's training editor with custom practice controls; 3,100+ downloads on BakkesPlugins.
- Implemented custom scenario-editing tools by reverse-engineering undocumented editor functions and hooking replay data to extract live car/ball state.
- Designed a compact binary serialization format using bit-packing and fixed-point quantization, cutting a 50-shot pack’s on-disk size by ~67%.

### Versatile Training Hub | Next.js, TypeScript, tRPC, Prisma, PostgreSQL | [Live Site](https://versatile-training-hub.vercel.app/) | [GitHub](https://github.com/abdurisaq/VersatileTrainingHub)

- Shipped a community platform for publishing, discovering, and previewing custom Rocket League training packs.
- Connected the website to the locally running game client through a local HTTP API, enabling users to upload/update packs and trigger in-game loading.

### Android Music Player | Kotlin, Jetpack Compose, Ktor, Room | [GitHub](https://github.com/abdurisaq/MusicApp)

- Built a music player using Jetpack Compose, Ktor for remote media retrieval, and Room for local playlists.
- Added YouTube downloads, background playback, shuffle, and Bluetooth controls.

## Experience

### Control Room Operator — Vancouver International Airport (April 2022 – Present)

Vancouver, British Columbia

- Coordinate airport vehicle/equipment movements and relay live updates to ground teams.
- Resolve urgent operational issues and customer escalations across service teams.

## Technical Skills

- **Languages:** C++, Python, Kotlin, TypeScript, JavaScript, SQL, C, Java
**Frameworks:** React, Next.js, FastAPI, Flask, tRPC, Prisma, SQLModel, Ktor, Jetpack Compose, Dear ImGui, Cereal
**Databases and Tools:** PostgreSQL, SQLite, Supabase, Room, Docker, Git, CMake, vcpkg, pytest
**Systems/Networking:** Linux, Windows APIs, SDL2, standalone Asio, OpenSSL, libevdev, TCP/IP, REST APIs
