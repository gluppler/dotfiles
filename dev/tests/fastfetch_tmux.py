import contextlib
import errno
import fcntl
import os
import pty
import re
import select
import shutil
import signal
import struct
import subprocess
import sys
import tempfile
import termios
import time
from pathlib import Path


SIXEL = re.compile(rb"\x1bP[0-9;]*q[^\x1b]+\x1b\\")
SYNC_START = b"\x1b[?2026h"
SYNC_END = b"\x1b[?2026l"
PROMPT = "fixture[0]>"
PROMPT_STATUS = re.compile(r"fixture\[([0-9]+)\]>")
CHAFA_GLYPH = re.compile(r"[\u2500-\u259f\u2800-\u28ff\U0001fb00-\U0001fbff]")
REPLIES = {
    b"\x1b[c": b"\x1b[?62;4c",
    b"\x1b[?2026$p": b"\x1b[?2026;2$y",
}


def wait_for(description, probe, pump):
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        result = probe()
        if result:
            return result
        pump(0.05)
    raise AssertionError(f"Timed out waiting for {description}")


class Client:
    def __init__(self, master, cell, term):
        self.term = term
        self.master = master
        self.cell = cell
        self.output = b""

    def resize(self, columns, rows):
        width, height = self.cell
        size = struct.pack("HHHH", rows, columns, columns * width, rows * height)
        fcntl.ioctl(self.master, termios.TIOCSWINSZ, size)

    def pump(self, timeout):
        if not select.select([self.master], [], [], timeout)[0]:
            return
        try:
            data = os.read(self.master, 65536)
        except OSError as error:
            if error.errno == errno.EIO:
                raise AssertionError("The tmux client closed its terminal") from error
            raise
        if not data:
            raise AssertionError("The tmux client closed its terminal")
        for query, reply in REPLIES.items():
            prefix = self.output[-(len(query) - 1):]
            if query in prefix + data:
                if self.term == "vt100" and query == b"\x1b[c":
                    reply = b"\x1b[?62c"
                os.write(self.master, reply)
        self.output += data

    def drain(self):
        wait_for("queued output", lambda: not select.select([self.master], [], [], 0)[0], self.pump)

    def redraw(self, marker, offset=0, *, also=b""):
        def snapshot():
            output = self.output[offset:]
            frames = output.split(SYNC_START)[1:]
            for frame in frames:
                data, end, _ = frame.partition(SYNC_END)
                if end and marker in data and also in data:
                    return data
            return None

        return wait_for(f"tmux redraw of {marker!r} and {also!r}", snapshot, self.pump)


class Fixture:
    def __init__(self, root, config):
        self.env = {
            key: os.environ[key]
            for key in ("PATH", "TERMINFO", "TERMINFO_DIRS")
            if key in os.environ
        }
        self.env.update(
            HOME=str(root), XDG_CONFIG_HOME=str(config), TERM="foot",
            SHELL=shutil.which("bash"), PS1="fixture[$?]> ",
            HISTFILE=os.devnull, BASH_SILENCE_DEPRECATION_WARNING="1",
            LC_ALL="C.UTF-8" if sys.platform == "linux" else "en_US.UTF-8",
        )
        if sys.platform == "darwin":
            self.env["PROMPT_COMMAND"] = "set +m"
        self.command = ["tmux", "-u", "-S", str(root / "s"), "-f", str(config / "tmux/tmux.conf")]

    def tmux(self, *args, check=True):
        return subprocess.run(
            [*self.command, *args], env=self.env, capture_output=True, check=check, timeout=10,
        ).stdout.decode("utf-8").rstrip("\n")

    def new_session(self, session):
        self.tmux(
            "new-session", "-dx", "100", "-y", "30", "-s", session, "-c", self.env["HOME"],
            self.env["SHELL"], "--noprofile", "--norc", "-i",
        )

    @contextlib.contextmanager
    def attach(self, session, cell, term="foot", size=(100, 30)):
        master, slave = pty.openpty()
        client = Client(master, cell, term)
        try:
            client.resize(*size)
            with subprocess.Popen(
                [*self.command, "-T", "sync", "attach-session", "-t", session], env=dict(self.env, TERM=term),
                stdin=slave, stdout=slave, stderr=slave,
            ) as process:
                try:
                    yield client, os.ttyname(slave), process
                finally:
                    if process.poll() is None:
                        process.terminate()
                    try:
                        process.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        process.kill()
                        process.wait()
        finally:
            os.close(slave)
            os.close(master)

    def send(self, session, command):
        self.tmux("send-keys", "-lt", session, command)
        self.tmux("send-keys", "-t", session, "Enter")

    def pane(self, session):
        return self.tmux("capture-pane", "-pt", session).split("\n")

    def run_fastfetch(self, session, pump):
        wait_for(f"{session} shell prompt", lambda: self.pane(session)[0] == PROMPT, pump)
        self.send(session, "fastfetch")

        def finished():
            rows = self.pane(session)
            prompts = [match for row in rows[1:] if (match := PROMPT_STATUS.fullmatch(row))]
            return (rows, prompts[-1][1]) if prompts else None

        rows, status = wait_for(f"{session} fastfetch result", finished, pump)
        assert status == "0", f"{session} fastfetch exited with status {status}"
        assert rows[0] == f"{PROMPT} fastfetch", f"{session} fastfetch command row changed"
        title = re.fullmatch(r"( +)[^\s@]+@[^\s@]+", rows[1])
        assert title, f"{session} title placement: {rows[:3]!r}"
        return rows, len(title[1])


