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

assert(not package.loaded.dap and not package.loaded.dapui and not package.loaded.nio, "Debugger loaded at startup")
assert(vim.fn.maparg("<leader>cd", "n", false, true).desc == "Line diagnostics")
assert(vim.fn.maparg("<leader>d", "n") == "", "Space d is occupied by a standalone map")
assert(vim.fn.exists(":DapAttachArm") == 2)

local function keys(input)
  vim.api.nvim_feedkeys(input, "mx", false)
end

local input = vim.fn.input
local missing_sources = {}
local function stop_at(source, line, executable, args)
  local adapter = executable and "gdb" or "go"
  vim.fn.input = function(opts)
    if opts.prompt == "Arguments (Enter keeps defaults): " then return args end
    assert(opts.prompt == "Executable: " and executable, vim.inspect(opts))
    return executable
  end
  vim.cmd.edit(source)
  vim.api.nvim_win_set_cursor(0, { line, 0 })
  keys(" db")
  local dap = require("dap")
  dap.set_log_level("DEBUG")
  dap.listeners.after.event_output.editor_check = function(_, body)
    if body.output:find("No source file named", 1, true) then
      table.insert(missing_sources, body.output)
    end
  end
  local stopped
  dap.listeners.after.event_stopped.editor_check = function(_, body) stopped = body end
  keys(args and " da" or " dc")
  assert(vim.wait(30000, function()
    local session = dap.session()
    return stopped and session and session.current_frame
  end), "No stopped stack frame from " .. adapter .. ": " .. dap.status())
  local session = dap.session()
  local frame = session.current_frame
  vim.fn.input = input
  assert(session.config.type == adapter and stopped.reason == "breakpoint", vim.inspect(stopped))
  if args then assert(vim.deep_equal(session.config.args, { "a b", "c" })) end
  assert(frame.line == line and frame.source.path == vim.fn.fnamemodify(source, ":p"), vim.inspect(frame))
  assert(vim.iter(vim.api.nvim_list_wins()):any(function(win)
    return vim.bo[vim.api.nvim_win_get_buf(win)].filetype == "dapui_scopes"
  end), "Debugger scopes panel missing")
  dap.listeners.after.event_stopped.editor_check = nil
  local notify, message = vim.notify
  vim.notify = function(text) message = text end
  keys(" da")
  vim.notify = notify
  assert(message and message:find("Space d t"), "Argument shortcut did not explain the active session")
  assert(dap.session() == session and session.current_frame == frame, "Argument shortcut resumed the program")

  local exit_code
  dap.listeners.after.event_exited.editor_check = function(_, body) exit_code = body.exitCode end
  keys(" dc")
  assert(vim.wait(10000, function() return not dap.session() end), "Session did not close")
  assert(exit_code == 0, "Expected debuggee to exit successfully")
  assert(vim.wait(2000, function()
    return not vim.iter(vim.api.nvim_list_wins()):any(function(win)
      return vim.bo[vim.api.nvim_win_get_buf(win)].filetype == "dapui_scopes"
    end)
  end), "Debugger scopes panel did not close")
  dap.listeners.after.event_exited.editor_check = nil
  dap.listeners.after.event_output.editor_check = nil
  dap.clear_breakpoints()
  print("Passed " .. adapter .. " at " .. source .. ":" .. line)
end

stop_at("native/main.c", 4, "native/debuggee")
local dap = require("dap")
local cpp, project_input = dap.configurations.cpp, vim.ui.input
local binary = vim.fn.fnamemodify("native/cpp example", ":p")
local inputs = 0
vim.fn.writefile({ vim.json.encode({
  inputs = { { id = "binary", type = "promptString", description = "Binary" } },
  configurations = { { name = "Project", type = "gdb", request = "launch", program = "${input:binary}" } },
}) }, "native/launch.json")
dap.configurations.cpp = require("dap.ext.vscode").getconfigs("native/launch.json")
vim.ui.input = function(opts, accept)
  assert(opts.prompt == "Binary: ")
  inputs = inputs + 1
  accept(binary)
end
stop_at("native/main.cpp", 4, binary, '"a b" c')
assert(inputs == 1)
dap.configurations.cpp, vim.ui.input = cpp, project_input
stop_at("native/main.rs", 3, "native/rust-example")
stop_at("go-debug/main.go", 5)

local continue = dap.continue
local before
dap.continue = function(opts) before = opts.before end
keys(" da")
dap.continue = continue
local defaults = { "a b", "", "c", "a'b", [[c:\tmp]] }
local function arguments(args, key)
  vim.api.nvim_feedkeys(vim.keycode(key), "nt", false)
  return before({ args = args }).args
end
assert(arguments(defaults, "<Esc>") == dap.ABORT)
assert(arguments(nil, "<CR>") == nil)
local deferred = coroutine.create(function() end)
assert(arguments(deferred, "<CR>") == deferred)
local saved = arguments(defaults, "<CR>")
assert(vim.deep_equal(saved, defaults), "Changed arguments: " .. vim.inspect(saved))
assert(#missing_sources == 0, vim.inspect(missing_sources))

local run, notify = dap.run, vim.notify
local attached, warning
dap.run = function(config) attached = config end
vim.notify = function(message) warning = message end
local function attach(elf, port)
  attached, warning = nil, nil
  vim.fn.input = function(opts)
    if opts.prompt == "Firmware ELF: " then return elf end
    assert(opts.prompt == "Local OpenOCD GDB port: " and opts.default == "3333")
    return port
  end
  vim.cmd.DapAttachArm()
end
attach("")
assert(not attached and not warning)
attach("missing.elf")
assert(not attached and warning:find("Cannot read"))
attach("native/debuggee", "")
assert(not attached and not warning)
for _, port in ipairs({ "0", "-1", "65536", "3.5", "remote:3333" }) do
  attach("native/debuggee", port)
  assert(not attached and warning:find("65535"))
end
for _, port in ipairs({ "1", "3333", "65535" }) do
  attach("native/debuggee", port)
  assert(attached.request == "attach" and attached.type == "gdb")
  assert(attached.target == "127.0.0.1:" .. port)
  assert(attached.program == vim.fn.fnamemodify("native/debuggee", ":p"))
end
dap.run, vim.notify, vim.fn.input = run, notify, input
assert(vim.v.errmsg == "", vim.v.errmsg)
print("C, C++, Rust and Go stopped at source breakpoints")

vim.cmd.edit("native/main.c")
local loose = vim.api.nvim_get_current_buf()
vim.fn.mkdir("marked")
vim.fn.writefile({}, "marked/Makefile")
vim.fn.writefile(vim.fn.readfile("native/main.c"), "marked/main.c")
vim.cmd.edit("marked/main.c")
assert(vim.wait(10000, function()
  local client = vim.lsp.get_clients({ name = "clangd", bufnr = 0 })[1]
  return client and client.initialized
end), "clangd did not attach to the Makefile project")
local servers = vim.lsp.get_clients({ name = "clangd" })
assert(#servers == 1 and servers[1].root_dir == vim.fn.getcwd() .. "/marked", "Expected one project clangd")
assert(#vim.lsp.get_clients({ name = "clangd", bufnr = loose }) == 0, "clangd attached to a loose file")
servers[1]:stop()
assert(vim.wait(5000, function() return #vim.lsp.get_clients({ name = "clangd" }) == 0 end), "clangd did not stop")
print("One clangd for the Makefile project, none for the loose file")
