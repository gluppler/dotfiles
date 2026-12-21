import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


PACKAGES = Path(__file__).resolve().parents[2] / "pkgs/kh-packages"


@unittest.skipUnless(shutil.which("bash") and shutil.which("jq"), "requires Bash and jq")
class PackageActions(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.log = self.root / "commands"
        self.log.touch()
        self.workstation = self.root / "etc/nixos-workstation"
        self.workstation.mkdir(parents=True)
        (self.workstation / "flake.nix").write_text("{}")
        self.lock = self.workstation / "flake.lock"
        self.lock.write_text("previous")
        self.backup = self.workstation / "flake.lock.previous"
        self.backup.write_text("older")
        self.active = self.root / "run/current-system"
        self.profile = self.root / "host/nix/var/nix/profiles/system"
        self.previous_system = self.root / "previous-system"
        self.built_system = self.root / "built"
        self.previous_system.mkdir()
        self.built_system.mkdir()
        for link in (self.active, self.profile):
            link.parent.mkdir(parents=True)
            link.symlink_to(self.previous_system)
        self.env = dict(os.environ, PATH=f"{self.root}:{os.environ['PATH']}", HOME=str(self.root),
                        XDG_STATE_HOME=str(self.root / "state"),
                        DETAILS=json.dumps(dict(name="hello-2.12", description="A greeting",
                                                mainProgram="hello", longDescription="Print a greeting.",
                                                license="Unlicense OR MIT",
                                                homepage="https://example.org/hello")),
                        LOG=str(self.log), UPDATE="kh-workstation-update", LANG="en_US.UTF-8",
                        ACTIVE=str(self.active), PROFILE=str(self.profile),
                        READLINK=shutil.which("readlink"), MV=shutil.which("mv"))
        for name, body in {
            "nix": """
if [[ -n ${MOCK_NIX_SCRIPT:-} ]]; then
    source "$MOCK_NIX_SCRIPT"
    exit $?
fi
case "$*" in
    "flake metadata --json nixpkgs")
        if [[ -n ${CATALOG:-} ]]; then echo "$CATALOG"; exit 0; fi
        if [[ -e $HOME/resolved ]]; then echo '{"path":"/nix/store/replacement"}'
        else touch "$HOME/resolved"; echo '{"path":"/nix/store/initial"}'; fi ;;
    *builtins.attrNames*) echo '["hello","hello-world","-option"]' ;;
    *eval*) echo "$DETAILS"; exit "${DETAIL_STATUS:-0}" ;;
    "profile list --json")
        if [[ -f "$HOME/choices" && -n ${CHANGED_ELEMENTS:-} ]]; then echo "$CHANGED_ELEMENTS"
        else echo "${ELEMENTS:-}"; fi ;;
    "flake update"*)
        if [[ -n ${KILL_PREPARATION:-} ]]; then kill -KILL "$PPID"; exit 1; fi
        printf next > "${!#}" ;;
    "build "*) [[ -s "${!#}" ]] || exit 1
        [[ -z ${EDIT_SOURCE:-} ]] || printf changed > machine.nix
        if [[ $2 = --out-link ]]; then
            ln -s "$HOME/built" "$3"
            [[ $5 == *^out ]] || ln -s "$HOME/built" "$3-man"
        fi
        exit "${BUILD_STATUS:-0}" ;;
esac
""",
            "nix-store": """
[[ $1 == --add-root && $3 == --realise && -d $4 ]] || exit 2
[[ -z ${ROOT_FAILURE:-} ]] || exit 1
ln -s "$4" "$2"
""",
            "fzf": """if [[ -n ${MOCK_FZF_SCRIPT:-} ]]; then
    source "$MOCK_FZF_SCRIPT"
    exit $?
fi
cat > "$HOME/choices"
if [[ -n ${PREVIEW:-} ]]; then
    while [[ $# -gt 0 && $1 != --preview ]]; do shift; done
    [[ $# -gt 1 ]] || exit 2
    [[ $2 == 'details {}' ]] && details hello > "$HOME/preview" || exit 1
fi
[[ -z "${CANCEL:-}" ]] || exit 130
head -1 "$HOME/choices"
""",
            "flock": 'exit "${BUSY:-0}"',
            "notify-send": """replace=0
for arg in "$@"; do
    case "$arg" in
        --replace-id=*) replace=${arg#*=} ;;
    esac
done
if [[ $replace =~ ^[1-9][0-9]*$ ]]; then
    echo "$replace"
else
    seq_file="$HOME/notice-seq"
    next=42
    if [[ -f $seq_file ]]; then next=$(( $(< "$seq_file") + 1 )); fi
    printf '%s\\n' "$next" > "$seq_file"
    echo "$next"
fi
exit "${NOTIFY_STATUS:-0}" """,
            "busctl": """case "$*" in
    *GetId) printf 's "%s"\\n' "${BUS_ID:-bus-1}" ;;
    *GetNameOwner*) printf 's "%s"\\n' "${BUS_OWNER:-:1.10}" ;;
    *CloseNotification*) exit 0 ;;
    *) exit 2 ;;
esac""",
            "run0": """
[[ $* == *--pipe* ]] || exit 2
while [[ $# -gt 0 && $1 != -- ]]; do shift; done
[[ $2 == "$UPDATE" ]] || exit 2
if [[ -n ${WIDGET_TEST:-} ]]; then shift 2; exec bash -euo pipefail "$WIDGET_TEST" "$@"; fi
printf '%s\\n' "${PROGRESS:-}"
exit "${AUTH_STATUS:-0}"
""",
            "nixos-rebuild": """
if [[ $3 == */*.before ]]; then
    [[ -z ${RESTORE_FAILURE:-} ]] || exit 1
    old=$("$READLINK" -f "$3")
    ln -sfn "$old" "$ACTIVE"
    [[ $1 != switch ]] || ln -sfn "$old" "$PROFILE"
    exit 0
fi
if [[ $1 == test ]]; then
    [[ -z ${TEST_STATUS:-} ]] || exit "$TEST_STATUS"
    [[ -z ${TEST_EDIT:-} ]] || printf manual > flake.lock
    [[ -n ${SKIP_TEST_ACTIVATION:-} ]] || ln -sfn "$HOME/built" "$ACTIVE"
    exit 0
fi
[[ -z "${EDIT_LOCK:-}" ]] || printf manual > flake.lock
[[ -z "${EDIT_BACKUP:-}" ]] || printf manual > flake.lock.previous
[[ -z "${EDIT_ACTIVE_SOURCE:-}" ]] || printf changed > machine.nix
if [[ ${SWITCH_STATUS:-0} == 0 || -n "${UPDATE_PROFILE:-}" ]]; then
    ln -sfn "$HOME/built" "$PROFILE"
fi
if [[ ${SWITCH_STATUS:-0} == 0 ]]; then
    ln -sfn "$HOME/built" "$ACTIVE"
fi
[[ -z "${INTERRUPT_SWITCH:-}" ]] || kill -TERM "$PPID"
exit "${SWITCH_STATUS:-0}"
""",
            "mv": """
if [[ -n "${FAIL_MOVE:-}" ]]; then
    count=$(grep -c '^mv ' "$LOG")
    [[ $count != "$FAIL_MOVE" ]] || exit 1
fi
[[ $1 != -fT ]] || shift
exec "$MV" -f "$@"
""",
            "readlink": '[[ $1 == -e && -e $2 ]] && exec "$READLINK" -f "$2"',
            "sync": 'for path in "$@"; do [[ -e $path ]] || exit 1; done',
            "unlink": """
if [[ $1 == */.update.pending && -n ${KILL_AFTER_PUBLISH:-} ]]; then kill -KILL "$PPID"; exit 1; fi
command rm -f -- "$1" || exit 1
if [[ $1 == */.update.pending && -n ${KILL_CLEANUP:-} ]]; then kill -KILL "$PPID"; fi
""",
            "sudo": "exit 0",
        }.items():
            script = self.root / name
            script.write_text('#!/usr/bin/env bash\nprintf "%s %s\\n" "${0##*/}" "$*" >> "$LOG"\n' + body + "\n")
            script.chmod(0o755)

    def invoke(self, action, keys="", **overrides):
        script = self.root / "launcher"
        script.write_text((PACKAGES / "packages.sh").read_text().replace("/etc/nixos-workstation", str(self.workstation)))
        return subprocess.run(["bash", "-euo", "pipefail", script, action],
                              env=self.env | overrides, input=keys, text=True, capture_output=True)

    def updater_body(self):
        body = (PACKAGES / "update.sh").read_text()
        if os.uname().sysname == "Darwin":
            body = body.replace("stat -c %a:%u:%g", "stat -f %Lp:%u:%g")
        for path, fixture in (
            ("/etc/nixos-workstation", self.workstation),
            ("/run/current-system", self.active),
            ("/nix/var/nix/profiles/system", self.profile),
        ):
            body = body.replace(path, str(fixture))
        return body

    def update(self, *args, **overrides):
        return subprocess.run(["bash", "-euo", "pipefail", "-c", self.updater_body(), "helper", *args], env=self.env | overrides,
                              input="", text=True, capture_output=True)

    def test_search_browses_real_names_and_install_needs_consent(self):
        result = self.invoke("search", "y\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("hello-2.12", result.stdout)
        self.assertNotIn("[y/N]", result.stdout)
        self.assertNotIn("profile add", self.log.read_text())
        self.assertNotIn("-option", (self.root / "choices").read_text())
        self.assertEqual(self.invoke("install", "n\n").returncode, 0)
        self.assertNotIn("profile add", self.log.read_text())
        result = self.invoke("install", "y\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("nix profile add path:/nix/store/replacement#hello\n", self.log.read_text())
        self.assertNotIn("sudo", self.log.read_text())

    def test_picker_preview_and_install_share_one_immutable_catalog(self):
        result = self.invoke("install", "y\n", PREVIEW="1")
        self.assertEqual(result.returncode, 0, result.stderr)
        preview = (self.root / "preview").read_text()
        self.assertIn(preview, result.stdout.split("[y/N]")[0])
        for field in ["nixpkgs#hello", "hello-2.12", "A greeting", "Print a greeting.",
                      "Unlicense OR MIT", "https://example.org/hello", "Command"]:
            self.assertIn(field, preview)
        commands = self.log.read_text()
        self.assertEqual(commands.count("nix flake metadata "), 1)
        self.assertIn("path:/nix/store/initial#legacyPackages.x86_64-linux", commands)
        self.assertEqual(commands.count("nix eval --json path:/nix/store/initial#hello "), 2)
        self.assertIn("nix profile add path:/nix/store/initial#hello\n", commands)

    def test_preview_then_cancel_leaves_the_profile_untouched(self):
        result = self.invoke("install", "y\n", LANG="ja_JP.UTF-8", PREVIEW="1", CANCEL="1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("ライセンス", (self.root / "preview").read_text())
        self.assertNotIn("[y/N]", result.stdout)
        calls = self.log.read_text()
        self.assertIn("tab:toggle-preview", calls)
        self.assertNotIn("nix profile", calls)
        self.assertNotIn("nix build", calls)

    def test_search_displays_only_available_metadata_as_plain_text(self):
        data = dict(name="hello", version="1.0", license="MIT",
                    description="Hello\x1b[2J\rworld\u009b\u202e!", homepage=None)
        result = self.invoke("search", DETAILS=json.dumps(data))
        self.assertEqual(result.returncode, 0, result.stderr)
        for field in ["1.0", "MIT", "Hello", "world"]:
            self.assertIn(field, result.stdout)
        for missing in ["null", "Homepage", "Command", "\x1b", "\u009b", "\u202e"]:
            self.assertNotIn(missing, result.stdout)

    def test_description_keeps_paragraphs_in_preview_and_final_details(self):
        data = dict(name="hello", longDescription="\nFirst paragraph.\n\nSecond\x1b paragraph.\n")
        result = self.invoke("install", "n\n", DETAILS=json.dumps(data), PREVIEW="1")
        self.assertEqual(result.returncode, 0, result.stderr)
        preview = (self.root / "preview").read_text()
        self.assertEqual(preview, "nixpkgs#hello  ·  hello\n\nFirst paragraph.\n\nSecond  paragraph.\n")
        self.assertIn(preview, result.stdout.split("[y/N]")[0])
        self.assertNotIn("profile add", self.log.read_text())

    def test_missing_or_failed_metadata_cannot_reach_the_install_prompt(self):
        for failure in [dict(DETAIL_STATUS="1"), dict(DETAILS="{}"), dict(DETAILS="broken"),
                        dict(CATALOG='{"path":"/nix/store/source/../elsewhere"}')]:
            result = self.invoke("install", "y\n", **failure)
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("[y/N]", result.stdout)
        self.assertNotIn("profile add", self.log.read_text())

    def test_cancelling_or_rejecting_an_action_never_mutates(self):
        self.assertEqual(self.invoke("install", "y\n", CANCEL="1").returncode, 0)
        self.assertEqual(self.invoke("remove", "y\n", ELEMENTS='{"elements":{}}').returncode, 0)
        self.assertEqual(self.invoke("update", "n\n").returncode, 0)
        self.assertNotEqual(self.invoke("upgrade;id").returncode, 0)
        calls = self.log.read_text()
        for command in ["sudo", "profile add", "profile remove", "flake update"]:
            self.assertNotIn(command, calls)

    def test_remove_uses_a_profile_name_and_never_a_pattern_or_index(self):
        elements = '{"elements":{"--all":{},"*":{},"12":{},"hello-1":{},"hello-2":{}}}'
        self.assertEqual(self.invoke("remove", "\n", ELEMENTS=elements).returncode, 0)
        self.assertNotIn("profile remove", self.log.read_text())
        result = self.invoke("remove", "y\n", ELEMENTS=elements)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.root / "choices").read_text().splitlines(), ["hello-1", "hello-2"])
        self.assertIn("nix profile remove hello-1\n", self.log.read_text())
        self.assertNotIn("sudo", self.log.read_text())

    def test_replaced_or_disappeared_profile_entries_require_a_new_choice(self):
        elements = '{"elements":{"hello":{"storePaths":["/nix/store/old-hello"]}}}'
        for current in ['{"elements":{}}', elements.replace("old-hello", "new-hello")]:
            (self.root / "choices").unlink(missing_ok=True)
            result = self.invoke("remove", "y\n", ELEMENTS=elements, CHANGED_ELEMENTS=current)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("changed", result.stderr)
            self.assertNotIn("profile remove", self.log.read_text())

    def test_personal_changes_are_serialized_after_confirmation(self):
        for action in ("install", "remove"):
            result = self.invoke(action, "y\n", ELEMENTS='{"elements":{"hello":{}}}', BUSY="1")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("in progress", result.stderr)
        calls = self.log.read_text()
        self.assertNotIn("profile add", calls)
        self.assertNotIn("profile remove", calls)
        self.assertEqual(calls.count("flock -n 9"), 2)

    def test_update_requires_explicit_confirmation_and_has_no_user_arguments(self):
        self.assertEqual(self.invoke("update", "y\n").returncode, 0)
        self.assertNotIn("sudo", self.log.read_text())
        result = self.invoke("update", "update\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.log.read_text().strip(), "sudo -k -- kh-workstation-update")

    def test_checkout_update_never_requests_authentication(self):
        self.lock.unlink()
        result = self.invoke("update", "update\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(str(self.workstation), result.stderr)
        self.assertNotIn("sudo", self.log.read_text())

    def test_widget_updates_without_terminal_input(self):
        result = self.invoke("update-widget", PROGRESS="Building NixOS\nTesting NixOS\nSwitching NixOS")
        self.assertEqual(result.returncode, 0, result.stderr)
        commands = self.log.read_text()
        self.assertEqual(commands.count("run0 "), 1)
        self.assertNotIn("sudo ", commands)
        self.assertNotIn("Type update", result.stdout)
        self.assertIn("--expire-time=0", commands)
        self.assertIn("--replace-id=42", commands)
        for message in ("Building NixOS", "Testing NixOS", "Switching NixOS", "Update complete"):
            self.assertIn(message, commands)

    def test_widget_cancellation_or_failure_never_reports_success(self):
        result = self.invoke("update-widget", AUTH_STATUS="1")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Update canceled or failed", self.log.read_text())
        self.assertNotIn("Update complete", self.log.read_text())

    def test_widget_reports_pending_recovery_in_japanese_without_auth(self):
        (self.workstation / ".update.pending").symlink_to(".update.work")
        result = self.invoke("update-widget", LANG="ja_JP.UTF-8")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("復旧", self.log.read_text())
        self.assertNotIn("run0 ", self.log.read_text())

    def test_widget_restores_both_saved_systems_after_failed_switch(self):
        boot = self.root / "boot"
        boot.mkdir()
        self.profile.unlink()
        self.profile.symlink_to(boot)
        script = self.write_hook("updater", self.updater_body())
        self.assertNotEqual(self.invoke("update-widget", WIDGET_TEST=script, SWITCH_STATUS="1", UPDATE_PROFILE="1").returncode, 0)
        self.assertIn("--replace-id=0 --urgency=critical", self.log.read_text())
        result = self.invoke("restore-widget", WIDGET_TEST=script)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.active.resolve(), self.previous_system)
        self.assertEqual(self.profile.resolve(), boot)
        self.assertEqual(self.lock.read_text(), "previous")
        self.assertEqual(self.backup.read_text(), "older")
        self.assertFalse(list(self.workstation.glob(".update.*")))
        self.assertIn("Restore complete", self.log.read_text())

    def test_restore_handles_interrupted_lock_publication(self):
        self.backup.unlink()
        self.assertNotEqual(self.update(KILL_AFTER_PUBLISH="1").returncode, 0)
        result = self.update("restore")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.lock.read_text(), "previous")
        self.assertFalse(self.backup.exists())

    def test_restore_rejects_changed_locks_and_preserves_recovery_on_failure(self):
        self.assert_recoverable(self.update(TEST_STATUS="1"), "previous")
        self.assert_recoverable(self.update("restore", RESTORE_FAILURE="1"), "previous")
        before = self.log.read_text().count("nixos-rebuild ")
        self.lock.write_text("manual")
        self.assert_recoverable(self.update("restore"), "manual")
        self.assertEqual(self.log.read_text().count("nixos-rebuild "), before)

    def test_widget_duplicate_and_absent_recovery_stop_before_authentication(self):
        for action in ["restore-widget", "update-widget"]:
            result = self.invoke(action, BUSY="1" if action == "update-widget" else "0")
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("run0 ", self.log.read_text())

    def test_restore_rejects_backup_pair_not_produced_by_publication(self):
        self.assert_recoverable(self.update(TEST_STATUS="1"), "previous")
        self.backup.write_text(self.lock.read_text())
        self.assertNotEqual(self.update("restore").returncode, 0)
        self.assertNotIn("nixos-rebuild switch", self.log.read_text())
        self.assertEqual(self.backup.read_text(), "previous")

    def test_restore_keeps_independent_nested_edits(self):
        module = self.workstation / "modules" / "local.nix"
        module.parent.mkdir()
        module.write_text("{}")
        self.assert_recoverable(self.update(TEST_STATUS="1"), "previous")
        module.write_text("{ a = 1; }")
        self.assert_recoverable(self.update("restore"), "previous")
        self.assertNotIn("nixos-rebuild switch", self.log.read_text())

    def test_restore_rejects_mode_only_source_edit(self):
        helper = self.workstation / "helper"
        helper.write_text("true")
        self.assert_recoverable(self.update(TEST_STATUS="1"), "previous")
        helper.chmod(0o755)
        self.assert_recoverable(self.update("restore"), "previous")
        self.assertNotIn("nixos-rebuild switch", self.log.read_text())

    def test_restore_respects_lock_modes(self):
        self.assert_recoverable(self.update(TEST_STATUS="1"), "previous")
        for path in self.lock, self.backup:
            mode = path.stat().st_mode
            path.chmod(mode ^ 0o040)
            self.assertNotEqual(self.update("restore").returncode, 0)
            self.assertNotIn("nixos-rebuild switch", self.log.read_text())
            path.chmod(mode)

    def test_invalid_marker_needs_manual_recovery(self):
        (self.workstation / ".update.pending").touch()
        for action in "update-widget", "restore-widget":
            self.log.write_text("")
            self.assertNotEqual(self.invoke(action).returncode, 0)
            self.assertIn("recovery guide", self.log.read_text())
            self.assertNotIn("run0 ", self.log.read_text())

    def test_restore_closes_prior_interruption_alert_before_status(self):
        script = self.write_hook("updater", self.updater_body())
        alert_file = self.root / "state/workstation/update-alert"
        self.assertNotEqual(self.invoke("update-widget", WIDGET_TEST=script, SWITCH_STATUS="1").returncode, 0)
        saved_id = alert_file.read_text().strip().split("\t")[-1]
        self.assertNotEqual(saved_id, "42")
        self.log.write_text("")
        result = self.invoke("restore-widget", WIDGET_TEST=script)
        self.assertEqual(result.returncode, 0, result.stderr)
        commands = self.log.read_text()
        close_call = f"busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u {saved_id}"
        self.assertIn(close_call, commands)
        self.assertLess(commands.index(close_call), commands.index("Restoring NixOS"))
        self.assertLess(commands.index(close_call), commands.index("Restore complete"))
        self.assertFalse(alert_file.exists())

    def test_restore_skips_closing_alert_when_notification_daemon_changes(self):
        script = self.write_hook("updater", self.updater_body())
        alert_file = self.root / "state/workstation/update-alert"
        for overrides in (dict(BUS_OWNER=":1.99"), dict(BUS_ID="bus-2")):
            with self.subTest(overrides=overrides):
                self.assertNotEqual(
                    self.invoke("update-widget", WIDGET_TEST=script, SWITCH_STATUS="1", BUS_ID="bus-1", BUS_OWNER=":1.10").returncode,
                    0,
                )
                self.assertTrue(alert_file.exists())
                self.log.write_text("")
                result = self.invoke("restore-widget", WIDGET_TEST=script, **overrides)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertNotIn("CloseNotification", self.log.read_text())
                self.assertFalse(alert_file.exists())

    def test_restore_failure_replaces_saved_critical_alert(self):
        script = self.write_hook("updater", self.updater_body())
        alert_file = self.root / "state/workstation/update-alert"
        self.assertNotEqual(self.invoke("update-widget", WIDGET_TEST=script, SWITCH_STATUS="1").returncode, 0)
        first_id = alert_file.read_text().strip().split("\t")[-1]
        self.log.write_text("")
        self.assertNotEqual(self.invoke("restore-widget", AUTH_STATUS="1").returncode, 0)
        second_id = alert_file.read_text().strip().split("\t")[-1]
        self.assertNotEqual(second_id, first_id)
        self.assertIn(f"CloseNotification u {first_id}", self.log.read_text())
        self.log.write_text("")
        result = self.invoke("restore-widget", WIDGET_TEST=script)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f"CloseNotification u {second_id}", self.log.read_text())
        self.assertFalse(alert_file.exists())

    def test_restore_rejects_mode_only_directory_edit(self):
        module = self.workstation / "modules" / "local.nix"
        module.parent.mkdir()
        module.write_text("{}")
        self.assert_recoverable(self.update(TEST_STATUS="1"), "previous")
        module_mode = module.parent.stat().st_mode
        module.parent.chmod(module_mode ^ 0o050)
        self.assert_recoverable(self.update("restore"), "previous")
        self.assertNotIn("nixos-rebuild switch", self.log.read_text())
        module.parent.chmod(module_mode)
        root_mode = self.workstation.stat().st_mode
        self.workstation.chmod(root_mode ^ 0o050)
        self.assert_recoverable(self.update("restore"), "previous")
        self.assertNotIn("nixos-rebuild switch", self.log.read_text())
        self.workstation.chmod(root_mode)
        result = self.update("restore")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_runtime_language_wins_over_session_locale(self):
        state = self.root / "state/workstation"
        state.mkdir(parents=True)
        (state / "language").write_text("ja\n")
        result = self.invoke("update", "n\n", XDG_STATE_HOME=str(state.parent))
        self.assertIn("更新", result.stdout)
        self.assertNotIn("sudo", self.log.read_text())

    def test_failed_build_or_competing_update_preserves_lock_and_never_switches(self):
        for failure in [{"BUSY": "1"}, {"BUILD_STATUS": "1"}]:
            with self.subTest(failure=failure):
                result = self.update(**failure)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(self.lock.read_text(), "previous")
                self.assertNotIn("nixos-rebuild", self.log.read_text())

    def test_switch_receives_the_built_lock_and_retains_a_backup(self):
        self.lock.chmod(0o600)
        result = self.update()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.lock.read_text(), "next")
        self.assertEqual(self.lock.stat().st_mode & 0o777, 0o600)
        self.assertEqual((self.workstation / "flake.lock.previous").read_text(), "previous")
        commands = self.log.read_text()
        self.assertLess(commands.index("nix build"), commands.index("nixos-rebuild test"))
        self.assertLess(commands.index("nixos-rebuild test"), commands.index("nixos-rebuild switch"))
        build_link = commands.split("nix build --out-link ")[1].split()[0]
        self.assertIn("nixos-rebuild test --store-path " + build_link, commands)
        self.assertIn("nixos-rebuild switch --store-path " + build_link, commands)
        self.assertNotIn("--flake", commands)
        self.assertEqual(len(list(self.workstation.glob(".update.*"))), 0)

    def test_failed_test_preserves_recovery_and_prevents_switch(self):
        self.assert_recoverable(self.update(TEST_STATUS="1"), "previous")
        self.assertNotIn("nixos-rebuild switch", self.log.read_text())
        self.assertEqual(self.profile.resolve(), self.previous_system)

    def test_test_must_activate_the_expected_system(self):
        self.assert_recoverable(self.update(SKIP_TEST_ACTIVATION="1"), "previous")
        self.assertNotIn("nixos-rebuild switch", self.log.read_text())

    def test_manual_lock_edit_during_test_stops_the_switch(self):
        self.assert_recoverable(self.update(TEST_EDIT="1"), "manual")
        self.assertNotIn("nixos-rebuild switch", self.log.read_text())

    def test_switch_failure_after_test_retains_running_test_and_old_boot_default(self):
        self.assert_recoverable(self.update(SWITCH_STATUS="1"), "previous")
        self.assertEqual(self.active.resolve(), self.built_system)
        self.assertEqual(self.profile.resolve(), self.previous_system)
        second = self.update()
        self.assert_recoverable(second, "previous")
        self.assertIn("Unresolved", second.stderr)
        self.assertEqual(self.log.read_text().count("nixos-rebuild switch "), 1)

    def test_missing_recovery_root_prevents_switch(self):
        self.assertNotEqual(self.update(ROOT_FAILURE="1").returncode, 0)
        self.assertNotIn("nixos-rebuild", self.log.read_text())
        self.assertEqual(self.lock.read_text(), "previous")
        self.assertEqual(self.backup.read_text(), "older")
        self.assertEqual(list(self.workstation.glob(".update.*")), [])

    def test_distinct_previous_systems_remain_rooted_while_pending(self):
        boot = self.root / "previous-boot"
        boot.mkdir()
        self.profile.unlink()
        self.profile.symlink_to(boot)
        self.assert_recoverable(self.update(FAIL_MOVE="1"), "previous")
        stage = self.workstation / ".update.pending"
        self.assertEqual((stage / "active.before").resolve(strict=True), self.previous_system)
        self.assertEqual((stage / "profile.before").resolve(strict=True), boot)
        commands = self.log.read_text()
        self.assertEqual(commands.count("nix-store --add-root "), 2)
        self.assertLess(commands.rindex("nix-store --add-root "), commands.index("nixos-rebuild switch "))

    def test_killed_preparation_can_retry_without_reconciling_a_switch(self):
        result = self.update(KILL_PREPARATION="1")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.workstation / ".update.pending").exists())
        self.assertNotIn("nixos-rebuild", self.log.read_text())
        self.assertEqual(self.lock.read_text(), "previous")
        self.assertEqual(self.backup.read_text(), "older")
        self.assertEqual(self.update().returncode, 0)
        self.assertEqual(self.lock.read_text(), "next")
        self.assertFalse((self.workstation / ".update.work").exists())

    def test_killed_cleanup_can_retry_after_publication(self):
        self.assertNotEqual(self.update(KILL_CLEANUP="1").returncode, 0)
        self.assertEqual(self.lock.read_text(), "next")
        self.assertEqual(self.backup.read_text(), "previous")
        self.assertFalse((self.workstation / ".update.pending").is_symlink())
        self.assertEqual(self.update().returncode, 0)
        self.assertFalse((self.workstation / ".update.work").exists())
        self.assertEqual(self.backup.read_text(), "previous")
        self.assertEqual(self.log.read_text().count("nixos-rebuild switch "), 1)

    def test_abandon_after_both_renames_can_restore_the_distinct_backup(self):
        self.backup.chmod(0o600)
        self.assertNotEqual(self.update(KILL_AFTER_PUBLISH="1").returncode, 0)
        stage = self.workstation / ".update.pending"
        self.assertEqual(self.lock.read_text(), "next")
        self.assertEqual(self.backup.read_text(), "previous")
        self.assertEqual((stage / "original").read_text(), "previous")
        self.assertEqual((stage / "previous").read_text(), "older")
        self.assertEqual((stage / "previous").stat().st_mode & 0o777, 0o600)
        self.assertFalse((stage / "no-previous").exists())
        self.assertNotEqual(self.update().returncode, 0)

    def test_abandon_after_first_update_records_the_absence_of_a_backup(self):
        self.backup.unlink()
        self.assertNotEqual(self.update(KILL_AFTER_PUBLISH="1").returncode, 0)
        stage = self.workstation / ".update.pending"
        self.assertEqual(self.backup.read_text(), "previous")
        self.assertTrue((stage / "no-previous").is_file())
        self.assertFalse((stage / "previous").exists())

    def test_nonregular_backup_stops_the_update_before_build(self):
        self.backup.unlink()
        self.backup.symlink_to(self.lock)
        self.assertNotEqual(self.update().returncode, 0)
        self.assertNotIn("nix build", self.log.read_text())
        self.assertTrue(self.backup.is_symlink())

    def test_unchanged_inputs_can_switch_without_rotating_the_backup(self):
        self.lock.write_text("next")
        result = self.update()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.active.resolve(), self.built_system)
        self.assertEqual(self.backup.read_text(), "older")
        self.assertNotIn("mv ", self.log.read_text())

    def test_foreign_staging_directory_is_preserved(self):
        stage = self.workstation / ".update.work"
        stage.mkdir()
        original = stage / "original"
        original.write_text("unrelated")
        self.assertNotEqual(self.update().returncode, 0)
        self.assertEqual(original.read_text(), "unrelated")
        self.assertNotIn("nix build", self.log.read_text())

    def assert_recoverable(self, result, live_lock):
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.lock.read_text(), live_lock)
        self.assertEqual(self.backup.read_text(), "older")
        stage = self.workstation / ".update.pending"
        self.assertIn(str(stage), result.stderr)
        self.assertEqual((stage / "original").read_text(), "previous")
        self.assertEqual((stage / "flake.lock").read_text(), "next")
        self.assertEqual((stage / "system").resolve(strict=True), self.built_system)

    def test_failed_live_lock_rename_retains_the_built_inputs(self):
        self.assert_recoverable(self.update(FAIL_MOVE="1"), "previous")
        self.assertEqual(self.active.resolve(), self.built_system)

    def test_failed_second_rename_retains_the_built_inputs_and_older_backup(self):
        self.assert_recoverable(self.update(FAIL_MOVE="2"), "next")
        self.lock.write_text("manual after publication")
        result = self.update()
        self.assert_recoverable(result, "manual after publication")
        commands = self.log.read_text()
        self.assertEqual(commands.count("nix build "), 1)
        self.assertEqual(commands.count("nixos-rebuild switch "), 1)

    def test_manual_lock_edit_during_switch_is_preserved_for_recovery(self):
        self.assert_recoverable(self.update(EDIT_LOCK="1"), "manual")

    def test_editing_the_machine_during_build_cancels_activation(self):
        machine = self.workstation / "machine.nix"
        machine.write_text("original")
        result = self.update(EDIT_SOURCE="1")
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("nixos-rebuild", self.log.read_text())
        self.assertEqual(machine.read_text(), "changed")
        self.assertEqual(self.lock.read_text(), "previous")

    def test_new_machine_file_during_switch_requires_reconciliation(self):
        self.assert_recoverable(self.update(EDIT_ACTIVE_SOURCE="1"), "previous")
        self.assertEqual((self.workstation / "machine.nix").read_text(), "changed")

    def test_manual_backup_edit_during_switch_is_preserved_for_recovery(self):
        self.assertNotEqual(self.update(EDIT_BACKUP="1").returncode, 0)
        self.assertEqual(self.backup.read_text(), "manual")
        self.assertEqual((self.workstation / ".update.pending/previous").read_text(), "older")
        self.assertEqual(self.lock.read_text(), "previous")

    def test_switch_interruption_retains_the_built_inputs(self):
        self.assert_recoverable(self.update(INTERRUPT_SWITCH="1"), "previous")
        self.assertEqual(self.active.resolve(), self.built_system)

    def test_switch_failure_after_profile_changed_needs_recovery(self):
        self.assert_recoverable(self.update(SWITCH_STATUS="1", UPDATE_PROFILE="1"), "previous")
        self.assertEqual(self.active.resolve(), self.built_system)
        self.assertEqual(self.profile.resolve(), self.built_system)

    def write_hook(self, name: str, body: str) -> str:
        path = self.root / name
        path.write_text(body)
        return str(path)

    def test_listing_disables_deprecated_aliases(self):
        result = self.invoke("search")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("config.allowAliases = false", self.log.read_text())

    def test_preview_handles_moved_nonpackage_stale_and_unverified_replacements(self):
        nix_hook = self.write_hook("nix_preview.sh", """
case "$*" in
    "flake metadata --json nixpkgs")
        echo '{"locked":{"type":"path","path":"/nix/store/59pnz1gpkii5dk7yqicznp9b4rxcnp63-source"},"path":"/nix/store/59pnz1gpkii5dk7yqicznp9b4rxcnp63-source"}' ;;
    *builtins.attrNames*)
        echo '["youtube-dl","yt-dlp","asitop","lib","hello"]' ;;
    *"#youtube-dl "*)
        printf "error: 'youtube-dl' has been removed due to lack of maintenace, use \\`yt-dlp\\` instead\\n" >&2; exit 1 ;;
    *"#yt-dlp "*)
        echo '{"name":"yt-dlp-2026.11.23","description":"Feature-rich command-line audio/video downloader"}' ;;
    *"#asitop "*)
        printf "error: 'asitop' has been renamed to/replaced by 'macpm'\\n" >&2; exit 1 ;;
    *"#macpm "*)
        echo "error: KH_UNSUPPORTED" >&2; exit 1 ;;
    *"#atom "*)
        printf "error: flake does not provide attribute 'atom'\\n       Did you mean one of atop, abtop?\\n" >&2; exit 1 ;;
    *"#atop "*)
        echo '{"name":"atop-2.10","description":"System monitor"}' ;;
    *"#lib "*)
        echo "error: KH_NOT_PACKAGE" >&2; exit 1 ;;
    *"#hello "*)
        echo '{"name":"hello-2.12","description":"A greeting"}' ;;
esac
""")
        fzf_hook = self.write_hook("fzf_preview.sh", """
cat > "$HOME/choices"
details youtube-dl > "$HOME/preview-youtube-dl"
details asitop > "$HOME/preview-asitop"
details atom > "$HOME/preview-atom"
details lib > "$HOME/preview-lib"
details hello > "$HOME/preview-hello"
echo "hello"
""")
        result = self.invoke("search", MOCK_NIX_SCRIPT=nix_hook, MOCK_FZF_SCRIPT=fzf_hook, FZF_PREVIEW_LINES="24")
        self.assertEqual(result.returncode, 0, result.stderr)
        yt = (self.root / "preview-youtube-dl").read_text()
        self.assertIn("nixpkgs#youtube-dl  ·  Unavailable", yt)
        self.assertIn("Verified replacement:\n  nixpkgs#yt-dlp", yt)
        asitop = (self.root / "preview-asitop").read_text()
        self.assertIn("No verified replacement available", asitop)
        self.assertNotIn("macpm", asitop.split("No verified replacement")[1])
        atom = (self.root / "preview-atom").read_text()
        self.assertIn("No verified replacement available", atom)
        self.assertNotIn("nixpkgs#atop", atom)
        lib_p = (self.root / "preview-lib").read_text()
        self.assertIn("Not an installable package", lib_p)
        self.assertIn("nixpkgs#hello  ·  hello-2.12", (self.root / "preview-hello").read_text())

    def test_renamed_attr_offers_verified_replacement_and_installs_same_catalog(self):
        nix_hook = self.write_hook("nix_replace.sh", """
case "$*" in
    "flake metadata --json nixpkgs")
        echo '{"locked":{"type":"path","path":"/nix/store/59pnz1gpkii5dk7yqicznp9b4rxcnp63-source"},"path":"/nix/store/59pnz1gpkii5dk7yqicznp9b4rxcnp63-source"}' ;;
    *builtins.attrNames*)
        echo '["yt-dlp","hello"]' ;;
    *"#_1password "*)
        printf "error: '_1password' has been renamed to/replaced by '_1password-cli'\\n" >&2; exit 1 ;;
    *"#_1password-cli "*)
        echo '{"name":"1password-cli-2.42.0","description":"1Password CLI"}' ;;
    *"#youtube-dl "*)
        printf "error: 'youtube-dl' has been removed, use \\`yt-dlp\\` instead\\n" >&2; exit 1 ;;
    *"#yt-dlp "*)
        echo '{"name":"yt-dlp-2026.11.23","description":"Video downloader"}' ;;
esac
""")
        fzf_hook = self.write_hook("fzf_unmatched.sh", """
cat > "$HOME/choices"
printf '%s\\n%s\\n' "${MOCK_QUERY:-youtube-dl}" ""
exit 1
""")
        res_n = self.invoke("install", "n\n", MOCK_NIX_SCRIPT=nix_hook, MOCK_FZF_SCRIPT=fzf_hook)
        self.assertEqual(res_n.returncode, 0, res_n.stderr)
        self.assertIn("Verified replacement: nixpkgs#yt-dlp", res_n.stdout)
        self.assertIn("Install nixpkgs#yt-dlp (pinned:59pnz1g)? [y/N]", res_n.stdout)
        self.assertNotIn("profile add", self.log.read_text())

        res_y = self.invoke("install", "y\n", MOCK_NIX_SCRIPT=nix_hook, MOCK_FZF_SCRIPT=fzf_hook, MOCK_QUERY="_1password")
        self.assertEqual(res_y.returncode, 0, res_y.stderr)
        self.assertIn("Verified replacement: nixpkgs#_1password-cli", res_y.stdout)
        self.assertIn("nix profile add path:/nix/store/59pnz1gpkii5dk7yqicznp9b4rxcnp63-source#_1password-cli\n", self.log.read_text())

    def test_interactive_unrecoverable_selection_preserves_query_and_stays_usable(self):
        nix_hook = self.write_hook("nix_recover.sh", """
case "$*" in
    "flake metadata --json nixpkgs")
        echo '{"locked":{"type":"path","path":"/nix/store/59pnz1gpkii5dk7yqicznp9b4rxcnp63-source"},"path":"/nix/store/59pnz1gpkii5dk7yqicznp9b4rxcnp63-source"}' ;;
    *builtins.attrNames*)
        echo '["lib","hello"]' ;;
    *"#lib "*)
        echo "error: KH_NOT_PACKAGE" >&2; exit 1 ;;
    *"#hello "*)
        echo '{"name":"hello-2.12","description":"A greeting"}' ;;
esac
""")
        fzf_hook = self.write_hook("fzf_recover.sh", """
cat > "$HOME/choices"
count_file="$HOME/fzf_count"
n=0
if [[ -f "$count_file" ]]; then read -r n < "$count_file"; fi
n=$((n + 1))
echo "$n" > "$count_file"
printf '%s\\0' "$*" >> "$HOME/fzf_args"
if [[ $n -eq 1 ]]; then
    printf 'li\\n\\nlib\\n'
else
    printf 'li\\n\\nhello\\n'
fi
""")
        res = self.invoke("search", MOCK_NIX_SCRIPT=nix_hook, MOCK_FZF_SCRIPT=fzf_hook, KH_PACKAGES_INTERACTIVE="1")
        self.assertEqual(res.returncode, 0, res.stderr)
        args = (self.root / "fzf_args").read_text().split("\0")[:-1]
        self.assertEqual(len(args), 2)
        self.assertIn("--query=li", args[1])
        self.assertIn("nixpkgs#lib: Not an installable package", args[1])
        self.assertIn("nixpkgs#hello  ·  hello-2.12", res.stdout)

    def test_ctrl_r_refreshes_pinned_registry_preserves_query_and_installs_new_revision(self):
        nix_hook = self.write_hook("nix_refresh.sh", """
case "$*" in
    "flake metadata --json nixpkgs")
        echo '{"locked":{"type":"path","path":"/nix/store/initial1111111111111111111111111-source"},"path":"/nix/store/initial1111111111111111111111111-source"}' ;;
    "flake metadata --json --refresh --no-write-lock-file github:NixOS/nixpkgs/nixos-unstable")
        echo '{"path":"/nix/store/fresh222222222222222222222222222-source","revision":"23bf3288d87fd6d46b0f2ef6e7050b770839f5d6","url":"github:NixOS/nixpkgs/23bf3288d87fd6d46b0f2ef6e7050b770839f5d6?narHash=sha256-test"}' ;;
    *"/nix/store/initial1111111111111111111111111-source#legacyPackages.x86_64-linux"*)
        echo '["oldpkg"]' ;;
    *"github:NixOS/nixpkgs/23bf3288d87fd6d46b0f2ef6e7050b770839f5d6?narHash=sha256-test#legacyPackages.x86_64-linux"*)
        echo '["newpkg"]' ;;
    *"github:NixOS/nixpkgs/23bf3288d87fd6d46b0f2ef6e7050b770839f5d6?narHash=sha256-test#newpkg "*)
        echo '{"name":"newpkg-1.0","description":"Fresh package"}' ;;
esac
""")
        fzf_hook = self.write_hook("fzf_refresh.sh", """
cat > "$HOME/choices"
count_file="$HOME/fzf_count"
n=0
if [[ -f "$count_file" ]]; then read -r n < "$count_file"; fi
n=$((n + 1))
echo "$n" > "$count_file"
printf '%s\\0' "$*" >> "$HOME/fzf_args"
if [[ $n -le 2 ]]; then
    printf 'newp\\nctrl-r\\n\\n'
else
    details newpkg > "$HOME/preview-fresh"
    printf 'newp\\n\\nnewpkg\\n'
fi
""")
        res = self.invoke("install", "y\n", MOCK_NIX_SCRIPT=nix_hook, MOCK_FZF_SCRIPT=fzf_hook)
        self.assertEqual(res.returncode, 0, res.stderr)
        args = (self.root / "fzf_args").read_text().split("\0")[:-1]
        self.assertEqual(len(args), 3)
        self.assertIn("nixpkgs pinned:initial", args[0])
        self.assertIn("--query=newp", args[1])
        self.assertIn("nixpkgs 23bf328", args[1])
        self.assertIn("Refreshed · 23bf328", args[1])
        self.assertIn("--query=newp", args[2])
        self.assertIn("nixpkgs 23bf328", args[2])
        self.assertEqual((self.root / "choices").read_text().strip(), "newpkg")
        self.assertIn("nixpkgs#newpkg  ·  newpkg-1.0", (self.root / "preview-fresh").read_text())
        self.assertIn("Install nixpkgs#newpkg (23bf328)? [y/N]", res.stdout)
        calls = self.log.read_text()
        self.assertEqual(calls.count("nix flake metadata --json --refresh --no-write-lock-file github:NixOS/nixpkgs/nixos-unstable"), 2)
        self.assertIn("nix profile add github:NixOS/nixpkgs/23bf3288d87fd6d46b0f2ef6e7050b770839f5d6?narHash=sha256-test#newpkg\n", calls)
        self.assertEqual(self.lock.read_text(), "previous")

    def test_offline_refresh_fallback_and_japanese_strings(self):
        nix_hook = self.write_hook("nix_offline.sh", """
case "$*" in
    "flake metadata --json nixpkgs")
        echo '{"locked":{"type":"path","path":"/nix/store/initial1111111111111111111111111-source"},"path":"/nix/store/initial1111111111111111111111111-source"}' ;;
    "flake metadata --json --refresh --no-write-lock-file github:NixOS/nixpkgs/nixos-unstable")
        echo "error: network unreachable" >&2; exit 1 ;;
    *builtins.attrNames*)
        echo '["hello"]' ;;
    *"#hello "*)
        echo '{"name":"hello-2.12","description":"A greeting"}' ;;
esac
""")
        fzf_hook = self.write_hook("fzf_offline.sh", """
cat > "$HOME/choices"
count_file="$HOME/fzf_count"
n=0
if [[ -f "$count_file" ]]; then read -r n < "$count_file"; fi
n=$((n + 1))
echo "$n" > "$count_file"
printf '%s\\0' "$*" >> "$HOME/fzf_args"
if [[ $n -eq 1 ]]; then
    printf 'hel\\nctrl-r\\n\\n'
else
    printf 'hel\\n\\nhello\\n'
fi
""")
        res = self.invoke("search", LANG="ja_JP.UTF-8", MOCK_NIX_SCRIPT=nix_hook, MOCK_FZF_SCRIPT=fzf_hook)
        self.assertEqual(res.returncode, 0, res.stderr)
        args = (self.root / "fzf_args").read_text().split("\0")[:-1]
        self.assertIn("Ctrl+R 更新", args[0])
        self.assertIn("nixpkgs 固定:initial", args[0])
        self.assertIn("--query=hel", args[1])
        self.assertIn("更新に失敗しました — 現在のカタログを使用 (固定:initial)", args[1])
        self.assertIn("nixpkgs#hello  ·  hello-2.12", res.stdout)
        self.assertEqual(self.log.read_text().count("--refresh"), 1)
