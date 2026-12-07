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
- the six object-oriented design solutions, from their notebooks;
- every diagram in the archive.

Changes made for this edition:
- the layout follows the library's Arm Reference pages;
- the README is split into pages at its top-level headings;
- web addresses are shown as text;
- links between sections point to the local pages.

Not imported:
- the Japanese and Chinese translations of the README;
- the contribution guide;
- the Anki flashcard decks;
- the OmniGraffle source files.

Thirteen solution diagrams that the source links from an external image host
are not in the archive. Each one is named in a note where it appears. Every
diagram that ships in that solution's folder is shown at the end of its page.

Rebuild with:

```sh
python3 -B library/system-design-src/build.py [archive]
python3 -B library/system-design-src/build.py [archive] --check
```

The default archive path is
`library/mirror/doc-system-design/ae9bbd7b02d90b9866215de185217d33f39ab733`.
