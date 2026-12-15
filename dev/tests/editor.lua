assert(vim.v.errmsg == "", vim.v.errmsg)
assert(vim.o.loadplugins, "Plugin loading disabled")
assert(vim.fn.isdirectory(vim.fn.stdpath("data") .. "/site/pack/hm/start") == 1, "Missing Home Manager packages")
assert(MiniBase16.config.palette.base0D == arg[1], "The editor did not load the shared gold accent")
assert(vim.api.nvim_get_hl(0, { name = "Normal" }).bg == nil, "Opaque editor background")

for _, plugin in ipairs({ "fzf-lua", "blink.cmp", "gitsigns", "which-key", "conform", "mini.files", "mini.icons" }) do
  assert(package.loaded[plugin], "Plugin not set up: " .. plugin)
end
for _, keys in ipairs({ "<leader><space>", "<leader>/", "<leader>e", "<leader>ff", "<leader>gg", "<leader>cf", "]h" }) do
  assert(vim.fn.maparg(keys, "n") ~= "" or vim.fn.maparg(keys, "n", false, true).callback, "Missing mapping " .. keys)
end
for _, tool in ipairs({ "fzf", "rg", "fd", "lazygit" }) do
  assert(vim.fn.executable(tool) == 1, "Missing tool " .. tool)
end
for _, language in ipairs({ "bash", "c", "cpp", "devicetree", "go", "kconfig", "nix", "python", "rust" }) do
  assert(vim.treesitter.language.add(language), "Missing parser for " .. language)
  assert(vim.treesitter.query.get(language, "highlights"), "Missing highlights for " .. language)
end

vim.cmd.edit("main.go")
assert(vim.bo.filetype == "go")
assert(vim.treesitter.get_parser(0):lang() == "go")
assert(vim.wait(120000, function()
  for _, diagnostic in ipairs(vim.diagnostic.get(0, { severity = vim.diagnostic.severity.ERROR })) do
    if diagnostic.lnum == 1 and diagnostic.message:find("int") then return true end
  end
end), "gopls did not diagnose the invalid declaration")
assert(#vim.lsp.get_clients({ bufnr = 0, name = "gopls" }) == 1)
assert(vim.fn.maparg("gd", "n", false, true).buffer == 1)
assert(vim.fn.maparg("gr", "n", false, true).buffer == 1)
vim.api.nvim_buf_set_lines(0, 1, 2, false, { "var value int = 1" })
vim.cmd.write()
assert(vim.wait(30000, function()
  return #vim.diagnostic.get(0, { severity = vim.diagnostic.severity.ERROR }) == 0
end), "The diagnostic remained after saving the correction")
assert(vim.v.errmsg == "", vim.v.errmsg)
print("Palette, plugins, parsers, definition mapping and live Go diagnostics passed")
