# Standard Library CLI & Testing

Prefer standard-library modules for repository tooling and deterministic checks:

| Module | Purpose |
| --- | --- |
| `argparse` | Typed CLI flag and subcommand parsing |
| `subprocess` | External command execution (`check=True`, `capture_output=True`, `text=True`) |
| `json` | Deterministic JSON serialization (`sort_keys=True`, `indent=2`) |
| `re` / `tokenize` | Pattern matching and comment-aware Python lexical scanning |
| `hashlib` | SHA-256 verification of specifications and pinned artifacts |
| `unittest` | Built-in test runner (`python3 -m unittest discover -s tests -p "test_*.py" -v`) |
| `dataclasses` / `typing` | Structured records and static type annotations |

Run `python3 -B` in build/verification scripts to avoid polluting read-only or tracked trees with `__pycache__`.
