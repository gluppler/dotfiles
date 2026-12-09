{ khPalette, ... }:

{
  programs.neovim = {
    enable = true;
    defaultEditor = true;
    viAlias = true;
    vimAlias = true;
    withRuby = false;
    withPython3 = false;
    initLua = ''
      vim.g.mapleader = " "
      vim.keymap.set("n", "<leader>w", "<cmd>update<CR>", { desc = "Write buffer" })
      vim.keymap.set("n", "<leader>q", "<cmd>quit<CR>", { desc = "Close window" })
      vim.keymap.set("n", "<leader>e", "<cmd>Explore<CR>", { desc = "Browse files" })
      vim.keymap.set("n", "<leader>b", "<cmd>buffers<CR>", { desc = "List buffers" })
      local shortcuts = {
        { "n", "<cmd>bnext<CR>", "Next buffer" },
        { "p", "<cmd>bprevious<CR>", "Previous buffer" },
        { "x", "<cmd>bdelete<CR>", "Close buffer" },
        { "s", "<cmd>split<CR>", "Split horizontally" },
        { "v", "<cmd>vsplit<CR>", "Split vertically" },
        { "h", "<C-w>h", "Focus left split" },
        { "j", "<C-w>j", "Focus lower split" },
        { "k", "<C-w>k", "Focus upper split" },
        { "l", "<C-w>l", "Focus right split" },
        { "f", ":edit ", "Open a file with path completion" },
        { "g", ":grep ", "Search files and populate the quickfix list" },
        { "c", "<cmd>copen<CR>", "Open quickfix list" },
        { "]", "<cmd>cnext<CR>", "Next quickfix result" },
        { "[", "<cmd>cprev<CR>", "Previous quickfix result" },
        { "d", vim.diagnostic.open_float, "Show diagnostic details" },
      }
      for _, shortcut in ipairs(shortcuts) do
        vim.keymap.set("n", "<leader>" .. shortcut[1], shortcut[2], { desc = shortcut[3] })
      end

      vim.opt.number = true
      vim.opt.relativenumber = true
      vim.opt.termguicolors = true
      vim.opt.clipboard = "unnamedplus"
      vim.opt.expandtab = true
      vim.opt.shiftwidth = 2
      vim.opt.tabstop = 2
      vim.opt.ignorecase = true
      vim.opt.smartcase = true
      vim.opt.signcolumn = "yes"
      vim.opt.updatetime = 250
      vim.opt.scrolloff = 6
      vim.opt.visualbell = false
      vim.opt.errorbells = false
      local hi = vim.api.nvim_set_hl
      hi(0, "Normal", { fg = "${khPalette.textPrimary}", bg = "NONE" })
      hi(0, "NormalFloat", { fg = "${khPalette.textPrimary}", bg = "${khPalette.surface1}" })
      hi(0, "FloatBorder", { fg = "${khPalette.accentGold}", bg = "${khPalette.surface1}" })
      hi(0, "CursorLine", { bg = "${khPalette.surface2}" })
      hi(0, "LineNr", { fg = "${khPalette.textMuted}" })
      hi(0, "CursorLineNr", { fg = "${khPalette.accentGold}", bold = true })
      hi(0, "StatusLine", { fg = "${khPalette.textPrimary}", bg = "${khPalette.surface1}" })
      hi(0, "Visual", { bg = "${khPalette.surface3}" })
      hi(0, "Search", { fg = "${khPalette.surface0}", bg = "${khPalette.accentGold}" })
      hi(0, "Comment", { fg = "${khPalette.textMuted}", italic = true })
      hi(0, "String", { fg = "${khPalette.gaugeHpEmerald}" })
      hi(0, "Keyword", { fg = "${khPalette.accentInfo}", bold = true })
      hi(0, "Function", { fg = "${khPalette.accentGold}" })
      hi(0, "Type", { fg = "${khPalette.textHighlight}" })
      hi(0, "DiagnosticError", { fg = "${khPalette.stateDanger}" })
      hi(0, "DiagnosticWarn", { fg = "${khPalette.accentGold}" })
      hi(0, "DiagnosticInfo", { fg = "${khPalette.accentInfo}" })
    '';
  };
}
