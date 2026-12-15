local M = {}

local plain = {
  { "K I N G D O M   H E A R T S", "WorkstationStartTitle" },
}

local art = {
  { "    🬞🬚", "WorkstationStartTitleLight" },
  { "🬞🬵🬹█🬆    🬞🬭🬹🬆           🬞🬏             🬭🬭🬹🬹🬹🬹🬹🬹🬭", "WorkstationStartTitleLight" },
  { "🬆🬂██   🬯█🬝🬆🬵🬓 🬞🬹🬃  🬭🬻🬟🬭🬹🬹🬻🬰🬂🬊█🬋🬩🬹🬭   🬞🬸🬺🬭  🬦█ ▐█🬝🬎🬺🬹🬏", "WorkstationStartTitle" },
  { "  ██🬭🬹🬻🬆🬀🬇🬫█▌🬇🬻█🬺🬱🬑██🬉██ 🬂🬎🬐🬇█🬺 🬁🬨█🬏🬵█🬆🬂🬬🬺🬏▐█ ▐█▌ 🬁██", "WorkstationStartTitle" },
  { "  ███🬐    ▐█▌ ██🬁🬊███ ██ 🬫█▌ ██  🬷█🬀█🬲  🬦█🬄▐█ 🬉█▌ 🬷█🬕", "WorkstationStartTitle" },
  { "  ██🬊🬬🬺🬭  🬫█▌ 🬎█  ▐██🬁🬬🬝🬎🬬█🬄🬞██🬻█🬎🬀 🬁🬎█🬻🬝🬀🬞██  🬉🬟🬻🬝🬆", "WorkstationStartTitle" },
  { "🬇🬻██  🬊🬬█🬹🬭🬊   🬁    🬂    🬁🬄                🬁🬬   █🬆", "WorkstationStartTitle" },
  { "  🬊█    🬊🬎🬎🬬█🬹🬹🬹🬹🬭🬭🬭🬏                           █", "WorkstationStartTitleDeep" },
  { "   🬉", "WorkstationStartTitleDeep" },
  { "", "WorkstationStartTitle" },
  { "         🬭🬚                                   🬏", "WorkstationStartTitleLight" },
  { "     🬞🬵🬻█🬆                🬏           🬭🬭🬭   🬭🬻🬀", "WorkstationStartTitleLight" },
  { "     🬂🬂██   🬵🬓🬞🬭🬭🬭🬭🬭🬏  🬞🬭🬻▌🬞🬵🬹🬹🬹🬹🬹🬹🬻█🬝🬎🬬██🬝🬎█▌", "WorkstationStartTitle" },
  { "       ██ 🬊🬬█▌🬦██🬂🬰🬊🬄 🬨█🬕█▌🬦█🬺🬹🬻█🬀  █▌  🬁🬬🬺🬭🬑🬀", "WorkstationStartTitle" },
  { "       ██🬂🬂🬨█▌ ██🬊🬎🬟 🬭🬻🬝🬬█▌▐█▌🬦🬻█🬄  █▌    🬁🬊🬬🬺🬓", "WorkstationStartTitle" },
  { "      🬞██  ▐█▌🬇🬬█🬺🬻█🬏🬬█🬚🬵█▌🬉█▌🬻█🬀  🬵█▌   🬦🬲🬭🬷█🬝", "WorkstationStartTitle" },
  { "      🬎██   🬂🬂           🬊▌ 🬁 🬊🬬🬱🬭  🬁🬄  🬵█🬝🬎🬎🬆🬀", "WorkstationStartTitle" },
  { "       🬁█                             🬞🬜🬆", "WorkstationStartTitleDeep" },
  { "        🬁                           🬇🬅🬂", "WorkstationStartTitleDeep" },
}

local rule = {
  { "", "WorkstationStartTitle" },
  { "─────────  ◆  ─────────", "WorkstationStartTitle" },
  { "", "WorkstationStartTitle" },
}

local items = {
  { key = "e", label = "新規作成", hint = "New file", run = function() vim.cmd.enew() end },
  { key = "r", label = "履歴", hint = "Recent files", run = function()
    local files = vim.tbl_filter(function(file) return vim.fn.filereadable(file) == 1 end, vim.v.oldfiles)
    vim.ui.select(files, { prompt = M.english and "Recent files" or "履歴" }, function(file) if file then vim.cmd.edit(vim.fn.fnameescape(file)) end end)
  end },
  { key = "f", label = "検索", hint = "Find file", run = function() vim.api.nvim_feedkeys(":find ", "n", false) end },
  { key = "b", label = "閲覧", hint = "Browse files", run = function() vim.cmd.Explore() end },
  { key = "q", label = "終了", hint = "Quit", run = function() vim.cmd.quit() end },
}

local function english()
  local state = (os.getenv("XDG_STATE_HOME") or ((os.getenv("HOME") or "") .. "/.local/state")) .. "/workstation/language"
  local file = io.open(state)
  local code = file and file:read("*l")
  if file then file:close() end
  if code == "en" or code == "ja" then return code == "en" end
  return not (os.getenv("LANG") or ""):match("^ja")
