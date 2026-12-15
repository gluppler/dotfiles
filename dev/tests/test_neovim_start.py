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
    def run_nvim(self, *files: str, language: str | None = None, lang: str = "", size: str = "") -> list[str]:
        with tempfile.TemporaryDirectory() as directory:
            if language:
                state = Path(directory) / ".local/state/workstation"
                state.mkdir(parents=True)
                (state / "language").write_text(language + "\n")
            rtp = Path(directory) / "rtp/lua/workstation"
            rtp.mkdir(parents=True)
            shutil.copy(ROOT / "config/neovim/start.lua", rtp / "start.lua")
            check = Path(directory) / "check.lua"
            check.write_text(CHECK if not files else
                'vim.fn.writefile({ vim.bo.filetype .. "|" .. vim.fn.expand("%:t") }, os.getenv("OUT")) vim.cmd("qa!")')
            out = Path(directory) / "out"
            subprocess.run(
                ["nvim", "--headless", "-u", "NONE", "-i", "NONE", "--cmd", f"set rtp^={directory}/rtp {size}",
                 "-c", 'lua require("workstation.start").setup()',
                 "-c", f"lua vim.schedule(function() dofile('{check}') end)", *files],
                env={"OUT": str(out), "PATH": "/usr/bin:/bin:" + str(Path(shutil.which("nvim")).parent),
                     "HOME": directory, "LANG": lang}, capture_output=True, text=True, timeout=30, check=False)
            return out.read_text("utf-8").splitlines()

    def test_japanese_start_shows_the_title_menu(self) -> None:
        out = self.run_nvim(language="ja", lang="en_US.UTF-8")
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

    def test_english_menu_drops_the_japanese_labels(self) -> None:
        for kwargs in ({}, {"language": "en", "lang": "ja_JP.UTF-8"}):
            out = self.run_nvim(**kwargs)
            menu = [line.removeprefix("menu:").strip() for line in out if line.startswith("menu:")]
            rows = [line.split(maxsplit=1) for line in menu if line.split()[0] in "erfbq"]
            self.assertEqual(rows, [["e", "New file"], ["r", "Recent files"], ["f", "Find file"],
                                    ["b", "Browse files"], ["q", "Quit"]], kwargs)
            self.assertEqual(out[-1], "|1")

    def test_a_roomy_window_draws_the_title_in_block_art(self) -> None:
        out = self.run_nvim(lang="en_US.UTF-8", size="lines=40 columns=120")
        menu = [line.removeprefix("menu:") for line in out if line.startswith("menu:")]
        art = [line for line in menu if any(c in "█▌▐" or "\U0001fb00" <= c <= "\U0001fb3b" for c in line)]
        self.assertEqual(len(art), 18, "KINGDOM and HEARTS each fill nine rows")
        self.assertNotIn("K I N G D O M", "\n".join(menu))
        self.assertEqual(menu[len(art)].strip(), "─────────  ◆  ─────────")
        middle = lambda line: (len(line) - len(line.lstrip()) + len(line.rstrip())) / 2
        self.assertLess(abs(max(map(middle, art)) - 60), 12, "the art sits in the middle of the window")
        rows = [line.split(maxsplit=1) for line in menu if line.split()[0] in "erfbq"]
        self.assertEqual([row[0] for row in rows], ["e", "r", "f", "b", "q"])
        self.assertEqual(out[-1], "|1")

    def test_lang_picks_japanese_without_a_saved_choice(self) -> None:
        out = self.run_nvim(lang="ja_JP.UTF-8")
        self.assertIn("e   新規作成", "\n".join(out))

    def test_a_file_argument_skips_the_menu(self) -> None:
        self.assertEqual(self.run_nvim(str(ROOT / "flake.nix")), ["|flake.nix"])


if __name__ == "__main__":
    unittest.main()
