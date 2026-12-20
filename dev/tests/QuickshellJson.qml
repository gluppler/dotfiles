import QtQuick
import Quickshell
import Quickshell.Io

ShellRoot {
    FileView {
        id: view
        path: Quickshell.env("JSON_TEST")
        adapter: JsonAdapter {
            id: data
            property list<int> values
            property list<string> labels
            property var details
        }
        onLoaded: Qt.callLater(() => {
            data.values.push(7)
            view.writeAdapter()
        })
        onSaved: Qt.quit()
    }
}