def run_image_lifecycle(fixture, client, terminal, process):
    session = "attached"
    marker = b"image-anchor"

    wait_for("restored 9×20 window cells", lambda: fixture.tmux(
        "display-message", "-pt", session, "#{window_cell_width}x#{window_cell_height}"
    ) == "9x20", client.pump)

    def resize(columns, rows, anchor=marker):
        client.resize(columns, rows)
        process.send_signal(signal.SIGWINCH)
        wait_for(
            f"{columns}×{rows} client",
            lambda: fixture.tmux("display-message", "-pt", session, "#{pane_width}x#{pane_height}")
            == f"{columns}x{rows - 1}",
            client.pump,
        )
        client.pump(0)
        start = len(client.output)
        fixture.tmux("refresh-client", "-t", terminal)
        return client.redraw(anchor, start)

    def check_image(frame, row):
        image = SIXEL.search(frame)
        assert image, f"SIXEL disappeared from row {row}"
        assert b'"1;1;96;96' in image.group(), "Reattached window retained stale cell dimensions"
        assert frame[:image.start()].endswith(f"\x1b[{row};70H".encode()), (
            f"SIXEL did not follow its text row to {row}"
        )
        assert fixture.pane(session)[row - 1] == marker.decode()

    start = len(client.output)
    pixels = "-".join(["!96~"] * 16)
    header = "x" * 95
    fixture.send(
        session,
        r"printf '\033[2J\033[H%s\033[4;1Himage-%s\033[4;70H"
        rf'''\033Pq"1;1;96;96#0;2;100;0;0{pixels}\033\\' {header} anchor''',
    )
    wait_for("positioned SIXEL", lambda: SIXEL.search(client.output, start), client.pump)
    frame = resize(80, 30)
    history = fixture.tmux("capture-pane", "-pS", "-", "-t", session)
    assert f"{header[:80]}\n{header[80:]}\n" in history, "Text above the image did not reflow"
    check_image(frame, 4)

    alternate = b"alt-screen"
    start = len(client.output)
    fixture.send(session, r"printf '\033[999H\033[?1049h\033[Halt-%s\033[5H' screen")
    assert not SIXEL.search(client.redraw(alternate, start)), "Main-screen SIXEL is visible on the alternate screen"
    assert not SIXEL.search(resize(80, 28, alternate)), "Main-screen SIXEL appeared during alternate-screen resize"

    start = len(client.output)
    fixture.send(session, r"printf '\033[?1049l'")
    check_image(client.redraw(marker, start), 2)

    partial = SIXEL.search(resize(80, 26, PROMPT.encode()))
    assert partial and b'"1;1;96;76' in partial.group(), "Visible part of the SIXEL was not cropped at row one"
    with fixture.attach(session, (12, 24), size=(80, 26)) as (larger, _, _):
        frame = larger.redraw(PROMPT.encode())
        image = SIXEL.search(frame)
        assert image and b'"1;1;96;72' in image.group(), "Partial SIXEL did not follow the 24-pixel row"
    wait_for("original client after larger detach", lambda: fixture.tmux(
        "display-message", "-pt", session, "#{session_attached}:#{window_cell_width}:#{window_cell_height}"
    ) == "1:9:20", client.pump)
    client.drain()
    assert not SIXEL.search(resize(80, 21, PROMPT.encode())), "History image leaked into the pane"
    assert marker.decode() not in fixture.pane(session)
    assert marker.decode() in fixture.tmux("capture-pane", "-pS", "-", "-t", session).splitlines()
    fixture.send(session, r"printf '\033[1;70HX\033[9;17r\033[1S\033[17H\n\033[r\033[999H'")
    wait_for("edit above restored text", lambda: fixture.pane(session)[0][69:70] == "X", client.pump)
    check_image(resize(80, 31), 2)

    assert not SIXEL.search(resize(77, 31)), "SIXEL remained after being clipped"
    assert not SIXEL.search(resize(100, 31)), "SIXEL reappeared after expanding"

    start = len(client.output)
    fixture.send(
        session,
        r"printf '\033[2J\033[H\033[4;1Himage-%s\033[4;70H"
        rf'''\033Pq"1;1;96;96#0;2;100;0;0{pixels}\033\\\033[10;1H' anchor; '''
        r"printf '%095d\r\n' {1..13}; printf 'body-%s\n' anchor",
    )
    body = b"body-anchor"
    wait_for("long lines below image", lambda: body.decode() in fixture.pane(session), client.pump)
    wait_for("image before width-only change", lambda: SIXEL.search(client.output, start), client.pump)
    assert not SIXEL.search(resize(80, 31, body))
    assert marker.decode() not in fixture.pane(session)
    assert marker.decode() in fixture.tmux("capture-pane", "-pS", "-", "-t", session).splitlines()
    check_image(resize(100, 31, body), 4)
    fixture.send(session, r"printf '\033[30;1H'; printf '\n%.0s' {1..10}")
    wait_for("emblem in scrollback", lambda: marker.decode() not in fixture.pane(session), client.pump)
    assert marker.decode() in fixture.tmux("capture-pane", "-pS", "-", "-t", session).splitlines()
    check_image(resize(100, 41, body), 4)

    partial = SIXEL.search(resize(100, 37, body))
    assert partial and b'"1;1;96;76' in partial.group()
    fixture.send(session, r"printf '\033[9;17r\033[1S\033[r\033[12Hedge-%s\033[999H' kept")
    wait_for("scroll below partial image", lambda: fixture.pane(session)[11].startswith("edge-kept"), client.pump)
    start = len(client.output)
    fixture.tmux("refresh-client", "-t", terminal)
    retained = SIXEL.search(client.redraw(body, start, also=b"edge-kept"))
    assert retained and b'"1;1;96;56' in retained.group(), "Region scroll erased the remaining visible rows"
    partial = SIXEL.search(resize(100, 36, body))
    assert partial and b'"1;1;96;36' in partial.group()
    fixture.tmux("clear-history", "-t", session)
    assert partial.group() in resize(100, 37, body), "Clearing history removed visible pixels"


