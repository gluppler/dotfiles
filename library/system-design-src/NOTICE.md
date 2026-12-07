# The System Design Primer

The pages under `library/system-design-reference/primer/` are imported from
The System Design Primer by Donne Martin. Copyright 2017 Donne Martin. Licensed
under the Creative Commons Attribution 4.0 International License (CC BY 4.0):
https://creativecommons.org/licenses/by/4.0/

Source: https://github.com/donnemartin/system-design-primer, revision
`ae9bbd7b02d90b9866215de185217d33f39ab733`. The archive is pinned as
`doc-system-design` in `library/sources.lock`, and the importer refuses an archive
whose SHA-256 differs.

What is imported:
- the English README, one page per top-level section;
- the eight system design interview solutions, each with its Python sources
  and the diagrams in its folder;
- the six object-oriented design solutions, from their notebooks, each followed
  by its Python source file, which carries fixes the notebook lacks;
- every diagram in the archive, including the study guide diagram from
  `resources/`, shown on the study guide page.

Changes made for this edition:
- the layout follows the library's Arm Reference pages;
- the README is split into pages at its top-level headings;
- web addresses are shown as text;
- links between sections, including the solutions' full GitHub addresses for
  primer sections, point to the local pages;
- `:+1:` is shown as the emoji it stands for.

Not imported:
- the Japanese and Chinese translations of the README and the translation guide
  (`TRANSLATIONS.md`);
- the contribution guide (`CONTRIBUTING.md`) and the `.github` templates;
- the Anki flashcard decks;
- the OmniGraffle source files;
- the e-book build files (`epub-metadata.yaml`, `generate-epub.sh`).

Links to these files, and to the upstream issue tracker, are shown as text.

Thirteen diagrams that the source links from an external image host are not in
the archive: twelve in the solutions and one in the appendix. Each one is named
in a note where it appears. Every
diagram that ships in that solution's folder is shown at the end of its page.

Rebuild with:

```sh
python3 -B library/system-design-src/build.py [archive]
python3 -B library/system-design-src/build.py [archive] --check
```

The default archive path is
`library/mirror/doc-system-design/ae9bbd7b02d90b9866215de185217d33f39ab733`.
