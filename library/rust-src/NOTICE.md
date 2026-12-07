# Rust documentation

After building the local shelf, open [Rust 1.95.0](../rust-reference/index.html). The
[language reference](../rust-reference/reference/index.html),
[standard library](../rust-reference/std/index.html), [Book](../rust-reference/book/index.html)
and [Cargo Book](../rust-reference/cargo/index.html) are entry points into the
complete x86_64 Linux rust-docs component. The release contains 48,625 HTML
files, including source listings, indexes, API aliases and upstream redirects.
Its mdBook and rustdoc search assets accompany the pages.

The input is the official Rust distribution archive recorded as
`doc-rust-docs` in [sources.lock](../sources.lock). Its SHA-256 is
`0f472fe2a1f8195610dd587ac7ce507d33a4b64eaed06e7b92d3bd12ba13745f`.
The importer verifies it before reading any entries. With Python 3.11 or
later, reproduce and check the pages from the repository root:

```sh
python3 -B library/rust-src/build.py
python3 -B library/rust-src/build.py --check
```

Both commands use the pinned file in `library/mirror/doc-rust-docs/` by default.
Use `--archive /path/to/rust-docs-1.95.0-x86_64-unknown-linux-gnu.tar.xz`
to point to another copy. The generated pages, fonts, images and indexes support local reading and
search. The generated shelf is committed under `library/rust-reference/`.

The import preserves the upstream text, examples, editions and navigation.
It adds a link back to the library, serves matching documentation links from
this snapshot, preserves website addresses as inactive citations and disables
network resources and the remote Playground. The upstream Clippy manual
references a remote MathJax script; any formulas that use it remain readable
as their TeX source. Search and expand/collapse controls use the bundled
upstream scripts. A few trait pages reference optional implementation index
scripts absent from the distribution. The importer leaves out those script
requests and retains the trait documentation and all supplied indexes.

Copyright © The Rust Project Contributors. The distribution includes a
[copyright notice](../rust-reference/COPYRIGHT), the [Apache 2.0 license](../rust-reference/LICENSE-APACHE)
and the [MIT license](../rust-reference/LICENSE-MIT). Fonts and other third-party
materials retain the notices in their respective directories.
