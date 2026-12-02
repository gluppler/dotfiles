# POSIX shell: temporary files and traps

```sh
#!/bin/sh
set -eu
umask 077

work=$(mktemp -d "${TMPDIR:-/tmp}/example.XXXXXXXX")
trap 'rm -rf "$work"' 0
trap 'exit 130' INT
trap 'exit 143' HUP TERM

if [ "$#" != 1 ]; then
    printf 'Usage: %s input-file\n' "$0" >&2
    exit 2
fi

sort -u "$1" >"$work/sorted"
cat "$work/sorted"
```

The exit trap runs on success and failure. The signal traps select an exit status
and let the exit trap remove the temporary directory. Quote paths and use `read -r`
when input must retain backslashes.

Run `sh example.sh names.txt` on NixOS. The script uses POSIX shell syntax
and the `mktemp` utility from GNU coreutils. Read `mktemp --help` for its
template syntax. In Bash, use `help trap` to look up the builtin. Interactive
Zsh settings belong in the user's Zsh configuration.
