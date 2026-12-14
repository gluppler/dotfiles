# Offline reference library

Open the [offline library home page](index.html) for the NixOS daily-driver
workflow. Start with [Neovim](neovim-reference/index.html) for editing,
[Zephyr](zephyr-reference/index.html) for firmware, [KiCad](kicad-reference/index.html)
for schematic and board checks, or [NixOS](nixos-reference/index.html) for
configuration checks and closure measurement. Every topic has its own top-level
`library/<topic>-reference/` directory styled after Jon's Arm Reference.

The [library home page](index.html) also opens the electronics guide, Arm
reference and The Book of Secret Knowledge. These pages work offline and can
be read independently of the system configuration.

The system does not install the library, so a rebuild never changes it. Read
it from a clone of this repository. In LibreWolf, press `Ctrl+O`, open
`library/index.html` and bookmark it with `Ctrl+D`. The HTML pages are
generated and committed with their sources, so nothing needs to be built.
To update the library, run `git pull` in the clone and reload the page.

* [Requirements](REQUIREMENTS.md) records the owner's requests.
* [Inventory](INVENTORY.md) records the sources, checks and remaining gaps.

| Path | Contents | License |
| --- | --- | --- |
| `index.html` | The library's home page: open it first. It links the offline reference collections below. | Project-authored |
| `electronics/` | Illustrated, animated electronics guide in 27 HTML pages: schematic symbols, DC, AC, semiconductors, op-amps, digital logic, signals and control, robotics mathematics plus expanded robotics dynamics/control, mobile SLAM/planning, and BLDC FOC/real-time actuation, microcontroller interfaces, PCB design, badges and hardware projects, transmission lines, parts chapters (resistors, capacitors, inductors and transformers, diodes and transistors, ICs and SoCs, memory, and other parts), Smith chart, RF/signal integrity/electromagnetism, Verilog/FPGAs/timing/Logisim components, and a formula sheet. Interactive quizzes and timed exams run via a single CSP-hashed inline script (`runtime.js` + `expr.py`), and every page reads without it. | Project-authored |
| `electronics-src/` | Python generator for `electronics/` (standard library only). `code/` holds the worked programs and their conventions (`code/README.md`). `asmvm.py` builds and runs the x86-64 and AArch64 programs with gcc in small Alpine Linux virtual machines; `asmvm.lock` pins what they are made from. `armref.py` checks every AArch64 instruction against Jon's Arm Reference and links it there. `quizzes.py`, `quizzes_parts.py`, `runtime.js` and `expr.py` power the interactive practice and timed exam layer. | Project-authored |
| `practice/` | Offline Rustlings-format Rust exercises (`practice/rust/`), Golings-format Go exercises (`practice/go/`), and Verilog exercises with `verify.py` (`practice/verilog/`). | Project-authored |
| `notes-src/` | Python generator (standard library only) for the 17 top-level `<topic>-reference/` directories (`notes-src/topics/`), `secret-knowledge/`, and `index.html`. Markdown stays the source; web addresses appear as text, not links. | Project-authored |
| `arm-reference/` | Jon's Arm Reference, version 2026.09: every Armv8-A and Armv9-A instruction (base, SIMD and floating point, SVE, SME) and system register, as 4,285 pages in the guide's look. Open `arm-reference/index.html`. Built from the Markdown archive in `arm-src/` by `arm-src/build.py`; see `arm-src/NOTICE.md`. | Arm Limited's copyright, no licence; included by owner decision (charter A10) |
| `secret-knowledge/` | Seven chapters selected from The Book of Secret Knowledge, as Markdown with an HTML page beside each (open `secret-knowledge/index.html`). | MIT, see `secret-knowledge/LICENSE.md` |
| `sources.lock` | Pinned downloads: name, archive root or file, SHA256 and URL. Only the records are committed. | Records only; each document keeps its publisher's terms |
| `books.lock` | Eleven Linux From Scratch family books pinned to git revisions. | Records only |
| `catalogue.txt` | Section, title and path of each downloadable document. | Project-authored |
| `mirror/` | Local copies of every pinned file, each checked against its SHA256. **Ignored by Git and never committed**: several files are for personal use only. | Each publisher's terms |

## Practice layer and offline exercises

`electronics-src/runtime.js` checks numeric and multiple-choice answers,
runs timed exams with hidden hints/verdicts until completion, and tracks
chapter progress in `00-contents.html`. All 25 chapters (`01-symbols`–`11-badges`
and `13-transmission-lines`–`26-robotics-actuation-realtime`, 58 unique quiz IDs) ship
interactive `Practice and timed exam` suites, while keeping full offline
readability when JavaScript is disabled. Offline code drills sit in
`library/practice/{rust,go,verilog}/`.

## Regenerate or check the electronics guide

```sh
cd library/electronics-src
python3 -B build.py --check   # exit 0: the HTML matches the generator
python3 -B build.py           # rewrite library/electronics from the source
python3 -B build.py --check-code   # build and run every program; each must print the page's output
```

`--check-code` needs `cc`, `rustc`, `go`, `python3`, `iverilog` and, for the
assembly, QEMU (`qemu-system-x86_64`, `qemu-system-aarch64`); a missing tool
is reported as skipped. The assembly runs in Alpine Linux virtual machines
fetched once into the ignored `library/mirror/vm/`:

```sh
python3 -B asmvm.py fetch    # download, verify Alpine's signatures, record asmvm.lock
python3 -B asmvm.py verify   # check the mirror against asmvm.lock
python3 -B asmvm.py smoke    # build and run one small program on each architecture
```

A pass there is a test in a virtual machine, not on any physical machine.

## Regenerate or check the notes pages

```sh
cd library/notes-src
python3 -B build.py --check   # exit 0: <topic>-reference/, secret-knowledge/ and index.html match the Markdown
python3 -B build.py           # rewrite them
```

## Build the full language references locally

Non-electronics references use the layout from the local Jon’s Arm Reference
edition, defined in `reference_layout.py`. Every topic now has its own top-level
`<topic>-reference/` directory (`assembly-reference/`, `boards-and-cyberdecks-reference/`,
`computer-architecture-reference/`, `embedded-reference/`,
`hardware-hacking-reference/`, `hardware-optimization-reference/`, `kicad-reference/`,
`neovim-reference/`, `nixos-reference/`, `ports-cables-wireless-reference/`,
`python-reference/`, `security-hardening-reference/`, `shell-reference/`,
`system-design-reference/`, `systemd-network-reference/`, `wayland-desktop-reference/`,
`zephyr-reference/` alongside `arm-reference/`, `c-reference/`, `cpp-reference/`,
`go-reference/`, and `rust-reference/`). The C, C++, Go and Rust shelves build
into separate local directories; generate them before opening their `index.html` files.

| Reference | Reproduction instructions |
| --- | --- |
| C and C++ | [cppreference snapshot](c-src/README.md) |
| Go 1.27.4 | [Go reference](go-src/README.md) |
| Rust 1.95.0 | [Rust documentation component](rust-src/NOTICE.md) |

## Refill the mirror

Every record in `sources.lock` can be fetched again and checked against its
SHA256; a file whose hash differs is not accepted. The LFS-family books are
git revisions; `library/mirror/books/<book>.git` holds bare copies. How the
NixOS configuration installs the library is a design decision recorded in the
architecture proposal.
