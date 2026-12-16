import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


DESKTOP_ENTRIES = """pragma Singleton
import QtQml
QtObject {
    property var applications: ({ values: [] })
    function byId(id) {
        return applications.values.find(entry => entry.id === id) ?? null
    }
}
"""

QUICKSHELL = """pragma Singleton
import QtQml
QtObject {
    property var calls: []
    function execDetached(options) { calls.push(options) }
}
"""

LANG = """pragma Singleton
import QtQml
QtObject {
    function t(text) { return text }
}
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--runner", default="qmltestrunner")
    parser.add_argument("-I", "--import-path")
    args = parser.parse_args()
    env = dict(os.environ, QT_QPA_PLATFORM="offscreen", QT_QUICK_BACKEND="software",
               QML_DISABLE_DISK_CACHE="1")
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        quickshell = root / "Quickshell"
        quickshell.mkdir()
        (quickshell / "qmldir").write_text(
            "module Quickshell\n"
            "singleton DesktopEntries 1.0 DesktopEntries.qml\n"
            "singleton Quickshell 1.0 Quickshell.qml\n", encoding="utf-8")
        (quickshell / "DesktopEntries.qml").write_text(DESKTOP_ENTRIES, encoding="utf-8")
        (quickshell / "Quickshell.qml").write_text(QUICKSHELL, encoding="utf-8")
        bin_path = root / "bin"
        bin_path.mkdir()
        harmless_executable = shutil.which("true")
        for executable in ("fixture", "kitty", "foot", "kh-packages"):
            (bin_path / executable).symlink_to(harmless_executable)
        env["PATH"] = os.pathsep.join((str(bin_path), env["PATH"]))
        (root / "qmldir").write_text("singleton Lang 1.0 Lang.qml\n", encoding="utf-8")
        (root / "Lang.qml").write_text(LANG, encoding="utf-8")
        shutil.copyfile(args.source / "CommandMenu.qml", root / "CommandMenu.qml")
        test = Path(__file__).with_name("tst_CommandMenuInput.qml")
        shutil.copyfile(test, root / test.name)
        command = [args.runner, "-input", str(root / test.name), "-import", temp]
        if args.import_path:
            command.extend(["-import", args.import_path])
        return subprocess.run(command, env=env, timeout=120).returncode


if __name__ == "__main__":
    raise SystemExit(main())
