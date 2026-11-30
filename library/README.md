# Offline reference library

Reference material written for the earlier FreeBSD project and carried over
unchanged (charter amendment A2). Every file here works offline. Nothing here
is installed or configured yet; how the desktop opens it is a design decision
recorded in the architecture proposal.

| Path | Contents | License |
| --- | --- | --- |
| `electronics/` | Illustrated, animated electronics guide in 13 HTML pages: schematic symbols, DC, AC, semiconductors, op-amps, digital logic, signals and control, robotics mathematics, microcontroller interfaces, PCB design, badges and hardware projects, and a formula sheet. Pages link only to each other and load nothing from the network. | Project-authored |
| `electronics-src/` | Python generator for `electronics/` (standard library only). `runtime.js` and `expr.py` were uncommitted work in the source project. | Project-authored |
| `reference/` | Short language and tool notes: assembly, C, C++, Go, Python, Rust, shell, Zephyr, vis. Some mention FreeBSD paths and the old `nostromo-docs` command. | Project-authored |
| `secret-knowledge/` | Six chapters selected from The Book of Secret Knowledge. | MIT, see `secret-knowledge/LICENSE.md` |
| `sources.lock` | The 58 `doc-*` records of the source project's downloadable library: name, archive root, SHA256 and URL. Only the records are kept; no document is committed. | Records only; each document keeps its publisher's terms |

## Quizzes, tests and exams: unfinished

The library is for practising engineering and hardware hacking offline. The
practice layer was started but not finished. `electronics-src/runtime.js`
checks answers, runs timed exams, recomputes calculators and keeps progress in
the browser. `electronics-src/expr.py` keeps the page's arithmetic identical to
the Python that draws the figures. No chapter uses either one yet, the page
builder does not emit questions or load the script, and no questions have been
written. Every page must keep working with the script absent. Details are in
`docs/audit/historical-audit.md`.

The guide also lacks transmission lines, the Smith chart, RF, high-speed
signal integrity, measurement and hardware-hacking chapters. See
`docs/proposal/library-coverage.md`.

## Provenance

Copied on 2026-12-01 from `../freebsd-dotfiles` at commit
`564b83fe832acca9c5297ed7c530de0e0f1d8e07`, plus that checkout's uncommitted
`.install/electronics/expr.py` and `.install/electronics/runtime.js`. Source
paths: `docs/electronics`, `.install/electronics`, `docs/reference`,
`docs/secret-knowledge` and the `doc-*` lines of `.install/sources.lock`.

One change was made: `electronics-src/build.py` now writes to
`library/electronics` instead of `docs/electronics`.

Not carried over: the `nostromo-docs` reader, its man page and menu entries,
the FreeBSD project guides in `docs/*.md`, FreeBSD port research in
`docs/research/`, and the FreeBSD visual design notes in `docs/design/`.

## Regenerate or check the electronics guide

```sh
cd library/electronics-src
python3 -B build.py --check   # exit 0: the HTML matches the generator
python3 -B build.py           # rewrite library/electronics from the source
```

Verified on 2026-12-01 with Python 3.13.13 on macOS: `--check` exited 0. A
copy with one page edited exited 1 and named `02-dc.html`.

## The downloadable library

`sources.lock` lists the books the guide summarizes, plus language standards
and systems reading: circuits (MIT 6.002, Lessons in Electric Circuits,
Logisim), robotics and control, PCB and badge documentation, POSIX, the C and
C++ drafts, the Arm ABI, Go by Example, the style guides and the systems
library. Several are licensed for personal use only, so they must never be
committed or pushed to a public binary cache. Whether to fetch them with Nix
is an open decision.
