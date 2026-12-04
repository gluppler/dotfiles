# Concurrency & Offline pydoc

## Execution Modes

- `concurrent.futures.ThreadPoolExecutor` / `ProcessPoolExecutor`: bounded worker pools for I/O or CPU-bound batch tasks.
- `asyncio`: single-threaded cooperative event loop (`asyncio.run`, `asyncio.gather`, `asyncio.create_subprocess_exec`).

## Offline Documentation

```sh
python3 -I -m pydoc pathlib
python3 -I -m pydoc subprocess.run
python3 -I -m pydoc unittest.TestCase
```

The `-I` flag isolates Python from user site-packages and current-directory imports so `pydoc` always reflects the system/Nix environment cleanly.
