# Offline reference library

The offline library for practising engineering and hardware hacking with the
network unplugged (charter amendments A2, A3, A9). It is the main priority of
this repository and will also be used by a larger project, so it is kept
self-contained here: nothing in this folder depends on the NixOS
configuration.

* [REQUIREMENTS.md](REQUIREMENTS.md): what the owner asked for, quoted, with dates.
* [INVENTORY.md](INVENTORY.md): everything the library holds or pins, where it came from, what was verified, and what is still missing.

| Path | Contents | License |
| --- | --- | --- |
| `index.html` | The library's home page: open it first. It links the four collections below. | Project-authored |
| `electronics/` | Illustrated, animated electronics guide in 21 HTML pages: schematic symbols, DC, AC, semiconductors, op-amps, digital logic, signals and control, robotics mathematics, microcontroller interfaces, PCB design, badges and hardware projects, transmission lines, chapters on the parts themselves (resistors, capacitors, inductors and transformers, diodes and transistors, ICs and SoCs, memory, and the other parts on a board), and a formula sheet. Worked programs print the same results in every language they are given in. Some figures turn in 3D with the mouse, a finger or the arrow keys, using one inline script allowed by its hash; every page reads without it. Pages link only to each other and load nothing from the network. | Project-authored |
| `electronics-src/` | Python generator for `electronics/` (standard library only). `code/` holds the worked programs and their conventions (`code/README.md`). `asmvm.py` builds and runs the x86-64 and AArch64 programs with gcc in small Alpine Linux virtual machines; `asmvm.lock` pins what they are made from. `armref.py` checks every AArch64 instruction against Jon's Arm Reference and links it there. `runtime.js` and `expr.py` are the unfinished practice layer. | Project-authored |
| `reference/` | Language and tool notes with example templates: assembly, C, C++, Go, Python, Rust, shell, Zephyr, vis, and embedded development, as Markdown with an HTML page beside each (open `reference/index.html`). Some mention FreeBSD paths and the old `nostromo-docs` command. | Project-authored |
| `notes-src/` | Python generator (standard library only) for the HTML pages of `reference/` and `secret-knowledge/` and for `index.html`. The Markdown stays the source; web addresses appear as text, not links. | Project-authored |
| `arm-reference/` | Jon's Arm Reference, version 2026.09: every Armv8-A and Armv9-A instruction (base, SIMD and floating point, SVE, SME) and system register, as 4,285 pages in the guide's look. Open `arm-reference/index.html`. Built from the Markdown archive in `arm-src/` by `arm-src/build.py`; see `arm-src/NOTICE.md`. | Arm Limited's copyright, no licence; included by owner decision (charter A10) |
| `secret-knowledge/` | Seven chapters selected from The Book of Secret Knowledge, as Markdown with an HTML page beside each (open `secret-knowledge/index.html`). | MIT, see `secret-knowledge/LICENSE.md` |
| `sources.lock` | Pinned downloads: name, archive root or file, SHA256 and URL. Only the records are committed. | Records only; each document keeps its publisher's terms |
| `books.lock` | Eleven Linux From Scratch family books pinned to git revisions. | Records only |
| `catalogue.txt` | Section, title and path of each downloadable document, from the old reader's catalogue. | Project-authored |
| `mirror/` | Local copies of every pinned file, each checked against its SHA256. **Ignored by Git and never committed**: several files are for personal use only. | Each publisher's terms |

## Practice layer: unfinished

`electronics-src/runtime.js` checks answers, runs timed exams, recomputes
calculators and keeps progress in the browser. `electronics-src/expr.py` keeps
the page's arithmetic identical to the Python that draws the figures. No
chapter uses either one yet, no questions have been written, and the pages'
Content-Security-Policy (`page.py`) blocks all scripts, so the script could not
run as the pages are built today. Every page must keep working with the script
absent.

## Provenance

Copied on 2026-12-01 from `../freebsd-dotfiles` at commit
`564b83fe832acca9c5297ed7c530de0e0f1d8e07`, plus that checkout's uncommitted
`.install/electronics/expr.py` and `.install/electronics/runtime.js`. Source
paths: `docs/electronics`, `.install/electronics`, `docs/reference`,
`docs/secret-knowledge`, `docs/EMBEDDED.md` (now `reference/embedded.md`), the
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
python3 -B build.py --check   # exit 0: reference/, secret-knowledge/ and index.html match the Markdown
python3 -B build.py           # rewrite them
```

## Refill the mirror

Every record in `sources.lock` can be fetched again and checked against its
SHA256; a file whose hash differs is not accepted. The LFS-family books are
git revisions; `library/mirror/books/<book>.git` holds bare copies. How the
NixOS configuration installs the library is a design decision recorded in the
architecture proposal.