def run_narrow_pane(fixture):
    session = "narrow"
    fixture.new_session(session)
    pane = fixture.tmux(
        "split-window", "-hdbP", "-l", "11", "-F", "#{pane_id}", "-t", session,
        fixture.env["SHELL"], "--noprofile", "--norc", "-i",
    )
    with fixture.attach(session, (9, 20)) as (client, _, _):
        wait_for("narrow pane", lambda: fixture.tmux(
            "display-message", "-pt", pane, "#{pane_width}:#{window_cell_width}:#{window_cell_height}"
        ) == "11:9:20", client.pump)
        pixels = "-".join(["!96~"] * 16)
        fixture.send(pane, rf'''printf '\033[2J\033[4;3H\033Pq"1;1;96;96#0;2;100;0;0{pixels}\033\\' ''')
        image = wait_for("inset SIXEL", lambda: SIXEL.search(client.output), client.pump)
        assert b'"1;1;81;96' in image.group(), "SIXEL crossed the pane separator"


def write_copy_image(fixture):
    pixels = b"-".join([b"!96~"] * 16)
    home = Path(fixture.env["HOME"])
    home.joinpath("paint").write_bytes(
        b'\x1b[2J\x1b[3J\x1b[5;20Hcopy-anchor\x1b[5;3H'
        + b'\x1bPq"1;1;96;96#0;2;100;0;0' + pixels
        + b'\x1b\\\x1b[11;20Hother-row\x1b[12;1H'
    )


def run_clear_below(fixture):
    session = "clearbelow"
    fixture.new_session(session)
    write_copy_image(fixture)
    with fixture.attach(session, (9, 20)) as (client, _, _):
        wait_for("clear shell", lambda: fixture.pane(session)[0] == PROMPT, client.pump)
        fixture.send(session, "cat paint")
        image = wait_for("clear image", lambda: SIXEL.search(client.output), client.pump).group()
        fixture.send(session, r"printf '\033[12;1H\033[J\033[12;1Hfresh-%s' done")
        wait_for("updated prompt", lambda: b"fresh-done" in client.output, client.pump)
        after = client.output.rsplit(image, 1)[-1]
        assert not re.search(rb"\x1b\[\d+S", after), "Region scroll can erase the image above the prompt"


