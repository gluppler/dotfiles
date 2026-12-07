# Offline library: inventory

**Status: incomplete.** This inventory tracks committed material, pinned inputs
and local reference candidates against the [library requirements](REQUIREMENTS.md).
Git ignores all files under `mirror/`.

## Pinned and mirrored

| Group | Records | Mirror state |
| --- | --- | --- |
| Earlier library (`doc-*` from freebsd-dotfiles) | 58 | All downloaded and SHA256-verified against the old pins |
| cppreference HTML archive | 1 | Copied from `freebsd-dotfiles/.build/downloads`; matches its pin |
| MIT 6.002 quizzes, exams, homework, labs | 30 | All downloaded; hashes recorded at download |
| Caltech CHIC | 3 | Hajimiri's analog draft, Davis's *Linear Circuit Analysis* and its sharing permission. The two YouTube playlists are links only |
| Cornell ECE4070/MSE6050 2017 | 13 | All downloaded; hashes recorded at download |
| DocBook XML 4.5 and XSL 1.79.2 (`tool-*`) | 2 | Copied from linux-dotfiles; MD5 matches the pinned BLFS 13.1 book |
| LFS-family books (`books.lock`) | 11 | Bare git copies in `mirror/books/` |
| Rust 1.95.0 documentation (`doc-rust-docs`) | 1 | Downloaded; SHA256 matches the `.sha256` file Rust publishes beside it |
| The Linux Command Line, Pro Git, Levin's Discrete Mathematics | 3 | Downloaded from the authors' own release sites; Creative Commons licences read from each file |
| Rustlings v6.5.0 and Golings v0.8.0 sources | 2 | Downloaded; 94 Rust and 43 Go exercise files. Rustlings includes its solutions |
| ETH DDCA spring 2026 | 160 | 41 lecture PDFs, 34 lab files, 26 exams and solutions, 57 readings, 1 assignment guide, the MIPS reference card. Five links on the spring 2026 pages were broken; those files come from the spring 2025 course. Lecture `.pptx` copies are not pinned |
| ETH DDCA recovered readings | 5 | FPGA routing, O-GEHL and the three readings verified below |
| Steer, *Microwave and RF Design*, volumes 2 and 3 | 2 | Third edition PDFs, verified and pinned for the Transmission Lines and Smith Chart chapter |

On 2026-12-04 all 279 records in `sources.lock` matched their files in the
main worktree's `mirror/`. `catalogue.txt` gives each reading a section and title.

## Arm reference (committed by owner decision)

`arm-reference/`: Jon's Arm Reference, Armv8-A and Armv9-A instructions and
system registers, version 2026.09, as 4,285 pages in the guide's look (55 MB),
with no links off the machine. Built by `arm-src/build.py` from the Markdown
archive in `arm-src/archive/` (4,285 pages and 7 figures, 31 MB), copied
unchanged on 2026-12-01 from the 64kb project, `arm-reference/` at commit
`85783f9`. `python3 -I build.py --check` exit 0 on 2026-12-01.
Every page is "Copyright © 2010-2026 Arm Limited" and the archive has no
licence; it is in the library by the owner's decision (charter A10,
decision 0010). Source, version, copyright and what the
build changes are in `arm-src/NOTICE.md`.

## Recovered ETH readings

