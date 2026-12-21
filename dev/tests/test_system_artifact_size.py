import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class SystemArtifactSizeTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.plymouth = root / "plymouth"
        self.sddm = root / "sddm"
        self.plymouth.mkdir()
        self.sddm.mkdir()
        for name in ("kingdom-hearts.plymouth", "kingdom-hearts.script"):
            (self.plymouth / name).write_bytes(b"x")
        for name in ("Main.qml", "metadata.desktop", "theme.conf"):
            (self.sddm / name).write_bytes(b"x")
        self.etc = root / "etc"
        self.lock_pam = self.etc / "pam.d/swaylock"
        self.broker_session = self.etc / "dbus-broker/session.conf"
        self.broker_launch = self.etc / "dbus-broker/launch"
        self.broker_unit = self.etc / "systemd/user/dbus-broker.service.d/overrides.conf"
        for artifact in (self.etc / "plymouth/plymouthd.conf", self.etc / "sddm.conf.d/00-nixos.conf",
                         self.lock_pam, self.broker_session, self.broker_launch, self.broker_unit):
            artifact.parent.mkdir(parents=True, exist_ok=True)
            artifact.write_bytes(b"x")
        shell = f"/nix/store/{'a' * 32}-bash-5.3p9/bin/bash"
        self.limine = root / "limine-install.sh"
        self.settings = root / f"{'c' * 32}-limine-install.json"
        self.settings.write_text('{"globalConfig":"interface_branding: Kingdom Hearts NixOS"}')
        self.limine_program = f"/nix/store/{'d' * 32}-limine-install-0.1.0/bin/limine-install"
        self.limine_preamble = f"#!{shell}\nset -euo pipefail\n"
        self.limine_call = f'{self.limine_program} {self.settings} "$@"\n'
        self.limine.write_text(self.limine_preamble + self.limine_call + "\n")
        self.vpn = root / "vpn-switch"
        self.vpn.write_bytes(b"x")
        self.wrapper = root / "kh-boot-usb"
        self.payload = root / f"{'g' * 32}-removable-boot.py"
        self.python = f"/nix/store/{'h' * 32}-python3-3.13.13/bin/python3"
        runtime_bins = ":".join(
            f"/nix/store/{digest * 32}-{package}/bin"
            for digest, package in (("i", "util-linux-2.42-bin"), ("j", "systemd-260.1"), ("k", "mtools-4.0.49"))
        )
        self.usb_preamble = (
            f"#!{shell}\nset -o errexit\nset -o nounset\nset -o pipefail\n\n"
            f'export PATH="{runtime_bins}:$PATH"\n\nexport KH_BOOT_USB_COMMAND="$0"\n'
        )
        self.usb_call = f'exec {self.python} -IB {self.payload} "$@"\n'
        self.wrapper.write_text(self.usb_preamble + self.usb_call + "\n", encoding="utf-8")
        self.payload.write_bytes(b"x")

    def run_check(self):
        return subprocess.run(
            [sys.executable, "-IB", str(ROOT / "dev/system-artifact-size.py"),
             self.plymouth, self.sddm, self.etc, self.vpn, self.wrapper, self.payload, self.limine],
            capture_output=True, text=True,
        )

    def test_caps_complete_modules_and_follows_symlinks(self):
        script = self.plymouth / "kingdom-hearts.script"
        script.unlink()
        target = self.plymouth.parent / "plymouth-output"
        script.symlink_to(target)
        target.write_bytes(b"x")
        (self.plymouth / "plate-0.png").write_bytes(b"x" * 65537)
        (self.sddm / "title-plate.jpg").write_bytes(b"x" * 65537)
        for module, artifact, other_bytes in (
            ("system-kh-boot", target, 6 + self.limine.stat().st_size + self.settings.stat().st_size),
            ("system-vpn", self.vpn, 0),
            ("system-base", self.lock_pam, sum(p.stat().st_size for p in
                (self.broker_session, self.broker_launch, self.broker_unit))),
            ("system-removable-boot", self.payload, self.wrapper.stat().st_size),
        ):
            for size in (65535, 65536, 65537):
                with self.subTest(module=module, size=size):
                    artifact.write_bytes(b"x" * (size - other_bytes))
                    result = self.run_check()
                    self.assertEqual(result.returncode, int(size > 65536), result.stderr)
                    self.assertIn(f"{module}\t{size}\ttotal\n", result.stdout)
                    if size > 65536:
                        self.assertIn(f"{module} deployment uses {size} bytes", result.stderr)
            artifact.write_bytes(b"x")

    def test_requires_installed_broker_files(self):
        for path in (self.broker_session, self.broker_launch, self.broker_unit):
            with self.subTest(path=path):
                path.unlink()
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(str(path.relative_to(self.etc)), result.stderr)
                path.write_bytes(b"x")

    def test_rejects_retired_startup_overlay(self):
        (self.plymouth / "bands.png").write_bytes(b"x")
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unclassified theme file: plymouth/bands.png", result.stderr)

    def test_rejects_unknown_and_missing_outputs(self):
        extra = self.sddm / "helper.qml"
        extra.write_bytes(b"x")
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unclassified theme file: sddm/helper.qml", result.stderr)
        extra.unlink()

        (self.sddm / "title-heart.png").mkdir()
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unclassified theme file: sddm/title-heart.png", result.stderr)
        (self.sddm / "title-heart.png").rmdir()

        (self.plymouth / "kingdom-hearts.plymouth").unlink()
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing or empty system artifact: plymouth/kingdom-hearts.plymouth", result.stderr)

    def test_rejects_a_wrapper_with_an_unmeasured_python_program(self):
        self.wrapper.write_text(self.usb_preamble + f'exec {self.python} -IB other.py "$@"\n\n')
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("measured removable-boot.py", result.stderr)

    def test_requires_the_exact_python_payload_argument(self):
        other = self.payload.with_name(f"{'m' * 32}-removable-boot.py")
        other.write_bytes(b"x" * 65537)
        for line in (f'exec {self.python} -IB {other} "$@"', f'echo {self.payload}',
                     f'exec {self.python} -IB other.py {self.payload} "$@"',
                     f'exec /bin/other -IB {self.payload} "$@"'):
            with self.subTest(line=line):
                self.wrapper.write_text(self.usb_preamble + line + "\n\n", encoding="utf-8")
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("measured removable-boot.py", result.stderr)

    def test_rejects_shell_changes_to_usb_launcher(self):
        for name, preamble, call in (
            ("command before exec", self.usb_preamble + ". ./other.sh\n", self.usb_call),
            ("command after exec", self.usb_preamble, self.usb_call + ". ./other.sh\n"),
            ("expanded PATH", self.usb_preamble.replace(":$PATH", ":$(./other.sh):$PATH"), self.usb_call),
            ("different shell", self.usb_preamble.replace("/bin/bash", "/bin/sh"), self.usb_call),
            ("literal arguments", self.usb_preamble, self.usb_call.replace('"$@"', "'$@'")),
            ("expanded python path", self.usb_preamble,
             self.usb_call.replace(self.python, "/nix/store/$PYTHON_HOME/bin/python3")),
        ):
            with self.subTest(change=name):
                self.wrapper.write_text(preamble + call + "\n", encoding="utf-8")
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("measured removable-boot.py", result.stderr)

    def test_rejects_ambiguous_or_conditional_limine_inputs(self):
        invoke = self.limine_call
        other = self.settings.with_name("other.json")
        other.write_bytes(b"x" * 65537)
        conditional = f"if false; then\n{invoke}fi\n"
        for body in (invoke + invoke, conditional, conditional + invoke.replace(str(self.settings), str(other)),
                     invoke.replace(str(self.settings), self.settings.name)):
            with self.subTest(body=body):
                self.limine.write_text(self.limine_preamble + body + "\n")
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("packaged Limine settings", result.stderr)

    def test_rejects_shell_changes_to_limine_launcher(self):
        expanded_settings = self.settings.with_name("$SETTINGS-limine-install.json")
        expanded_settings.write_bytes(b"x")
        for name, preamble, call in (
            ("different shell", self.limine_preamble.replace("/bin/bash", "/bin/sh"), self.limine_call),
            ("literal arguments", self.limine_preamble, self.limine_call.replace('"$@"', "'$@'")),
            ("expanded program path", self.limine_preamble,
             self.limine_call.replace(self.limine_program, "/nix/store/$LIMINE_HOME/bin/limine-install")),
            ("expanded settings path", self.limine_preamble,
             self.limine_call.replace(str(self.settings), str(expanded_settings))),
        ):
            with self.subTest(change=name):
                self.limine.write_text(preamble + call + "\n")
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("packaged Limine settings", result.stderr)

    def test_requires_the_limine_configuration_used_by_the_installer(self):
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        for name, source in (("limine-install.sh", self.limine), ("limine-install.json", self.settings)):
            self.assertIn(f"system-kh-boot\t{source.stat().st_size}\tlimine/{name}\n", result.stdout)
        self.settings.unlink()
        self.assertNotEqual(self.run_check().returncode, 0)
        self.limine.write_text("true\n")
        self.assertNotEqual(self.run_check().returncode, 0)
