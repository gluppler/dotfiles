# Offline :help & Startup Profiling

Inside Neovim, all reference manuals ship locally:

- `:help BufWritePost` — inspect autocmd events
- `:help vim.keymap.set()` — inspect Lua mapping API
- `:helpgrep <pattern>` — search across all offline help files
- `Ctrl-]` / `Ctrl-T` — follow / pop help tag
- `:echo stdpath('config')` — print configuration directory
- `:Tutor` — launch interactive editing tutor

## Keep Startup & RSS Lean

```sh
nvim --startuptime startup.log +q
```

Lazy-load language-specific plugins by `ft` or command to keep Neovim startup under 30 ms and memory footprint in the tens of MiB.
