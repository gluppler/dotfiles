# Offline library: inventory

**Status: incomplete, 2026-12-01.** What the library holds or pins, and what is
missing against [REQUIREMENTS.md](REQUIREMENTS.md). Files under `mirror/` are
ignored by Git and are never committed.

## Pinned and mirrored

| Group | Records | Mirror state |
| --- | --- | --- |
| Earlier library (`doc-*` from freebsd-dotfiles) | 58 | 57 downloaded and SHA256-verified; `doc-feedback-systems` stopped partway (curl failed after HTTP 200), retry needed |
| cppreference HTML archive | 1 | Copied from `freebsd-dotfiles/.build/downloads`; matches its pin |
| MIT 6.002 quizzes, exams, homework, labs | 30 | All downloaded; hashes recorded at download |
| Caltech CHIC | 2 | Downloaded and pinned; Davis, *Linear Circuit Analysis* stopped partway, retry needed. The two YouTube playlists are links only |
| Cornell ECE4070/MSE6050 2017 | 13 | All downloaded; hashes recorded at download |
| DocBook XML 4.5 and XSL 1.79.2 (`tool-*`) | 2 | Copied from linux-dotfiles; MD5 matches the pinned BLFS 13.1 book |
| LFS-family books (`books.lock`) | 11 | Bare git copies in `mirror/books/` |
| Rust 1.95.0 documentation (`doc-rust-docs`) | 1 | Downloaded; SHA256 matches the `.sha256` file Rust publishes beside it |
| Rustlings v6.5.0 and Golings v0.8.0 sources | 2 | Downloaded; 94 Rust and 43 Go exercise files. Rustlings includes its solutions |

## Collected but not yet merged into `sources.lock`

* ETH DDCA spring 2026: 165 files after dropping slide decks that have a PDF copy. The first run pinned 116; 45 were refused with HTTP 403, mostly by the ETH server, and are being retried one at a time. One technical document returns 404. The 43 lecture `.pptx` files are not pinned.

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

## Gaps against the requirements

| Requirement | State |
| --- | --- |
| 1 Format: all Markdown converted to guide HTML | Not started |
| 2 Depth: when to use, worked example, something to try | Partial; the owner found it not deep enough |
| 3 Quizzes, tests, exams with hints | Not started; the page CSP blocks the script |
| 4 Code in C/C++, Rust, Go, Assembly, Verilog | Not started (guide code is Python and C) |
| 5 Rustlings and Golings format | Sources pinned; library exercises in their format not started |
| 6 Smith chart, RF, electromagnetism, FPGAs, signals depth | Missing, including the "black magic" of high-speed and RF design (signal integrity, transmission lines; confirmed by the owner 2026-12-01) |
| 7 Boards, cables, wireless, ports, cyberdecks, hardware hacking | Missing |
| 8 Architecture, system design patterns, Secret Knowledge | Partial; Networks chapter added |
| 9 Complete language references | Sources found for C, C++, Rust, Go, Python, Lua, CMake and LLVM (tables above); CMake needs an override. Not built or opened yet |
| 10 Course material offline | MIT and Cornell done; Caltech one file missing; ETH in progress |
| 11 Logisim recreated, no Java mention | Java sentence removed; recreation not started |
| 12 The Art of Electronics as cited reference | Rule recorded; never committed |
