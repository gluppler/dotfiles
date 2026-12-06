# Offline library: design

* **Date:** 2026-12-01
* **Status:** Draft for the owner. Implementation awaits design approval. Route the candidate to an eligible independent reviewer using the [model-routing policy](../engineering/model-routing.md).
* **Inputs:** [library/REQUIREMENTS.md](../../library/REQUIREMENTS.md) (the owner's requests Q1 to Q15), [library/INVENTORY.md](../../library/INVENTORY.md) (what is pinned and missing), the Goldfish brief [concepts_brief.md](../egm/concepts_brief.md) (B3, M5, M6, M7), charter amendments A2, A3, A7, A8 and A9.
* **Replaces:** the chapter list in [library-coverage.md](library-coverage.md) and section 7 of the [architecture proposal](architecture-proposal.md), once approved.

## Summary

The library becomes one static site built from one source folder by one
Python program, with no other dependencies. It has four parts: the guide (drawn
chapters with calculators, questions, hints and exams), language and tool
references, a shelf of the 269 pinned documents browsable by title, and
practice sets for Rust, Go and Verilog that run in Rustlings, Golings and a
runner of the same shape. Every page works without its script. With the
script, questions are checked, exams are timed and progress is kept. The
NixOS configuration packages the site but the site does not depend on NixOS,
so the larger project can use it as it is.

The work is staged. The first stage changes the builder and finishes one
chapter completely, so every later chapter follows a tested pattern. The
owner's named priorities come next: transmission lines, the Smith chart and
high-speed and RF design, then Verilog and FPGAs.

Nine decisions for the owner are listed in section 10.

## 1. What the library contains

| Part | Contents | Source today |
| --- | --- | --- |
| Guide | Chapters in four tracks (section 5), each with drawn figures, equations, calculators, questions, hints, worked solutions and an exam | `library/electronics-src/` (13 chapters) |
| References | One page per language or tool, each with templates: a short complete example of every construct, written so it compiles as shown (Q1) | `library/reference/*.md`, to be converted |
| Shelf | Every pinned document by section and title, linking to its local copy | `library/catalogue.txt`, `library/sources.lock`, `library/books.lock` |
| Practice sets | Rust exercises for Rustlings, Go exercises for Golings, Verilog exercises with a runner of the same shape (section 6) | Not started |

A single front page links all four parts, shows progress, and has the
export and import buttons for progress. It is the page the desktop's launcher
entry and start page open.

## 2. Page format and builder

* **One builder, one format.** `library/electronics-src/` becomes `library/src/` and builds every page into `library/site/`. It stays Python 3 standard library only, so the larger project needs nothing else. `build.py --check` keeps its meaning: exit 0 only when the committed pages match the source.
* **Markdown goes away for project-authored text.** The notes in `reference/*.md` and `reference/embedded.md` are rewritten once as builder modules, then the Markdown files are removed. Requirement 1 asks for one format.
* **Upstream text stays in its own format.** The Secret Knowledge chapters are converted at build time by a small converter that accepts only the Markdown they use (headings, lists, links, code). Anything else fails the build. Upstream updates can then be taken without hand edits.
* **Equations carry their use.** `eq()` gains three required fields: `use` (when to use it), `example` (a worked calculation with numbers) and `try_` (something to try). The build fails if any is missing (Q5, Q9). The 135 existing equations need these fields; this is most of the depth work on the existing chapters.
* **Code in several languages.** A new `code_set()` takes one sample per language and shows them as tabs made with radio buttons and CSS, so they work without the script (Q5, Q10). The languages per page are in section 5.
* **Every sample is checked.** `build.py --check-code` compiles each sample (C, C++, Rust, Go, assembly) and simulates each Verilog sample with its testbench. A missing tool is reported as "skipped: tool missing", never as a pass. On NixOS the tools come from one development shell.
* **The Art of Electronics is cited, never copied.** A `cite()` helper prints chapter, section and page of the owner's copy. No text or figure from it enters the repository.

## 3. Practice layer

The started work is kept: `runtime.js` (23.6 KB) already checks answers,
shows hints, times exams, recomputes calculators, moves live figures and
stores progress, and `expr.py` keeps its arithmetic identical to the figures.
No page uses them yet (the built pages contain no forms).

### 3.1 Letting the script run

The page security policy at `page.py:240` blocks every script. The new policy
allows exactly one script, by its hash:

```
default-src 'none'; script-src 'sha256-<hash of the inline runtime>';
style-src 'unsafe-inline'; img-src data:; font-src 'self';
base-uri 'none'; form-action 'none'
```

The runtime is placed inline in each page and the builder computes its hash.
A hash rule matches the same way whether a page is opened from a file or from
a local server, which avoids the open question of how Firefox treats `'self'`
for `file://` pages. `--check` fails if the hash and the inline script
disagree. Fonts loaded with `'self'` from a file page are still unverified
(see section 9).

### 3.2 Questions

| Kind | Checked by | Example |
| --- | --- | --- |
| Numeric | Value and unit within a tolerance; SI prefixes accepted (`4k7`, `2.2 µF`) | "What current flows through R2?" |
| Choice | One or more correct options | "Which termination stops this reflection?" |
| Steps | A worked problem split into steps, each checked in turn | A Smith chart matching problem |
| Drill | Generated: the script picks new values for an equation written in `expr` syntax and computes the answer from the same expression | Divider output with random R1, R2, Vin |

Every question has an author-assigned id that never changes and is never
reused. The builder fails on a duplicate id or on an id listed in
`library/src/retired-ids.txt`. Each question has up to three hints, shown one
at a time, a worked solution, and a source line ("adapted from MIT 6.002 quiz
1, fall 2003, problem 2", or "original").

Without the script, each answer, hint and solution is in a closed
`<details>` element, so the page still works as a printed problem set.

### 3.3 Exams

* One timed exam per chapter, drawn from that chapter's questions and drills. No hints during the exam; afterwards each answer shows its worked solution and links to the section that explains it.
* Track exams mixing chapters, in the style of the course exams they draw on (MIT 6.002, ETH DDCA).
* Leaving a running exam asks for confirmation.

### 3.4 Progress

* Stored, as the owner asked for tests and exams (Q7, Q13), unless decision L9 says otherwise.
* One storage key holding a versioned record: `{"v": 1, "done": {id: date}, "exams": {id: [score, date]}}`. Ids are the stable question ids, so adding chapters or questions never moves progress.
* The front page exports progress to a JSON file and imports it again: the backup, and the way to carry progress between the T14 and the Omen.
* "Forget" works per chapter and asks first.
* Where the pages open from decides whether storage is shared and kept (decision L1).

## 4. Course material and licences

| Material | Licence (to confirm on the pinned files) | How the library uses it |
| --- | --- | --- |
| MIT 6.002 quizzes, exams, homework | MIT OpenCourseWare, Creative Commons BY-NC-SA | Decision L2: adapt the problems into interactive questions with attribution, or write original questions on the same topics. MIT publishes no solutions for this course, so every hint and worked solution is ours and numeric answers are checked by `expr` |
| ETH DDCA, Cornell ECE4070, Caltech CHIC | Not stated in what was downloaded | Linked from the chapters ("Read: ETH lecture 5"). Questions are original. No text copied |
| The Art of Electronics | The owner's copy, all rights reserved | Cited by chapter, section and page only |
| The Book of Secret Knowledge | MIT | Converted and included, with its licence |
| Rustlings, Golings | MIT; Apache-2.0 | Their programs run our exercise sets; their own exercises stay in the shelf |
| Project-authored pages | None yet; the repository has no licence | Decision L3 |

### Sources to add for stages S2 and S3

The pinned set is thin on electromagnetics, RF and the Smith chart: the
owner's *Art of Electronics* gives transmission lines about 13 pages
(1116–1128) and the Smith chart one (1121), according to its subject index.
Open textbooks fill the gap:

| Source | Licence | Covers |
| --- | --- | --- |
| Ellingson, *Electromagnetics*, vols. 1 and 2 (Virginia Tech) | CC BY-SA 4.0 | Transmission lines first, fields, waves; problem sets with a solution manual. No Smith chart |
| Steer, *Microwave and RF Design*, vols. 2–3, 3rd ed. (NC State University, 2019) | CC BY-NC 4.0 | Transmission lines, Smith charts, matching and S-parameters. [Verified editions and offline pins](../../library/INVENTORY.md#transmission-lines-and-smith-chart). |
| IEEE 1800-2023 SystemVerilog standard | Free through the IEEE GET Program, sign-in needed | The language definition for the Verilog chapter |
| Yosys, nextpnr, Verilator and Icarus Verilog manuals | Open; to read before pinning | The FPGA tool flow |

### Reference books

The owner keeps copies of the books below outside the repository. They are
used the way *The Art of Electronics* is: read while writing, cited by chapter
and section. No text, figure, problem or solution is copied from them, and
none is committed, pinned, put on the shelf or passed to the larger project.
Questions written for the library are original even when a book covers the
same topic. The open sources above stay the base, so the library does not
depend on any of these books.

Checked on 2026-12-01: edition and licence from each copyright page, and the
table of contents from bookmarks, or by OCR for scanned copies.

| Book | Copy | Library chapters it informs |
| --- | --- | --- |
| Pozar, *Microwave Engineering*, 4th ed. (2012) | Text | Transmission lines (ch. 2, including 2.4 the Smith chart, 2.5 quarter-wave transformer, 2.8 transients); RF (ch. 4 S-parameters and ABCD matrices, ch. 5 matching: L networks, stubs, multisection, Bode–Fano; ch. 10 noise and distortion; ch. 12 amplifiers; ch. 13 oscillators and mixers; ch. 14 systems); electromagnetism (ch. 1) |
| Ludwig and Bretchko, *RF Circuit Design* | Scanned; OCR reads cleanly | Smith chart (ch. 3), transmission lines (ch. 2), multiport networks (ch. 4), RF filters (ch. 5), matching and biasing (ch. 8), amplifiers (ch. 9), oscillators and mixers (ch. 10) |
| Johnson and Graham, *High-Speed Digital Design: A Handbook of Black Magic* | Scanned; OCR reads cleanly | High-speed signal integrity: rise time and bandwidth (ch. 1), logic gates (ch. 2), transmission lines (ch. 4), ground planes and stack-up (ch. 5), terminations (ch. 6), vias (ch. 7), power systems (ch. 8), connectors and ribbon cables (ch. 9–10), clock distribution and oscillators (ch. 11–12); measurement (ch. 3) |
| Bogatin, *Signal and Power Integrity, Simplified*, 2nd ed. (2010) | Text | High-speed signal integrity: time and frequency domains (ch. 2), the physical basis of R, C and L (ch. 4–6), transmission lines and reflections (ch. 7–8), lossy lines (ch. 9), crosstalk (ch. 10), differential pairs (ch. 11), S-parameters (ch. 12), power distribution (ch. 13); rules of thumb (app. A–B) |
| Ott, *Electromagnetic Compatibility Engineering* (2009) | Text | EMC and ESD: cabling, grounding, filtering, passive components, shielding (ch. 2–6), digital grounding, power distribution and radiation (ch. 10–12), conducted emissions, immunity, ESD (ch. 13–15), PCB stack-up and mixed-signal layout (ch. 16–17), pre-compliance measurement (ch. 18) |
| IPC-2221A (2003) | Text | PCB: electrical clearance, conductor sizing and impedance control (section 6), thermal management (7), holes (9). A later revision exists; cite the section |
| Rappaport, *Wireless Communications*, 2nd ed. (2002) | Scanned; no contents pages; running headers OCR cleanly | Wireless: path loss and link budgets, fading and multipath, modulation, diversity and coding, multiple access, wireless networking. Predates current Wi-Fi and BLE |
| Liao, *Microwave Devices and Circuits*, 3rd ed. | Scanned; OCR reads cleanly | Minor: transmission lines (ch. 3), waveguides (ch. 4), microstrip (ch. 11). Pozar covers the same ground |
| Kang and Leblebici, *CMOS Digital Integrated Circuits*, 3rd ed. | Text | Semiconductors and digital logic at transistor level: MOS transistor, inverter switching and interconnect, dynamic logic, memories, low power, chip I/O circuits, design for test |
| Halliday, Resnick and Walker, *Fundamentals of Physics*, 10th ed.; Serway and Jewett, *Physics for Scientists and Engineers*, 10th ed. | Text | Electromagnetism foundations: charge and fields to Maxwell's equations and electromagnetic waves (Halliday ch. 21–33, Serway ch. 22–33) |
| Mano and Ciletti, *Digital Design*, 5th ed. (2013) and 6th ed. | Text | Verilog and digital logic: HDL sections in every chapter (3.9, 4.12, 5.6, 6.6, chapter 8 register-transfer level, 8.13 SystemVerilog in the 6th), FPGA lab experiments (9.19). The main Verilog teaching reference, because the Harris copy below is unusable |
| Harris and Harris, *Digital Design and Computer Architecture, RISC-V Edition* | **Damaged**: syntax errors; body text neither renders nor extracts, only figures | Not usable |
| Harris and Harris, online chapter 9, "Embedded I/O Systems" (RISC-V edition) | Text | Interfaces and boards: memory-mapped I/O, GPIO, SPI, UART, I2C, PWM, ADC and DAC, LCD and VGA, Bluetooth modules, on the SiFive FE310 |
| Patterson and Hennessy, *Computer Organization and Design*, RISC-V 2nd ed. and MIPS revised 4th ed. | Text | Computer architecture: instructions, arithmetic, the processor and pipelining, memory hierarchy, parallel processors; logic design basics (app. A) |
| Bryant and O'Hallaron, *Computer Systems: A Programmer's Perspective*, 3rd ed. | Text | Systems programming and assembly: data representation, x86-64 machine code, optimisation, memory hierarchy, linking, exceptions, virtual memory, system I/O, network programming, concurrency |
| Kernighan and Ritchie, *The C Programming Language*, 2nd ed.; King, *C Programming*, 2nd ed.; Seacord, *Effective C* (2020); Koenig, *C Traps and Pitfalls* | Text | The C reference page: templates and pitfalls. The C23 draft and cppreference stay the authority |
| Gourley et al., *HTTP: The Definitive Guide* (2002) | Text | Networking: HTTP/1.1 messages, caching, proxies. The pinned HTTP/2 and HTTP/3 books cover the newer protocols |
| Silberschatz, Korth and Sudarshan, *Database System Concepts*, 7th ed. | Text | Distributed systems and system design: storage, indexing, transactions, recovery, distributed databases |
| Cormen et al., *Introduction to Algorithms*, 4th ed.; Sedgewick, *Algorithms*, 4th ed.; Weiss (C++ and Java); Knuth, *TAOCP* vols. 1–2 | Text | Supporting: graph search and data structures for robotics and systems; fixed-point and floating-point arithmetic (Knuth vol. 2) |
| Stewart and Spivak (calculus); Rosen and Epp (discrete mathematics); Sipser, *Theory of Computation* | Text | Background only: the mathematics behind the signals chapter, Boolean logic and state machines |

Four of the owner's books are under Creative Commons licences. Three were
pinned on 2026-12-01 from their authors' own sites rather than from these copies: Shotts, *The
Linux Command Line* (CC BY-NC-ND 3.0, shipped unmodified) for the shell
reference; Chacon and Straub, *Pro Git*, 2nd ed. (CC BY-NC-SA 3.0); Levin,
*Discrete Mathematics: An Open Introduction*, 4th ed. (CC BY-NC-SA 4.0).
Downey's *Think Python* (2012, CC BY-NC 3.0) teaches Python 2 and is not
needed.

The rest of the folder does not bear on the library: artificial
intelligence, JavaScript and React, Java, general computer science surveys,
software engineering, research-paper writing, two saved web pages, and an
85-page sample of *Clean Code*.

Documents licensed for personal use stay in the ignored `library/mirror/`
and in a separately installed package (section 8). Nothing paywalled is
copied or shipped.

## 5. Chapters

Tracks group the chapters on the front page. Code languages per chapter are
listed so the owner can see what Q5 and Q10 mean in practice.

### A. Electrical engineering

| Chapter | State | Code samples | Main sources |
| --- | --- | --- | --- |
| Symbols, DC, AC, semiconductors, op-amps | Existing; deepen every equation | C, Rust, Go, Python (calculations) | MIT 6.002, Lessons in Electric Circuits, Caltech CHIC (Davis, Hajimiri), AoE (cite) |
| Signals and systems: Fourier, Laplace, z-transform, convolution, FIR and IIR filters | New, split from the existing signals chapter | C, Rust, Go, Python | Feedback Systems, AoE (cite) |
| Electromagnetism: fields, Maxwell's equations in use, inductance, shielding, skin effect | New (Q9) | Python, C | Ellingson, *Electromagnetics* vols. 1–2 (to pin) |
| Transmission lines: waves, Z0, reflections, standing waves, VSWR, return loss, termination | New (Q9, Q14) | C, Python | Ellingson vol. 1 ch. 3, Steer vol. 2 §§2.2–2.6, AoE pp. 1116–1128 (cite) |
| The Smith chart: interactive, drag a load, watch Γ and VSWR, step through L-network and stub matching | New (Q9, Q14) | Python, C | Steer vol. 3 §§3.4–3.5, 6.4, 6.7–6.9, AoE p. 1121 (cite) |
| High-speed signal integrity ("black magic"): rise time and bandwidth, reflections, crosstalk, ground bounce, eye diagrams, losses, differential pairs, power distribution | New (Q14, owner-confirmed meaning) | C, Python | AoE pp. 858ff and 868–870 (cite), Steer vol. 2 for transmission lines and coupling |
| RF building blocks: dB and dBm, link budgets, S-parameters, matching, antennas, oscillators, PLLs, mixers, noise | New (Q9) | C, Python | Steer vol. 3 for S-parameters and matching. Verify sources for the remaining topics. AoE (cite) |
| Power conversion; EMC and ESD | New | C | AoE (cite) |
| Semiconductor physics: bands, carriers, pn junction physics | New | Python | Cornell ECE4070 |
| Measurement: oscilloscope and probes, logic analyser, multimeter, spectrum analyser, SDR | New | Python, C | AoE (cite) |

### B. Digital design and computer architecture

| Chapter | State | Code samples | Main sources |
| --- | --- | --- | --- |
| Digital logic | Existing; add Verilog to every circuit | Verilog, C | ETH lectures 2–4a, Logisim guides, MIT 6.002 |
| Verilog: modules, combinational and sequential code, testbenches, simulation | New (Q10) | Verilog | ETH lecture 5, labs 1–9, IEEE 1800-2023 (to obtain), AoE pp. 775 and 778 (cite) |
| FPGAs: LUTs, routing, block RAM, DSP blocks, clocking; synthesis, place and route, timing reports; the open toolchain | New (Q8) | Verilog | ETH lecture 4b and labs, AoE pp. 764–789 (cite), Yosys and nextpnr manuals (to pin) |
| Timing: setup and hold, metastability, clock-domain crossing, verification | New | Verilog | ETH lectures 6 and 6b |
| Computer architecture: ISA, single-cycle to pipelined to out-of-order, branch prediction, caches, memory, DRAM and RowHammer, SIMD and GPUs | New (Q5) | Assembly, C, Verilog | ETH lectures 7–26 and readings |
| Assembly programming | New | Assembly | ETH lecture 9b, Arm ABI documents |

### C. Hardware

| Chapter | State | Code samples | Main sources |
| --- | --- | --- | --- |
| Robotics, interfaces, PCB, badges | Existing; deepen | C, C++, Rust, Assembly (Cortex-M) | Existing sources |
| Boards: ESP32, Raspberry Pi and RP2040, Arduino, STM32: drawn pinouts, boot modes, flashing, debugging | New (Q5) | C, C++, Rust, MicroPython | Vendor documents (to pin, section 9) |
| Ports and interfaces: USB, UART and RS-232/485, SPI, I2C, CAN, JTAG and SWD, Ethernet, HDMI and DisplayPort, PCIe, SD | New (Q5) | C, Rust | Interface chapter, AoE (cite) |
| Cables: twisted-pair categories, T568A and T568B, coax, fibre, PoE, crimping | New (Q5) | none | to pin |
| Wireless: Wi-Fi, Bluetooth classic, BLE and GATT, 802.15.4 and Thread, LoRa | New (Q5) | C, Rust | to pin; links to the RF chapter |
| Cyberdecks: power and batteries, displays, keyboards, enclosures, heat | New (Q5) | C | to pin |
| Hardware hacking, on your own devices: UART and JTAG/SWD discovery, flash dumping, bus sniffing, glitching basics | New (Q12, Q13) | C, Python, Rust | to pin |

### D. Computing

| Chapter | State | Code samples | Main sources |
| --- | --- | --- | --- |
| Systems programming | New | C, Rust, Go, Assembly (x86-64, AArch64) | POSIX, C and C++ drafts, systems library |
| Networking | New | C, Go, Rust | Secret Knowledge, HTTP/2 and HTTP/3 books |
| Distributed systems and system design patterns | New (Q3, Q5) | Go, Rust | System Design Primer, Awesome Scalability |

### E. References

C, C++, Rust, Go, Assembly (Cortex-M Thumb-2, RISC-V, x86-64, AArch64),
Verilog, Python, shell and Lua. AArch64 pages link each instruction and
system register to `library/arm-reference/` (charter A10), already built from
its Markdown archive by `library/arm-src/build.py`. The language pages are converted from `reference/*.md`,
expanded with templates, and linked to the full manuals on the shelf (Rust
1.95 docs, cppreference, Go spec, Python docs).

### Formula sheet

Kept; it lists every named equation in every chapter.

## 6. Rust, Go and Verilog practice sets

Each set follows its tool's own format, so the real tool runs it (Q11).

* **Rust: `library/practice/rust/`.** A Rustlings community-exercises project, the format Rustlings 6 documents (`website/content/community-exercises/index.md` in the pinned v6.5.0 source): `info.toml` with each exercise's name and hint, `exercises/*.rs`, `solutions/*.rs` and a `Cargo.toml`. It runs with the `rustlings` program (6.5.0 in Nixpkgs). No crate dependencies, so it works offline. `rustlings dev check` is part of the build check.
* **Go: `library/practice/go/`.** The Golings format, read from the pinned v0.8.0 source: `info.toml` entries with `name`, `path`, `mode` (`compile` or `test`) and `hint`; each exercise file starts with `// I AM NOT DONE`. Golings reads `info.toml` from the folder it runs in. Golings has no solutions folder, so ours sits beside the exercises, and the build check runs every solution. Golings is not in Nixpkgs, so the NixOS side packages the pinned source.
* **Verilog: `library/practice/verilog/`.** The same shape (exercise, hint, testbench that fails until solved, solution), with a small runner offering `watch`, `hint` and `verify` on Icarus Verilog. This one goes beyond what was asked (decision L8).
* **Topics tie to chapters.** Rust: fixed-point ADC arithmetic, ring buffers, parsing UART frames, register access. Go: protocol parsers, concurrency, network tools. Verilog: the circuits of the digital and FPGA chapters. Each chapter links to its exercises; each hint links back to the section that explains it.

## 7. Verilog and FPGAs

* **Today:** the guide has no Verilog or FPGA content.
* **Sources on hand:** ETH lecture 4b (FPGAs and labs), lecture 5 (Verilog), lectures 6 and 6b (timing, verification and testing), nine lab manuals with supplements and files, and exams from 2012 to 2025, most with solutions. The owner's *Art of Electronics* covers programmable logic on pages 764–789 (PAL, CPLD and FPGA devices, HDL entry from page 775, a Verilog example on page 778, place and route, when to use one), according to its subject index.
* **To obtain:** IEEE 1800-2023, the SystemVerilog standard, which also defines Verilog, is free through the IEEE GET Program after signing in. The owner downloads it; it stays in the ignored mirror.
* **Reference books** (section 4): Mano and Ciletti teach Verilog in every chapter and include FPGA lab experiments; Kang and Leblebici cover the transistor level. The owner's copy of the ETH course textbook (Harris and Harris) is damaged and unusable. "A Tutorial on FPGA Routing" did not download (section 9).
* **Tools in Nixpkgs 26.05:** Icarus Verilog, Verilator, Yosys 0.62, nextpnr, IceStorm, Trellis, openFPGALoader, GTKWave, Surfer, SymbiYosys, Verible, slang and GHDL (package files read on the `nixos-26.05` branch; none built).
* **The ETH labs use Xilinx Vivado** (lab 1 manual, page 1), which is proprietary and not in Nixpkgs. The guide teaches with the open tools; the lab manuals remain readable for their exercises.
* **Boards:** simulation needs no board. For hardware, the open toolchain fully supports Lattice iCE40 and ECP5 parts; Xilinx 7-series support is experimental (verify). Decision L5.

## 8. Packaging and checks

* **Standalone first.** `python3 -B library/src/build.py` builds `library/site/` on any machine with Python 3. The larger project uses that folder.
* **NixOS.** One package builds the site and runs the checks. The pinned documents are a separate package that fetches each file by its SHA256, so a dead URL never blocks a system update (Goldfish M5). Neither is ever pushed to a public binary cache.
* **Local-only material stays local.** Personal-use documents and anything else without a licence to share live only in the ignored mirror. If the builder renders them for reading, it writes to an ignored folder, never to `site/`, never into a package, and `--check` fails if any of their files appear in committed output.
* **A stable path.** Pages open from a fixed path or address, never from a `/nix/store` path, so bookmarks and progress survive rebuilds (decision L1).
* **Checks run by `build.py --check`.** Pages match the source; every internal link resolves; no page loads anything from the network; the script hash matches; question ids are unique and not retired; every equation has its use, example and something to try; every question has an answer, at least one hint and a worked solution; and every page reads correctly without the script.
* **Checks needing toolchains** (`--check-code`): code samples compile; Verilog samples simulate; `rustlings dev check` passes; every Go and Verilog solution passes.

## 9. Not yet verified

* How Firefox and LibreWolf treat storage and fonts for `file://` pages: whether pages share storage and whether it survives closing the browser. This is tested in the VM before decision L1 is final.
* The exact Creative Commons version on the pinned MIT 6.002 files, and the terms on the ETH, Cornell and Caltech material.
* Whether Michroma and Azeret Mono, the guide's fonts, are under the SIL Open Font License, so the site can ship them.
* Open documents for the hardware chapters (board datasheets and reference manuals, cable standards summaries, Bluetooth and Wi-Fi primers): each needs its terms read before it is pinned.
* The Yosys, nextpnr, Verilator and Icarus manuals: their licences and an offline form to pin.
* Five ETH readings that did not download (listed in INVENTORY.md).

## 10. Decisions for the owner

| # | Decision | Recommendation | Why |
| --- | --- | --- | --- |
| L1 | Where pages open from | A local server bound to 127.0.0.1 only, started on demand by a systemd user socket; pages still open from files for reading | One origin gives one shared, lasting store for progress and a browser exception that can name it. File pages' storage is unverified |
| L2 | MIT 6.002 problems | Adapt them into interactive questions with attribution, in their own folder under CC BY-NC-SA | It is what Q7 asked for; the separate folder keeps the licence boundary clear |
| L3 | Licence for the project's own pages | Owner's choice; it matters for the larger project | The repository has no licence today |
| L4 | Look | The current plain dark style with its fonts shipped, and an optional Kingdom Hearts skin added by the dotfiles | The larger project gets a site with no owner-supplied assets; the desktop still gets KH |
| L5 | FPGA hardware | Simulation first; if a board is wanted, a Lattice iCE40 or ECP5 board | Fully supported by open tools in Nixpkgs |
| L6 | Chapters and order | Section 5 and the stages below | Owner's priorities first, after one complete chapter |
| L7 | Assembly targets | Cortex-M Thumb-2 for microcontroller pages, RISC-V for architecture pages (MIPS where a page follows ETH material), x86-64 and AArch64 for systems pages | Each matches the hardware the page is about |
| L8 | Verilog practice set in the Rustlings shape | Yes | One way of practising for all three languages |
| L9 | Store progress | Yes, with export and import | Exams and tests were asked for; export covers backup and the second laptop |

### Stages

| Stage | Contents | Done when |
| --- | --- | --- |
| S1 | Builder changes (policy and inline script, `eq` fields, `code_set`, questions, ids, checks), the front page and shelf, and the DC chapter finished completely | DC passes every check, with drills, MIT questions, an exam and code in four languages; reviewed by an eligible independent peer |
| S2 | Transmission lines, Smith chart, high-speed signal integrity, RF, electromagnetism | Each chapter as complete as DC |
| S3 | Verilog, FPGAs, timing, digital logic upgraded; Verilog practice set | Every sample simulates |
| S4 | Hardware track and measurement | Sources pinned with their terms read |
| S5 | Architecture, computing, references; Rust and Go practice sets | `rustlings dev check` and every Go solution pass |
| S6 | Remaining existing chapters deepened; track exams | Every equation has its use, example and something to try |