Two previously missing PDFs were recovered and SHA-256 pinned in the main
worktree's ignored mirror. The FPGA routing tutorial came from the
[University of Florida](https://gstitt.ece.ufl.edu/courses/fall25/eel4720_5721/reading/Routing.pdf).
The O-GEHL paper came from the
[ISCA proceedings](https://pages.cs.wisc.edu/~isca2005/papers/06B-03.PDF).
The three remaining readings were recovered on 2026-12-04.

| Reading | Source | Verification |
| --- | --- | --- |
| Seznec, "An Optimized 2bcgskew Branch Predictor" (2003) | [IRISA original, archived 2005-10-24](https://web.archive.org/web/20051024223356id_/http://www.irisa.fr/caps/people/seznec/Optim2bcgskew.pdf) | Three pages. First-page title, author and date match. The payload matches the archive's recorded digest. |
| Seznec and Michaud, "A Case for (Partially) Tagged Geometric History Length Branch Prediction" (2006) | [Journal of Instruction-Level Parallelism, volume 8](https://jilp.org/vol8/v8paper1.pdf) | 23 pages. OCR of the rendered first page confirms title and authors. |
| Boole, "The Mathematical Analysis of Logic" (1847) | [Project Gutenberg eBook 36884, UK Mirror Service](https://www.mirrorservice.org/sites/ftp.ibiblio.org/pub/docs/books/gutenberg/3/6/8/8/36884/36884-pdf.pdf) | 101 PDF pages. The title, author and Gutenberg identifier match. The 2011 transcription includes the Gutenberg terms. |

The recovered PDFs stay in the ignored mirror under their source IDs. Keep
their publisher terms with the reference copies and use `sources.lock`
to verify restored files.

## Transmission Lines and Smith Chart

Michael Steer's third edition was published by NC State University in 2019.
Both PDFs carry the [CC BY-NC 4.0 licence](https://creativecommons.org/licenses/by-nc/4.0/).
Keep attribution with the copies and observe the noncommercial restriction.
The NC State download URLs returned bot-detection pages during verification.
The pins use the Syiah Kuala University open educational resources mirror.
The PDF title and copyright pages match the edition and ebook ISBNs in the
NC State records.

| Volume | Publisher record | Pinned download record | Coverage checked |
| --- | --- | --- | --- |
| 2, *Transmission Lines* (9781469656939) | [UNC Press](https://uncpress.org/9781469656939/microwave-and-rf-design-volume-2/) | [Syiah Kuala University](https://oer.usk.ac.id/items/show/2943) | 304 PDF pages. §§2.2–2.6 cover waves, reflection, VSWR and termination. |
| 3, *Networks* (9781469656953) | [UNC Press](https://uncpress.org/9781469656953/microwave-and-rf-design-volume-3/) | [Syiah Kuala University](https://oer.usk.ac.id/items/show/2945) | 260 PDF pages. §§3.4–3.5 cover the Smith chart. §§6.4 and 6.7–6.9 cover L-network and stub matching. |

## Language and tool manuals from Nixpkgs

Checked against the `nixos-26.05` branch on 2026-12-01 by reading each package
file. Nothing has been built; these are claims about the package definitions.

| Manual | Where it comes from | Note |
| --- | --- | --- |
| C library and system calls | `man-pages`, `man-pages-posix` | Package files exist |
| C++ library | `stdman`, `cppreference-doc` | Package files exist; the pinned cppreference archive is kept as well |
| Rust books and standard library | `doc-rust-docs` record above | Nixpkgs builds `rustc` with `--disable-docs`, so its `doc` output does not hold them. The default `rust` is 1.95 |
| Go spec, memory model, assembler guide, GODEBUG | `go` (1.26 default) | Its install copies the `doc` folder into `share/go`; `go help` and `go doc` are built in |
| Python | `pythonDocs` (HTML and text) | Attribute exists in `all-packages.nix` |
| Lua 5.4 manual | `lua5_4`, `doc` output | Installs the reference manual to `share/doc/lua-<version>` |
| CMake manuals | `cmake` only with `buildDocs = true` | The default `cmake` has no UI toolkits, so it builds no manuals. An override rebuilds CMake locally |
| LLVM, Clang, LLDB man pages | `llvmPackages.llvm-manpages`, `clang-manpages`, `lldb-manpages` | Default `llvmPackages` is 21 |
| Rustlings | `rustlings` 6.5.0 | Same version as the pinned source |
| Golings | Not in Nixpkgs | Use the pinned source with Go |
| DocBook 4.5 DTD and XSL stylesheets | DocBook DTD 4.5 and `docbook-xsl` | Package files exist; the pinned archives are kept for the LFS books |
| NixOS, Nix and Home Manager manuals | `documentation.nixos.enable`, `documentation.doc.enable`, Home Manager `manual.html.enable` | Options known from NixOS; check on the first VM build |
| Offline viewers | `zeal`, `kiwix`, `kiwix-tools` | Package files exist; none chosen. The library itself needs only a browser |

## Local language-reference candidates (2026-12-03)

All twelve topic guides previously under `library/reference/` now live in dedicated top-level `library/<topic>-reference/` directories styled after Jon's Arm Reference, and `library/reference/` has been removed.

| Candidate | Source and reproduction evidence | Local output bytes |
| --- | --- | --- |
| C and C++ | Pinned `doc-cppreference` v20250209 archive. Its hash passed the builder check, with 627 C and 6,011 C++ articles and zero drift. | 8,635,593 C and 85,058,147 C++ |
| Go | Local Go 1.27.4. The builder's check reproduced all 427 files with zero drift using a temporary build cache and offline Go settings. | 10,315,388 |
| Rust | The [Rust importer](rust-src/NOTICE.md) verifies the pinned Rust 1.95.0 archive. After regeneration, its check found zero differing or extra files across 48,625 HTML pages and 51,910 files in total. | 680,071,316 |

A static HTML scan found no missing target paths or active remote HTTP links
in the C, C++ and Go candidates, across 628, 6,012 and 418 HTML pages
respectively. After the Rust importer repair, the Rust scan found no missing
or external targets across 1,712,512 local references. The scan covers HTML
`href` and `src` attributes. It skips data, mail, telephone and JavaScript
schemes, and does not verify every fragment ID or URL built at runtime.

Headless Chromium in offline mode opened all four entry pages. Rust Book and
standard library search each returned a local result that opened. Browser
checks also confirmed that the repaired slice sort link reached its method,
the optional missing trait script was absent, an included trait index still
loaded, and the previously active Playground anchors were inactive.

A clean tracked-source extraction of `0a9566f` reproduced the C, C++, Go and
Rust output trees byte for byte using the existing pinned archives and Go
1.27.4. Matching file counts were 634, 6,078, 427 and 51,910 respectively.

The C, C++, Go and Rust importers and their source notices are tracked.
They use the local Arm reference page layout. The generated full reference
trees stay local pending license and shelf integration review.

## Note-shelf imports for Arm Reference parity (Decision 0024)

Each note shelf keeps its original pages and gains the complete licensed manuals
for its subject. The notes builder links each import from the shelf's own index.

| Shelf | Imported manual | Source and licence | Builder |
| --- | --- | --- | --- |
| `system-design-reference` | The System Design Primer (`primer/`) | Pinned `doc-system-design` archive, revision `ae9bbd7`, CC BY 4.0. Details: [NOTICE](system-design-src/NOTICE.md) | `system-design-src/build.py` |

## Gaps against the requirements

| Requirement | State |
| --- | --- |
| 1 Format: all Markdown converted to guide HTML | The reference notes and Secret Knowledge chapters have generated HTML. Complete coverage of imported course and language material remains open. |
| 2 Depth: when to use, worked example, something to try | Partial; the owner found it not deep enough |
| 3 Quizzes, tests, exams with hints | Interactive `Practice and timed exam` suites (`runtime.js` + `expr.py`) wired for all 25 chapters (`01-symbols`–`11-badges` and `13-transmission-lines`–`26-robotics-actuation-realtime`, 58 unique quiz IDs, with `00-contents.html` progress tracker). |
| 4 Code in C/C++, Rust, Go, Assembly, Verilog | Committed electronics examples include C, Rust, Go, Python, Verilog, x86-64 and AArch64 assembly. C++ examples exist in the reference shelf. Electronics C++ expansion remains open. |
| 5 Rustlings and Golings format | Offline practice sets created under `library/practice/{rust,go,verilog}/` with solutions and `verify.py`. |
| 6 Smith chart, RF, electromagnetism, FPGAs, signals depth | Chapters `13-transmission-lines`, `21-smith-chart`, `22-rf-and-em`, and `23-verilog-and-fpgas` implemented with worked L-match/stub/skin-depth/Friis/CDC/timing labs, SVGs, and tables. |
| 7 Boards, cables, wireless, ports, cyberdecks, hardware hacking | Dedicated top-level offline references added (`boards-and-cyberdecks-reference/`, `ports-cables-wireless-reference/`, `hardware-hacking-reference/`) covering ESP32, STM32, Raspberry Pi, Arduino, cyberdecks, USB-C PD/PCIe/ports, Ethernet/PoE/fiber cables, Wi-Fi/Bluetooth/BLE, and authorized hardware hacking (UART/JTAG/SWD, flash dumping, logic analysis, side-channel/SDR). |
| 8 Architecture, system design patterns, Secret Knowledge | Dedicated `computer-architecture-reference/` (pipelines, 2bcgskew/O-GEHL/TAGE, Tomasulo/ROB, SIMD/Roofline, caches/MESI/DRAM) and `system-design-reference/` (resilience patterns, CAP/PACELC, Raft/quorums, Little's Law/tail latency) added alongside `secret-knowledge/` (including `networks.md`). |
| 9 Complete language references | Sources found for C, C++, Rust, Go, Python, Lua, CMake and LLVM (tables above); CMake needs an override. AArch64 instructions and registers: `arm-reference/`, built. C, C++, Go and Rust have local candidates above. Remaining manual and coverage gaps are open |
| 10 Course material offline | MIT, Caltech, Cornell and ETH inputs are pinned and verified in the local mirror. Imported course HTML coverage is tracked separately in requirement 1. |
| 11 Logisim recreated, no Java mention | Offline Logisim component reference added in `23-verilog-and-fpgas.html` with zero Java mention. |
| 12 The Art of Electronics as cited reference | Rule recorded; never committed |

## Source history

Copied on 2026-12-01 from `../freebsd-dotfiles` at commit
`564b83fe832acca9c5297ed7c530de0e0f1d8e07`, plus that checkout's uncommitted
`.install/electronics/expr.py` and `.install/electronics/runtime.js`. Source
paths: `docs/electronics`, `.install/electronics`, `docs/reference`,
`docs/secret-knowledge`, `docs/EMBEDDED.md` (now `embedded-reference/`), the
`doc-*` and `cppreference` lines of `.install/sources.lock`, and the catalogue
in `bin/nostromo-docs`. `books.lock` and the DocBook records come from
`../linux-dotfiles`. `secret-knowledge/networks.md` was added from the local
clone of The Book of Secret Knowledge at the same upstream commit as the other
chapters. Later additions are listed in INVENTORY.md.

Changes to carried-over files:

* `electronics-src/build.py` writes to `library/electronics` instead of `docs/electronics`.
* `electronics-src/digital.py` no longer says Logisim is a Java program that this desktop cannot run, as the owner asked on 2026-11-13; `electronics/06-digital.html` was regenerated.

Not carried over: the `nostromo-docs` reader, its man page and menu entries,
the FreeBSD project guides in `docs/*.md` other than `EMBEDDED.md`, FreeBSD
port research in `docs/research/`, and the FreeBSD visual design notes.
