import argparse
from contextlib import contextmanager, suppress
import hashlib
import json
import os
from pathlib import Path
import platform
import select
import signal
import socket
import subprocess
import tempfile
import time


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def command(*argv, env=None):
    return subprocess.check_output(argv, env=env, text=True, timeout=15).strip()


def wait_for(get, message, seconds=20):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        value = get()
        if value:
            return value
        time.sleep(0.05)
    raise TimeoutError(message)


@contextmanager
def process(argv, env, log):
    with log.open("wb") as output:
        child = subprocess.Popen(argv, env=env, stdin=subprocess.DEVNULL, stdout=output,
                                 stderr=subprocess.STDOUT, cwd=log.parent, start_new_session=True)
        try:
            yield child
        finally:
            with suppress(ProcessLookupError):
                os.killpg(child.pid, signal.SIGTERM)
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                with suppress(ProcessLookupError):
                    os.killpg(child.pid, signal.SIGKILL)
                child.wait(timeout=5)


def socket_for(child, runtime, pattern):
    def find():
        require(child.poll() is None, f"{child.args[0]} exited before creating its socket")
        return next((path for path in runtime.glob(pattern) if path.is_socket()), None)

    return wait_for(find, f"No {pattern} socket in the private runtime directory")


class Events:
    def __init__(self, stream):
        self.stream = stream
        self.buffer = b""
        stream.sendall(b'"EventStream"\n')
        require(self.read(time.monotonic() + 8) == {"Ok": "Handled"}, "IPC handshake failed")

    def read(self, deadline):
        while b"\n" not in self.buffer:
            remaining = deadline - time.monotonic()
            if remaining <= 0 or not select.select([self.stream], [], [], remaining)[0]:
                return None
            chunk = self.stream.recv(65536)
            require(chunk, "Niri IPC event stream disconnected")
            self.buffer += chunk
            require(len(self.buffer) <= 262144, "Oversized IPC event")
        line, _, self.buffer = self.buffer.partition(b"\n")
        return json.loads(line)

    def config(self, seconds=8):
        deadline = time.monotonic() + seconds
        while (event := self.read(deadline)) is not None:
            if "ConfigLoaded" in event:
                return event["ConfigLoaded"]["failed"]
        return None


def watcher_status(pid):
    for task in Path(f"/proc/{pid}/task").iterdir():
        try:
            if (task / "comm").read_text().strip() == "Filesystem Watc":
                return task / "status"
        except FileNotFoundError:
            continue
    return None


def voluntary_switches(status):
    fields = dict(line.split(":", 1) for line in status.read_text().splitlines() if ":" in line)
    return int(fields["voluntary_ctxt_switches"])


def check_watcher(niri, env, child, ipc, main, include):
    def msg(*argv):
        return command(niri, "msg", "--json", *argv, env=dict(env, NIRI_SOCKET=str(ipc)))

    def full_size():
        output = json.loads(msg("outputs")).get("winit")
        if output is None or output["current_mode"] is None:
            return False
        mode = output["modes"][output["current_mode"]]
        return (mode["width"], mode["height"]) == (2560, 1440)

    wait_for(full_size, "Private Niri did not reach 2560 × 1440")

    def names():
        return sorted(workspace["name"] for workspace in json.loads(msg("workspaces"))
                      if workspace["name"] is not None)

    with socket.socket(socket.AF_UNIX) as stream:
        stream.settimeout(8)
        stream.connect(str(ipc))
        events = Events(stream)

        def expect(case, expected, failed=False):
            observed = events.config()
            require(observed is failed, f"{case}: expected failed={failed}, got {observed}")
            wait_for(lambda: names() == sorted(expected), f"{case}: workspace state was not applied", 4)
            print(f"PASS {case}", flush=True)

        expect("initial config", ["initial"])
        status = wait_for(lambda: watcher_status(child.pid), "No watcher thread")
        require(events.config(0.5) is None, "Unexpected second startup reload")
        before = voluntary_switches(status)
        require(events.config(3) is None, "Config reloaded during idle")
        delta = voluntary_switches(status) - before
        require(delta == 0, f"Watcher made {delta} voluntary context switches in 3 idle seconds")
        print("PASS zero idle watcher switches", flush=True)

        previous = main.stat()
        replacement = main.with_suffix(".new")
        replacement.write_text(main.read_text().replace('"initial"', '"atomic"'))
        os.utime(replacement, ns=(previous.st_atime_ns, previous.st_mtime_ns))
        replacement.replace(main)
        current = main.stat()
        require(current.st_mtime_ns == previous.st_mtime_ns and current.st_ino != previous.st_ino,
                "Replacement must preserve mtime and change inode")
        expect("same-mtime atomic replacement", ["atomic"])

        with include.open("x") as config:
            config.write('workspace "created')
            config.flush()
            require(events.config(1) is None, "Reloaded an incomplete first write")
            config.write('"\n')
            config.flush()
            expect("new include flushed before close", ["atomic", "created"])
        require(events.config(0.5) is None, "Duplicate reload after closing a new include")

        include.chmod(0o000)
        expect("permission loss preserves applied config", ["atomic", "created"], failed=True)
        include.chmod(0o600)
        expect("permission restored without rewrite", ["atomic", "created"])

        os.truncate(include, 0)
        expect("truncate without a close event", ["atomic"])
        with include.open("w") as config:
            config.write('workspace "flushed"\n')
            config.flush()
            expect("flushed edit before close", ["atomic", "flushed"])
        require(events.config(0.5) is None, "Duplicate reload on clean close")

        msg("action", "load-config-file")
        expect("explicit reload with unchanged contents", ["atomic", "flushed"])


