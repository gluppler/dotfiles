import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class KhNativeGreeterTests(unittest.TestCase):
    def test_native_greeter_wiring_and_greetd_ipc(self) -> None:
        gr_src = (ROOT / "pkgs/kh-native-shell/kh_greeter_main.c").read_text("utf-8")
        for token in (
            "GREETD_SOCK",
            "create_session",
            "post_auth_message_response",
            "start_session",
            "niri-session",
            "zwlr_layer_shell_v1",
            "kh_render_greeter",
        ):
            self.assertIn(token, gr_src)

        boot_nix = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        self.assertIn("services.greetd", boot_nix)
        self.assertIn("kh-greeter", boot_nix)


if __name__ == "__main__":
    unittest.main()
