# Build the local Go reference

Run these commands from the repository root with Go 1.27.4 on `PATH`:

```sh
python3 -B library/go-src/build.py
python3 -B library/go-src/build.py --check
```

Open `library/go-reference/index.html`. The generator uses the installed
toolchain's source and `go doc`, with Go modules, downloads and telemetry
disabled. It keeps platform-specific API variants and example source. The
generated shelf stays local.

The Go Authors' [Go Modules Reference](https://go.dev/ref/mod) and minimum
version selection diagrams are supplied in `website/`. The generator wraps
that content in the shared reference layout and turns external addresses into
offline citations. The diagrams and license come from the [upstream website snapshot](https://github.com/golang/website/tree/8fb3fd8a82012375f393966d77e53af48fa2f39f).
The diagram metadata has trailing spaces removed. See [the website license](website/LICENSE) and the copy of the Go toolchain
license in the generated shelf.
