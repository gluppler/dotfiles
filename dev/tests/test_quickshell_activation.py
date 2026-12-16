import os
from pathlib import Path
import socket
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
REFRESH = ROOT / "config/quickshell/refresh.sh"


MOCK = r"""
set -euo pipefail
timeout() { shift; "$@"; }
sleep() { SECONDS=$((SECONDS + 1)); }
systemd-run() {
    echo spawn
    [[ $mode != spawn-fails ]]
    touch started
}
systemctl() {
    case "$2" in
        show) echo 411 ;;
        stop) echo "stop $3" ;;
        *) exit 15 ;;
    esac
}
quickshell() {
    case "$1" in
        list)
            [[ $2 == --path && $3 == "$root/shell.qml" && $4 == --json ]] || exit 16
            if [[ $mode == timeout ]]; then return 124; fi
            if [[ $mode == malformed ]]; then echo broken; return; fi
            if [[ $mode == none ]]; then return; fi
            local path=$3
            if [[ $mode == custom ]]; then path=elsewhere; fi
            printf '[{"config_path":"%s","id":"old","pid":300}' "$path"
            if [[ -f started || $mode == multiple ]]; then
                local pid=411
                if [[ $mode == race ]]; then pid=413; fi
                printf ',{"config_path":"%s","id":"new","pid":%d}' "$path" "$pid"
            fi
            if [[ $mode == late && -f probed ]]; then
                printf ',{"config_path":"%s","id":"other","pid":412}' "$path"
            fi
            echo ']'
            ;;
        ipc)
            [[ $2 == --id ]] || exit 17
            case "$4" in
                show)
                    echo 'target pauseMenu'
                    if [[ $mode != unrelated ]]; then echo 'target workspaceStatus'; fi
                    if [[ $mode == soft* ]]; then echo 'target workstationConfig'; fi
                    ;;
                call)
                    [[ $5 == workstationConfig ]] || exit 18
                    case "$6" in
                        stamp)
                            if [[ $3 == old ]]; then
                                if [[ $mode == soft-unready ]]; then return 0; fi
                                if [[ ! -f reloaded || $mode == soft-stalled ]]; then echo 100; else echo 101; fi
                            elif [[ $3 == new && $mode != unready ]]; then
                                touch probed
                                echo 102
                            fi
                            ;;
                        reload)
                            [[ $3 == old ]] || exit 19
                            echo reload >> actions
                            touch reloaded
                            [[ $mode != soft-fails ]]
                            ;;
                        *) exit 20 ;;
                    esac
                    ;;
            esac
            ;;
        kill)
            [[ $2 == --id && $3 == old ]] || exit 21
            echo "retire $3"
            [[ $mode != retire-fails ]]
            ;;
        *) exit 22 ;;
    esac
}
source "$script"
"""


class QuickshellRefreshTests(unittest.TestCase):
    def test_activation_runs_after_linking_in_the_user_session(self):
        module = (REFRESH.parent / "default.nix").read_text()
        activation = module.split("home.activation.refreshQuickshell = ", 1)[1].split("'';", 1)[0]
        self.assertIn('entryAfter [ "linkGeneration" ]', activation)
        self.assertIn('is-active --quiet niri.service', activation)
        self.assertIn('run env "$runtime"', activation)
        self.assertIn("systemd-run --user --quiet --wait --collect", activation)
        self.assertIn('"$oldGenPath/home-files/$relative" "$newGenPath/home-files/$relative"', activation)

    def check(self, mode, ok, actions):
        with tempfile.TemporaryDirectory() as folder, socket.socket(socket.AF_UNIX) as connection:
            directory = Path(folder)
            for name in ("old", "new", "active"):
                (directory / name).mkdir()
            (directory / "old/shell.qml").write_text("same")
            (directory / "new/shell.qml").write_text("same")
            (directory / "old/PauseMenu.qml").write_text("old")
            (directory / "new/PauseMenu.qml").write_text("old" if mode == "unchanged" else "new")
            for f in (directory / "new").iterdir():
                (directory / "active" / f.name).symlink_to(f)
            if mode == "unmanaged":
                (directory / "active/PauseMenu.qml").unlink()
            if mode == "first":
                (directory / "old/shell.qml").unlink()
            connection.bind(str(directory / "niri.sock"))
            result = subprocess.run(
                ["bash", "-c", MOCK, "refresh", "active", "old", "new"], cwd=directory,
                env=dict(os.environ, script=str(REFRESH), mode=mode, NIRI_SOCKET="niri.sock",
                         WAYLAND_DISPLAY="" if mode == "offline" else "wayland-test"),
                text=True, capture_output=True, timeout=15,
            )
            log = directory / "actions"
            actual = (log.read_text() if log.exists() else "") + result.stdout
            self.assertEqual(actual.splitlines(), actions, result.stderr)
            self.assertEqual(result.returncode, 0 if ok else 1, result.stderr)

    def test_no_session_or_no_unique_changed_stock_configuration(self):
        for mode in ("offline", "first", "unchanged", "unmanaged", "none", "multiple", "custom", "unrelated"):
            with self.subTest(mode=mode):
                self.check(mode, True, [])

    def test_soft_reload_must_produce_a_new_ready_shell(self):
        self.check("soft-unready", False, [])
        for mode in ("soft", "soft-stalled", "soft-fails"):
            with self.subTest(mode=mode):
                self.check(mode, mode == "soft", ["reload"])

    def test_failed_instance_query_reports_failure(self):
        for mode in ("timeout", "malformed"):
            with self.subTest(mode=mode):
                self.check(mode, False, [])

    def test_legacy_retirement_requires_the_ready_owned_replacement(self):
        self.check("legacy", True, ["spawn", "retire old"])
        self.check("spawn-fails", False, ["spawn"])
        for mode in ("unready", "race", "late", "retire-fails"):
            with self.subTest(mode=mode):
                retired = ["retire old"] if mode == "retire-fails" else []
                self.check(mode, False, ["spawn", *retired, "stop workstation-quickshell-old.service"])