def resized_copy(fixture, session, client, terminal, process, columns, rows):
    client.resize(columns, rows)
    process.send_signal(signal.SIGWINCH)
    wait_for(f"{columns}×{rows} client", lambda: fixture.tmux(
        "display-message", "-pt", session, "#{pane_width}x#{pane_height}"
    ) == f"{columns}x{rows - 1}", client.pump)
    client.drain()
    start = len(client.output)
    fixture.tmux("refresh-client", "-t", terminal)
    return client.redraw(b"other-row", start)


def run_copy_resize(fixture):
    session = "copyresize"
    fixture.new_session(session)
    write_copy_image(fixture)
    with fixture.attach(session, (9, 20)) as (client, terminal, process):
        wait_for("resize shell", lambda: fixture.pane(session)[0] == PROMPT, client.pump)
        fixture.send(session, "cat paint")
        image = wait_for("resize image", lambda: SIXEL.search(client.output), client.pump).group()
        fixture.tmux("copy-mode", "-t", session)
        for width in (98, 111, 100):
            frame = resized_copy(fixture, session, client, terminal, process, width, 30)
            assert b"copy-anchor" in frame and b"\x1b[5;3H" + image in frame, (
                "Intact copy rows must survive a width change"
            )
        resized = resized_copy(fixture, session, client, terminal, process, 100, 20)
        assert b"copy-anchor" not in resized and not SIXEL.search(resized), (
            "Copy mode must not show pixels from above the viewport"
        )
        start = len(client.output)
        fixture.tmux("send-keys", "-t", session, "-X", "history-top")
        top = client.redraw(b"copy-anchor", start)
        assert b"\x1b[5;3H" + image in top, "The image must follow its row back into view"


def run_divergent_copy(fixture, row, column, digits):
    session = f"reflow{row}"
    fixture.new_session(session)
    write_copy_image(fixture)
    with fixture.attach(session, (9, 20)) as (client, terminal, process):
        wait_for("reflow shell", lambda: fixture.pane(session)[0] == PROMPT, client.pump)
        fixture.send(session, f"cat paint; while [ ! -e {session} ]; do sleep .1; done; "
                     rf"printf '\033[{row};{column}H%0{digits}d\033[15;1H' 7")
        image = wait_for("reflow image", lambda: SIXEL.search(client.output), client.pump).group()
        fixture.tmux("copy-mode", "-t", session)
        Path(fixture.env["HOME"], session).touch()
        wait_for("wider live row", lambda: fixture.pane(session)[row - 1].endswith("0007"), client.pump)
        frame = resized_copy(fixture, session, client, terminal, process, 90, 30)
        assert b"copy-anchor" in frame and b"\x1b[5;3H" + image in frame, (
            "Live text must not reflow the image in a frozen copy"
        )
        fixture.tmux("send-keys", "-t", session, "-X", "cancel")
        client.drain()
        start = len(client.output)
        fixture.tmux("refresh-client", "-t", terminal)
        live = client.redraw(b"copy-anchor", start)
        if row == 1:
            assert fixture.pane(session)[0] == "00007", "Live row must wrap across the history boundary"
            assert b"\x1b[5;3H" + image in live, "Live reflow must survive copy mode"
        else:
            assert not SIXEL.search(live), "Rewrapping the live image row must discard its placement"


def run_frozen_copy(fixture):
    session = "frozen"
    write_copy_image(fixture)
    fixture.new_session(session)
    with fixture.attach(session, (9, 20)) as (client, terminal, process):
        wait_for("alternate shell", lambda: fixture.pane(session)[0] == PROMPT, client.pump)
        fixture.send(session, r"printf '\033[?1049h'; cat paint; "
                     r"while [ ! -e proceed ]; do sleep .1; done; printf '\033[999H\n\033[15H'; "
                     r"while [ ! -e erase ]; do sleep .1; done; printf '\033[2J\033[Hvacated-%s' screen")
        image = wait_for("alternate image", lambda: SIXEL.search(client.output), client.pump).group()
        fixture.tmux("copy-mode", "-t", session)
        Path(fixture.env["HOME"], "proceed").touch()
        wait_for("moved alternate grid", lambda: "copy-anchor" in "".join(fixture.pane(session)[3:4]),
                 client.pump)
        client.drain()
        start = len(client.output)
        fixture.tmux("refresh-client", "-t", terminal)
        frozen = client.redraw(b"copy-anchor", start)
        assert b"\x1b[5;3H" + image in frozen, "Live scrolling must not move a frozen image"
        after = resized_copy(fixture, session, client, terminal, process, 98, 30)
        assert b"copy-anchor" in after and b"\x1b[5;3H" + image in after
        Path(fixture.env["HOME"], "erase").touch()
        wait_for("cleared live image", lambda: fixture.pane(session)[0].startswith("vacated-screen"),
                 client.pump)
        evicted = resized_copy(fixture, session, client, terminal, process, 100, 30)
        assert b"copy-anchor" in evicted and not SIXEL.search(evicted), "Freed rasters must stay gone"
        fixture.tmux("send-keys", "-t", session, "-X", "cancel")
        wait_for("leaving copy", lambda: fixture.tmux(
            "display-message", "-pt", session, "#{pane_in_mode}") == "0", client.pump)


