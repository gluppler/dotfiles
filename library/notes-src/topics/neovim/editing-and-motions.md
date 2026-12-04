# Modal Editing, Motions & Buffers

Open a file with `nvim example.c`. If the project provides a Nix development shell, enter it with `nix develop` first so Neovim can find the same tools as the build.

## Essential Motions & Operators

| Key | Action |
| --- | --- |
| `i` / `a` / `o` | Insert before cursor / after cursor / new line below |
| `Esc` | Return to Normal mode |
| `w` / `b` / `e` | Next word / previous word / end of word |
| `ciw` / `di"` / `ya(` | Change inner word / delete inside quotes / yank around parens |
| `/pattern` + `n` / `N` | Search forward + next / previous match |
| `:write` / `:quit` | Save buffer / close window |
| `qa` ... `q`, `@a` | Record macro into register `a`, replay macro |

## Lua Keymap & Save Autocmd Example

Save as `editor-demo.lua`, open `nvim --clean example.c`, and run `:luafile editor-demo.lua`. Press `F6` to toggle line numbers.

```lua
vim.keymap.set("n", "<F6>", function()
  vim.wo.number = not vim.wo.number
end, { desc = "Toggle line numbers" })

local group = vim.api.nvim_create_augroup("ReferenceSave", { clear = true })
vim.api.nvim_create_autocmd("BufWritePost", {
  group = group,
  callback = function(event)
    vim.notify("Saved " .. event.file)
  end,
})
```
