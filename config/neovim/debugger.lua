local M = {}

function M.setup(gdb, dlv)
  local dap, ui

  local function prompt_file(label, default)
    local path = vim.fn.input({ prompt = label .. ": ", default = default, completion = "file" })
    if path == "" then return dap.ABORT end
    path = vim.fn.fnamemodify(vim.fs.normalize(path), ":p")
    if vim.fn.filereadable(path) == 1 then return path end
    vim.notify("Cannot read " .. path, vim.log.levels.ERROR)
    return dap.ABORT
  end

  local function load()
    if dap then return end
    for _, plugin in ipairs({ "nvim-dap", "nvim-nio", "nvim-dap-ui" }) do
      vim.cmd.packadd(plugin)
    end
    local client, panels = require("dap"), require("dapui")
    panels.setup({
      icons = { expanded = "-", collapsed = "+", current_frame = ">" },
      controls = { icons = {
        pause = "||", play = ">", step_into = "in", step_over = "over", step_out = "out",
        step_back = "back", run_last = "redo", terminate = "stop", disconnect = "detach",
      } },
    })
    client.listeners.after.event_initialized.workstation = function(session)
      panels.open()
      session.on_close.workstation = function()
        vim.schedule(function()
          if not next(client.sessions()) then panels.close() end
        end)
      end
    end

    client.adapters.gdb = function(start, config)
      local args = { "--quiet", "--interpreter=dap" }
      if config.program and vim.startswith(config.program, "/") then
        table.insert(args, "--se=" .. config.program)
      end
      start({ type = "executable", command = gdb, args = args })
    end
    client.adapters.go = {
      type = "server",
      host = "127.0.0.1",
      port = "${port}",
      executable = { command = dlv, args = { "dap", "--listen=127.0.0.1:${port}" } },
    }
    for _, filetype in ipairs({ "c", "cpp", "rust" }) do
      client.configurations[filetype] = {
        {
          name = "Launch executable",
          type = "gdb",
          request = "launch",
          cwd = "${workspaceFolder}",
          program = function() return prompt_file("Executable", vim.fn.getcwd() .. "/") end,
        },
      }
    end
    client.configurations.go = {
      {
        name = "Debug Go package",
        type = "go",
        request = "launch",
        mode = "debug",
        program = "${fileDirname}",
        outputMode = "remote",
      },
    }

    dap, ui = client, panels
  end

  local function map(mode, key, desc, action)
    vim.keymap.set(mode, "<leader>d" .. key, function()
      load()
      action()
    end, { desc = desc })
  end

  local actions = {
    { "b", "toggle_breakpoint", "Toggle breakpoint" },
    { "c", "continue", "Run or continue" },
    { "C", "run_to_cursor", "Run to cursor" },
    { "g", "goto_", "Go to line without executing" },
    { "i", "step_into", "Step into" },
    { "j", "down", "Down stack frame" },
    { "k", "up", "Up stack frame" },
    { "l", "run_last", "Run last session" },
    { "o", "step_out", "Step out" },
    { "O", "step_over", "Step over" },
    { "P", "pause", "Pause" },
  }
  for _, action in ipairs(actions) do
    map("n", action[1], action[3], function() dap[action[2]]() end)
  end

  map("n", "B", "Conditional breakpoint", function()
    local condition = vim.fn.input("Breakpoint condition: ")
    if condition ~= "" then dap.set_breakpoint(condition) end
  end)
  local function with_arguments(config)
    local input = vim.fn.input({ prompt = "Arguments (Enter keeps defaults): ", cancelreturn = false })
    if input == false then return { args = dap.ABORT } end
    if input == "" then return config end
    local args = require("dap.utils").splitstr(input)
    return setmetatable({}, {
      __call = function()
        local resolved = vim.is_callable(config) and config() or config
        return vim.tbl_extend("force", resolved, { args = args })
      end,
    })
  end
  map("n", "a", "Run with arguments", function()
    if next(dap.sessions()) then
      vim.notify("Finish the debug session with Space d t before changing arguments")
      return
    end
    dap.continue({ before = with_arguments })
  end)
  map("n", "r", "Toggle debugger REPL", function() dap.repl.toggle() end)
  map("n", "s", "Debug session", function()
    local session = dap.session()
    vim.notify(session and session.config.name or "No active debug session")
  end)
  map("n", "t", "End debug session", function()
    local session = dap.session()
    if session and session.config.request == "attach" then
      dap.disconnect({ terminateDebuggee = false })
    else
      dap.terminate()
    end
  end)
  map("n", "w", "Debug widgets", function() require("dap.ui.widgets").hover() end)
  map("n", "u", "Toggle debugger UI", function() ui.toggle() end)
  map({ "n", "x" }, "e", "Evaluate expression", function() ui.eval() end)

  vim.api.nvim_create_user_command("DapAttachArm", function()
    load()
    local zephyr_elf = "build/zephyr/zephyr.elf"
    local default = vim.fn.filereadable(zephyr_elf) == 1 and zephyr_elf or vim.fn.getcwd() .. "/"
    local elf = prompt_file("Firmware ELF", default)
    if elf == dap.ABORT then return end
    local input = vim.fn.input({ prompt = "Local OpenOCD GDB port: ", default = "3333" })
    if input == "" then return end
    local port = input:match("^%d+$") and tonumber(input)
    if not port or port < 1 or port > 65535 then
      vim.notify("Enter a TCP port from 1 to 65535", vim.log.levels.ERROR)
      return
    end
    dap.run({
      name = "Attach to Arm board",
      type = "gdb",
      request = "attach",
      program = elf,
      target = "127.0.0.1:" .. port,
    })
  end, { desc = "Attach to an Arm board through local OpenOCD" })
end

return M