end

local function cue(event)
  if vim.fn.executable("canberra-gtk-play") == 1 then
    vim.fn.jobstart({ "canberra-gtk-play", "-i", event, "--property=canberra.xdg-theme.name=kingdom-hearts", "--property=canberra.enable=1" }, { detach = true })
  end
end

function M.open()
  local buf = vim.api.nvim_get_current_buf()
  M.english = english()
  local width = vim.api.nvim_win_get_width(0)
  local height = vim.api.nvim_win_get_height(0)
  local menuHeight = #items * 2 - 1
  local banner = (width >= 57 and height >= #art + #rule + menuHeight + 2) and art or plain
  local title = vim.list_extend(vim.list_extend({}, banner), rule)
  local lines, rows = {}, {}
  local top = math.max(0, math.floor((height - #title - menuHeight) / 2))
  for _ = 1, top do lines[#lines + 1] = "" end
  local function indent(text)
    return string.rep(" ", math.max(0, math.floor((width - vim.fn.strdisplaywidth(text)) / 2)))
  end
  local widest = ""
  for _, entry in ipairs(banner) do
    if vim.fn.strdisplaywidth(entry[1]) > vim.fn.strdisplaywidth(widest) then widest = entry[1] end
  end
  for index, entry in ipairs(title) do
    lines[#lines + 1] = indent(index <= #banner and widest or entry[1]) .. entry[1]
  end
  local column = math.max(0, math.floor((width - 30) / 2))
  for index, item in ipairs(items) do
    item.text = M.english and item.hint or item.label
    item.note = M.english and "" or item.hint
    item.pad = M.english and "" or string.rep(" ", 10 - vim.fn.strdisplaywidth(item.label))
    local text = string.rep(" ", column) .. item.key .. "   " .. item.text .. item.pad .. item.note
    lines[#lines + 1] = text
    rows[#lines] = index
    if index < #items then lines[#lines + 1] = "" end
  end

  vim.bo[buf].modifiable = true
  vim.api.nvim_buf_set_lines(buf, 0, -1, false, lines)
  vim.bo[buf].modifiable = false
  vim.bo[buf].buftype = "nofile"
  vim.bo[buf].bufhidden = "wipe"
  vim.bo[buf].swapfile = false
  vim.bo[buf].filetype = "workstation-start"
  for _, option in ipairs({ "number", "relativenumber", "cursorline", "list" }) do vim.wo[option] = false end
  vim.wo.signcolumn = "no"

  local ns = vim.api.nvim_create_namespace("workstation-start")
  local function paint(row, first, last, group)
    vim.api.nvim_buf_set_extmark(buf, ns, row - 1, first, { end_col = last or #lines[row], hl_group = group })
  end
  for index, entry in ipairs(title) do paint(top + index, 0, nil, entry[2]) end
  for row, index in pairs(rows) do
    local item = items[index]
    paint(row, column, column + 1, "WorkstationStartKey")
    paint(row, column + 4, column + 4 + #item.text, "WorkstationStartLabel")
    if item.note ~= "" then paint(row, column + 4 + #item.text + #item.pad, nil, "WorkstationStartHint") end
  end

  local marker = vim.api.nvim_create_namespace("workstation-start-marker")
  local menuRows = vim.tbl_keys(rows)
  table.sort(menuRows)
  local current = menuRows[1]
  local function select(row)
    current = row
    vim.api.nvim_buf_clear_namespace(buf, marker, 0, -1)
    vim.api.nvim_buf_set_extmark(buf, marker, row - 1, math.max(0, column - 3),
      { virt_text = { { "▶", "WorkstationStartKey" } }, virt_text_pos = "overlay" })
    vim.api.nvim_win_set_cursor(0, { row, column })
  end
  local function step(delta)
    for position, row in ipairs(menuRows) do
      if row == current then
        select(menuRows[(position - 1 + delta) % #menuRows + 1])
        cue("menu-move")
        return
      end
    end
  end
  local function run(item)
    cue("button-pressed")
    item.run()
  end
  local map = function(lhs, rhs) vim.keymap.set("n", lhs, rhs, { buffer = buf, nowait = true, silent = true }) end
  for _, lhs in ipairs({ "j", "<Down>", "<Tab>" }) do map(lhs, function() step(1) end) end
  for _, lhs in ipairs({ "k", "<Up>", "<S-Tab>" }) do map(lhs, function() step(-1) end) end
  map("<CR>", function() run(items[rows[current]]) end)
  for _, item in ipairs(items) do map(item.key, function() run(item) end) end
  select(current)
end

function M.setup()
  vim.api.nvim_create_autocmd("VimEnter", {
    group = vim.api.nvim_create_augroup("WorkstationStart", { clear = true }),
    once = true,
    callback = function()
      if vim.fn.argc() == 0 and vim.api.nvim_buf_line_count(0) == 1
        and vim.api.nvim_buf_get_lines(0, 0, 1, false)[1] == "" and vim.bo.buftype == "" then
        M.open()
      end
    end,
  })
end

return M
