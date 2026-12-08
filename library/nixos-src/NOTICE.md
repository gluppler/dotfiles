# NixOS Manual

The pages under `library/nixos-reference/manual/` are imported from the NixOS
manual in nixpkgs. Copyright (c) 2003-2026 Eelco Dolstra and the Nixpkgs/NixOS
contributors. Licensed under the MIT License; the full text from the archive's
`COPYING` is shown on `manual/license.html`.

Source: https://github.com/NixOS/nixpkgs, revision
`c555305170f8bdcc9d420912c04cdf3d6d61d08c`, the nixpkgs revision pinned in
`flake.lock`. The archive is pinned as `doc-nixos-manual` in
`library/sources.lock`, and the importer refuses an archive whose SHA-256
differs.

What is imported:
- every page listed in `nixos/doc/manual/nav.json`, in its order, with the
  files each page includes;
- every module chapter that a module under `nixos/modules/` names with
  `meta.doc`, placed where the manual places them (`@MODULE_CHAPTERS@`), in
  the order of the module file paths;
- every release notes section, one page each, including the nixpkgs notes
  that the 25.05 section includes from `doc/release-notes/`.

Changes made for this edition:
- the layout follows the library's Arm Reference pages;
- admonitions (`::: {.note}` and the other kinds) are shown as notes;
- definition lists are shown as lists with the term in bold;
- roles such as `{option}` and `{command}` and `[key]{.keycap}` spans are
  shown as code;
- links to sections are resolved to the local page that holds them, and a link
  with no text shows the title of the section it points to;
- web addresses are shown as text.

Not imported, because the manual generates them by evaluating nixpkgs when it is
built:
- the option reference (`@NIXOS_OPTIONS_JSON@`); its page keeps the text and
  says so; a link to a single option shows its text, or the option name in
  code when the link has no text;
- the NixOS test driver options and the `Machine` method reference in
  "Writing NixOS tests";
- the portable and systemd service option lists in "Modular services".

Each of these places carries a note saying what was left out.

Rebuild with:

```sh
python3 -B library/nixos-src/build.py [archive]
python3 -B library/nixos-src/build.py [archive] --check
```

The default archive path is
`library/mirror/doc-nixos-manual/c555305170f8bdcc9d420912c04cdf3d6d61d08c`.
