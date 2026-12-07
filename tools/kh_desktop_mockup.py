#!/usr/bin/env python3
from __future__ import annotations

import json

DESK_CSS = """
.desk-page{max-width:1680px;margin:0 auto;padding:16px max(16px,2vw) 40px}
.stage{position:relative;container-type:inline-size;aspect-ratio:16/9;min-width:960px;overflow:hidden;
border-radius:10px;border:1px solid var(--border);isolation:isolate;font-family:var(--f-ui);
background:linear-gradient(180deg,#081329 0%,#0d2a52 44%,#1b4f7d 62%,#0c2440 63%,#08172d 100%)}
.stage *{box-sizing:border-box}
.sky{position:absolute;inset:0;z-index:0;overflow:hidden;pointer-events:none}
.sky::before{content:"";position:absolute;left:-10%;right:-10%;top:56%;height:14%;
background:radial-gradient(60% 100% at 50% 100%,#7fc4ff55,transparent 70%);filter:blur(1cqw)}
.sky::after{content:"";position:absolute;left:0;right:0;top:62.6%;height:.12cqw;background:linear-gradient(90deg,transparent,#a8dcff88,transparent)}
.mote{position:absolute;bottom:-2cqw;left:var(--x);width:var(--s);height:var(--s);border-radius:50%;
background:radial-gradient(circle at 35% 35%,#ffffffcc,#8fd0ff55 45%,transparent 70%);opacity:0;display:none}
.stage[data-profile="cinematic"] .mote{display:block;animation:rise var(--t) linear infinite;animation-delay:var(--d)}
.stage:not(.on) .mote,.stage[data-ambient="paused"] .mote{animation-play-state:paused}
@keyframes rise{0%{transform:translateY(0);opacity:0}10%{opacity:.8}100%{transform:translateY(-62cqw);opacity:0}}
.glass{background:linear-gradient(180deg,#9fd4ff24,#10182bd9 46%,#10182bf0);border:1px solid #76b5ed55;
box-shadow:inset 0 1px 0 #ffffff40,0 .6cqw 1.8cqw #02081499;backdrop-filter:blur(14px) saturate(1.2);-webkit-backdrop-filter:blur(14px)}
.stage[data-profile="lightweight"] .glass{backdrop-filter:none;-webkit-backdrop-filter:none;background:#10182bf2}
.bar{position:absolute;left:1.2cqw;right:1.2cqw;top:1cqw;height:3cqw;z-index:5;display:flex;align-items:center;
gap:1.2cqw;padding:0 1cqw;border-radius:1.6cqw;font-size:.82cqw;letter-spacing:.08em}
.bar svg{width:1.7cqw;height:1.9cqw;color:var(--accent-info);flex:none}
.worlds{position:relative;display:flex;margin:0;padding:0;list-style:none}
.worlds li{position:relative;z-index:1;padding:.4cqw .8cqw;font:400 .82cqw/1 var(--f-menu);color:var(--text-muted);transition:color var(--base)}
.worlds li.on{color:var(--surface0)}
.worlds-pill{position:absolute;z-index:0;top:0;bottom:0;left:0;border-radius:1cqw;
background:linear-gradient(180deg,#bfe6ff,#6ab0f3);transition:transform var(--slow) var(--ease),width var(--slow) var(--ease)}
.clock{margin:0 auto;font:400 1.15cqw/1 var(--f-data);letter-spacing:.12em;color:var(--text-highlight)}
.status{display:flex;gap:.2cqw;margin:0;padding:0;list-style:none}
.status li{padding:.35cqw .7cqw;border-left:1px solid #76b5ed33;color:var(--text-muted);font:500 .74cqw/1 var(--f-mono)}
.status b{color:var(--text-primary);font-weight:600}
.status .mode{color:var(--accent-gold);transition:color var(--base)}
.track{position:absolute;left:0;right:0;top:0;height:300%;z-index:2;transition:transform var(--slow) var(--ease)}
.travelling .track{filter:blur(.12cqw)}
.world{position:relative;height:33.333%;}
.world h3{position:absolute;left:2cqw;top:5cqw;margin:0;font:400 .8cqw var(--f-menu);letter-spacing:.2em;color:#ffffff55}
.cols{position:absolute;left:2cqw;top:5cqw;bottom:17.5cqw;display:flex;gap:1cqw;transition:transform var(--slow) var(--ease)}
.win{position:relative;flex:none;border-radius:.6cqw;overflow:hidden;border:1px solid #76b5ed40;
background:#0a1222f2;box-shadow:0 .8cqw 2cqw #00000066;transition:border-color var(--base),box-shadow var(--base),opacity var(--base),filter var(--base)}
.win.focus{border-color:var(--accent-gold);box-shadow:0 0 0 1px var(--accent-gold),0 .8cqw 2.4cqw #00000080}
.win header{display:flex;gap:.6cqw;padding:.5cqw .8cqw;font:500 .7cqw/1 var(--f-mono);color:var(--text-muted);border-bottom:1px solid #76b5ed22}
.win header b{color:var(--accent-gold);font-weight:600}
.win pre{margin:0;padding:.8cqw;font:.78cqw/1.55 var(--f-mono);color:#d9e2f2;white-space:pre}
.k{color:#76b5ed}.s{color:#9fe0a7}.c{color:#8f9bb8}.g{color:#f4cf70}
.win.spawn{animation:spawn var(--slow) var(--ease)}
.win.out{opacity:0;transform:scale(.96);transition:opacity var(--fast) ease-in,transform var(--fast) ease-in}
@keyframes spawn{from{clip-path:inset(0 100% 0 0);opacity:.2}to{clip-path:inset(0 0 0 0);opacity:1}}
.stage[data-form="focus"] .win:not(.focus){opacity:.35;filter:saturate(.4)}
.reticle{position:absolute;inset:0;z-index:6;pointer-events:none;opacity:0;transition:opacity var(--fast)}
.reticle.on{opacity:1}
.reticle i{position:absolute;left:0;top:0;width:2.2cqw;height:2.2cqw;border:.28cqw solid var(--accent-gold);
filter:drop-shadow(0 0 .4cqw #f4cf70aa);transition:transform var(--base) var(--ease)}
.reticle i:nth-child(1){border-right:0;border-bottom:0}.reticle i:nth-child(2){border-left:0;border-bottom:0}
.reticle i:nth-child(3){border-right:0;border-top:0}.reticle i:nth-child(4){border-left:0;border-top:0}
.reticle span{position:absolute;left:0;top:0;padding:.25cqw .6cqw;font:400 .7cqw var(--f-menu);letter-spacing:.14em;
background:var(--accent-gold);color:var(--surface0);border-radius:.3cqw;transition:transform var(--base) var(--ease)}
.toasts{position:absolute;right:1.2cqw;top:5cqw;z-index:7;display:grid;gap:.6cqw;width:22cqw}
.toast{position:relative;padding:.9cqw 1cqw;border-radius:.8cqw;font-size:.8cqw;animation:tin var(--base) var(--ease)}
.toast b{display:block;font:400 .86cqw var(--f-menu);letter-spacing:.08em;color:var(--text-highlight)}
.toast span{color:var(--text-muted)}
.toast::after{content:"";position:absolute;left:1cqw;right:1cqw;bottom:.35cqw;height:2px;background:var(--accent-info);
transform-origin:left;animation:ttl 6s linear forwards}
.toast.out{animation:tout var(--fast) ease-in forwards}
@keyframes tin{from{transform:translateX(110%);opacity:0}}
@keyframes tout{to{transform:translateX(110%);opacity:0}}
@keyframes ttl{to{transform:scaleX(0)}}
.cmd{position:absolute;left:3.6cqw;bottom:4.6cqw;z-index:8;width:19cqw;transition:transform var(--base) var(--ease),opacity var(--base)}
.cmd.closed{transform:translateX(-120%);opacity:0;transition-duration:var(--fast)}
.cmd-head{display:inline-block;padding:.35cqw 2.4cqw .35cqw .9cqw;font:400 1cqw/1 var(--f-menu);letter-spacing:.24em;
color:var(--text-highlight);background:linear-gradient(90deg,#1e3a6e,#0f1d38);clip-path:polygon(0 0,100% 0,88% 100%,0 100%)}
.cmd ol{position:relative;margin:.3cqw 0 0;padding:0;list-style:none}
.cmd li{position:relative;z-index:1;height:2.7cqw;margin-bottom:.35cqw;padding:0 1cqw 0 1.4cqw;display:flex;align-items:center;
justify-content:space-between;font:400 1.15cqw/1 var(--f-menu);letter-spacing:.12em;color:var(--text-primary);
background:linear-gradient(90deg,#0f1d38f0,#13264af0);border-top:1px solid #76b5ed44;clip-path:polygon(0 0,100% 0,94% 100%,0 100%)}
.cmd li small{font:500 .62cqw var(--f-mono);letter-spacing:0;color:var(--text-muted)}
.cmd li.on{color:#ffffff;background:transparent}
.cmd li.on small{color:#e6f3ff}
.cmd .sel{position:absolute;z-index:0;left:0;top:0;width:100%;height:2.7cqw;transition:transform var(--fast) var(--ease);
background:linear-gradient(90deg,#3b82f6,#76b5ed 70%,#bfe6ff);clip-path:polygon(0 0,100% 0,94% 100%,0 100%);box-shadow:inset 0 1px 0 #ffffff88}
.glove{position:absolute;z-index:9;width:3.2cqw;height:2.2cqw;left:-3cqw;top:0;transition:transform var(--fast) var(--ease);
filter:drop-shadow(0 .2cqw .3cqw #00000080)}
.glove{animation:khGloveBob 1.1s ease-in-out infinite}
.glove.tap{animation:tap var(--fast) ease-out}
@keyframes tap{50%{translate:.6cqw 0}}
.cmd .sub{position:absolute;left:19.6cqw;bottom:0;width:17cqw;opacity:0;transform:translateX(-1cqw);pointer-events:none;
transition:transform var(--fast) ease-in,opacity var(--fast)}
.sub.open{opacity:1;transform:none;transition-duration:var(--base);transition-timing-function:var(--ease)}
.situation{position:absolute;left:3.6cqw;bottom:13.6cqw;z-index:8;display:flex;align-items:center;gap:.8cqw;height:2.6cqw;
padding:0 1.2cqw 0 .8cqw;font:400 1cqw var(--f-menu);letter-spacing:.12em;color:var(--surface0);
background:linear-gradient(90deg,#f4cf70,#fff5cd);clip-path:polygon(0 0,100% 0,95% 100%,0 100%);
transform:translateX(calc(-100% - 4cqw));transition:transform var(--fast) ease-in}
.situation.on{transform:none;transition-duration:var(--base);transition-timing-function:var(--ease);animation:beckon 2.8s ease-in-out infinite}
.stage:has(.cmd:not(.closed)) .situation.on{transform:translateY(-5.4cqw)}
.situation svg{width:1.4cqw;height:1.4cqw}
.situation kbd{font-size:.6cqw}
@keyframes beckon{50%{filter:brightness(1.15) drop-shadow(0 0 .6cqw #f4cf70)}}
.strip{position:absolute;left:0;right:0;bottom:0;z-index:7;height:3.2cqw;display:flex;align-items:center;justify-content:center;
font:400 .95cqw var(--f-menu);letter-spacing:.08em;color:var(--text-primary);
background:linear-gradient(90deg,transparent,#0b1a36e6 20%,#0b1a36e6 80%,transparent)}
.strip span{transition:opacity var(--fast)}
.strip.swap span{opacity:0}
.hud{position:absolute;right:1.4cqw;bottom:3.8cqw;z-index:8;width:30cqw;transition:opacity var(--base),transform var(--base) var(--ease)}
.stage.zen .hud{opacity:0;transform:translateY(1cqw);transition-duration:var(--fast)}
.hud svg{display:block;width:100%;overflow:visible}
.hud .lbl{font:400 13px var(--f-data);letter-spacing:.12em;fill:var(--text-primary)}
.hud .num{font:600 13px var(--f-mono);fill:var(--text-highlight)}
.g-hp{transition:stroke-dasharray 200ms var(--ease)}
.g-trail{transition:stroke-dasharray 600ms var(--ease) 450ms}
.g-mp,.g-focus{transition:stroke-dasharray var(--slow) var(--ease)}
.low .g-hp{stroke:var(--state-danger);animation:low 2.6s ease-in-out infinite}
@keyframes low{50%{opacity:.55}}
.medal{transition:transform var(--base) var(--ease)}
.medal.flash{animation:flash 600ms var(--ease)}
@keyframes flash{30%{transform:scale(1.12)}}
.wash{position:absolute;inset:0;z-index:10;pointer-events:none;opacity:0;box-shadow:inset 0 0 6cqw var(--wash,#f4cf70)}
.wash.go{animation:wash 600ms var(--ease)}
@keyframes wash{30%{opacity:1}}
.ov{position:absolute;inset:0;z-index:12;display:grid;place-items:center;background:#040a18aa;opacity:0;pointer-events:none;
transition:opacity var(--fast) ease-in}
.ov.open{opacity:1;pointer-events:auto;transition-duration:var(--base)}
.ov>.panel{transform:translateY(1.2cqw) scale(.985);transition:transform var(--fast) ease-in}
.ov.open>.panel{transform:none;transition-duration:var(--base);transition-timing-function:var(--ease)}
.panel{border-radius:1.2cqw;padding:1.6cqw}
.panel h4{margin:0 0 1cqw;font:400 1.3cqw var(--f-menu);letter-spacing:.24em;color:var(--text-highlight)}
.maps{display:flex;gap:1.2cqw}
.map{width:12cqw;padding:1cqw;border-radius:.8cqw;border:1px solid #76b5ed44;background:#0f1d38cc;transition:transform var(--base) var(--ease),border-color var(--base)}
.map.on{transform:translateY(-.5cqw);border-color:var(--accent-gold);box-shadow:0 0 1.2cqw #f4cf7055}
.map b{display:block;font:400 1cqw var(--f-menu);letter-spacing:.1em}
.map small{color:var(--text-muted);font:.7cqw var(--f-mono)}
.map i{display:flex;gap:.3cqw;height:4cqw;margin:.6cqw 0}
.map i u{flex:var(--w,1);border-radius:.25cqw;background:#76b5ed44}
.forms{display:flex;gap:1.4cqw}
.form{width:11cqw;text-align:center;padding:1cqw .6cqw;border-radius:.8cqw;border:1px solid #76b5ed33;transition:transform var(--base) var(--ease),border-color var(--base)}
.form.on{transform:translateY(-.4cqw);border-color:var(--c)}
.form svg{width:5cqw;height:5cqw}
.form b{display:block;font:400 1cqw var(--f-menu);letter-spacing:.14em;color:var(--c)}
.form small{display:block;margin-top:.3cqw;color:var(--text-muted);font-size:.66cqw;line-height:1.35}
.pause{width:76cqw;min-height:18cqw;display:grid;grid-template-rows:auto 1fr;gap:1cqw}
.tabs{position:relative;display:flex;gap:.3cqw;border-bottom:1px solid #76b5ed33}
.tabs button{all:unset;cursor:pointer;padding:.7cqw 1.1cqw;font:400 .95cqw var(--f-menu);letter-spacing:.16em;color:var(--text-muted);transition:color var(--fast)}
.tabs button.on{color:var(--text-highlight)}
.tabs .ul{position:absolute;left:0;bottom:-1px;height:.22cqw;background:var(--accent-gold);transition:transform var(--base) var(--ease),width var(--base) var(--ease)}
.pbody{display:grid;grid-template-columns:18cqw 1fr 1.25fr;gap:1.4cqw;align-items:start}
.pbody>*{transition:opacity var(--fast),transform var(--fast) var(--ease)}
.pbody.swap>*{opacity:0;transform:translateY(.4cqw)}
.acts{position:relative;margin:0;padding:0;list-style:none}
.acts li{position:relative;z-index:1;height:2.4cqw;margin-bottom:.3cqw;padding-left:1.2cqw;display:flex;align-items:center;
font:400 1cqw var(--f-menu);letter-spacing:.1em;background:#0f1d38cc;border-top:1px solid #76b5ed33;clip-path:polygon(0 0,100% 0,94% 100%,0 100%)}
.acts .sel{position:absolute;z-index:0;left:0;top:0;width:100%;height:2.4cqw;transition:transform var(--fast) var(--ease);
background:linear-gradient(90deg,#3b82f6,#76b5ed 70%,#bfe6ff);clip-path:polygon(0 0,100% 0,94% 100%,0 100%)}
.desc h5{margin:0 0 .5cqw;font:400 1.1cqw var(--f-menu);letter-spacing:.1em;color:var(--text-highlight)}
.desc p{margin:0 0 .8cqw;font-size:.86cqw;color:var(--text-primary);line-height:1.5}
.desc code{display:block;padding:.6cqw .8cqw;border-radius:.4cqw;background:#050b18;font:.74cqw var(--f-mono);color:#9fe0a7}
.work{border-radius:.8cqw;border:1px solid #76b5ed33;background:#0a1222cc;padding:1.1cqw;font-size:.82cqw}
.row{display:grid;grid-template-columns:9cqw 1fr 3.4cqw;align-items:center;gap:.8cqw;margin-bottom:.7cqw}
.row .meter{height:.6cqw;border-radius:.3cqw;background:#ffffff14;overflow:hidden}
.row .meter i{display:block;height:100%;width:var(--v);background:linear-gradient(90deg,var(--gauge-mp-cobalt),var(--accent-info));transition:width var(--base) var(--ease)}
.row .on{color:var(--accent-gold)}
.confirm{margin-top:1cqw;padding:.7cqw;border-radius:.5cqw;border:1px solid var(--state-danger);color:#ffd9d9;opacity:0;transition:opacity var(--fast)}
.confirm.show{opacity:1}
.confirm i{display:block;height:2px;margin-top:.5cqw;background:var(--state-danger);transform-origin:left}
.confirm.show i{animation:ttl 3s linear forwards}
.legend{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px 24px;margin-top:18px;font-size:14px;color:var(--text-muted)}
.legend p{margin:0}
.sim{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.stage.rm *,.stage.rm *::before,.stage.rm *::after{transition-property:opacity,color,background-color,border-color,stroke!important;animation:none!important}
@media (prefers-reduced-motion: reduce){.mote{display:none!important}.situation.on{animation:none}}
"""

