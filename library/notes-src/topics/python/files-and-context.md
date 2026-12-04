# Files, Paths & Context Managers

A context manager closes the file when the block ends, including when an exception leaves it.

```python
from pathlib import Path


def read_names(path: Path) -> list[str]:
    with path.open(encoding="utf-8") as source:
        return [line.strip() for line in source if line.strip()]


if __name__ == "__main__":
    for name in read_names(Path("names.txt")):
        print(name)
```

Put a few names in `names.txt`, one per line. From that directory, run `python3 example.py` with Python 3.9 or newer. The example uses only the standard library.

Use `python3 -I -m pydoc pathlib.Path.open` for the local interpreter's documentation. Substitute `json`, `contextlib`, or `asyncio` to read about another standard-library module.
