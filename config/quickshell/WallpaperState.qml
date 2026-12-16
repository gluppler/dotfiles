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
    Component.onCompleted: choice = storage.text().trim()
    readonly property string selected: keys.includes(choice) ? choice : personal.toString() ? "personal" : "title"

    function image(key) {
        if (!keys.includes(key) || key === "title") return title
        if (key === "personal") return personalVersion ? personal + "?v=" + personalVersion : personal
        return directory.toString() + key + ".jpg"
    }

    function apply(key) {
        if (!keys.includes(key) || !storage.saveChoice(key)) return false
        if (key === "personal") personalVersion++
        choice = key
        return true
    }
}
