import re
from pathlib import Path

LANG_CALL = re.compile(r'Lang\.t\(("(?:[^"\\\n]|\\.)*"|\'(?:[^\'\\\n]|\\.)*\')\)')


def qml_source(path: Path) -> str:
    """Read a QML file as its Japanese design text, without the Lang.t() lookups."""
    return LANG_CALL.sub(r"\1", path.read_text("utf-8"))
