import subprocess
import unittest
from pathlib import Path


class AudioSpectrumTests(unittest.TestCase):
    def test_player_state_output_frames_and_serialized_teardown(self):
        shell = Path(__file__).resolve().parents[2] / "config/quickshell"
        script = r"""
const assert = require("node:assert/strict")
const vm = require("node:vm")
const fs = require("node:fs")
const source = fs.readFileSync("AudioSpectrum.qml", "utf8")
const metricsSource = fs.readFileSync("WorkspaceMetrics.qml", "utf8")
const selectTarget = new Function("root", "UI", "Pipewire",
    metricsSource.match(/target: \{([\s\S]+?)\n        \}/)[1])
const parseFrame = vm.runInNewContext("(" + source.match(/function parseFrame[\s\S]+?\n    \}/)[0] + ")")
const media = 64
const ui = { DashboardState: { Media: media } }
const output = { ready: true, isSink: true, name: "test-output" }
const pipewire = { defaultAudioSink: output }
const metrics = { unlocked: true, sections: media, playingPlayer: {}, audio: {}, reducedMotion: false }

assert.equal(selectTarget(metrics, ui, pipewire), output)
for (const disabled of [
    { unlocked: false }, { sections: 0 }, { sections: 127 }, { playingPlayer: null },
    { audio: null }, { reducedMotion: true }
]) assert.equal(selectTarget({ ...metrics, ...disabled }, ui, pipewire), null)
for (const name of ["2nd_output", "5point1", "1.analog-stereo"]) {
    const sink = { ...output, name }
    assert.equal(selectTarget(metrics, ui, { defaultAudioSink: sink }), sink)
}
for (const defaultAudioSink of [
    null, { ...output, ready: false }, { ...output, isSink: false },
    { ...output, name: "" }, { ...output, name: "127" }, { ...output, name: "-1" },
    { ...output, name: "0x20" }, { ...output, name: "1e3" }
]) assert.equal(selectTarget(metrics, ui, { defaultAudioSink }), null)

const sample = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 99, 100]
assert.deepEqual(Array.from(parseFrame(sample.join(";") + ";\n")), sample)
assert.deepEqual(Array.from(parseFrame(sample.join(";"))), sample)
assert.deepEqual(Array.from(parseFrame("0;".repeat(16) + "\r\n")), Array(16).fill(0))
for (const corrupt of [
    "", ";", "nan", "1e2", "Infinity", "-1", "101", "0xF", "9.5"
]) assert.equal(parseFrame(sample.slice(0, 15).join(";") + ";" + corrupt + ";"), null)
assert.equal(parseFrame(sample.slice(1).join(";") + ";"), null)
assert.equal(parseFrame(sample.join(";") + ";1;"), null)
assert.equal(parseFrame(sample.join(";") + ";;"), null)

const deferred = new Set()
const starts = []
const stops = []
const playback = {
    capture: null,
    target: null,
    Qt: { callLater: callback => deferred.add(callback) },
    captureComponent: {
        createObject(parent, { sink, sinkName }) {
            assert.equal(parent.capture, null, "only one process can own capture")
            const capture = {
                sink,
                stopping: false,
                set running(value) {
                    assert.equal(value, false)
                    stops.push(sinkName)
                }
            }
            starts.push(sinkName)
            return capture
        }
    }
}
vm.createContext(playback)
vm.runInContext("root = this; " + source.match(/function startCapture[\s\S]+?\n    \}/)[0], playback)
const targetChanged = source.match(/onTargetChanged: \{([\s\S]+?)\n    \}/)[1]
const processStopped = source.match(/onRunningChanged: if \(!running\) \{([\s\S]+?)\n            \}/)[1]
const readHeights = source.match(/readonly property var heights: ([\s\S]+?)\n\n/)[1]
function changeTarget(target) {
    playback.target = target
    vm.runInContext(targetChanged, playback)
}
function flush() {
    const callbacks = [...deferred]
    deferred.clear()
    for (const callback of callbacks) callback()
}
function finish() {
    const stopped = playback.capture
    playback.stopping = stopped.stopping
    playback.destroy = () => assert.notEqual(playback.capture, stopped)
    vm.runInContext(processStopped, playback)
}
function visibleHeights() {
    return Array.from(vm.runInContext(readHeights, playback))
}

const first = { name: "first" }
const second = { name: "second" }
const replacement = { name: "first" }
changeTarget(first)
flush()
assert.deepEqual(starts, ["first"])
playback.capture.heights = sample
assert.deepEqual(visibleHeights(), sample)
changeTarget(null)
assert.deepEqual(visibleHeights(), [])
changeTarget(second)
changeTarget(replacement)
flush()
assert.deepEqual(stops, ["first"])
assert.deepEqual(starts, ["first"])
finish()
flush()
assert.deepEqual(starts, ["first", "first"])
finish()
flush()
assert.deepEqual(starts, ["first", "first"], "an unexpected exit must stay stopped")
changeTarget(null)
flush()
changeTarget(replacement)
flush()
assert.deepEqual(starts, ["first", "first", "first"])
changeTarget(null)
finish()
flush()
assert.equal(playback.capture, null)
assert.deepEqual(visibleHeights(), [])
"""
        subprocess.run(["node", "-e", script], cwd=shell, check=True)

    def test_passive_speaker_only_capture(self):
        root = Path(__file__).resolve().parents[2] / "config/quickshell"
        capture = (root / "AudioSpectrum.qml").read_text("utf-8")
        for prop in ("stream.capture.sink=true", "node.dont-fallback=true", "node.dont-move=true"):
            self.assertIn(prop, capture)
        self.assertIn("PIPEWIRE_NODE: sinkName", capture)
        config = (root / "spectrum.conf").read_text("utf-8").splitlines()
        for line in ("bars = 16", "framerate = 15", "method = pipewire", "active = 0", "ascii_max_range = 100"):
            self.assertIn(line, config)
