# not redact {

import "secrets.typ": secrets | secrets_var = secrets | } | secret("legal-name", default: [#blackout(9) *a.k.a.* "daylily"]) | Email[#email-link("")] | Phone[#secret("phone-number", default: blackout(10))] | GitHub[#github-link("coclique")] | LinkedIn[#with-secret("linkedin-profile", linkedin-link, default: blackout(14))]

## Education

Carnegie Mellon University
  - Coursework in: programming language theory, compiler design, database systems, parallel computing, distributed systems, category theory, introductory theory of computation, introductory HCI, vector calculus, statistics.

## Work Experience

#secret("undisclosed-financial-institution", default: [#blackout(8)#sym.space.hair])
  - Worked on libraries and CI/CD tooling for web development.

Google
  - (2025) Built a data pipeline for evaluating advertisers' potential earning upside with target ROAS bidding.
  - (2024) Implemented a feature in the Google Search math solver and a related Gemini integration.

MLabs Ltd.
  - Developed an embedded DSL in Haskell for writing and visualizing [Cardano blockchain](https://cardano.org/) transaction specifications.
  - Implemented unit and property testing libraries for the Plutus smart contract language.

Taichi Graphics
  - Proposed and implemented a type system for the [Taichi compiler](https://github.com/taichi-dev/taichi), in place of ad-hoc validation logic.
  - Implemented various refactors and small-scale compiler passes.

Chinese Academy of Sciences
  - Early contributor to the open-source HoTT proof assistant [Aya Prover](https://github.com/aya-prover/aya-dev).

## Personal Projects

### Cleff — https://github.com/coclique/cleff

  - Efficient and expressive effect handlers in Haskell; 2–5x performance gain compared to mainstream libraries.
  - Presented at #secret("cleff-venue", default: blackout(27)); project gained 100+ stars on GitHub.

### Inkclip — https://github.com/coclique/inkclip

  - A lightweight e-paper wearable accessory, as an exercise in blending technology and self-expression.
  - Custom STM32-based PCB, Rust ([embassy](https://embassy.dev/)) firmware, and [Svelte](https://svelte.dev/)-based web interface communicating via [WebHID](https://developer.mozilla.org/en-US/docs/Web/API/WebHID_API).

### Lilynet (AS401736) — https://daylily.network/

  - Educational dual-stack (IPv4+v6) network participating in global internet routing; active voting member of [ARIN](https://www.arin.net/).
  - 3 virtual PoPs providing services such as authoritative DNS, Tor relays, IPv6 tunneling, and anycast routing.

## Miscellaneous

  - **Specializations:** functional programming; compilers and type systems; full-stack web development; among others.
  - **Programming languages:** Haskell, TypeScript, HTML/CSS, OCaml, Kotlin, Java, C/C++, Rust, Python, LaTeX, etc.
  - **Natural languages:** bilingual in English and Mandarin Chinese.