def run_copy_after_scroll(fixture, alternate):
    session = "scroll-alt" if alternate else "scroll-history"
    write_copy_image(fixture)
    fixture.new_session(session)
    trigger = Path(fixture.env["HOME"], session)
    enter = r"printf '\033[?1049h'; " if alternate else ""
    lines = 12 if alternate else int(fixture.tmux("display-message", "-pt", session, "#{history_limit}")) + 100
    with fixture.attach(session, (9, 20)) as (client, terminal, _):
        wait_for("scroll shell", lambda: fixture.pane(session)[0] == PROMPT, client.pump)
        fixture.send(session, enter + f"cat paint; while [ ! -e {session} ]; do sleep .1; done; "
                     + r"printf '\033[999H'; printf '\n%.0s' {1.." + str(lines) + r"}; printf 'rolled-%s\n' off")
        image = wait_for("scroll image", lambda: SIXEL.search(client.output), client.pump).group()
        fixture.tmux("copy-mode", "-t", session)
        trigger.touch()
        wait_for("live scroll", lambda: "rolled-off" in "".join(fixture.pane(session)), client.pump)
        client.drain()
        start = len(client.output)
        fixture.tmux("refresh-client", "-t", terminal)
        frozen = client.redraw(b"copy-anchor", start)
        assert b"\x1b[5;3H" + image in frozen, f"Live {session} erased a frozen image"
        fixture.tmux("send-keys", "-t", session, "-X", "cancel")
        client.drain()
        start = len(client.output)
        fixture.tmux("refresh-client", "-t", terminal)
        assert not SIXEL.search(client.redraw(b"rolled-off", start)), "Expired image reappeared in live pane"


def run_history_clear(fixture, action):
    session = "history" + action
    write_copy_image(fixture)
    fixture.new_session(session)
    with fixture.attach(session, (9, 20)) as (client, terminal, _):
        wait_for("history prompt", lambda: fixture.pane(session)[0] == PROMPT, client.pump)
        fixture.send(session, "cat paint")
        image = wait_for("original image", lambda: SIXEL.search(client.output), client.pump).group()
        fixture.send(session, r"printf '\033[999H'; printf '\n%.0s' {1..10}; printf '\033[19Hgone-%s' up")
        wait_for("scrolled marker", lambda: fixture.pane(session)[18].startswith("gone-up"), client.pump)
        if action == "command":
            fixture.tmux("clear-history", "-t", session)
        if action == "pull":
            fixture.tmux("resize-pane", "-t", session, "-T")
        else:
            clear = r"\033[3J" if action == "ansi" else ""
            fixture.send(session, f"printf '{clear}" +
                         r"\033[12Hnew-12\033[17Hnew-17\033[H\033[Jafter-%s' clear")
            wait_for("cleared display", lambda: fixture.pane(session)[0].startswith("after-clear"), client.pump)
        fixture.tmux("copy-mode", "-t", session)
        fixture.tmux("send-keys", "-t", session, "-X", "history-top")
        client.drain()
        start = len(client.output)
        fixture.tmux("refresh-client", "-t", terminal)
        cleared = action in ("command", "ansi")
        frame = client.redraw(b"gone-up", start, also=b"new-12" if cleared else b"copy-anchor")
        if cleared:
            assert b"copy-anchor" not in frame and not SIXEL.search(frame), f"Stale image after {action}"
        else:
            assert b"copy-anchor" in frame and b"\x1b[5;3H" + image in frame, f"Misplaced after {action}"
        fixture.tmux("send-keys", "-t", session, "-X", "cancel")


def check_emblem(cell, column, image):
    columns = (96 + cell[0] - 1) // cell[0]
    assert column == 4 + columns, f"{cell} title at column {column}, expected {4 + columns}"
    canvas = b'"1;1;96;108' if cell[1] == 24 else b'"1;1;96;96'
    assert canvas in image.group(), f"{cell} incorrect SIXEL canvas"
    return columns


