{ khPalette, pkgs, ... }:

{
  xdg.configFile."nvim/lua/workstation/start.lua".source = ./start.lua;

  programs.neovim = {
    enable = true;
    defaultEditor = true;
    viAlias = true;
    vimAlias = true;
    withRuby = false;
    withPython3 = false;
    plugins = with pkgs.vimPlugins; [
      mini-base16
      (nvim-treesitter.withPlugins (p: [ p.bash p.cpp p.go p.nix p.python p.rust ]))
    ];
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

      require("mini.base16").setup({
        palette = {
          base00 = "${khPalette.surface0}", base01 = "${khPalette.surface1}",
          base02 = "${khPalette.surface3}", base03 = "${khPalette.textMuted}",
          base04 = "${khPalette.lightRule}", base05 = "${khPalette.textPrimary}",
          base06 = "${khPalette.textHighlight}", base07 = "${khPalette.lightCanvas}",
          base08 = "${khPalette.stateDanger}", base09 = "${khPalette.accentMutedGold}",
          base0A = "${khPalette.textHighlight}", base0B = "${khPalette.gaugeHpEmerald}",
          base0C = "${khPalette.gaugeDriveCyan}", base0D = "${khPalette.accentGold}",
          base0E = "${khPalette.accentInfo}", base0F = "${khPalette.gaugeMpCobalt}",
        },
        plugins = { default = false },
      })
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
      hi(0, "WorkstationStartTitle", { fg = "${khPalette.accentGold}", bold = true })
      hi(0, "WorkstationStartTitleLight", { fg = "${khPalette.textHighlight}", bold = true })
      hi(0, "WorkstationStartTitleDeep", { fg = "${khPalette.accentMutedGold}", bold = true })
      hi(0, "WorkstationStartKey", { fg = "${khPalette.accentInfo}", bold = true })
      hi(0, "WorkstationStartLabel", { fg = "${khPalette.textPrimary}" })
      hi(0, "WorkstationStartHint", { fg = "${khPalette.textMuted}" })
      require("workstation.start").setup()

      local group = vim.api.nvim_create_augroup("Workstation", { clear = true })
      vim.api.nvim_create_autocmd("FileType", {
        group = group,
        pattern = { "bash", "sh", "c", "cpp", "go", "nix", "python", "rust" },
        callback = function(event)
          vim.treesitter.start(event.buf, event.match == "sh" and "bash" or event.match)
        end,
      })
      vim.api.nvim_create_autocmd("LspAttach", {
        group = group,
        callback = function(event)
          vim.keymap.set("n", "gd", vim.lsp.buf.definition, { buffer = event.buf, desc = "Go to definition" })
        end,
      })
      local function server(name, command, types, markers)
        if vim.fn.executable(command[1]) == 0 then return end
        vim.lsp.config(name, {
          cmd = command, filetypes = types, root_markers = markers, workspace_required = true,
        })
        vim.lsp.enable(name)
      end
      server("clangd", { "clangd" }, { "c", "cpp" }, { "compile_commands.json", ".clangd", "CMakeLists.txt", "Makefile" })
      server("gopls", { "gopls" }, { "go", "gomod", "gowork" }, { "go.work", "go.mod" })
      server("nixd", { "nixd" }, { "nix" }, { "flake.nix", "default.nix" })
      server("pyright", { "pyright-langserver", "--stdio" }, { "python" }, { "pyrightconfig.json", "pyproject.toml", "setup.py" })
      server("rust_analyzer", { "rust-analyzer" }, { "rust" }, { "Cargo.toml", "rust-project.json" })
    '';
  };
}
