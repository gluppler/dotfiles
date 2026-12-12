import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class KhNativeGreeterTests(unittest.TestCase):
    def test_native_greeter_greetd_ipc(self) -> None:
        gr_src = (ROOT / "dev/experiments/kh-native-shell/kh_greeter_main.c").read_text("utf-8")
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


if __name__ == "__main__":
    unittest.main()
