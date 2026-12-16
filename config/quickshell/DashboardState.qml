import QtQml
import QtCore
import "." as UI

QtObject {
    id: root
    enum Section {
        Cpu = 1, Memory = 2, Gpu = 4, Network = 8, Power = 16,
        Gauges = 32, Media = 64, All = 127
    }
    required property string path
    readonly property Settings saved: Settings { location: "file://" + root.path.split("/").map(encodeURIComponent).join("/") }
    property int mask: UI.DashboardState.All
    property bool shown: true
    Component.onCompleted: {
        mask = saved.value("sections", mask)
        shown = String(saved.value("visible", true)) !== "false"
    }
    readonly property int selection: mask > 0 && mask <= UI.DashboardState.All ? mask : UI.DashboardState.All
    readonly property int active: shown ? selection : 0

    function show(next) {
        if (next) mask = next
        shown = !!next
        saved.setValue("sections", mask)
        saved.setValue("visible", shown)
        saved.sync()
    }

    function toggle() {
        show(shown ? 0 : selection)
    }

    function change(section) {
        show(active ^ section)
    }
}
