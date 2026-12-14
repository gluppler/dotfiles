import shutil
import subprocess
import tempfile
import unicodedata
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

CHECK = r"""
local out = {}
local function say(text) out[#out + 1] = text end
local function press(keys)
  vim.api.nvim_feedkeys(vim.api.nvim_replace_termcodes(keys, true, false, true), "x", false)
end
say(vim.bo.filetype)
for _, line in ipairs(vim.api.nvim_buf_get_lines(0, 0, -1, false)) do
  if line:match("%S") then say("menu:" .. line) end
end
local function row() return vim.api.nvim_win_get_cursor(0)[1] end
local first = row()
press("j")
local second = row()
press("kk")
local marker = vim.api.nvim_buf_get_extmarks(0, vim.api.nvim_create_namespace("workstation-start-marker"), 0, -1, {})
say(string.format("%d %d %d %d", first, second, row(), marker[1][2] + 1))
press("e")
say(vim.bo.filetype .. "|" .. vim.api.nvim_buf_line_count(0))
vim.fn.writefile(out, os.getenv("OUT"))
vim.cmd("qa!")
"""


@unittest.skipUnless(shutil.which("nvim"), "requires Neovim")
class NeovimStartTests(unittest.TestCase):
    def run_nvim(self, *files: str) -> list[str]:
        with tempfile.TemporaryDirectory() as directory:
            rtp = Path(directory) / "rtp/lua/workstation"
            rtp.mkdir(parents=True)
            shutil.copy(ROOT / "config/neovim/start.lua", rtp / "start.lua")
            check = Path(directory) / "check.lua"
            check.write_text(CHECK if not files else
                'vim.fn.writefile({ vim.bo.filetype .. "|" .. vim.fn.expand("%:t") }, os.getenv("OUT")) vim.cmd("qa!")')
            out = Path(directory) / "out"
            subprocess.run(
                ["nvim", "--headless", "-u", "NONE", "-i", "NONE", "--cmd", f"set rtp^={directory}/rtp",
                 "-c", 'lua require("workstation.start").setup()',
                 "-c", f"lua vim.schedule(function() dofile('{check}') end)", *files],
                env={"OUT": str(out), "PATH": "/usr/bin:/bin:" + str(Path(shutil.which("nvim")).parent),
                     "HOME": directory}, capture_output=True, text=True, timeout=30, check=False)
            return out.read_text("utf-8").splitlines()

    def test_empty_start_shows_the_title_menu(self) -> None:
        out = self.run_nvim()
        self.assertEqual(out[0], "workstation-start")
        menu = [line.removeprefix("menu:") for line in out if line.startswith("menu:")]
        self.assertIn("K I N G D O M   H E A R T S", menu[0])
        rows = [line for line in menu if line.split()[0] in "erfbq"]
        self.assertEqual([line.split()[0] for line in rows], ["e", "r", "f", "b", "q"])
        self.assertEqual([line.split(maxsplit=2)[2].strip() for line in rows],
                         ["New file", "Recent files", "Find file", "Browse files", "Quit"])
        cells = lambda text: sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in text)
        columns = {cells(line[:line.index(line.split(maxsplit=2)[2].strip())]) for line in rows}
        self.assertEqual(len(columns), 1, "hints line up in one column")
        first, second, wrapped, marker = map(int, out[-2].split())
        self.assertGreater(second, first)
        self.assertEqual(wrapped, marker, "the marker follows the selection after wrapping")
        self.assertGreater(wrapped, second)
        self.assertEqual(out[-1], "|1", "e opens an empty buffer")

    def test_a_file_argument_skips_the_menu(self) -> None:
        self.assertEqual(self.run_nvim(str(ROOT / "flake.nix")), ["|flake.nix"])


if __name__ == "__main__":
    unittest.main()
