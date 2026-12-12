import subprocess
import time
import wave
from pathlib import Path
from tempfile import TemporaryDirectory


def control(*args):
    return subprocess.run(
        ["playerctl", "--player=mpv", *args], check=True, capture_output=True, text=True, timeout=5
    ).stdout.strip()


def expect(player, status, track):
    deadline = time.monotonic() + 15
    observed = None
    while time.monotonic() < deadline:
        if player.poll() is not None:
            raise RuntimeError(f"mpv exited with status {player.returncode}")
        try:
            observed = (control("status"), control("metadata", "xesam:url"))
        except subprocess.CalledProcessError as exc:
            observed = exc.stderr
        if observed == (status, track.as_uri()):
            print(status, track.name, flush=True)
            return
        time.sleep(0.1)
    raise AssertionError(f"Expected {status} for {track.name}, observed {observed}")


def check(folder):
    first, second = folder / "a.wav", folder / "b.wav"
    for track in (first, second):
        with wave.open(str(track), "wb") as audio:
            audio.setparams((1, 1, 8000, 0, "NONE", "not compressed"))
            audio.writeframes(b"\x80" * 8000 * 60)
    with subprocess.Popen(["mpv", "--no-video", "--ao=null", "--pause", first, second],
                          stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL) as player:
        try:
            expect(player, "Paused", first)
            control("play-pause")
            expect(player, "Playing", first)
            control("next")
            expect(player, "Playing", second)
            control("previous")
            expect(player, "Playing", first)
            control("play-pause")
            expect(player, "Paused", first)
        finally:
            player.terminate()
            try:
                player.wait(timeout=5)
            except subprocess.TimeoutExpired:
                player.kill()


if __name__ == "__main__":
    with TemporaryDirectory() as workspace:
        check(Path(workspace).resolve())