def run_mixed_clients(fixture, cell, text_cell, size=(100, 30)):
    session = f"mixed-{cell[0]}-{text_cell[0]}"
    fixture.new_session(session)

    def geometry():
        return fixture.tmux("display-message", "-pt", session,
                            "#{client_termname}:#{pane_width}:#{pane_height}:"
                            "#{window_cell_width}:#{window_cell_height}")

    with fixture.attach(session, cell) as (graphics, _, _):
        foot = f"foot:100:29:{cell[0]}:{cell[1]}"
        wait_for("graphics client", lambda: geometry() == foot, graphics.pump)
        with fixture.attach(session, text_cell, "vt100", size) as (plain, tty, _):
            grid = f"vt100:{size[0]}:{size[1] - 1}:"
            wait_for("plain client grid", lambda: geometry().startswith(grid), plain.pump)
            _, column = fixture.run_fastfetch(session, graphics.pump)
            image = wait_for("graphics client SIXEL", lambda: SIXEL.search(graphics.output), graphics.pump)
            columns = check_emblem(cell, column, image)
            assert geometry() == f"{grid}{cell[0]}:{cell[1]}"
            fixture.tmux("refresh-client", "-t", tty)
            text = plain.redraw(b"SIXEL IMAGE"[:columns])
            assert not SIXEL.search(text), "Text-only client received raster data"
            if cell != text_cell:
                with fixture.attach(session, text_cell) as (other, _, _):
                    latest = f"foot:100:29:{text_cell[0]}:{text_cell[1]}"
                    wait_for("latest graphics client", lambda: geometry() == latest, other.pump)
        wait_for("original client grid", lambda: geometry() == foot, graphics.pump)


def run_copy_mode(fixture):
    session = "history"
    fixture.new_session(session)
    marker = b"copy-anchor"
    pixels = "-".join(["!96~"] * 16)
    with fixture.attach(session, (9, 20)) as (client, terminal, _):
        wait_for("history shell", lambda: fixture.pane(session)[0] == PROMPT, client.pump)
        fixture.send(
            session,
            r"printf '\033[2J\033[H\033[3;15Hcopy-%s\033[5;3H"
            rf'''\033Pq"1;1;96;96#0;2;100;0;0{pixels}\033\\\033[12H' anchor''',
        )
        image = wait_for("history image", lambda: SIXEL.search(client.output), client.pump).group()

        def verify(top):
            fixture.tmux("copy-mode", "-t", session)
            if top:
                fixture.tmux("send-keys", "-t", session, "-X", "history-top")
            assert fixture.tmux("display-message", "-pt", session, "#{pane_in_mode}") == "1"
            client.drain()
            offset = len(client.output)
            fixture.tmux("refresh-client", "-t", terminal)
            frame = client.redraw(marker, offset)
            assert image in frame, f"Copy mode lost the image (history top: {top})"
            fixture.tmux("send-keys", "-t", session, "-X", "cancel")

        verify(False)
        fixture.send(session, r"printf '\033[999H'; printf '\n%.0s' {1..10}")
        wait_for("history scroll", lambda: marker.decode() not in fixture.pane(session), client.pump)
        verify(True)


def run_client_crop(fixture, cell, expected):
    session = "crop" + str(cell[0])
    fixture.new_session(session)
    marker = b"crop-anchor"
    with fixture.attach(session, (9, 20)) as (client, _, _):
        wait_for("initial 9×20 client", lambda: fixture.tmux(
            "display-message", "-pt", session, "#{window_cell_width}x#{window_cell_height}"
        ) == "9x20", client.pump)
        pixels = "-".join(["!96~"] * 16)
        fixture.send(
            session,
            r"printf '\033[2J\033[H"
            rf'''\033Pq"1;1;96;96#0;2;100;0;0{pixels}\033\\\033[20;1Hcrop-%s\033[24H' anchor''',
        )
        wait_for("image on first row", lambda: SIXEL.search(client.output), client.pump)
    with fixture.attach(session, cell) as (client, terminal, _):
        for lines, dimensions in enumerate(expected):
            step = f"step-{lines}".encode() if lines else marker
            if lines:
                region = r"\033[9;17r\033[1S\033[r" if lines == 2 else ""
                fixture.send(session, rf"printf '\033[999H\n{region}\033[23Hstep-%s\033[24H' {lines}")
            wait_for("text anchor", lambda: marker.decode() in fixture.pane(session)[19 - lines:20 - lines],
                     client.pump)
            offset = len(client.output)
            fixture.tmux("refresh-client", "-t", terminal)
            image = SIXEL.search(client.redraw(marker, offset, also=step))
            if dimensions is None:
                assert not image, f"Offscreen SIXEL visible at {cell} after {lines} lines"
            else:
                size = f'"1;1;{dimensions}'.encode()
                assert image and size in image.group(), f"Expected {size!r} at {cell} after {lines} lines"
            if lines == 1 and cell == (14, 30):
                with fixture.attach(session, cell, "vt100") as (plain, _, _):
                    text = plain.redraw(marker, also=step)
                    assert b"SIXEL IMAGE" in text and b"SIXEL IMAGE (" not in text
                    assert not SIXEL.search(text)


