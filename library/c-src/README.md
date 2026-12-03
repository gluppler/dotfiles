# Building the offline C and C++ references

Build the local C and C++ shelves from the `doc-cppreference` archive in
`library/sources.lock`. The builder verifies the archive hash before
processing it. Run from the repository root:

```sh
python3 -B library/c-src/build.py
python3 -B library/c-src/build.py --check
```

Open `library/c-reference/index.html` or `library/cpp-reference/index.html`
from the generated output. The output trees are local. An optional path
argument selects an archive outside the usual local mirror.
The builder reads regular files from the tar stream without extracting paths.
It carries over every English C and C++ topic, cross-language links, section
targets and figures. Repeated site dropdowns and editing controls are removed.
Online citations are displayed locally. Links to obsolete section names lead
to the surviving article. The alphabetical article indexes provide a direct
route to every page, including pages absent from a topic menu.

See [NOTICE.txt](NOTICE.txt) for source and license details.