WORLDS = [
    ("01 Code", [("foot · tmux 0:nvim", "nvim", 46), ("yazi", "yazi", 26), ("librewolf", "web", 30)]),
    ("02 Web", [("librewolf · journal", "web", 62), ("foot", "sh", 34)]),
    ("03 Labs", [("qemu · vm-niri", "sh", 50), ("btop", "btop", 40)]),
    ("04 Docs", [("zathura", "doc", 58)]),
    ("05 Comms", [("foot · aerc", "sh", 48)]),
]

PANES = {
    "nvim": (
        '<span class="c">modules/home/quickshell/CommandMenu.qml</span>\n'
        '<span class="k">Item</span> {\n  <span class="k">property bool</span> open: <span class="g">false</span>\n'
        '  <span class="k">property bool</span> reducedMotion: Theme.reducedMotion\n'
        '  <span class="k">Behavior on</span> cursorY {\n    <span class="k">NumberAnimation</span> {\n'
        '      duration: reducedMotion ? <span class="g">0</span> : <span class="g">160</span>\n'
        '      easing.type: Easing.OutExpo\n    }\n  }\n}\n\n'
        '<span class="c">NORMAL  CommandMenu.qml  ln 7  WS 01</span>'
    ),
    "yazi": "  library/\n  modules/\n<span class=\"g\">› theme/</span>\n  tools/\n  flake.nix\n  flake.lock\n\n<span class=\"c\">4 dirs · 2 files</span>",
    "web": "<span class=\"g\">Journal</span>  Offline Portal · /library/index.html\n\n  Electronics guide\n  Wayland desktop notes\n  NixOS reference\n  Rust reference",
    "sh": "<span class=\"s\">❯</span> nix flake check\n<span class=\"c\">checking flake output 'nixosConfigurations'…</span>\n<span class=\"s\">❯</span> ",
    "btop": "cpu  <span class=\"g\">▁▂▁▁▃▁▁</span>  6%\nmem  <span class=\"k\">█████░░░░░</span> 5.6 / 24 GiB\nswap 0 B",
    "doc": "Wayland protocol\n\n  wlr-layer-shell-unstable-v1\n  xdg-shell\n  ext-session-lock-v1",
}