def run_zoomed_pane(fixture):
    session = "zoomed"
    fixture.new_session(session)
    pane = fixture.tmux(
        "split-window", "-hdbP", "-l", "10", "-F", "#{pane_id}", "-t", session,
        fixture.env["SHELL"], "--noprofile", "--norc", "-i",
    )
    fixture.tmux("resize-pane", "-Z", "-t", pane)
    geometry = "#{window_zoomed_flag}:#{pane_width}x#{pane_height}:#{window_cell_width}x#{window_cell_height}"

    def ready(expected):
        return fixture.tmux("display-message", "-pt", session, geometry) == "1:" + expected

    def refresh(client, terminal, label):
        fixture.send(session, rf"printf '{label}-%s\n' complete")
        marker = f"{label}-complete".encode()
        wait_for("zoomed shell", lambda: marker in client.output, client.pump)
        start = len(client.output)
        fixture.tmux("refresh-client", "-t", terminal)
        return client.redraw(marker, start)

    device = fixture.tmux("display-message", "-pt", pane, "#{pane_tty}")

    def settled(client, final, *allowed):
        with open(device, "rb", buffering=0) as tty:
            def check():
                actual = struct.unpack("HHHH", fcntl.ioctl(tty, termios.TIOCGWINSZ, bytes(8)))
                if allowed:
                    assert actual in (final, *allowed), f"Pane mixed grid and cell sizes {actual}"
                return actual == final

            wait_for(f"zoomed PTY {final}", check, lambda _: client.pump(0.002))

    with fixture.attach(session, (9, 20)) as (client, _, _):
        wait_for("zoomed pane", lambda: ready("100x29:9x20"), client.pump)
        settled(client, (29, 100, 900, 580))
        fixture.run_fastfetch(session, client.pump)
        image = wait_for("zoomed SIXEL", lambda: SIXEL.search(client.output), client.pump)
    with fixture.attach(session, (12, 24)) as (client, terminal, process):
        wait_for("reattached zoomed pane", lambda: ready("100x29:12x24"), client.pump)
        settled(client, (29, 100, 1200, 696))
        frame = refresh(client, terminal, "reattached")
        assert image.group() in frame, "Pixel-only resize lost the image in a zoomed pane"
        client.resize(96, 29)
        process.send_signal(signal.SIGWINCH)
        wait_for("resized zoomed pane", lambda: ready("96x28:12x24"), client.pump)
        frame = refresh(client, terminal, "resized")
        assert image.group() in frame, "Zoomed pane lost its emblem after resize"

        def request(columns, rows, cell):
            client.cell = cell
            client.resize(columns, rows)
            process.send_signal(signal.SIGWINCH)
            width, height = cell
            target = f"{columns}x{rows - 1}:{width}x{height}"
            wait_for(target, lambda: ready(target), client.pump)
            return rows - 1, columns, columns * width, (rows - 1) * height

        start = request(97, 28, (12, 24))
        settled(client, start)
        smaller = request(96, 26, (9, 20))
        settled(client, smaller, start)
        brief = request(97, 28, (9, 20))
        request(96, 26, (9, 20))
        settled(client, request(96, 26, (12, 24)), smaller, brief)