def run(niri, weston, work):
    runtime = work / "run"
    runtime.mkdir(mode=0o700)
    main = work / "niri.kdl"
    include = work / "optional.kdl"
    main.write_text('xwayland-satellite { off; }\nworkspace "initial"\n'
                    'include optional=true "optional.kdl"\n')
    env = {key: os.environ[key] for key in ("LIBGL_DRIVERS_PATH", "__EGL_VENDOR_LIBRARY_DIRS",
                                           "GBM_BACKENDS_PATH") if key in os.environ}
    env.update(HOME=str(work), PATH=str(work / "bin"), XDG_CONFIG_HOME=str(work / "config"),
               XDG_CACHE_HOME=str(work / "cache"), XDG_RUNTIME_DIR=str(runtime),
               XDG_DATA_HOME=str(work / "data"), XDG_STATE_HOME=str(work / "state"),
               DBUS_SESSION_BUS_ADDRESS=f"unix:path={runtime}/unused-bus",
               DBUS_SYSTEM_BUS_ADDRESS=f"unix:path={runtime}/unused-bus",
               LIBGL_ALWAYS_SOFTWARE="1", NIRI_DISABLE_SYSTEM_MANAGER_NOTIFY="1",
               NIRI_WORKSPACE_PROJECTION="0", RUST_LOG="warn,niri::utils::watcher=debug", NO_COLOR="1")
    weston_command = [weston, "--backend=headless", "--renderer=pixman", "--shell=kiosk-shell.so",
                      "--socket=watch-parent", "--idle-time=0", "--no-config", "--width=2560", "--height=1440"]
    try:
        with process(weston_command, env, work / "weston.log") as parent:
            socket_for(parent, runtime, "watch-parent")
            with process([niri, "--config", main], dict(env, WAYLAND_DISPLAY="watch-parent"),
                         work / "niri.log") as child:
                ipc = socket_for(child, runtime, f"niri.wayland-*.{child.pid}.sock")
                executable = Path(f"/proc/{child.pid}/exe").resolve(strict=True)
                with executable.open("rb") as binary:
                    digest = hashlib.file_digest(binary, "sha256").hexdigest()
                print(f"Niri executable {executable} sha256={digest}", flush=True)
                check_watcher(niri, env, child, ipc, main, include)
    except Exception:
        for log in work.glob("*.log"):
            print(f"=== {log.name} ===\n{log.read_text(errors='replace')[-8192:]}", flush=True)
        raise


def interrupted(_signal, _frame):
    raise KeyboardInterrupt


def main():
    parser = argparse.ArgumentParser(description="Check reload and idle behavior of prebuilt Niri on a private Wayland display")
    parser.add_argument("niri", type=Path)
    parser.add_argument("weston", type=Path)
    args = parser.parse_args()
    require(platform.system() == "Linux" and platform.machine() == "x86_64" and os.geteuid() != 0,
            "Run as the unprivileged user on x86-64 Linux")
    home = Path.home().resolve(strict=True)
    for directory in (home, *home.parents):
        require(command("findmnt", "-nT", str(directory), "-o", "FSTYPE") == "btrfs",
                f"Expected Btrfs at {directory} for the local watcher")
    binaries = [binary.resolve(strict=True) for binary in (args.niri, args.weston)]
    require(all(binary.is_file() and os.access(binary, os.X_OK) for binary in binaries),
            "Expected executable Niri and Weston paths")
    signal.signal(signal.SIGTERM, interrupted)
    with tempfile.TemporaryDirectory(prefix=".niri-watch-", dir=home) as directory:
        run(*binaries, Path(directory))


if __name__ == "__main__":
    main()
