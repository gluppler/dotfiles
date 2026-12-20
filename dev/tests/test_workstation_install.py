import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "pkgs/workstation-install/install.sh"
TEMPLATE = ROOT / "templates/workstation/flake.nix"
STUB = """#!/bin/sh
printf '%s\\n' "$(basename "$0") $*" >> "$TRACE"
[ "$(basename "$0")" = nix ] && printf '%s' "$NIX_CONFIG" > "$TRACE.nix-config"
case "$(basename "$0") $1" in
  "flock -n") [ "$2" = 9 ] && [ -d /dev/fd/9 ] && [ -z "$BUSY" ] || exit 1 ;;
  "id -u") echo "$ID_U" ;;
  "uname -m") echo "$ARCH" ;;
  "systemctl is-active") case "$*" in *NetworkManager*) [ "$MANAGER" = 1 ] ;; *sshd*) [ "$SSHD" = 1 ] ;; *) exit 1 ;; esac ;;
esac
"""


def modern_bash():
    for candidate in ("/run/current-system/sw/bin/bash", "/opt/homebrew/bin/bash", shutil.which("bash")):
        if candidate and Path(candidate).exists():
            version = subprocess.run([candidate, "-c", "echo ${BASH_VERSINFO[0]}"], capture_output=True, text=True)
            if version.stdout.strip().isdigit() and int(version.stdout) >= 5:
                return candidate
    return None