def run_case(fixture, cell):
    fixture.new_session("attached")
    assert fixture.tmux("show-options", "-Apv", "-t", "attached", "allow-passthrough") == "off"
    with fixture.attach("attached", cell) as (client, terminal, process):
        def ready(columns, rows):
            result = fixture.tmux(
                "display-message", "-p", "-c", terminal, "-t", "attached",
                "#{sixel_support}:#{client_width}:#{client_height}:#{client_cell_width}:"
                "#{client_cell_height}:#{window_cell_width}:#{window_cell_height}:"
                "#{pane_width}:#{pane_height}:#{client_termfeatures}",
                check=False,
            ).split(":")
            expected = (1, columns, rows, *cell, *cell, columns, rows - 1)
            return result[:-1] == list(map(str, expected)) and "sixel" in result[-1].split(",")

        wait_for(f"{cell} SIXEL client", lambda: ready(100, 30), client.pump)
        start = len(client.output)
        _, column = fixture.run_fastfetch("attached", client.pump)
        image = wait_for("native SIXEL", lambda: SIXEL.search(client.output, start), client.pump)
        check_emblem(cell, column, image)
        assert b"\x1bPtmux;" not in client.output[start:image.end()]

        fixture.new_session("detached")
        assert fixture.tmux("display-message", "-pt", "detached", "#{session_attached}") == "0"
        detached, title_column = fixture.run_fastfetch("detached", client.pump)
        assert any(CHAFA_GLYPH.search(line[:title_column]) for line in detached[1:10]), (
            f"{cell} detached fastfetch did not render the character emblem"
        )

        start = len(client.output)
        client.resize(98, 28)
        process.send_signal(signal.SIGWINCH)
        wait_for("resized client geometry", lambda: ready(98, 28), client.pump)
        redraw = client.redraw(PROMPT.encode(), start)
        assert SIXEL.search(redraw), f"{cell} SIXEL disappeared after a small resize"

    if cell == (12, 24):
        with fixture.attach("attached", (9, 20)) as (client, _, _):
            scaled = SIXEL.search(client.redraw(PROMPT.encode()))
            assert scaled and b'"1;1;72;81' in scaled.group(), "Smaller cells stretched the emblem"
    if cell == (9, 20):
        with fixture.attach("attached", (12, 24)) as (client, _, _):
            assert image.group() in client.redraw(PROMPT.encode()), "Larger cells stretched the image"
        for smaller, side in (((12, 18), 90), ((7, 18), 77)):
            with fixture.attach("attached", smaller) as (client, _, _):
                scaled = SIXEL.search(client.redraw(PROMPT.encode()))
                expected = f'"1;1;{side};{side}'.encode()
                assert scaled and expected in scaled.group(), f"Distorted raster at {smaller}"
        with fixture.attach("attached", cell, "vt100") as (client, _, _):
            redraw = client.redraw(PROMPT.encode())
            assert not SIXEL.search(redraw), "Unsupported terminal received a SIXEL"
            assert b"SIXEL IMAGE" in redraw and b"SIXEL IMAGE (" not in redraw, "Fallback crossed the text"

    with fixture.attach("attached", cell) as (client, _, _):
        assert SIXEL.search(client.redraw(PROMPT.encode())), f"{cell} SIXEL disappeared after reattaching"
        fixture.send("attached", r"printf '\033[2J\033[Hcleared\n'")
        wait_for("cleared pane", lambda: fixture.pane("attached")[0] == "cleared", client.pump)

    with fixture.attach("attached", cell) as (client, terminal, process):
        assert not SIXEL.search(client.redraw(b"cleared")), f"{cell} SIXEL reappeared after clearing"
        if cell == (9, 20):
            run_image_lifecycle(fixture, client, terminal, process)
    if cell == (9, 20):
        run_mixed_clients(fixture, (9, 20), (9, 20))
        run_mixed_clients(fixture, (11, 24), (7, 18))
        run_mixed_clients(fixture, (7, 18), (11, 24), (96, 28))
        for action in ("scroll", "command", "ansi", "pull"):
            run_history_clear(fixture, action)
        run_copy_mode(fixture)
        run_clear_below(fixture)
        run_copy_resize(fixture)
        run_frozen_copy(fixture)
        run_copy_after_scroll(fixture, True)
        run_copy_after_scroll(fixture, False)
        run_divergent_copy(fixture, 1, 1, 95)
        run_divergent_copy(fixture, 5, 40, 55)
        run_narrow_pane(fixture)
        run_zoomed_pane(fixture)
        run_client_crop(fixture, (14, 30), ("96;96", "96;66", "96;36", "96;6", None))
        run_client_crop(fixture, (7, 18), ("77;77", "77;59", "77;41", "77;23", "77;5", None))


def main():
    config = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ["XDG_CONFIG_HOME"]).resolve()
    for path in ("fastfetch/config.jsonc", "tmux/tmux.conf"):
        if not (config / path).is_file():
            raise SystemExit(f"XDG_CONFIG_HOME is missing {path}")
    for program in ("bash", "tmux", "fastfetch"):
        if not shutil.which(program):
            raise SystemExit(f"PATH is missing {program}")
    for cell in ((9, 20), (7, 18), (12, 24), (14, 30)):
        with tempfile.TemporaryDirectory(prefix="ff-tmux-") as root:
            fixture = Fixture(Path(root), config)
            try:
                run_case(fixture, cell)
            finally:
                fixture.tmux("kill-server", check=False)
        print(f"{cell[0]}×{cell[1]} cells passed")


if __name__ == "__main__":
    main()
