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
            "fzf": """cat > "$HOME/choices"
if [[ -n ${PREVIEW:-} ]]; then
    while [[ $# -gt 0 && $1 != --preview ]]; do shift; done
    [[ $# -gt 1 ]] || exit 2
    [[ $2 == 'details {}' ]] && details hello > "$HOME/preview" || exit 1
fi
[[ -z "${CANCEL:-}" ]] || exit 130
head -1 "$HOME/choices"
""",
            "flock": 'exit "${BUSY:-0}"',
            "nixos-rebuild": """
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

    def update(self, **overrides):
        body = (PACKAGES / "update.sh").read_text()
        for path, fixture in (
            ("/etc/nixos-workstation", self.workstation),
            ("/run/current-system", self.active),
            ("/nix/var/nix/profiles/system", self.profile),
        ):
            body = body.replace(path, str(fixture))
        return subprocess.run(["bash", "-euo", "pipefail", "-c", body], env=self.env | overrides,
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
        self.assertLess(commands.index("nix build"), commands.index("nixos-rebuild switch"))
        build_link = commands.split("nix build --out-link ")[1].split()[0]
        self.assertIn("nixos-rebuild switch --store-path " + build_link, commands)
        self.assertNotIn("--flake", commands)
        self.assertEqual(len(list(self.workstation.glob(".update.*"))), 0)

    def test_switch_failure_requires_reconciliation_even_with_unchanged_links(self):
        self.assert_recoverable(self.update(SWITCH_STATUS="1"), "previous")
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
        self.assertEqual(self.active.resolve(), self.previous_system)
        self.assertEqual(self.profile.resolve(), self.built_system)
