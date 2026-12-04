# Text & Process Inspection Tools

| Tool | Typical Usage |
| --- | --- |
| `rg -n <pat>` | Fast recursive regex search respecting `.gitignore` |
| `jq '.key'` | Deterministic JSON filtering and formatting |
| `awk '{print $1}'` | Column extraction and line aggregation |
| `sed -n '1,20p'` | Stream line slicing and deterministic substitution |
| `find . -maxdepth 2 -type f` | File-tree traversal without shell glob limits |
| `wc -c < file` | Exact byte count for size-gate verification |

Check exit codes (`$?`) and prefer `printf` over `echo` in portable scripts.