COMMANDS = {
    "Launch": [
        ("Terminal", "foot", "Open a foot terminal in the focused world.", "sh"),
        ("Files", "yazi", "Browse files with Yazi in a new column.", "yazi"),
        ("Browser", "librewolf", "Open LibreWolf on the offline start page.", "web"),
        ("Journal", "library", "Search the offline engineering library.", "web"),
    ],
    "Windows": [
        ("Lock-On", "Super+T", "Target the focused window for the next action.", ""),
        ("Next target", "Super+]", "Move the target to the next window.", ""),
        ("Close target", "Super+Q", "Close the targeted window.", ""),
    ],
    "Workspaces": [
        ("World Map", "Super+W", "See every world and travel to one.", ""),
        ("Next world", "Super+Down", "Travel to the world below.", ""),
    ],
    "System": [
        ("Pause Menu", "Super+Esc", "Audio, network, Bluetooth, display, save points and power.", ""),
        ("Drive Form", "Super+D", "Switch workflow mode: gaps, notifications and visual profile.", ""),
    ],
}

ROOT_DESC = {
    "Launch": "Start an application in the focused world.",
    "Windows": "Target, move and close windows.",
    "Workspaces": "Travel between worlds.",
    "System": "Session, devices and workflow modes.",
}

FORMS = [
    ("base", "Base", "#c9d2e3", "Default gaps, notifications on, Balanced profile."),
    ("engineering", "Engineering", "#f4cf70", "Tight gaps, build alerts first, Balanced profile."),
    ("research", "Research", "#76b5ed", "Wide columns for reading, Cinematic profile."),
    ("focus", "Focus", "#46d66d", "Dims other windows, Do Not Disturb, Lightweight profile."),
    ("presentation", "Presentation", "#fff5cd", "Hides the HUD, holds notifications, Lightweight profile."),
]

