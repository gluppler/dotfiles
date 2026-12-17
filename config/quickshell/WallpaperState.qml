import QtQml

QtObject {
    required property QtObject storage
    required property url title
    required property url directory
    required property url personal
    required property var designs
    readonly property var labels: {
        const result = {title: "", boxart: ""}
        for (const design of designs) {
            result[design.key + "-style"] = design.name
            result[design.key + "-rando"] = design.name
        }
        if (personal.toString()) result.personal = ""
        return result
    }
    readonly property var keys: Object.keys(labels)
    property string choice: ""
    property int personalVersion: 0
    property url appliedPersonal
    Component.onCompleted: {
        appliedPersonal = personal
        choice = storage.text().trim()
    }
    readonly property string selected: choice !== "personal" && keys.includes(choice) ? choice
        : appliedPersonal.toString() ? "personal" : "title"

    function image(key, preview = false) {
        if (key === "personal") {
            const source = preview ? personal : appliedPersonal
            return source.toString() ? source : title
        }
        if (!keys.includes(key) || key === "title") return title
        return directory.toString() + key + ".jpg"
    }

    function apply(key) {
        if (!keys.includes(key) || !storage.saveChoice(key)) return false
        if (key === "personal") {
            personalVersion++
            appliedPersonal = personal + "?v=" + personalVersion
        }
        choice = key
        return true
    }
}
