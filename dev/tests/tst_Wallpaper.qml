import QtQuick
import QtTest

TestCase {
    id: test
    name: "Wallpaper"
    when: windowShown
    visible: true
    width: 960
    height: 540
    readonly property var designs: [
        {key: "classic", name: "Classic"}, {key: "remix", name: "ReMix"},
        {key: "dream-drop", name: "Dream Drop"}, {key: "sleep", name: "Sleep"},
        {key: "tres", name: "Tres"}, {key: "anniversary", name: "Anniversary"},
        {key: "elaborate", name: "Elaborate"}, {key: "melody", name: "Melody"}
    ]
    component ChoiceStore: QtObject {
        property string data: ""
        property bool writable: true
        function text() { return data }
        function saveChoice(key) {
            if (!writable) return false
            data = key
            return true
        }
    }
    readonly property QtObject storage: ChoiceStore {}
    readonly property QtObject lockStorage: ChoiceStore {}
    property var cues: []
    function play(cue) { cues.push(cue) }
    function hover() { play("menu-move") }

    Component {
        id: factory
        WallpaperState {
            storage: test.storage
            designs: test.designs
            title: "file:///art/title.jpg"
            directory: "file:///art/"
        }
    }

    Component {
        id: viewer
        WallpaperView {
            width: 480
            height: 270
            theme: ({})
            preview: true
            reducedMotion: true
            pixelRatio: 1
            gallery: WallpaperState {
                storage: test.storage
                designs: test.designs
                title: Qt.resolvedUrl("title.jpg")
                directory: Qt.resolvedUrl("wallpapers/")
                personal: ""
            }
        }
    }

    Component {
        id: chooser
        WallpaperPicker {
            width: test.width
            height: test.height
            pixelRatio: 1
            reducedMotion: true
            soundCue: test
            lockStorage: test.lockStorage
            theme: ({
                fontData: "Sans", textPrimary: "white", accentGold: "gold", accentMutedGold: "gold",
                workspaceGlassBorder: "blue", gaugeMpCobalt: "blue", accentInfo: "cyan",
                menuGlove: "", workspaceEmblem: "", surface0: "black",
                lockPreview: Qt.resolvedUrl("title.jpg")
            })
            gallery: WallpaperState {
                storage: test.storage
                designs: test.designs
                title: Qt.resolvedUrl("title.jpg")
                directory: Qt.resolvedUrl("wallpapers/")
                personal: ""
            }
        }
    }

    SignalSpy { id: completion; signalName: "finished" }

    function gallery(personal = "") {
        const value = createTemporaryObject(factory, test, {personal})
        verify(!!value)
        return value
    }

    function init() {
        storage.writable = true
        storage.data = ""
        lockStorage.writable = true
        lockStorage.data = ""
    }

    function test_stock_and_personal() {
        const state = gallery()
        compare(state.keys.length, 18)
        compare(state.selected, "title")
        compare(String(state.image("title")), "file:///art/title.jpg")
        compare(String(state.image("boxart")), "file:///art/boxart.jpg")
        compare(String(state.image("dream-drop-rando")), "file:///art/dream-drop-rando.jpg")
        const personal = gallery("file:///own.jpg")
        compare(personal.keys.length, 19)
        compare(personal.selected, "personal")
        compare(String(personal.image("personal")), "file:///own.jpg")
        verify(personal.apply("title"))
        compare(gallery("file:///own.jpg").selected, "title")
        verify(personal.apply("personal"))
        const first = String(personal.image("personal"))
        verify(personal.apply("personal"))
        verify(first !== String(personal.image("personal")))
        compare(gallery("file:///own.jpg").selected, "personal")
        compare(gallery().selected, "title")
    }

    function test_whitelist_and_persistence() {
        const state = gallery()
        const urls = new Set()
        for (const key of state.keys) {
            const url = String(state.image(key))
            verify(!urls.has(url))
            urls.add(url)
            verify(state.apply(key))
            compare(state.selected, key)
            compare(gallery().selected, key)
        }
        for (const bad of ["../somefile", "file:///untrusted", "constructor", "personal", ""]) {
            verify(!state.apply(bad))
            compare(String(state.image(bad)), String(state.title))
            storage.data = bad
            compare(gallery().selected, "title")
        }
    }

    Component {
        id: original
        Image { cache: false; visible: false }
    }

    function test_real_catalog_decodes() {
        const view = createTemporaryObject(viewer, test, {selection: "title"})
        verify(!!view)
        const image = createTemporaryObject(original, test)
        compare(view.gallery.keys.length, 18)
        for (const key of view.gallery.keys) {
            image.source = view.gallery.image(key)
            tryCompare(image, "status", Image.Ready)
            const size = image.sourceSize
            verify(size.width >= 3840 && size.height >= 2160, key + " " + size)
            compare(size.width * 3, size.height * 5)
            view.selection = key
            tryVerify(() => view.ready || view.unavailable)
            verify(view.ready, key)
        }
    }

    function test_retry_failed_image_after_switch() {
        const view = createTemporaryObject(viewer, test, {selection: "title"})
        verify(!!view)
        tryVerify(() => view.ready)
        view.failed = view.requested
        verify(view.unavailable)
        view.selection = "boxart"
        tryVerify(() => view.ready)
        view.selection = "title"
        tryVerify(() => view.ready)
    }

    function test_independent_lock_wallpaper() {
        storage.data = "boxart"
        lockStorage.data = "tres-style"
        const picker = createTemporaryObject(chooser, test)
        verify(!!picker)
        picker.forceActiveFocus()
        completion.target = picker
        completion.clear()
        compare(picker.key, "boxart")
        keyClick(Qt.Key_Right)
        keyClick(Qt.Key_T)
        compare(picker.key, "tres-style")
        compare(picker.control, 2)
        compare(picker.count, 18)
        keyClick(Qt.Key_End)
        compare(picker.key, "melody-rando")
        keyClick(Qt.Key_Escape)
        compare(completion.signalArguments[0][0], false)
        compare(storage.data, "boxart")
        compare(lockStorage.data, "tres-style")
        completion.clear()
        keyClick(Qt.Key_Home)
        tryVerify(() => picker.canApply)
        lockStorage.writable = false
        keyClick(Qt.Key_Return)
        verify(picker.saveFailed)
        keyClick(Qt.Key_T)
        verify(!picker.saveFailed)
        compare(picker.key, "boxart")
        keyClick(Qt.Key_Tab)
        keyClick(Qt.Key_Tab)
        keyClick(Qt.Key_Tab)
        keyClick(Qt.Key_Return)
        compare(picker.key, "tres-style")
        keyClick(Qt.Key_Left)
        tryVerify(() => picker.canApply)
        lockStorage.writable = true
        keyClick(Qt.Key_Return)
        compare(lockStorage.data, picker.key)
        compare(storage.data, "boxart")
        compare(completion.signalArguments[0][0], true)
    }

    function test_target_pointer_and_personal_isolation() {
        failOnWarning(/.*/)
        lockStorage.data = "personal"
        const picker = createTemporaryObject(chooser, test)
        verify(!!picker)
        picker.gallery.personal = Qt.resolvedUrl("wallpapers/boxart.jpg")
        picker.forceActiveFocus()
        keyClick(Qt.Key_End)
        compare(picker.key, "personal")
        const preview = findChild(picker, "lockPreview")
        compare(String(preview.source), "")
        const button = findChild(picker, "target-lock")
        verify(!!button)
        mouseClick(button)
        compare(picker.key, "title")
        compare(String(preview.source), String(picker.theme.lockPreview))
        compare(picker.count, 18)
        compare(picker.control, 2)
        keyClick(Qt.Key_End)
        compare(picker.key, "melody-rando")
        mouseClick(button)
        compare(picker.key, "melody-rando")
        tryVerify(() => picker.canApply)
        keyClick(Qt.Key_Return)
        compare(lockStorage.data, "melody-rando")
        compare(storage.data, "")
        const again = createTemporaryObject(chooser, test)
        mouseClick(findChild(again, "target-lock"))
        compare(again.key, "melody-rando")
        mouseClick(findChild(again, "target-desktop"))
        compare(again.key, "title")
    }

    function test_preview_cancel_scroll_apply() {
        const picker = createTemporaryObject(chooser, test)
        verify(!!picker)
        picker.forceActiveFocus()
        completion.target = picker
        completion.clear()
        cues = []
        keyClick(Qt.Key_Left)
        compare(picker.index, 17)
        keyClick(Qt.Key_Right)
        compare(picker.index, 0)
        const wheel = findChild(picker, "wallpaperWheel")
        verify(!!(wheel.acceptedDevices & PointerDevice.TouchPad))
        verify(!!(wheel.acceptedDevices & PointerDevice.Mouse))
        wheel.scroll(-360, -45)
        compare(picker.index, 3)
        wheel.scroll(120 * 21, 315)
        compare(picker.index, 0)
        wheel.scroll(-40, 0)
        compare(picker.index, 0)
        wheel.scroll(-80, 0)
        compare(picker.index, 1)
        wheel.scroll(-8, -picker.unit * 3)
        compare(picker.index, 4)
        wheel.scroll(0, picker.unit * 2)
        compare(picker.index, 2)
        keyClick(Qt.Key_Escape)
        compare(completion.count, 1)
        compare(completion.signalArguments[0][0], false)
        compare(gallery().selected, "title")
        compare(cues.slice(0, -1), Array(7).fill("menu-move"))
        compare(cues[cues.length - 1], "button-pressed")
        keyClick(Qt.Key_Tab)
        compare(picker.control, 3)
        keyClick(Qt.Key_Backtab)
        compare(picker.control, 2)
        tryVerify(() => picker.canApply)
        storage.writable = false
        keyClick(Qt.Key_Return)
        verify(picker.saveFailed)
        compare(completion.count, 1)
        compare(picker.gallery.selected, "title")
        storage.writable = true
        keyClick(Qt.Key_Return)
        compare(completion.count, 2)
        compare(completion.signalArguments[1][0], true)
        compare(gallery().selected, "classic-style")
    }

    function test_new_personal_file_data() {
        return ["", "personal", "boxart", "unknown"].map(saved => ({tag: saved || "first", saved}))
    }

    function test_new_personal_file(row) {
        failOnWarning(/.*/)
        storage.data = row.saved
        const picker = createTemporaryObject(chooser, test)
        verify(!!picker)
        const state = picker.gallery
        const initial = row.saved === "boxart" ? "boxart" : "title"
        compare(state.selected, initial)
        const previous = state.image(initial)
        state.personal = Qt.resolvedUrl("wallpapers/boxart.jpg")
        compare(state.keys.length, 19)
        compare(state.selected, initial)
        picker.forceActiveFocus()
        keyClick(Qt.Key_End)
        compare(picker.key, "personal")
        tryVerify(() => picker.canApply)
        completion.target = picker
        completion.clear()
        keyClick(Qt.Key_Escape)
        compare(completion.signalArguments[0][0], false)
        compare(state.selected, initial)
        compare(state.image(state.selected), previous)
        compare(storage.data, row.saved)
        storage.writable = false
        keyClick(Qt.Key_Return)
        verify(picker.saveFailed)
        compare(state.selected, initial)
        compare(storage.data, row.saved)
        storage.writable = true
        keyClick(Qt.Key_Return)
        compare(state.selected, "personal")
        compare(storage.data, "personal")
        verify(String(state.image("personal")).startsWith(String(state.personal)))
    }

    function test_removed_file_does_not_replace_the_desktop_on_open() {
        failOnWarning(/.*/)
        const desktop = createTemporaryObject(viewer, test, {selection: "personal", preview: false})
        verify(!!desktop)
        const state = desktop.gallery
        state.personal = Qt.resolvedUrl("wallpapers/boxart.jpg")
        verify(state.apply("personal"))
        tryVerify(() => desktop.ready)
        const shown = desktop.requested
        state.personal = ""
        const picker = createTemporaryObject(chooser, test, {gallery: state})
        verify(!!picker)
        compare(picker.key, "title")
        compare(state.selected, "personal")
        compare(desktop.requested, shown)
        compare(storage.data, "personal")
        desktop.failed = shown
        verify(desktop.unavailable)
        state.personal = Qt.resolvedUrl("wallpapers/boxart.jpg")
        picker.forceActiveFocus()
        keyClick(Qt.Key_End)
        tryVerify(() => picker.canApply)
        verify(desktop.unavailable)
        keyClick(Qt.Key_Return)
        tryVerify(() => desktop.ready)
        verify(desktop.requested !== shown)
        picker.destroy()
        tryVerify(() => !Qt.isQtObject(picker))
    }
}
