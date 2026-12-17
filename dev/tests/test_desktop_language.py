import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from qml_text import LANG_CALL

ROOT = Path(__file__).resolve().parents[2]
JAPANESE = re.compile(r"[぀-ヿ一-鿿]")
LITERAL = re.compile(r'//[^\n]*|"(?:[^"\\\n]|\\.)*"|\'(?:[^\'\\\n]|\\.)*\'')
NATIVE_NAMES = {'"日本語"'}


def shell_sources() -> list[Path]:
    return sorted((ROOT / "config/quickshell").glob("*.qml"))


class DesktopLanguageTests(unittest.TestCase):
    def test_every_japanese_shell_string_has_an_english_entry(self) -> None:
        english = json.loads((ROOT / "config/language/en.json").read_text("utf-8"))
        used = set()
        for path in shell_sources():
            text = path.read_text("utf-8")
            used |= {json.loads(m.group(1)) if m.group(1)[0] == '"' else m.group(1)[1:-1] for m in LANG_CALL.finditer(text)}
            bare = [m.group(0) for m in LITERAL.finditer(LANG_CALL.sub("", text))
                    if not m.group(0).startswith("//") and JAPANESE.search(m.group(0)) and m.group(0) not in NATIVE_NAMES]
            with self.subTest(file=path.name):
                self.assertEqual(bare, [])
        for path in (ROOT / "modules/system/kh-boot.nix", ROOT / "config/niri/default.nix"):
            text = path.read_text("utf-8")
            used |= {json.loads(m) for m in re.findall(r'\bsay ("(?:[^"\\\n]|\\.)*")', text)}
            bare = [line for line in text.splitlines() if JAPANESE.search(line) and "say \"" not in line]
            with self.subTest(file=path.name):
                self.assertEqual(bare, [])
        self.assertEqual(sorted(used - english.keys()), [])
        self.assertEqual(sorted(english.keys() - used), [])
        self.assertEqual([v for v in english.values() if JAPANESE.search(v)], [])

    def test_typing_shortcut_is_independent_of_desktop_language(self) -> None:
        keys = (ROOT / "config/niri/default.nix").read_text()
        bindings = [line for line in keys.splitlines() if line.strip().startswith("Alt+Shift+Space ")]
        self.assertEqual(len(bindings), 1)
        binding = bindings[0]
        self.assertNotIn("allow-when-locked", binding)
        self.assertIn('Mod+Space repeat=false { spawn "quickshell" "ipc" "call" "commandMenu"', keys)
        self.assertIn('prefix = "C-Space"', (ROOT / "config/tmux/default.nix").read_text())
        self.assertIn('["Alt+Shift+Space",', (ROOT / "config/quickshell/PauseMenu.qml").read_text())
        self.assertIn("`Alt+Shift+Space`", (ROOT / "docs/guides/keyboard.md").read_text())

    def test_language_command_sets_state_locale_and_toggles(self) -> None:
        bash = shutil.which("bash")
        if not bash:
            self.skipTest("requires Bash")
        source = (ROOT / "config/language/workstation-language.sh").read_text("utf-8")
        with tempfile.TemporaryDirectory() as home:
            journals = {code: Path(home, f"journal-{code}") for code in ("en", "ja")}
            script = lambda default: (source.replace("@default@", default)
                                      .replace("@journal_en@", str(journals["en"])).replace("@journal_ja@", str(journals["ja"])))
            env = {"PATH": os.environ["PATH"], "HOME": home}
            run = lambda *args, default="en": subprocess.run([bash, "-c", script(default), "workstation-language", *args],
                                                             env=env, capture_output=True, text=True)
            link = Path(home, ".local/state/workstation/journal")
            self.assertEqual(run().stdout, "en\n")
            self.assertEqual(run("refresh", default="ja").stdout, "ja\n")
            self.assertEqual(os.readlink(link), str(journals["ja"]))
            state = Path(home, ".local/state/workstation/language")
            self.assertFalse(state.exists())
            self.assertEqual(run("toggle").stdout, "ja\n")
            self.assertEqual(state.read_text(), "ja\n")
            self.assertEqual(run("refresh", default="en").stdout, "ja\n")
            self.assertEqual(os.readlink(link), str(journals["ja"]))
            self.assertEqual(Path(home, ".config/environment.d/60-workstation-language.conf").read_text(), "LANG=ja_JP.UTF-8\n")
            self.assertEqual(run("status").stdout, "ja\n")
            self.assertEqual(run("en").stdout, "en\n")
            self.assertEqual(Path(home, ".config/environment.d/60-workstation-language.conf").read_text(), "LANG=en_US.UTF-8\n")
            self.assertEqual(os.readlink(link), str(journals["en"]))
            bad = run("fr")
            self.assertEqual(bad.returncode, 2)
            self.assertEqual(state.read_text(), "en\n")

    def test_system_default_reaches_the_shell_and_locale(self) -> None:
        module = (ROOT / "modules/system/language.nix").read_text("utf-8")
        self.assertIn('type = lib.types.enum [ "en" "ja" ];', module)
        self.assertIn('default = "en";', module)
        self.assertIn("defaultLocale = locale.${config.workstation.language};", module)
        quickshell = (ROOT / "config/quickshell/default.nix").read_text("utf-8")
        self.assertIn("language = osConfig.workstation.language;", quickshell)
        self.assertIn('"quickshell/strings-en.json".source = ../language/en.json;', quickshell)


if __name__ == "__main__":
    unittest.main()
