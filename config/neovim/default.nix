{ khPalette, lib, osConfig, pkgs, ... }:

let
  adapter = package: name:
    if osConfig.workstation.development.enable then lib.getExe' package name else name;
in
{
  xdg.configFile."nvim/lua/workstation/start.lua".source = ./start.lua;
  xdg.configFile."nvim/lua/workstation/debugger.lua".source = ./debugger.lua;

  programs.neovim = {
    enable = true;
    defaultEditor = true;
    viAlias = true;
    vimAlias = true;
    withRuby = false;
    withPython3 = false;
    plugins = with pkgs.vimPlugins; [
      mini-base16
      mini-icons
      mini-files
      fzf-lua
      blink-cmp
      gitsigns-nvim
      which-key-nvim
      conform-nvim
      (nvim-treesitter.withPlugins (p: [
        p.bash p.c p.cmake p.cpp p.devicetree p.diff p.gitcommit p.go p.json p.kconfig
        p.lua p.make p.markdown p.markdown_inline p.nix p.python p.rust p.toml p.vimdoc p.yaml
      ]))
    ] ++ map (plugin: { inherit plugin; optional = true; }) [ nvim-dap nvim-nio nvim-dap-ui ];
    extraPackages = with pkgs; [ git fzf ripgrep fd lazygit ];
    initLua = ''
      vim.g.mapleader = " "
      local function fzf(picker)
        return function() require("fzf-lua")[picker]() end
      end
      local function git(action)
        return function() require("gitsigns")[action]() end
      end
      local function explore()
        local path = vim.api.nvim_buf_get_name(0)
        MiniFiles.open(vim.uv.fs_stat(path) and path or nil)
      end
      local shortcuts = {
        { "<leader>w", "<cmd>update<CR>", "Write buffer" },
        { "<leader>q", "<cmd>quit<CR>", "Close window" },
        { "<leader>e", explore, "File explorer" },
        { "<leader><space>", fzf("files"), "Find files" },
        { "<leader>/", fzf("live_grep"), "Search in files" },
        { "<leader>,", fzf("buffers"), "Switch buffer" },
        { "<leader>ff", fzf("files"), "Find files" },
        { "<leader>fr", fzf("oldfiles"), "Recent files" },
        { "<leader>fb", fzf("buffers"), "Buffers" },
        { "<leader>fn", "<cmd>enew<CR>", "New file" },
        { "<leader>sg", fzf("live_grep"), "Search in files" },
        { "<leader>sw", fzf("grep_cword"), "Search word under cursor" },
        { "<leader>sr", fzf("resume"), "Resume last search" },
        { "<leader>ss", fzf("lsp_document_symbols"), "Symbols in file" },
        { "<leader>sS", fzf("lsp_live_workspace_symbols"), "Symbols in project" },
        { "<leader>sd", fzf("diagnostics_document"), "Diagnostics in file" },
        { "<leader>sD", fzf("diagnostics_workspace"), "Diagnostics in project" },
        { "<leader>sh", fzf("helptags"), "Help pages" },
        { "<leader>sk", fzf("keymaps"), "Key bindings" },
        { "<leader>ca", vim.lsp.buf.code_action, "Code action" },
        { "<leader>cr", vim.lsp.buf.rename, "Rename symbol" },
        { "<leader>cf", function() require("conform").format({ lsp_format = "fallback" }) end, "Format buffer" },
        { "<leader>cd", vim.diagnostic.open_float, "Line diagnostics" },
        { "<leader>xx", vim.diagnostic.setloclist, "Diagnostics list" },
        { "<leader>xq", "<cmd>copen<CR>", "Quickfix list" },
        { "<leader>gg", function() vim.cmd("tabnew | terminal lazygit") vim.cmd.startinsert() end, "Lazygit" },
        { "<leader>gs", fzf("git_status"), "Changed files" },
        { "<leader>gl", fzf("git_commits"), "Commit log" },
        { "<leader>gb", git("blame_line"), "Blame line" },
        { "<leader>ghs", git("stage_hunk"), "Stage hunk" },
        { "<leader>ghr", git("reset_hunk"), "Reset hunk" },
        { "<leader>ghp", git("preview_hunk"), "Preview hunk" },
        { "]h", function() require("gitsigns").nav_hunk("next") end, "Next hunk" },
        { "[h", function() require("gitsigns").nav_hunk("prev") end, "Previous hunk" },
        { "<leader>bd", "<cmd>bdelete<CR>", "Close buffer" },
        { "<leader>bb", "<cmd>edit #<CR>", "Other buffer" },
        { "<S-h>", "<cmd>bprevious<CR>", "Previous buffer" },
        { "<S-l>", "<cmd>bnext<CR>", "Next buffer" },
        { "<leader>-", "<cmd>split<CR>", "Split below" },
        { "<leader>|", "<cmd>vsplit<CR>", "Split right" },
        { "<C-h>", "<C-w>h", "Focus left split" },
        { "<C-j>", "<C-w>j", "Focus lower split" },
        { "<C-k>", "<C-w>k", "Focus upper split" },
        { "<C-l>", "<C-w>l", "Focus right split" },
      }
      for _, shortcut in ipairs(shortcuts) do
        vim.keymap.set("n", shortcut[1], shortcut[2], { desc = shortcut[3] })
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
        plugins = {
          default = false,
          ["nvim-mini/mini.nvim"] = true,
          ["echasnovski/mini.nvim"] = true,
          ["folke/which-key.nvim"] = true,
          ["lewis6991/gitsigns.nvim"] = true,
          ["ibhagwan/fzf-lua"] = true,
          ["Saghen/blink.cmp"] = true,
        },
      })
      require("mini.icons").setup()
      MiniIcons.mock_nvim_web_devicons()
      require("mini.files").setup({ options = { use_as_default_explorer = false } })
      require("fzf-lua").setup({ winopts = { border = "single", preview = { border = "single" } } })
      require("fzf-lua").register_ui_select()
      require("gitsigns").setup()
      require("blink.cmp").setup({
        keymap = { preset = "enter" },
        fuzzy = { implementation = "lua" },
        completion = { documentation = { auto_show = true } },
        signature = { enabled = true },
      })
      require("conform").setup({
        formatters_by_ft = { c = { "clang_format" }, cpp = { "clang_format" }, go = { "gofmt" }, rust = { "rustfmt" } },
        format_on_save = function(buf)
          if vim.tbl_contains({ "c", "cpp", "go", "rust" }, vim.bo[buf].filetype) then return { timeout_ms = 1000 } end
        end,
      })
      require("which-key").setup({
        spec = {
          { "<leader>b", group = "buffer" }, { "<leader>c", group = "code" }, { "<leader>d", group = "debug" },
          { "<leader>f", group = "file" },
          { "<leader>g", group = "git" }, { "<leader>gh", group = "hunks" }, { "<leader>s", group = "search" },
          { "<leader>x", group = "lists" },
        },
      })
      vim.diagnostic.config({ virtual_text = true, severity_sort = true, float = { border = "single" } })
      local hi = vim.api.nvim_set_hl
      hi(0, "Normal", { fg = "${khPalette.textPrimary}", bg = "NONE" })
      hi(0, "NormalFloat", { fg = "${khPalette.textPrimary}", bg = "${khPalette.surface1}" })
      hi(0, "FloatBorder", { fg = "${khPalette.accentGold}", bg = "${khPalette.surface1}" })
      hi(0, "FzfLuaBorder", { link = "FloatBorder" })
      hi(0, "FzfLuaTitle", { fg = "${khPalette.accentGold}", bold = true })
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
      require("workstation.debugger").setup("${adapter pkgs.gdb "gdb"}", "${adapter pkgs.delve "dlv"}")

      local group = vim.api.nvim_create_augroup("Workstation", { clear = true })
      vim.api.nvim_create_autocmd("FileType", {
        group = group,
        callback = function(event)
          local language = vim.treesitter.language.get_lang(event.match)
          local ok, added = pcall(vim.treesitter.language.add, language or "")
          if ok and added then vim.treesitter.start(event.buf, language) end
        end,
      })
      vim.api.nvim_create_autocmd("LspAttach", {
        group = group,
        callback = function(event)
          vim.keymap.set("n", "gd", vim.lsp.buf.definition, { buffer = event.buf, desc = "Go to definition" })
          local lists = {
            { "gr", "lsp_references", "References" },
            { "gI", "lsp_implementations", "Go to implementation" },
            { "gy", "lsp_typedefs", "Go to type definition" },
          }
          for _, list in ipairs(lists) do
            vim.keymap.set("n", list[1], fzf(list[2]), { buffer = event.buf, desc = list[3], nowait = true })
          end
        end,
      })
      vim.lsp.config("*", { capabilities = require("blink.cmp").get_lsp_capabilities() })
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
