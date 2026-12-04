# Native LSP, Diagnostics & DevShells

Neovim includes a built-in LSP client (`vim.lsp`). Pair it with language servers provided by your Nix flake `devShell` (`clangd`, `rust-analyzer`, `gopls`, `nil`, `pyright`, `qmlls`).

## Built-in LSP & Diagnostic Bindings

```lua
vim.keymap.set("n", "gd", vim.lsp.buf.definition)
vim.keymap.set("n", "K", vim.lsp.buf.hover)
vim.keymap.set("n", "<leader>ca", vim.lsp.buf.code_action)
vim.keymap.set("n", "<leader>rn", vim.lsp.buf.rename)
vim.keymap.set("n", "[d", function() vim.diagnostic.jump({ count = -1 }) end)
vim.keymap.set("n", "]d", function() vim.diagnostic.jump({ count = 1 }) end)
```

For C/C++ and embedded projects, generate `compile_commands.json` in the build directory so `clangd` resolves cross-compiler sysroots accurately.