class WorkstationInstallTests(unittest.TestCase):
    def setUp(self) -> None:
        self.bash = modern_bash()
        if self.bash is None:
            self.skipTest("bash 5 is required")
        self.temp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.temp)
        self.root = self.temp / "root"
        for folder in ("etc/nixos", "sys/firmware/efi", "proc/sys/kernel", "sys/bus/pci/devices/0000:01:00.0"):
            (self.root / folder).mkdir(parents=True)
        if not (self.root / "etc/NIXOS").exists():
            (self.root / "etc/NIXOS").write_text("")
        (self.root / "etc/nixos/hardware-configuration.nix").write_text("{ fileSystems.\"/\".device = \"/dev/sda2\"; }\n")
        (self.root / "etc/nixos/configuration.nix").write_text('{\n  system.stateVersion = "24.11"; # Did you read the comment?\n}\n')
        (self.root / "proc/sys/kernel/hostname").write_text("nixos\n")
        (self.root / "var/lib/nixos").mkdir(parents=True)
        self.accounts("alex:$y$hash")
        self.cpu("AuthenticAMD")
        self.gpu("0x030000", "0x1002")
        self.stubs = self.temp / "bin"
        self.stubs.mkdir()
        for name in ("id", "uname", "systemctl", "nix", "nixos-rebuild", "passwd", "flock"):
            stub = self.stubs / name
            stub.write_text(STUB)
            stub.chmod(0o755)
        self.trace = self.temp / "trace"

    def accounts(self, alex_shadow: str, declared: str = "") -> None:
        (self.root / "etc/passwd").write_text(
            "root:x:0:0::/root:/bin/sh\nalex:x:1000:100::/home/alex:/bin/zsh\n"
            "sam:x:1001:100::/srv/home/sam:/bin/bash\nkim:x:1002:100::/home/kim:/bin/bash\n"
            "nixbld1:x:30001:30000::/var/empty:/bin/false\n")
        (self.root / "etc/shadow").write_text(f"root:!:1::::::\n{alex_shadow}:1::::::\nsam:$y$s:1::::::\n")
        (self.root / "etc/group").write_text("wheel:x:1:alex,sam\nusers:x:100:\n")
        (self.root / "var/lib/nixos/declarative-users").write_text(declared)

    def cpu(self, vendor: str) -> None:
        (self.root / "proc/cpuinfo").write_text(f"processor\t: 0\nvendor_id\t: {vendor}\n")

    def gpu(self, kind: str, vendor: str, driver: str = "", slot: str = "0000:01:00.0") -> None:
        device = self.root / "sys/bus/pci/devices" / slot
        device.mkdir(parents=True, exist_ok=True)
        (device / "class").write_text(kind + "\n")
        (device / "vendor").write_text(vendor + "\n")
        if driver:
            (device / "driver").symlink_to(f"../../../bus/pci/drivers/{driver}")

    def test_bound_open_gpu_drivers_load_in_the_initrd_for_the_splash(self) -> None:
        self.cpu("GenuineIntel")
        self.gpu("0x030000", "0x8086", "i915", "0000:00:02.0")
        self.gpu("0x038000", "0x1002", "amdgpu", "0000:03:00.0")
        self.gpu("0x030000", "0x10de", "nvidia")
        self.gpu("0x020000", "0x8086", "e1000e", "0000:00:1f.6")
        result = self.install("\n\n\n\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('boot.initrd.kernelModules = [ "i915" "amdgpu" ];', self.target("machine.nix"))

    def test_no_open_gpu_driver_leaves_the_initrd_alone(self) -> None:
        self.gpu("0x030000", "0x10de", "nouveau-not-listed")
        result = self.install("\n\n\n\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("boot.initrd.kernelModules", self.target("machine.nix"))

    def install(self, answers: str, **env: str) -> subprocess.CompletedProcess:
        self.trace.write_text("")
        settings = {
            "PATH": f"{self.stubs}:{os.environ['PATH']}", "TRACE": str(self.trace), "INSTALL_ROOT": str(self.root),
            "TEMPLATE": str(TEMPLATE), "WORKSTATION_REV": "0123abcd", "SUDO_USER": "alex",
            "ID_U": "0", "ARCH": "x86_64", "MANAGER": "1", "SSHD": "0",
        }
        settings.update(env)
        return subprocess.run([self.bash, "-euo", "pipefail", str(SCRIPT)], input=answers, env=settings,
            capture_output=True, text=True, cwd=self.temp)

    def calls(self) -> list[str]:
        return [line for line in self.trace.read_text().splitlines() if not line.startswith(("id ", "uname ", "systemctl ", "flock "))]

    def target(self, name: str) -> str:
        return (self.root / "etc/nixos-workstation" / name).read_text()

    def test_fresh_amd_laptop_keeps_network_manager_and_stops_before_switch(self) -> None:
        result = self.install("\n\n\n\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        flake = self.target("flake.nix")
        for line in ('systemStateVersion = "24.11";', 'login = "alex";', 'hostName = "nixos";', "extraModules = [ ./machine.nix ];"):
            self.assertIn(line, flake)
        self.assertNotIn("throw", flake)
        self.assertIn('inputs.workstation.url = "github:gluppler/dotfiles";', flake)
        machine = self.target("machine.nix")
        self.assertIn("hardware.cpu.amd.updateMicrocode = true;", machine)
        self.assertIn("networking.networkmanager.enable = true;", machine)
        self.assertIn("networking.wireless.iwd.enable = false;", machine)
        self.assertNotIn("intel", machine)
        self.assertNotIn("users.users.alex", machine)
        self.assertIn('workstation.language = "en";', machine)
        self.assertNotIn("time.timeZone", machine)
        self.assertEqual(self.target("hardware-configuration.nix"),
            (self.root / "etc/nixos/hardware-configuration.nix").read_text())
        self.assertEqual(self.calls(), [
            "nix flake lock --override-input workstation github:gluppler/dotfiles/0123abcd",
            "nix build --no-link --no-update-lock-file .#nixosConfigurations.workstation.config.system.build.toplevel",
            "nixos-rebuild test --no-update-lock-file --flake .#workstation",
        ])
        self.assertIn("Not switched", result.stdout)
        self.assertNotIn("sudo nixos-rebuild switch", result.stdout)
        self.assertNotIn("reconnect with Super+Alt+W", result.stdout)
        self.assertEqual((self.root / "etc/nixos/configuration.nix").read_text().count("24.11"), 1)

    def test_intel_machine_with_nvidia_switches_when_asked(self) -> None:
        self.cpu("GenuineIntel")
        self.gpu("0x030000", "0x10de")
        result = self.install("lab\n\n\n\ny\n", MANAGER="0")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('hostName = "lab";', self.target("flake.nix"))
        machine = self.target("machine.nix")
        self.assertIn("hardware.cpu.intel.updateMicrocode = true;", machine)
        self.assertNotIn("networkmanager", machine)
        self.assertIn("NVIDIA GPU was found", result.stdout)
        self.assertIn("reconnect with Super+Alt+W", result.stdout)
        calls = self.calls()
        self.assertNotIn("passwd alex", calls, "an existing account keeps its password")
        self.assertEqual(calls[-1], f"nixos-rebuild switch --no-update-lock-file --flake {self.root}/etc/nixos-workstation#workstation")

    def test_unsupported_systems_stop_before_writing(self) -> None:
        for env, message in (({"ID_U": "1000"}, "run as root"), ({"ARCH": "aarch64"}, "x86-64 only")):
            with self.subTest(message=message):
                result = self.install("", **env)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)
        shutil.rmtree(self.root / "sys/firmware/efi")
        result = self.install("")
        self.assertIn("UEFI", result.stderr)
        self.assertFalse((self.root / "etc/nixos-workstation").exists())
        self.assertEqual(self.calls(), [])

    def test_bad_answers_and_a_declined_summary_write_nothing(self) -> None:
        for answers, user, message in (("", "ghost", "account ghost does not exist"), ("", "root", "with sudo from the account"),
                                       ("", "Bad User", "login 'Bad User' is not valid"),
                                       ("bad_host!\n", "alex", "host name 'bad_host!' is not valid"), ("\n\n\nn\n", "alex", "stopped before writing"), ("\nfr\n", "alex", "language 'fr' is not valid")):
            with self.subTest(user=user, answers=answers):
                result = self.install(answers, SUDO_USER=user)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)
                self.assertFalse((self.root / "etc/nixos-workstation").exists())

    def test_closed_or_partial_confirmation_cannot_start_install(self) -> None:
        for answers in ("", "\n\n\n", "\n\n\ny", "\n\n\nyesterday\n"):
            with self.subTest(answers=answers):
                result = self.install(answers)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse((self.root / "etc/nixos-workstation").exists())
                self.assertEqual(self.calls(), [])

    def test_reusing_an_install_requires_confirmation_before_build(self) -> None:
        self.assertEqual(self.install("\n\n\n\n").returncode, 0)
        for answers in ("", "n\n", "yes"):
            with self.subTest(answers=answers):
                self.assertNotEqual(self.install(answers).returncode, 0)
                self.assertEqual(self.calls(), [])

    def test_boot_switch_requires_a_complete_yes(self) -> None:
        self.assertEqual(self.install("\n\n\n\n").returncode, 0)
        for answer in ("", "y", "yes", "yellow\n", "\n", "YeS\n"):
            with self.subTest(answer=answer):
                result = self.install("y\n" + answer)
                self.assertEqual(result.returncode, 0, result.stderr)
                expected = "switch" if answer == "YeS\n" else "test"
                self.assertTrue(self.calls()[-1].startswith(f"nixos-rebuild {expected} "), self.calls())

    def test_a_local_checkout_or_fork_can_replace_the_pinned_source(self) -> None:
        result = self.install("\n\n\n\n", WORKSTATION_SOURCE="path:/mnt/candidate")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.calls()[0], "nix flake lock --override-input workstation path:/mnt/candidate")
        result = self.install("\n\n\n\n", WORKSTATION_REV="")
        self.assertIn("nix flake lock", self.calls())

    def test_the_account_that_ran_sudo_is_used_with_its_home(self) -> None:
        result = self.install("\n\n\n\n", SUDO_USER="sam")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('login = "sam";', self.target("flake.nix"))
        self.assertIn('users.users.sam.home = "/srv/home/sam";', self.target("machine.nix"))
        self.assertNotIn("Desktop login", result.stdout)

    def test_a_root_shell_uses_the_only_regular_account(self) -> None:
        (self.root / "etc/passwd").write_text("root:x:0:0::/root:/bin/sh\nalex:x:1000:100::/home/alex:/bin/zsh\n"
            "svc:x:1001:100::/var/svc:/run/current-system/sw/bin/nologin\nnixbld1:x:30001:30000::/var/empty:/bin/false\n")
        result = self.install("\n\n\n\n", SUDO_USER="")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('login = "alex";', self.target("flake.nix"))

    def test_other_declared_accounts_survive_the_switch(self) -> None:
        self.accounts("alex:$y$hash", "root alex sam kim nixbld1 Bad")
        result = self.install("\n\n\n\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        machine = self.target("machine.nix")
        self.assertIn('users.users.sam = { isNormalUser = true; home = "/srv/home/sam"; extraGroups = [ "wheel" ]; };', machine)
        self.assertIn('users.users.kim = { isNormalUser = true; home = "/home/kim"; };', machine)
        for absent in ("users.users.alex", "users.users.root", "nixbld1", "Bad"):
            self.assertNotIn(absent, machine)
        self.assertIn("Other accounts declared in /etc/nixos are kept: sam kim.", result.stdout)

    def test_an_existing_login_without_a_usable_password_gets_one(self) -> None:
        for shadow in ("alex:!", "alex:", "alex:*"):
            with self.subTest(shadow=shadow):
                shutil.rmtree(self.root / "etc/nixos-workstation", ignore_errors=True)
                self.accounts(shadow)
                result = self.install("\n\n\n\n")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(self.calls()[-1], "passwd alex")

    def test_a_callers_nix_config_is_kept(self) -> None:
        result = self.install("\n\n\n\n", NIX_CONFIG="substituters = https://cache.example")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(Path(f"{self.trace}.nix-config").read_text(),
            "substituters = https://cache.example\nextra-experimental-features = nix-command flakes")
        self.install("\n\n\n\n")
        self.assertEqual(Path(f"{self.trace}.nix-config").read_text(), "extra-experimental-features = nix-command flakes")

    def test_ssh_is_always_asked_and_off_by_default(self) -> None:
        result = self.install("\n\nY\ny\n\n", SSHD="1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("SSH is running now. The desktop turns it off unless you keep it.", result.stdout)
        self.assertIn("services.openssh.enable = true;", self.target("machine.nix"))
        self.assertEqual(self.calls()[-1], "nixos-rebuild test --no-update-lock-file --flake .#workstation", "the Y answered SSH, not the switch")
        for answers in ("\n\nY\ny\n\n", "\n\n\n\n", "\n\nyesterday\ny\nn\n"):
            with self.subTest(answers=answers):
                shutil.rmtree(self.root / "etc/nixos-workstation")
                result = self.install(answers)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertNotIn("SSH is running now", result.stdout)
                self.assertEqual("services.openssh.enable = true;" in self.target("machine.nix"), answers.startswith("\n\nY"))
                self.assertEqual(self.calls()[-1], "nixos-rebuild test --no-update-lock-file --flake .#workstation")

    def test_language_choice_and_time_zone_reach_machine_nix(self) -> None:
        (self.root / "etc/nixos/configuration.nix").write_text(
            '{\n  system.stateVersion = "24.11";\n  time.timeZone = "Asia/Kuala_Lumpur";\n}\n')
        result = self.install("\nja\n\n\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        machine = self.target("machine.nix")
        self.assertIn('workstation.language = "ja";', machine)
        self.assertIn('time.timeZone = "Asia/Kuala_Lumpur";', machine)

    def test_missing_state_version_is_asked_for(self) -> None:
        (self.root / "etc/nixos/configuration.nix").write_text("{ }\n")
        result = self.install("25.05\n\n\n\n\nn\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('systemStateVersion = "25.05";', self.target("flake.nix"))

    def test_installer_respects_in_progress_and_interrupted_updates(self) -> None:
        self.assertEqual(self.install("\n\n\n\nn\n").returncode, 0)
        self.assertNotEqual(self.install("y\n", BUSY="1").returncode, 0)
        self.assertEqual(self.calls(), [])
        pending = self.root / "etc/nixos-workstation/.update.pending"
        pending.mkdir()
        result = self.install("y\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(".update.pending", result.stderr)
        self.assertEqual(self.calls(), [])
        self.assertTrue(pending.is_dir())

    def test_rerun_reuses_the_configuration_and_its_lock(self) -> None:
        self.assertEqual(self.install("\n\n\n\nn\n").returncode, 0)
        (self.root / "etc/nixos-workstation/flake.lock").write_text("{}\n")
        result = self.install("y\nn\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Reusing the existing configuration", result.stdout)
        self.assertEqual(self.calls(), [
            "nix build --no-link --no-update-lock-file .#nixosConfigurations.workstation.config.system.build.toplevel",
            "nixos-rebuild test --no-update-lock-file --flake .#workstation",
        ])

    def test_flake_exposes_the_installer_as_an_app(self) -> None:
        flake = (ROOT / "flake.nix").read_text("utf-8")
        self.assertIn("apps.x86_64-linux.install", flake)
        self.assertIn('rev = self.rev or "";', flake)
        package = (ROOT / "pkgs/workstation-install/default.nix").read_text("utf-8")
        self.assertIn('TEMPLATE = "${../../templates/workstation/flake.nix}";', package)


if __name__ == "__main__":
    unittest.main()
