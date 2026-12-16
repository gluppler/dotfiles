import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


FIXTURES = {
    "PersistentProperties.qml": """import QtQml
QtObject {
    property string reloadableId
}
""",
    "Scope.qml": """import QtQml
QtObject {
    default property list<QtObject> objects
}
""",
    "Lang.qml": """pragma Singleton
import QtQml
QtObject {
    property string code: "en"
    function t(text) { return text }
}
""",
    "ShellScreen.qml": """import QtQml
QtObject {}
""",
    "PanelWindow.qml": """import QtQuick
Window {
    property int implicitWidth
    property int implicitHeight
    width: implicitWidth
    height: implicitHeight
}
""",
    "Notification.qml": """import QtQml
QtObject {
    property bool tracked: false
    property bool lastGeneration: false
    property int notificationId: 42
    property bool isTransient: false
    property int expireTimeout: 0
    property int urgency: 1
    property string appName: "Fixture"
    property string summary
    property string body: ""
    property var actions: []
    function expire() { tracked = false }
    function dismiss() { expire() }
}
""",
    "NotificationServer.qml": """import QtQml
import QtQml.Models
QtObject {
    property bool keepOnReload
    property bool actionsSupported
    property ListModel trackedNotifications: ListModel {
        readonly property var values: Array.from({length: count}, (_, i) => get(i).modelData)
    }
    signal notification(Notification message)
    function publish(message) {
        notification(message)
        if (message.tracked)
            trackedNotifications.append({modelData: message})
    }
}
""",
}


def adapt(source):
    source = re.sub(r"^import Quickshell(?:\.(?:Services\.Notifications|Wayland))?\n",
                    "", source, flags=re.MULTILINE)
    source = re.sub(r"\.transient\b", ".isTransient", source)
    source = re.sub(r"\bmessage\.id\b", "message.notificationId", source)
    source = source.replace("NotificationUrgency.Critical", "2").replace("NotificationUrgency.Low", "0")
    return re.sub(
        r"^        (?:screen: root\.screen|anchors \{[^\n]*\}|margins \{[^\n]*\}"
        r"|exclusionMode: ExclusionMode\.Ignore|mask: Region \{\}|WlrLayershell\.[^\n]*)\n",
        "", source, flags=re.MULTILINE,
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--runner", default="qmltestrunner")
    parser.add_argument("-I", "--import-path")
    args = parser.parse_args()
    env = dict(os.environ, QT_QPA_PLATFORM="offscreen", QT_QUICK_BACKEND="software",
               QML_DISABLE_DISK_CACHE="1")
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        for name, data in FIXTURES.items():
            (root / name).write_text(data, encoding="utf-8")
        for name in ("Notifications.qml", "SituationCommand.qml"):
            source = (args.source / name).read_text(encoding="utf-8")
            (root / name).write_text(adapt(source), encoding="utf-8")
        shutil.copyfile(Path(__file__).with_name("tst_NotificationCountdowns.qml"),
                        root / "tst_NotificationCountdowns.qml")
        (root / "qmldir").write_text("".join(
            f"{'singleton ' if qml.stem == 'Lang' else ''}{qml.stem} 1.0 {qml.name}\n"
            for qml in sorted(root.glob("*.qml"))), encoding="utf-8")
        command = [args.runner, "-input", temp]
        if args.import_path:
            command.extend(("-import", args.import_path))
        return subprocess.run(command, env=env, timeout=40).returncode


if __name__ == "__main__":
    raise SystemExit(main())
