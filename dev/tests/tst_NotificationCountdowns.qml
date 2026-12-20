import QtQuick
import QtTest

Item {
    id: fixture
    width: 2560
    height: 1440
    property bool unlocked: true
    property var invoked: []
    property var spawned: []
    readonly property var colors: ({
        surface0: "black", surface1: "black", accentGold: "white",
        gaugeHpEmerald: "white", textHighlight: "white", accentInfo: "white",
        textPrimary: "white", textMuted: "white", fontUi: Qt.fontFamilies()[0],
        radius: 0, borderWidth: 0, accentMutedGold: "white", stateDanger: "red",
        gaugeMpCobalt: "blue", lightCanvas: "white", lightDescStrip: "white", lightWatermark: "white",
        lightSelectBarStart: "white", lightCursorGlow: "white", lightTextActive: "black", workspaceCardFill: "black",
        workspaceGlassTop: "black", workspaceGlassMiddle: "black", workspaceGlassBottom: "black",
        workspaceEmblem: ""
    })
    readonly property var server: Array.from(banners.objects).find(object => object.publish)

    ShellScreen { id: output }

    QtObject {
        id: adapter
        function spawnCommand(argv) {
            fixture.spawned.push(argv.join(" "))
        }
    }

    Notifications {
        id: banners
        palette: fixture.colors
        ready: fixture.unlocked
        rightInset: 0.1925
        screen: output
        viewportScale: 1
        reducedMotion: true
        menuOpen: false
    }

    SituationCommand {
        id: prompt
        palette: fixture.colors
        ready: banners.ready && !banners.menuOpen && !banners.open && (!banners.dnd || banners.critical)
        screen: output
        viewportScale: 1
        reducedMotion: true
        adapter: adapter
        banners: banners
    }

    Notification { id: earlier; summary: "Earlier" }
    Notification { id: latest; summary: "Latest" }
    Notification { id: alarm; summary: "Battery low"; urgency: 2 }

    TestCase {
        name: "NotificationCountdowns"
        when: windowShown

        function action(message, identifier) {
            return {
                identifier: identifier,
                invoke: () => fixture.invoked.push(message.summary + " " + identifier)
            }
        }

        function verifyCountdown(scope, durationMs) {
            const countdown = Array.from(scope.objects).find(object =>
                object.target === scope && object.property === "ttlLeft" && object.running)
            verify(countdown, "An active animation should drive ttlLeft")
            compare(countdown.duration, durationMs)
        }

        function init() {
            failOnWarning(/\.qml:\d+:/)
            fixture.invoked = []
            fixture.spawned = []
            for (const notification of [earlier, latest, alarm]) {
                notification.tracked = false
                notification.lastGeneration = false
                notification.isTransient = false
                notification.actions = [action(notification, "other"), action(notification, "default")]
            }
        }

        function cleanup() {
            prompt.dismiss()
            banners.clearBanner()
            banners.reducedMotion = true
            banners.open = false
            banners.dnd = false
            banners.menuOpen = false
            fixture.unlocked = true
            fixture.server.trackedNotifications.clear()
        }

        function test_reload_keeps_inbox_and_critical_action_without_replaying_routine_banners() {
            verify(fixture.server.keepOnReload)
            earlier.lastGeneration = true
            latest.lastGeneration = true
            alarm.lastGeneration = true
            latest.isTransient = true
            fixture.server.publish(earlier)
            verify(earlier.tracked && !banners.wanted)
            fixture.server.publish(latest)
            verify(!latest.tracked && !banners.wanted)
            banners.activeCriticalId = alarm.notificationId
            fixture.server.publish(alarm)
            verify(banners.critical && prompt.active)
            prompt.trigger()
            compare(fixture.invoked, ["Battery low default"])
            compare(banners.activeCriticalId, -1)
            fixture.server.trackedNotifications.clear()
            alarm.tracked = false
            fixture.server.publish(alarm)
            verify(!banners.wanted && !prompt.active)
            prompt.trigger()
            compare(fixture.invoked, ["Battery low default"])
            banners.open = true
            verify(banners.inbox.includes(alarm))
        }

        function test_replay_before_readiness_data() {
            return [{tag: "ordinary", dnd: false}, {tag: "quiet", dnd: true}]
        }

        function test_replay_before_readiness(row) {
            fixture.unlocked = false
            alarm.lastGeneration = true
            banners.activeCriticalId = alarm.notificationId
            banners.dnd = row.dnd
            fixture.server.publish(alarm)
            verify(alarm.tracked && !banners.wanted && !prompt.active)
            prompt.trigger()
            compare(fixture.invoked, [])
            fixture.unlocked = true
            verify(banners.wanted && prompt.active)
            prompt.trigger()
            prompt.trigger()
            compare(fixture.invoked, ["Battery low default"])
            verify(!banners.wanted && !prompt.active)
        }

        function test_dismissed_critical_stays_only_in_the_inbox_on_reload() {
            fixture.server.publish(alarm)
            verify(prompt.active)
            prompt.dismiss()
            compare(banners.activeCriticalId, -1)
            fixture.server.trackedNotifications.clear()
            alarm.lastGeneration = true
            alarm.tracked = false
            fixture.server.publish(alarm)
            verify(!banners.wanted && !prompt.active)
            banners.open = true
            verify(banners.inbox.includes(alarm))
        }

        function test_banner_restarts_and_expires_without_discarding_history() {
            fixture.server.publish(earlier)
            verify(prompt.active, "The first default action should be available")
            verifyCountdown(banners, 5000)
            tryVerify(() => banners.ttlLeft > 0 && banners.ttlLeft < 0.6)
            const previous = banners.ttlLeft

            fixture.server.publish(latest)
            tryVerify(() => banners.ttlLeft > previous, 1000, "The replacement must start a fresh countdown")
            compare(banners.current, latest)
            verify(prompt.active, "The replacement's default action should be available")
            tryVerify(() => banners.ttlLeft > 0 && banners.ttlLeft < 0.15, 7000)
            verify(prompt.active, "The replacement must stay actionable through its own countdown")
            tryCompare(banners, "ttlLeft", 0)

            prompt.trigger()
            compare(fixture.invoked, [], "An expired banner must not invoke its action")
            verify(!banners.wanted && !prompt.active, "The banner and action should both disappear at expiry")

            banners.open = true
            verify(banners.wanted, "Expiry should not disable opening the inbox")
            compare(banners.inbox, [latest, earlier], "The inbox should retain both messages, newest first")
            banners.move(1)
            compare(banners.current, earlier)
            prompt.trigger()
            compare(fixture.invoked, [], "Viewing the inbox must not invoke an expired banner")
        }

        function test_explicit_command_expires_without_spawning() {
            prompt.push("Expiring", "", ["fixture", "expired"])
            verify(prompt.active, "The explicit command should be available before expiry")
            verifyCountdown(prompt, 12000)
            tryVerify(() => prompt.ttlLeft > 0 && prompt.ttlLeft < 1)
            tryCompare(prompt, "ttlLeft", 0, 15000)

            prompt.trigger()
            compare(fixture.spawned, [], "An expired explicit command must not spawn")
            verify(!prompt.active, "The explicit prompt should disappear at expiry")
        }

        function test_explicit_command_takes_priority() {
            prompt.push("Priority", "", ["fixture", "priority"])
            fixture.server.publish(latest)
            prompt.trigger()
            compare(fixture.spawned, ["fixture priority"])
            compare(fixture.invoked, [])

            prompt.trigger()
            prompt.trigger()
            compare(fixture.spawned, ["fixture priority"])
            compare(fixture.invoked, ["Latest default"], "Only the default action should run, once")
        }

        function test_lock_menu_and_dnd_cancel_banner_actions() {
            for (const suppress of [
                value => { fixture.unlocked = !value },
                value => { banners.menuOpen = value },
                value => { banners.dnd = value }
            ]) {
                fixture.server.publish(latest)
                verify(prompt.active)
                suppress(true)
                prompt.trigger()
                suppress(false)
                prompt.trigger()
                compare(fixture.invoked, [], "Suppression must clear the old action even after it ends")
                verify(!banners.wanted && !prompt.active)
                fixture.server.trackedNotifications.clear()
            }
        }

        function test_critical_banner_waits_for_dismissal() {
            banners.dnd = true
            fixture.server.publish(alarm)
            verify(banners.wanted, "A critical notice should break through DND")
            compare(banners.ttlLeft, 1)
            fixture.server.publish(latest)
            compare(banners.current, alarm, "A routine notice must not replace the critical banner")
            wait(5200)
            verify(banners.wanted, "A critical banner must not time out")
            verify(prompt.active, "The critical notice's default action stays available")
            prompt.dismiss()
            verify(!banners.wanted && !prompt.active, "Super+Shift+R dismisses the critical banner")
            banners.open = true
            compare(banners.inbox, [latest, alarm], "Both notices stay in the inbox")
        }

        function test_critical_banner_without_an_action_still_dismisses() {
            fixture.server.publish(alarm)
            alarm.actions = []
            verify(banners.wanted && !prompt.active, "No action means no Situation Command")
            prompt.dismiss()
            verify(!banners.wanted, "Super+Shift+R must clear a critical banner that has no action")
        }

        function test_enabling_reduced_motion_settles_active_critical_banner() {
            banners.reducedMotion = false
            fixture.server.publish(alarm)
            const window = Array.from(banners.objects).find(object => object.contentItem)
            verify(window, "The notification window should exist")
            const pulse = findChild(window.contentItem, "criticalPulse")
            const crest = findChild(window.contentItem, "bannerCrest")
            verify(pulse && crest, "The critical pulse and banner crest should exist")
            tryVerify(() => pulse.opacity > 0 && Math.abs(crest.scale - 1) > 0.01, 1000,
                "The critical pulse and crest arrival should be in progress")

            banners.reducedMotion = true
            compare(pulse.opacity, 0, "The critical pulse should clear immediately")
            compare(crest.scale, 1, "The banner crest should settle immediately")
            verify(banners.wanted && banners.critical && prompt.active)
            compare(banners.current, alarm)
            compare(banners.ttlLeft, 1)
        }
    }
}