PAUSE = [
    ("Status", [
        ("Battery · HP", "Charge, power source and the low-battery Situation Command at 15%.", "upower -i /org/freedesktop/UPower/devices/battery_BAT0", "hp"),
        ("Memory · MP", "Available RAM and swap pressure, read from /proc/meminfo every 2 s while visible.", "btop", "mp"),
        ("CPU · Focus", "CPU and iGPU load. Opening btop shows per-process use.", "btop", "focus"),
    ]),
    ("Audio", [
        ("Output", "Choose where sound plays. h and l change the volume.", "wpctl set-default 52", "audio"),
        ("Event sounds", "Kingdom Hearts menu sounds on their own PipeWire stream. One key mutes them.", "wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle", "sounds"),
    ]),
    ("Network", [
        ("Wi-Fi", "Networks seen by iwd. Enter connects.", "iwctl station wlan0 connect home-5g", "wifi"),
        ("VPN", "Bring a configured WireGuard tunnel up or down.", "vpn-switch wg-home", "vpn"),
    ]),
    ("Bluetooth", [
        ("Devices", "Paired BlueZ devices. Enter connects or disconnects.", "bluetoothctl connect AA:BB:CC:DD:EE:01", "bt"),
    ]),
    ("Display", [
        ("Visual profile", "Lightweight drops blur and ambient motion. Cinematic adds light motes. Every profile keeps the same keys.", "kh-profile set balanced", "profile"),
        ("Reduced motion", "Stops travel and keeps colour and state changes.", "kh-profile reduced-motion on", "motion"),
    ]),
    ("Save Point", [
        ("Generations", "Compare the running NixOS generation with the previous one before you switch.", "nvd diff /run/booted-system /run/current-system", "gens"),
    ]),
    ("Power", [
        ("Lock", "Lock the session with swaylock.", "loginctl lock-session", "power"),
        ("Suspend", "Sleep to RAM. Press Enter twice.", "systemctl suspend", "power"),
        ("Power off", "Shut down. Press Enter twice.", "systemctl poweroff", "power"),
    ]),
]


def hud_svg(p: dict[str, str]) -> str:
    arc = "M 370 30 A 70 70 0 0 0 320.5 149.5 L 40 150"
    return (
        '<svg viewBox="0 0 460 200" role="img" aria-label="HP, MP and Focus gauges">'
        '<defs><radialGradient id="silver" cx="40%" cy="35%"><stop offset="0" stop-color="#ffffff"/>'
        '<stop offset=".55" stop-color="#c9d2e3"/><stop offset="1" stop-color="#6d7ea8"/></radialGradient></defs>'
        f'<path d="{arc}" fill="none" stroke="#ffffff1c" stroke-width="13" stroke-linecap="round" pathLength="100"/>'
        f'<path class="g-trail" d="{arc}" fill="none" stroke="{p["stateDanger"]}" stroke-width="13" stroke-linecap="round" pathLength="100" stroke-dasharray="72 100"/>'
        f'<path class="g-hp" d="{arc}" fill="none" stroke="{p["gaugeHpEmerald"]}" stroke-width="13" stroke-linecap="round" pathLength="100" stroke-dasharray="72 100"/>'
        '<path d="M 318 176 L 110 176" fill="none" stroke="#ffffff1c" stroke-width="8" stroke-linecap="round" pathLength="100"/>'
        f'<path class="g-mp" d="M 318 176 L 110 176" fill="none" stroke="{p["gaugeMpCobalt"]}" stroke-width="8" stroke-linecap="round" pathLength="100" stroke-dasharray="77 100"/>'
        '<g class="medal" style="transform-origin:370px 100px">'
        '<circle cx="370" cy="100" r="52" fill="url(#silver)"/><circle cx="370" cy="100" r="44" fill="#10182b"/>'
        f'<circle class="g-focus" cx="370" cy="100" r="58" fill="none" stroke="{p["accentGold"]}" stroke-width="4" pathLength="100" stroke-dasharray="6 100" transform="rotate(-90 370 100)"/>'
        '<text id="formName" x="370" y="96" text-anchor="middle" class="lbl" style="font-size:12px">BASE</text>'
        '<text x="370" y="114" text-anchor="middle" class="num" style="font-size:10px">DRIVE</text></g>'
        '<text x="40" y="132" class="lbl">HP</text><text id="hpNum" x="72" y="132" class="num">72% · battery</text>'
        '<text x="40" y="181" class="lbl">MP</text><text id="mpNum" x="72" y="181" class="num" style="font-size:11px">18.4 GiB free</text>'
        '<text x="300" y="22" text-anchor="end" class="lbl">FOCUS</text><text id="fcNum" x="306" y="22" class="num">6% cpu</text>'
        "</svg>"
    )


