from pathlib import Path
import os
import select
import subprocess
import sys

if sys.platform != "linux" or sys.flags.optimize:
    raise SystemExit("This check requires Linux with Python assertions enabled")
if len(sys.argv) != 2 or not sys.argv[1]:
    raise SystemExit("Pass the path to workstation-network-status")
binary = Path(sys.argv[1]).resolve(strict=True)
command = [str(binary)]
credentials = {}
if os.geteuid() == 0:
    if os.readlink("/proc/self/ns/net") == os.readlink("/proc/1/ns/net"):
        raise SystemExit("Run with sudo unshare --net in a disposable network namespace")
    uid = int(os.environ.get("SUDO_UID", "0"))
    if uid <= 0 or not os.environ.get("SUDO_GID"):
        raise SystemExit("Run from an unprivileged account")
    credentials = dict(user=uid, group=int(os.environ["SUDO_GID"]), extra_groups=[])
else:
    original = os.readlink("/proc/self/ns/net")
    try:
        os.unshare(os.CLONE_NEWNET)
    except (AttributeError, OSError) as error:
        raise SystemExit(f"{error}. Use unshare --user --map-current-user --keep-caps with Python 3.12 or later")
    if original == os.readlink("/proc/self/ns/net"):
        raise SystemExit("Network namespace did not change")
    command = ["setpriv", "--no-new-privs", "--bounding-set=-all", "--inh-caps=-all",
               "--ambient-caps=-all", "--", str(binary)]
links = Path("/proc/net/dev").read_text().splitlines()[2:]
if [row.split(":")[0].strip() for row in links] != ["lo"]:
    raise SystemExit("Expected a fresh network namespace with only loopback")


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
with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                      bufsize=0, **credentials) as watcher:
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
