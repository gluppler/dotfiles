# Neovim editing and offline help

Open a file with `nvim example.c`. If the project provides a Nix development
shell, enter it with `nix develop` first so Neovim can find the same tools as
the build. Press `i` to insert text, then `Esc` to return to Normal mode.
Use `:write` to save, `/pattern` to search, `n` to find the next match and
`:quit` to close the window.

## Try a mapping and a save hook

Save this example as `editor-demo.lua`. Open a scratch file with
`nvim --clean example.c` in the same directory and run `:luafile editor-demo.lua`.
Press `F6` to toggle line numbers in the current window. Edit the file and
run `:write` to see its name after a successful save.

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

The group lets you reload the example without registering a second callback.
To keep either change, add it to the Lua configuration you already maintain.
Inside Neovim, `:echo stdpath('config')` shows the configuration directory.

## Look up a command offline

Run `:help BufWritePost` for the save event or `:help vim.keymap.set()` for the
mapping API. Follow a help tag with `Ctrl-]`, return with `Ctrl-T` and close
the help window with `:quit`. Use `:Tutor` for a hands-on editing lesson.