def world_html(index: int, name: str, wins: list[tuple[str, str, int]]) -> str:
    cols = []
    for j, (title, kind, width) in enumerate(wins):
        app, _, rest = title.partition(" · ")
        focus = " focus" if j == 0 else ""
        cols.append(
            f'<article class="win{focus}" style="width:{width}cqw" data-title="{title}">'
            f"<header><b>{app}</b><span>{rest}</span></header><pre>{PANES[kind]}</pre></article>"
        )
    return f'<section class="world" data-w="{index}" aria-label="World {name}"><div class="cols">{"".join(cols)}</div></section>'


DESK_JS = """
const D=__DATA__,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const st=$('#stage'),track=$('#track'),strip=$('#strip span'),glove=$('#cursor'),cmd=$('#cmd');
const state={mode:'desk',world:0,cmd:0,sub:-1,subIdx:0,target:null,tab:0,act:0,form:0,map:0,hp:72,mp:77,fc:6,confirm:-1,
reduced:matchMedia('(prefers-reduced-motion: reduce)').matches};
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
function say(t){strip.parentNode.classList.add('swap');setTimeout(()=>{strip.textContent=t;strip.parentNode.classList.remove('swap')},120)}
function clock(){const d=new Date();$('#clock').textContent=d.toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'})+'  '+d.toLocaleDateString([], {weekday:'short',day:'numeric',month:'short'})}
clock();setInterval(clock,15000);
const io=new IntersectionObserver(e=>st.classList.toggle('on',e[0].isIntersecting));io.observe(st);
document.addEventListener('visibilitychange',()=>st.classList.toggle('on',!document.hidden));
function worldsBar(){const li=$$('.worlds li');li.forEach((l,i)=>l.classList.toggle('on',i===state.world));
const a=li[state.world],pill=$('.worlds-pill');pill.style.width=a.offsetWidth+'px';pill.style.transform=`translateX(${a.offsetLeft}px)`}
function travel(i){if(i===state.world||i<0||i>=D.worlds.length)return;st.classList.add('travelling');state.world=i;$('#reticle').classList.remove('on');
track.style.transform=`translateY(${-i*33.333}%)`;worldsBar();say('Travelling to '+D.worlds[i]);
setTimeout(()=>{st.classList.remove('travelling');placeReticle()},420)}
function focusWin(){return $$('.world')[state.world].querySelector('.win.focus')}
function rel(el){const a=el.getBoundingClientRect(),b=st.getBoundingClientRect();return{x:a.left-b.left,y:a.top-b.top,w:a.width,h:a.height}}
function placeReticle(){const r=$('#reticle');if(state.target===null||state.targetWorld!==state.world){r.classList.remove('on');return}
const wins=$$('.world')[state.world].querySelectorAll('.win');state.target=Math.min(state.target,wins.length-1);
const el=wins[state.target],q=rel(el),c=r.querySelectorAll('i'),k=st.clientWidth/100*2.2;
const pts=[[q.x-6,q.y-6],[q.x+q.w-k+6,q.y-6],[q.x-6,q.y+q.h-k+6],[q.x+q.w-k+6,q.y+q.h-k+6]];
c.forEach((n,i)=>n.style.transform=`translate(${pts[i][0]}px,${pts[i][1]}px)`);
const tag=r.querySelector('span');tag.textContent='LOCK-ON · '+el.dataset.title;tag.style.transform=`translate(${q.x+q.w-tag.offsetWidth-k-6}px,${q.y+6}px)`;r.classList.add('on')}
function moveSel(list,sel,i){const li=list.querySelectorAll('li')[i];if(!li)return;sel.style.transform=`translateY(${li.offsetTop}px)`;
list.querySelectorAll('li').forEach((n,j)=>n.classList.toggle('on',j===i))}
function moveGlove(list,i){const li=list.querySelectorAll('li')[i],c=cmd.getBoundingClientRect(),a=li.getBoundingClientRect();
glove.style.transform=`translate(${a.left-c.left}px,${a.top-c.top+a.height*.1}px)`}
function renderCmd(){const root=$('#cmdList'),sub=$('#cmdSub');
moveSel(root,root.querySelector('.sel'),state.cmd);
if(state.sub>=0){moveSel(sub,sub.querySelector('.sel'),state.subIdx);moveGlove(sub,state.subIdx);
say(D.commands[D.order[state.sub]][state.subIdx][2]+'  ·  Enter')}else{moveGlove(root,state.cmd);say(D.rootDesc[D.order[state.cmd]]+'  ·  Enter opens')}}
function openSub(){state.sub=state.cmd;state.subIdx=0;const sub=$('#cmdSub');
sub.innerHTML='<div class="sel"></div>'+D.commands[D.order[state.sub]].map(c=>`<li>${c[0]}<small>${c[1]}</small></li>`).join('');
sub.classList.add('open');requestAnimationFrame(renderCmd)}
function closeSub(){state.sub=-1;$('#cmdSub').classList.remove('open');renderCmd()}
function toggleCmd(open){cmd.classList.toggle('closed',!open);state.mode=open?'cmd':'desk';if(open){state.sub=-1;$('#cmdSub').classList.remove('open');renderCmd()}else say('Super+Space opens the Command Menu')}
function toast(title,body){const t=document.createElement('div');t.className='toast glass';t.innerHTML=`<b>${title}</b><span>${body}</span>`;
if(D.forms[state.form][0]==='focus'||D.forms[state.form][0]==='presentation'){say('Held by Do Not Disturb: '+title);return}
$('#toasts').prepend(t);setTimeout(()=>dismiss(t),6000)}
function dismiss(t){t=t||$('#toasts .toast');if(!t||t.classList.contains('out'))return;t.classList.add('out');setTimeout(()=>t.remove(),160)}
function gauges(){$('.g-hp').style.strokeDasharray=state.hp+' 100';$('.g-trail').style.strokeDasharray=state.hp+' 100';
$('#hpNum').textContent=state.hp+'% · battery';$('.g-mp').style.strokeDasharray=state.mp+' 100';
$('#mpNum').textContent=(24*state.mp/100).toFixed(1)+' GiB free';$('.g-focus').style.strokeDasharray=state.fc+' 100';
$('#fcNum').textContent=state.fc+'% cpu';$('#hud').classList.toggle('low',state.hp<15);$('#bat').textContent=state.hp+'%'}
function situation(label,run){const s=$('#situation');s.querySelector('span').textContent=label;s.dataset.run=run;s.classList.add('on');toast('Situation Command',label+' · Super+R')}
function runSituation(){const s=$('#situation');if(!s.classList.contains('on'))return;s.classList.remove('on');say('Done: '+s.dataset.run)}
function lockStep(d){if(state.target===null||state.targetWorld!==state.world){state.target=0;state.targetWorld=state.world}
else{const n=$$('.world')[state.world].querySelectorAll('.win').length;state.target=(state.target+d+n)%n}placeReticle()}
function still(){return state.reduced||st.classList.contains('rm')}
function spawn(kind,title){const w=$$('.world')[state.world].querySelector('.cols'),wins=[...w.querySelectorAll('.win')];
const cur=w.querySelector('.win.focus')||wins[0],before=new Map(wins.map(n=>[n,n.getBoundingClientRect().left]));
wins.forEach(n=>n.classList.remove('focus'));
const a=document.createElement('article');a.className='win focus spawn';a.style.width='30cqw';a.dataset.title=title;
a.innerHTML=`<header><b>${title}</b><span>new</span></header><pre>${D.panes[kind]}</pre>`;cur?cur.after(a):w.prepend(a);
if(!still())before.forEach((x,n)=>{const dx=x-n.getBoundingClientRect().left;if(dx)n.animate([{transform:`translateX(${dx}px)`},{transform:'none'}],{duration:420,easing:'cubic-bezier(.16,1,.3,1)'})});
placeReticle()}
function execute(){const c=D.commands[D.order[state.sub]][state.subIdx];glove.classList.remove('tap');void glove.offsetWidth;glove.classList.add('tap');
toggleCmd(false);const name=c[0];
if(c[3]){spawn(c[3],c[1]);say('Opened '+c[1]+' in '+D.worlds[state.world]);return}
if(name==='Lock-On'){state.target=0;state.targetWorld=state.world;placeReticle()}else if(name==='Next target')lockStep(1)
else if(name==='Close target'){const t=$$('.world')[state.world].querySelectorAll('.win')[state.target??0];if(t)closeWin(t)}
else if(name==='World Map')overlay('map');else if(name==='Next world')travel(state.world+1);
else if(name==='Pause Menu')overlay('pause');else if(name==='Drive Form')overlay('drive')}
function closeWin(t){const rest=[...t.parentNode.querySelectorAll('.win')].filter(n=>n!==t);t.classList.add('out');state.target=null;placeReticle();
setTimeout(()=>{const before=new Map(rest.map(n=>[n,n.getBoundingClientRect().left]));t.remove();
if(!still())before.forEach((x,n)=>{const dx=x-n.getBoundingClientRect().left;if(dx)n.animate([{transform:`translateX(${dx}px)`},{transform:'none'}],{duration:420,easing:'cubic-bezier(.16,1,.3,1)'})});say('Closed '+(t.dataset.title||'window'))},still()?0:140)}
function overlay(id){if(id==='drive')state.form2=state.form;$$('.ov').forEach(o=>o.classList.toggle('open',o.id===id));state.mode=id||'desk';
if(id==='pause')renderPause(true);if(id==='map')renderMap();if(id==='drive')renderForms();if(!id)say('Back to '+D.worlds[state.world])}
function renderMap(){$$('.map').forEach((m,i)=>m.classList.toggle('on',i===state.map));say('World Map · '+D.worlds[state.map]+' · Enter travels')}
function renderForms(){$$('.forms .form').forEach((m,i)=>m.classList.toggle('on',i===state.form2));say(D.forms[state.form2][3])}
function drive(i){state.form=i;const f=D.forms[i];st.dataset.form=f[0];const n=$('#formName');n.textContent=f[1].toUpperCase();
if(f[1].length>8){n.setAttribute('textLength','62');n.setAttribute('lengthAdjust','spacingAndGlyphs')}else n.removeAttribute('textLength');
const sm=$('.status .mode');sm.textContent=f[1].toUpperCase();sm.style.color=f[2];const w=$('#wash');w.style.setProperty('--wash',f[2]);w.classList.remove('go');void w.offsetWidth;w.classList.add('go');
const m=$('.medal');m.classList.remove('flash');void m.getBBox();m.classList.add('flash');
setProfile(f[0]==='research'?'cinematic':f[0]==='focus'||f[0]==='presentation'?'lightweight':'balanced');
st.classList.toggle('zen',f[0]==='presentation');overlay(null);say('Drive Form: '+f[1]+'. '+f[3])}
function setProfile(p){st.dataset.profile=p;$$('[data-profile-btn]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.profileBtn===p))}
function work(kind){const P={hp:()=>row('Battery',state.hp,state.hp+'%')+row('Power source',0,'Battery')+row('Low warning',15,'15%'),
mp:()=>row('Available',state.mp,(24*state.mp/100).toFixed(1)+' GiB')+row('Swap used',2,'0.4 GiB'),focus:()=>row('CPU',state.fc,state.fc+'%')+row('iGPU',3,'3%'),
audio:()=>row('Speakers',40,'40%',1)+row('HDMI · Display',0,'—')+row('Headphones',0,'off'),sounds:()=>row('Menu sounds',60,'60%',1)+row('Muted',0,'no'),
wifi:()=>row('home-5g',82,'●●●●',1)+row('lab-2g',44,'●●○○')+row('cafe-guest',20,'●○○○'),vpn:()=>row('wg-home',0,'down')+row('wg-lab',0,'down'),
bt:()=>row('Keyboard',100,'connected',1)+row('Headphones',0,'paired'),profile:()=>['lightweight','balanced','cinematic'].map(p=>row(p[0].toUpperCase()+p.slice(1),0,st.dataset.profile===p?'on':'',st.dataset.profile===p)).join(''),
motion:()=>row('Reduced motion',0,st.classList.contains('rm')?'on':'off',st.classList.contains('rm')),
gens:()=>row('142 · current',0,'today',1)+row('141',0,'2 days')+row('140',0,'5 days')+'<p class="c">+3 packages, −1, 41.2 MiB closure change</p>',
power:()=>row('Session',0,'unlocked')+'<div class="confirm" id="confirm">Press Enter again within 3 s.<i></i></div>'};
return (P[kind]||(()=>''))()}
function row(n,v,t,on){return `<div class="row"><span class="${on?'on':''}">${n}</span><span class="meter"><i style="--v:${v}%"></i></span><span>${t}</span></div>`}
function renderPause(fresh){const tabs=$$('.tabs button'),T=D.pause[state.tab];tabs.forEach((b,i)=>b.classList.toggle('on',i===state.tab));
const on=tabs[state.tab],ul=$('.tabs .ul');ul.style.width=on.offsetWidth+'px';ul.style.transform=`translateX(${on.offsetLeft}px)`;
const body=$('.pbody');const paint=()=>{const acts=$('#acts');acts.innerHTML='<div class="sel"></div>'+T[1].map(a=>`<li>${a[0]}</li>`).join('');
state.act=Math.min(state.act,T[1].length-1);const a=T[1][state.act];$('#desc').innerHTML=`<h5>${a[0]}</h5><p>${a[1]}</p><code>${a[2]}</code>`;
$('#work').innerHTML=work(a[3]);requestAnimationFrame(()=>moveSel(acts,acts.querySelector('.sel'),state.act));body.classList.remove('swap')};
if(fresh){body.classList.add('swap');setTimeout(paint,120)}else paint();say('Pause Menu · '+T[0]+' · Tab switches, Enter acts, Esc returns')}
function pauseEnter(){const a=D.pause[state.tab][1][state.act];
if(a[3]==='profile'){const ps=['lightweight','balanced','cinematic'];setProfile(ps[(ps.indexOf(st.dataset.profile)+1)%3]);renderPause()}
else if(a[3]==='motion'){st.classList.toggle('rm');renderPause()}
else if(a[3]==='power'&&a[0]!=='Lock'){if(state.confirm===state.act){say(a[0]+' confirmed (mockup: nothing happens)');state.confirm=-1}
else{state.confirm=state.act;renderPause();$('#confirm').classList.add('show');setTimeout(()=>{state.confirm=-1;const c=$('#confirm');c&&c.classList.remove('show')},3000)}}
else say('Runs: '+a[2])}
const keys={desk:{' ':()=>toggleCmd(true),Escape:()=>overlay('pause'),w:()=>{state.map=state.world;overlay('map')},d:()=>overlay('drive'),
t:()=>{state.target=state.target===null||state.targetWorld!==state.world?0:null;state.targetWorld=state.world;placeReticle()},']':()=>lockStep(1),'[':()=>lockStep(-1),
r:runSituation,n:()=>dismiss(),h:()=>st.classList.toggle('zen'),ArrowDown:()=>travel(state.world+1),ArrowUp:()=>travel(state.world-1)},
cmd:{ArrowDown:()=>step(1),j:()=>step(1),ArrowUp:()=>step(-1),k:()=>step(-1),Enter:()=>state.sub<0?openSub():execute(),l:()=>state.sub<0?openSub():execute(),
ArrowRight:()=>state.sub<0&&openSub(),Escape:()=>state.sub<0?toggleCmd(false):closeSub(),h:()=>state.sub<0?toggleCmd(false):closeSub(),ArrowLeft:()=>state.sub>=0&&closeSub(),' ':()=>toggleCmd(false)},
map:{ArrowRight:()=>{state.map=Math.min(4,state.map+1);renderMap()},l:()=>{state.map=Math.min(4,state.map+1);renderMap()},ArrowLeft:()=>{state.map=Math.max(0,state.map-1);renderMap()},
h:()=>{state.map=Math.max(0,state.map-1);renderMap()},Enter:()=>{overlay(null);travel(state.map)},Escape:()=>overlay(null),w:()=>overlay(null)},
drive:{ArrowRight:()=>{state.form2=Math.min(4,state.form2+1);renderForms()},ArrowLeft:()=>{state.form2=Math.max(0,state.form2-1);renderForms()},
Enter:()=>drive(state.form2),Escape:()=>overlay(null),d:()=>overlay(null)},
pause:{Tab:e=>{state.tab=(state.tab+(e.shiftKey?D.pause.length-1:1))%D.pause.length;state.act=0;renderPause(true)},
ArrowDown:()=>{state.act=Math.min(D.pause[state.tab][1].length-1,state.act+1);renderPause()},j:()=>{state.act=Math.min(D.pause[state.tab][1].length-1,state.act+1);renderPause()},
ArrowUp:()=>{state.act=Math.max(0,state.act-1);renderPause()},k:()=>{state.act=Math.max(0,state.act-1);renderPause()},Enter:pauseEnter,Escape:()=>overlay(null)}};
for(let i=1;i<=5;i++)keys.desk[String(i)]=()=>travel(i-1);
['1','2','3','4','5'].forEach((k,i)=>keys.drive[k]=()=>drive(i));
function step(d){if(state.sub>=0){const n=D.commands[D.order[state.sub]].length;state.subIdx=(state.subIdx+d+n)%n}else state.cmd=(state.cmd+d+4)%4;renderCmd()}
st.addEventListener('keydown',e=>{const f=(keys[state.mode]||{})[e.key];if(f){e.preventDefault();f(e)}});
$$('.tabs button').forEach((b,i)=>b.addEventListener('click',()=>{state.tab=i;state.act=0;renderPause(true)}));
$$('[data-sim]').forEach(b=>b.addEventListener('click',()=>{const k=b.dataset.sim;
if(k==='battery'){const was=state.hp;state.hp=Math.max(4,state.hp-12);gauges();if(was>=15&&state.hp<15)situation('ENABLE POWER SAVER','power profile set to power-saver')}
if(k==='load'){state.mp=Math.max(8,state.mp-20);state.fc=Math.min(96,state.fc+38);gauges();setTimeout(()=>{state.mp=77;state.fc=6;gauges()},2600)}
if(k==='usb'){situation('OPEN USB DRIVE','mounted /run/media/usb and opened Yazi')}
if(k==='build'){situation('JUMP TO FAILED PANE','focused tmux pane 0:2 at the first error')}
if(k==='charge'){state.hp=72;gauges();$('#situation').classList.remove('on')}st.focus()}));
$$('[data-profile-btn]').forEach(b=>b.addEventListener('click',()=>{setProfile(b.dataset.profileBtn);st.focus()}));
$('#ambient').addEventListener('click',e=>{const p=st.dataset.ambient==='paused';st.dataset.ambient=p?'':'paused';e.target.setAttribute('aria-pressed',!p);e.target.textContent=p?'Pause ambient motion':'Resume ambient motion'});
st.addEventListener('click',()=>st.focus());
(async()=>{worldsBar();const g=[state.hp,state.mp,state.fc];state.hp=state.mp=state.fc=0;gauges();st.focus({preventScroll:true});
await sleep(state.reduced?0:250);[state.hp,state.mp,state.fc]=g;gauges();await sleep(state.reduced?0:300);toggleCmd(true);
setTimeout(()=>toast('nixos-rebuild','Generation 142 is active.'),state.reduced?0:900)})();
addEventListener('resize',()=>{worldsBar();placeReticle();state.mode==='cmd'&&renderCmd()});
"""


