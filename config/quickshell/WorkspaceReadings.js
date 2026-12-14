function traffic(text, device, now, previous) {
    const row = text.split("\n").find(line => line.trim().startsWith(device + ":"))
    if (!row || !device) return null
    const fields = row.slice(row.indexOf(":") + 1).trim().split(/\s+/)
    const rx = Number(fields[0])
    const tx = Number(fields[8])
    if (!Number.isSafeInteger(rx) || !Number.isSafeInteger(tx) || rx < 0 || tx < 0) return null
    const sample = { device, now, rx, tx, rxKiBps: -1, txKiBps: -1 }
    if (!previous || previous.device !== device || rx < previous.rx || tx < previous.tx) return sample
    const elapsed = now - previous.now
    if (elapsed <= 0 || elapsed > 5000) return sample
    const scale = 1000 / (1024 * elapsed)
    sample.rxKiBps = (rx - previous.rx) * scale
    sample.txKiBps = (tx - previous.tx) * scale
    return sample
}

function diskDue(now, lastUpdate) {
    return now < lastUpdate || now - lastUpdate >= 60000
}

function primaryCard(entries) {
    const card = entries.match(/^(card\d+)\/(?:gt\/gt0\/rps_act_freq_mhz|device\/tile0\/gt0\/freq0\/act_freq|device\/gpu_busy_percent)$/m)?.[1]
        ?? entries.match(/^card\d+$/m)?.[0]
    return card ? "/sys/class/drm/" + card : ""
}

function gpuName(info) {
    const driver = info.match(/^DRIVER=(.+)$/m)?.[1]
    if (driver === "i915" && /^PCI_ID=8086:9A49$/m.test(info)) return "Iris Xe"
    if (driver === "i915" || driver === "xe") return "Intel"
    if (driver === "amdgpu") return "AMD"
    if (driver === "nvidia") return "NVIDIA"
    if (driver === "virtio_gpu") return "Virtio"
    return driver || ""
}

function gpuTelemetry(card, info) {
    const driver = info.match(/^DRIVER=(.+)$/m)?.[1]
    if (!card) return { path: "", maxPath: "", unit: " MHz" }
    if (driver === "i915") return { path: card + "/gt/gt0/rps_act_freq_mhz", maxPath: card + "/gt/gt0/rps_RP0_freq_mhz", unit: " MHz" }
    if (driver === "xe") return { path: card + "/device/tile0/gt0/freq0/act_freq", maxPath: card + "/device/tile0/gt0/freq0/max_freq", unit: " MHz" }
    if (driver === "amdgpu") return { path: card + "/device/gpu_busy_percent", maxPath: "", unit: "%" }
    return { path: "", maxPath: "", unit: " MHz" }
}

function readClock(text) {
    const value = text.trim()
    return /^\d+$/.test(value) ? Number(value) : -1
}

function cpuName(info) {
    const name = info.match(/^model name\s*:\s*(.+)$/m)?.[1] ?? ""
    return name.replace(/^\d+\w* Gen /, "").replace(/\((?:R|TM)\)/gi, "")
        .replace(/\s+@.*$/, "").trim()
}
