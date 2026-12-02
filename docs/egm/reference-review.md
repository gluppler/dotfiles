# Offline reference review, 2026-12-02

A native Codex Comprehension Goldfish in a fresh conversation read the eleven
reference notes, both shelf indexes, the generator and the library README at
`d021363`. Its read-only check found that all 90 links from the library home
page and the twelve reference HTML pages resolved.

| Finding | Change |
| --- | --- |
| Major. The Zephyr guide starts inside an initialized workspace. | Documented the external toolchain prerequisite, how to check an existing workspace and how to initialize and populate a standalone workspace while online. |
| Major. The Go test fails outside a module. | Added module initialization in an empty directory. |
| Major. A reader following the Zephyr example can edit the wrong configuration file. | Named the sample's configuration file relative to the specified working directory. |
| Nit. The running emulator retains the terminal. | Added the QEMU exit keys. |
| Nit. The x86-64 return instruction reads the stack. | Limited the register-only claim to the addition. |

The electronics and Arm guides have separate generators. For the reference
shelf, run `python3 -B library/notes-src/build.py --check` from the repository
root. Host checks exercised the four assembly listings, the C++, Go, Python,
Rust and shell examples, and the Neovim mapping and save hook. The Neovim
example also ran twice in the same session with one callback registered.
The Rust and cppreference index paths were checked inside the local archives.

The host lacked Nix, west and kicad-cli. The Zephyr and KiCad workflows were
checked against upstream documentation. Firmware execution and board
electrical and design-rule checks remain unverified on NixOS.