def render(p: dict[str, str]) -> tuple[str, str, str]:
    order = list(COMMANDS)
    data = {
        "worlds": [w for w, _ in WORLDS], "commands": COMMANDS, "order": order, "rootDesc": ROOT_DESC,
        "forms": FORMS, "pause": PAUSE, "panes": PANES,
    }
    motes = "".join(
        f'<i class="mote" style="--x:{(i * 37) % 100}%;--s:{0.4 + (i % 5) * 0.25}cqw;--t:{14 + (i * 7) % 11}s;--d:-{(i * 3) % 14}s"></i>'
        for i in range(22)
    )
    worlds = "".join(f'<li>{w}</li>' for w, _ in WORLDS)
    track = "".join(world_html(i, w, wins) for i, (w, wins) in enumerate(WORLDS))
    root = "".join(f"<li>{c}<small>{i + 1}</small></li>" for i, c in enumerate(order))
    maps = "".join(
        f'<div class="map"><b>{w}</b><i>{"".join(f"<u style=--w:{x}></u>" for _, _, x in wins)}</i>'
        f"<small>{len(wins)} window{'s' if len(wins) != 1 else ''}</small></div>"
        for w, wins in WORLDS
    )
    forms = "".join(
        f'<div class="form" style="--c:{c}"><svg viewBox="-60 -60 120 120" aria-hidden="true">'
        f'<circle r="50" fill="none" stroke="{c}" stroke-width="5"/><circle r="38" fill="#10182b"/>'
        f'<text y="9" text-anchor="middle" fill="{c}" style="font:400 28px var(--f-menu)">{n[0]}</text></svg>'
        f"<b>{n.upper()}</b><small>{d}</small></div>"
        for _, n, c, d in FORMS
    )
    tabs = "".join(f"<button type=\"button\">{t.upper()}</button>" for t, _ in PAUSE)
    tri = (
        '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 2 L19 18 L1 18 Z" fill="none" '
        f'stroke="{p["surface0"]}" stroke-width="2.4" stroke-linejoin="round"/></svg>'
    )
    stage = (
        '<div class="scroller"><section class="stage on" id="stage" tabindex="0" data-profile="balanced" data-form="base" '
        'aria-label="Desktop mockup. Focus it and use the keys listed below.">'
        f'<div class="sky" aria-hidden="true">{motes}</div>'
        f'<div class="track" id="track">{track}</div>'
        f'<nav class="bar glass" aria-label="Status bar"><svg aria-hidden="true"><use href="#crest"/></svg>'
        f'<ol class="worlds"><span class="worlds-pill"></span>{worlds}</ol><time class="clock" id="clock"></time>'
        '<ul class="status"><li>NET <b>wlan0</b></li><li>BT <b>on</b></li><li>VOL <b>40</b></li>'
        '<li>BAT <b id="bat">72%</b></li><li class="mode">BASE</li></ul></nav>'
        '<div class="reticle" id="reticle" aria-hidden="true"><i></i><i></i><i></i><i></i><span></span></div>'
        '<div class="toasts" id="toasts" aria-live="polite"></div>'
        f'<div class="situation" id="situation">{tri}<span></span><kbd>Super+R</kbd></div>'
        '<div class="cmd closed" id="cmd"><div class="cmd-head">COMMAND</div>'
        f'<ol id="cmdList" role="menu"><div class="sel"></div>{root}</ol><ol class="sub" id="cmdSub" role="menu"></ol>'
        '<svg class="glove" id="cursor" aria-hidden="true"><use href="#glove"/></svg></div>'
        f'<div class="hud" id="hud">{hud_svg(p)}</div>'
        '<p class="strip" id="strip"><span>Super+Space opens the Command Menu</span></p>'
        f'<div class="ov" id="map"><div class="panel glass"><h4>WORLD MAP</h4><div class="maps">{maps}</div></div></div>'
        f'<div class="ov" id="drive"><div class="panel glass"><h4>DRIVE FORM</h4><div class="forms">{forms}</div></div></div>'
        f'<div class="ov" id="pause"><div class="panel glass pause"><div class="tabs">{tabs}<span class="ul"></span></div>'
        '<div class="pbody"><ol class="acts" id="acts"></ol><div class="desc" id="desc"></div><div class="work" id="work"></div></div></div></div>'
        '<div class="wash" id="wash"></div></section></div>'
    )
    legend = (
        '<div class="legend">'
        "<p><kbd>Space</kbd> Command Menu (<kbd>Super+Space</kbd>). <kbd>↑</kbd><kbd>↓</kbd> or <kbd>j</kbd><kbd>k</kbd> move, "
        "<kbd>Enter</kbd> or <kbd>l</kbd> opens, <kbd>Esc</kbd> or <kbd>h</kbd> goes back.</p>"
        "<p><kbd>Esc</kbd> Pause Menu (<kbd>Super+Esc</kbd>). <kbd>Tab</kbd> switches tabs. Power actions need <kbd>Enter</kbd> twice.</p>"
        "<p><kbd>w</kbd> World Map, <kbd>1</kbd>–<kbd>5</kbd> or <kbd>↑</kbd><kbd>↓</kbd> travel between worlds (<kbd>Super+1..9</kbd>).</p>"
        "<p><kbd>t</kbd> Lock-On, <kbd>]</kbd><kbd>[</kbd> change target. <kbd>d</kbd> Drive Form. <kbd>r</kbd> runs the Situation Command. "
        "<kbd>n</kbd> dismisses a notification. <kbd>h</kbd> hides the HUD.</p></div>"
        '<div class="sim" aria-label="Simulate system events">'
        '<button class="btn" data-sim="battery">Drain battery 12%</button><button class="btn" data-sim="charge">Recharge</button>'
        '<button class="btn" data-sim="load">Run a heavy build</button><button class="btn" data-sim="usb">Plug in a USB drive</button>'
        '<button class="btn" data-sim="build">Fail a build</button>'
        '<button class="btn" data-profile-btn="lightweight" aria-pressed="false">Lightweight</button>'
        '<button class="btn" data-profile-btn="balanced" aria-pressed="true">Balanced</button>'
        '<button class="btn" data-profile-btn="cinematic" aria-pressed="false">Cinematic</button>'
        '<button class="btn" id="ambient" aria-pressed="false">Pause ambient motion</button></div>'
    )
    body = (
        '<main class="desk-page"><h1>Desktop</h1><p class="lede">Niri columns in five worlds, with the Command Menu bottom left, '
        "HP, MP and Focus bottom right, and status on the top edge. HP is the battery, MP is free memory and Focus is CPU load. "
        f"Click the desktop, then use the keys.</p>{stage}{legend}</main>"
    )
    script = DESK_JS.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    return body, DESK_CSS, script
