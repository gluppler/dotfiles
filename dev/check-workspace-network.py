from pathlib import Path
import os
import select
import subprocess
import sys

if sys.platform != "linux":
    raise SystemExit("This check requires Linux and a disposable network namespace")
if os.readlink("/proc/self/ns/net") == os.readlink("/proc/1/ns/net"):
    raise SystemExit("Run in a disposable network namespace: sudo unshare --net -- python3 -B check-workspace-network.py <helper>")
if sys.flags.optimize or not os.environ.get("SUDO_UID"):
    raise SystemExit("Run with sudo and Python assertions enabled")
links = Path("/proc/net/dev").read_text().splitlines()[2:]
if [row.split(":")[0].strip() for row in links] != ["lo"]:
    raise SystemExit("Expected a fresh network namespace with only loopback")
binary = Path(sys.argv[1]).resolve(strict=True)


def ip(*args):
    subprocess.run(["ip", *args], check=True, timeout=3)


def expect(status, interface=""):
    ready, _, _ = select.select([watcher.stdout], [], [], 3)
    actual = watcher.stdout.readline().rstrip(b"\n").decode("ascii") if ready else "<timeout>"
    expected = f"{status}\t{interface}"
    assert actual == expected, f"expected {expected!r}, got {actual!r}"


def expect_unchanged():
    ready, _, _ = select.select([watcher.stdout], [], [], .15)
    assert not ready, f"unexpected status {watcher.stdout.readline().strip()!r}"


ip("link", "set", "lo", "up")
uid = int(os.environ["SUDO_UID"])
with subprocess.Popen([str(binary)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                      bufsize=0, user=uid, group=int(os.environ["SUDO_GID"]), extra_groups=[]) as watcher:
    try:
        expect("disconnected")
        ip("-4", "route", "add", "default", "dev", "lo")
        expect_unchanged()
        ip("-4", "route", "del", "default", "dev", "lo")
        ip("-4", "route", "add", "unreachable", "default")
        ip("-6", "route", "add", "unreachable", "default")
        expect_unchanged()
        ip("-4", "route", "del", "unreachable", "default")
        ip("-6", "route", "del", "unreachable", "default")
        ip("link", "add", "rail0", "type", "dummy")
        ip("link", "set", "rail0", "up")
        ip("-4", "route", "add", "default", "dev", "rail0", "table", "120")
        ip("-4", "route", "add", "0.0.0.0/8", "dev", "rail0")
        expect_unchanged()
        ip("-6", "route", "add", "default", "dev", "rail0", "metric", "1024")
        expect("connected", "rail0")
        ip("-6", "route", "add", "blackhole", "default", "metric", "10")
        expect("disconnected")
        ip("-6", "route", "del", "blackhole", "default", "metric", "10")
        expect("connected", "rail0")
        ip("-4", "route", "add", "default", "dev", "rail0", "metric", "64")
        ip("-6", "route", "del", "default", "dev", "rail0", "metric", "1024")
        expect_unchanged()
        ip("link", "add", "rail1", "type", "dummy")
        ip("link", "set", "rail1", "up")
        ip("-4", "route", "add", "default", "dev", "rail1", "metric", "128")
        expect_unchanged()
        ip("-4", "route", "add", "default", "metric", "8",
           "nexthop", "dev", "rail0", "weight", "1", "nexthop", "dev", "rail1", "weight", "1")
        expect_unchanged()
        ip("-4", "route", "replace", "unreachable", "default", "metric", "8")
        expect("disconnected")
        ip("-4", "route", "del", "unreachable", "default", "metric", "8")
        expect("connected", "rail0")
        ip("link", "del", "rail0")
        expect("connected", "rail1")
        ip("link", "del", "rail1")
        expect("disconnected")
        watcher.stdin.close()
        assert watcher.wait(timeout=3) == 0
        print("IPv4, IPv6, rejects, loopback, tables, interface switching and shutdown passed")
    finally:
        watcher.terminate()
        watcher.wait(timeout=3)
