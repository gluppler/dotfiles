#!/usr/bin/env python3
from __future__ import annotations

import json

DESK_CSS = """
.desk-page{margin:0 auto;padding:1rem max(1rem,2vw) 2.5rem}
.stage{position:relative;container-type:inline-size;aspect-ratio:16/9;min-width:60rem;overflow:hidden;
border-radius:.625rem;border:.0625rem solid var(--border);isolation:isolate;font-family:var(--f-kh);
background:linear-gradient(180deg,#081329 0%,#0d2a52 44%,#1b4f7d 62%,#0c2440 63%,#08172d 100%)}
.stage *{box-sizing:border-box}
.scroller:has(.stage.crt){background:color-mix(in srgb,var(--surface0) 32%,black)}
.stage.crt{filter:url(#crt-curve);clip-path:url(#crt-glass);border-color:transparent}
.stage:focus-visible{outline:0}
.stage:focus-visible .bar-emblem{border-color:var(--accent-gold)}
.sky{position:absolute;inset:0;z-index:0;overflow:hidden;pointer-events:none}
.mote{position:absolute;bottom:-2cqw;left:var(--x);width:var(--s);height:var(--s);border-radius:50%;
background:radial-gradient(circle at 35% 35%,#ffffffcc,#8fd0ff55 45%,transparent 70%);opacity:0;display:none}
.stage[data-profile="cinematic"] .mote{display:block;animation:rise var(--t) linear infinite;animation-delay:var(--d)}
.stage:not(.on) .mote,.stage[data-ambient="paused"] .mote{animation-play-state:paused}
@keyframes rise{0%{transform:translateY(0);opacity:0}10%{opacity:.8}100%{transform:translateY(-62cqw);opacity:0}}
.glass{background:var(--surface-grain,none),linear-gradient(180deg,#345a88a8,#152e50e5 52%,#0f233cf0);border:.0625rem solid #83bcf078;
box-shadow:inset 0 .0625rem 0 #ffffff40,0 .6cqw 1.8cqw #02081499;backdrop-filter:blur(.875rem) saturate(1.2);-webkit-backdrop-filter:blur(.875rem)}
.stage[data-profile="lightweight"] .glass{backdrop-filter:none;-webkit-backdrop-filter:none;background:#10182bf2}
.bar{position:absolute;inset:.55cqw 19.25cqw auto .9cqw;z-index:5;height:2.36cqw}
.bar-group{position:absolute;height:100%;display:flex;align-items:center;padding:0 .66cqw;border-radius:1.3cqw;white-space:nowrap}
.bar-emblem{left:0;width:22.7cqw;gap:.5cqw;justify-content:space-between}
.bar svg{width:1.25cqw;height:1.3cqw;color:#c9e8ff;flex:none}
.bar-mark{color:#e0effb}
.worlds{position:relative;display:flex;margin:0;padding:0;list-style:none}
.worlds li{position:relative;z-index:1;padding:.38cqw .56cqw;color:#c5dbf5;transition:color var(--base)}
.worlds li.on{color:#fff}
.worlds-pill{position:absolute;z-index:0;top:0;bottom:0;left:0;border-radius:1cqw;
background:linear-gradient(180deg,#7dcaff,#2773c7 57%,#185ba5);box-shadow:inset 0 .0625rem 0 #cbeaff99;
transition:transform var(--slow) var(--ease),width var(--slow) var(--ease)}
.clock{left:33%;gap:.5cqw;color:#e3f1ff}
.clock b,.clock span,.pause-head time{font:400 max(.75rem,.88cqw)/1 var(--f-kh)}
.status{right:0;margin:0;list-style:none;padding-right:.3cqw}
.status li{padding:.35cqw .35cqw;border-left:.0625rem solid #76b5ed33;color:#bed3ed}
.status li:first-child{border-left:0}
.status .desk-button{padding:.29cqw .58cqw;background:linear-gradient(180deg,color-mix(in srgb,var(--accent-info) 40%,var(--surface1)),var(--surface1));
border-color:var(--accent-info);border-radius:1.2cqw}
.status .bar-action{display:grid;place-items:center;width:1.7cqw;height:1.6cqw;padding:0}
.bar-action svg{width:.92cqw;height:.92cqw}
.status b{color:var(--text-primary);font-weight:600}
.status .mode{color:var(--accent-gold);transition:color var(--base)}
.track{position:absolute;left:0;right:20.1cqw;top:0;height:300%;z-index:2;
transition:transform var(--slow) var(--ease),opacity var(--base)}
.stage:not(.with-windows) .track{opacity:0;pointer-events:none}
.desk-widgets{position:absolute;z-index:3;inset:0 19.2cqw 0 0;pointer-events:none;
transition:opacity var(--base),transform var(--base) var(--ease)}
.stage.with-windows .desk-widgets{opacity:0;transform:translateX(-.6cqw)}
.widget{padding:1cqw 1.15cqw;border-radius:1.05cqw}
.widget h3,.telemetry h3{margin:0;color:#e9f5ff;}
.telemetry h3{font:400 max(.6875rem,.72cqw) var(--f-kh)}
.widget-head{display:flex;justify-content:space-between;align-items:center;padding-bottom:.48cqw;border-bottom:.0625rem dashed #9ac6e65e}
.widget small{color:#c6dbef;font:500 max(.6875rem,.63cqw) var(--f-kh)}
.clock-widget{position:absolute;left:2.2cqw;top:5cqw;width:24.2cqw;height:11.75cqw}
.clock-widget time{display:block;margin:1.1cqw 0 .6cqw;font:400 3.55cqw/1 var(--f-kh);color:#e0f0ff}
.clock-widget time small{font:400 1cqw var(--f-kh);color:#8ee3ff;}
#widgetDate{font:600 .88cqw var(--f-kh)}
.media-widget{position:absolute;left:2.2cqw;top:18.62cqw;width:24.2cqw;height:9.25cqw;
display:grid;grid-template-columns:2.4cqw minmax(0,1fr) 2.4cqw;grid-template-rows:1fr .55cqw;gap:.56cqw .66cqw;
align-items:center;padding:.85cqw 1.1cqw 1.1cqw;border-radius:2.75cqw;pointer-events:auto;border-color:#a4d3fb99;
background:linear-gradient(180deg,#b5e3ff9c,#417cb7 11%,#2463a6 46%,#102e56)}
.media-controls{display:grid;gap:.37cqw}
.media-controls:first-child{grid-row:span 2}
.media-controls:nth-child(3){grid-area:1 / 3 / 3}
.media-controls button,.rail-pulse button{height:1.46cqw;border:.0625rem solid #93cafe7a;border-radius:1cqw;
background:linear-gradient(180deg,var(--surface3),var(--surface1));color:var(--text-primary);font:600 max(.6875rem,.7cqw) var(--f-kh);
cursor:pointer;transition:background-color var(--fast),border-color var(--fast)}
.media-controls button:hover,.rail-pulse button:hover{background:#246eb1;border-color:#c0e4ff}
.media-controls button:focus-visible,.rail-pulse button:focus-visible{outline:.125rem solid #e7f3ff;outline-offset:.125rem}
.media-readout{min-width:0;border-radius:1.55cqw;border:.0625rem solid #9ccfff66;background:#092852de;padding:.72cqw .95cqw}
.media-readout small{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.media-readout .media-elapsed{display:block;margin:.38cqw 0;color:#dbeeff;font:400 1.45cqw/1 var(--f-kh)}
.playback-progress{display:block;appearance:none;width:100%;height:.35cqw;border:0;border-radius:1cqw;
background:#0c2445;accent-color:var(--accent-info)}
.playback-progress::-webkit-progress-bar{background:transparent}
.playback-progress::-webkit-progress-value{border-radius:inherit;background:linear-gradient(90deg,#3692dd,#afe9ff)}
.media-widget .playback-progress{grid-column:2}
.queue-widget,.route-widget{position:absolute;bottom:2.05cqw;height:14.55cqw}
.queue-widget{left:2.2cqw;width:24.2cqw}
.stage:has(.cmd:not(.closed),.situation.on) .queue-widget{visibility:hidden}
.route-widget{right:1.55cqw;width:21.2cqw}
.queue-body{height:10.3cqw;display:grid;align-content:center;justify-items:center;gap:.45cqw;text-align:center;color:#ecf7ff}
.queue-body svg{width:2cqw;height:2cqw;color:#8ed8ff}
.queue-body b{font:600 .95cqw var(--f-kh)}
.route-widget svg{display:block;width:100%;height:8.2cqw;margin:.57cqw 0}
.route-line{fill:none;stroke:#9bd8ff82;stroke-width:1.4;stroke-dasharray:4 3}
.route-point{fill:#4b7ba6;stroke:#b0ddff;stroke-width:1.2;transition:fill var(--base),stroke-width var(--base)}
.route-point.on{fill:#a0e6ff;stroke-width:3}
.route-labels{display:flex;justify-content:space-between;gap:.3cqw}
.desk-button{border:.0625rem solid transparent;border-radius:.68cqw;background:transparent;color:var(--text-primary);
padding:.52cqw .75cqw;font:500 .79cqw var(--f-kh);cursor:pointer;transition:background-color var(--fast),border-color var(--fast)}
.desk-button:is(:hover,[aria-pressed=true]){background:#76b5ed32;border-color:#92c7f068}
.desk-button:focus-visible,#pause button:focus-visible{outline:.125rem solid #548dce;outline-offset:.125rem}
.telemetry{position:absolute;top:.82cqw;bottom:.82cqw;right:.85cqw;width:17.45cqw;z-index:5;
display:flex;flex-direction:column;gap:.44cqw;padding:.74cqw;border-radius:1.45cqw;
transition:opacity var(--base),transform var(--base) var(--ease)}
.stage.zen .telemetry{opacity:0;transform:translateX(1cqw);pointer-events:none}
.telemetry header{display:grid;gap:.28cqw;padding:.12cqw .2cqw .22cqw}
.telemetry-card{min-height:4.8cqw;padding:.58cqw .72cqw;border:.0625rem solid #79b2e048;border-radius:.92cqw;background:#33557948}
.telemetry-card.processor{min-height:8.2cqw}
.telemetry-card.memory,.telemetry-card.graphics{min-height:6.75cqw}
.telemetry-card.network{min-height:5.9cqw}
@container(max-width:68.75rem){.telemetry-card.graphics{min-height:min-content}}
.telemetry-card h4{margin:0 0 .46cqw;color:#def0ff;}
.telemetry-card p{display:flex;justify-content:space-between;margin:0 0 .34cqw;color:#d0e3f6}
.telemetry-card p:not(:first-of-type){margin-top:.35cqw}
.cpu-reading{display:grid;grid-template-columns:3.85cqw 1fr;gap:.7cqw;align-items:center;margin-top:.65cqw}
.cpu-ring{aspect-ratio:1;border-radius:50%;display:grid;place-items:center;color:#deeeff;
background:radial-gradient(closest-side,#244466 77%,transparent 78%),
conic-gradient(#8cd7ff var(--arc,6%),#83baff31 var(--arc,6%));font:400 max(.6875rem,.69cqw) var(--f-kh)}
.telemetry-card b{color:#eff8ff}
.rail-meter{height:.35cqw;border-radius:.3cqw;background:#9fc9ed30;overflow:hidden}
.rail-meter i{display:block;height:100%;width:var(--v);border-radius:inherit;background:linear-gradient(90deg,#4288dc,#91d9fc);transition:width var(--base) var(--ease)}
.hud-frame{margin-top:auto;padding:.55cqw .72cqw;border:.0625rem solid #79b2e048;border-radius:.92cqw;background:#33557948}
.pulse-head,.rail-pulse{display:flex;justify-content:space-between;align-items:center;gap:.32cqw}
.pulse-head{font:500 max(.6875rem,.64cqw) var(--f-kh);color:#d0e3f6}
.hud-frame .playback-progress{margin:.32cqw 0 .45cqw}
.rail-pulse{justify-content:center}
.rail-pulse button{width:2.6cqw;padding:0}
.travelling .track{filter:blur(.12cqw)}
.world{position:relative;height:33.333%;overflow:hidden}
.cols{position:absolute;inset:4.65cqw 1.75cqw 2.6cqw;display:flex;gap:1.25cqw}
.cols::after{content:"";flex:none;width:.5cqw}
.win{position:relative;flex:none;display:flex;flex-direction:column;border-radius:var(--r);overflow:hidden;
border:.125rem solid var(--border);background:var(--surface0);
box-shadow:0 .58cqw 1.45cqw #0007;transition:border-color var(--base),box-shadow var(--base),opacity var(--base),filter var(--base)}
.win:is([data-kind="sh"],[data-kind="yazi"],[data-kind="nvim"]){background:var(--surface-grain,none),color-mix(in srgb,var(--surface0) 78%,transparent)}
.win.focus{border-color:transparent;box-shadow:0 .7cqw 1.7cqw #0009}
.win.focus::after{content:"";position:absolute;inset:0;border:inherit;border-color:var(--accent-gold);filter:blur(.075rem);pointer-events:none}
.win header{display:flex;gap:.7cqw;padding:.7cqw 1.1cqw;font:500 max(.8125rem,.95cqw)/1.1 var(--f-kh);color:var(--text-primary);
background:color-mix(in srgb,var(--surface0) 70%,transparent);border-bottom:.0625rem solid color-mix(in srgb,var(--accent-info) 30%,transparent)}
.win header b{color:var(--accent-gold);font-weight:600}
.win pre{flex:1;margin:0;padding:.8cqw;font:max(.9375rem,1.02cqw)/1.55 var(--f-kh);color:var(--text-primary);white-space:pre-wrap;overflow-wrap:anywhere}
.win footer{padding:.28cqw .8cqw;background:var(--surface2);font:500 max(.75rem,.76cqw)/1.3 var(--f-kh)}
.k{color:color-mix(in srgb,var(--text-primary) 65%,var(--accent-info))}
.s{color:color-mix(in srgb,var(--text-primary) 78%,var(--gauge-hp-emerald))}
.c{color:color-mix(in srgb,var(--text-primary) 87%,var(--text-muted))}
.g{color:var(--text-highlight)}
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
.reticle span{position:absolute;left:0;top:0;padding:.25cqw .6cqw;font:400 .7cqw var(--f-kh);
background:var(--accent-gold);color:var(--surface0);border-radius:.3cqw;transition:transform var(--base) var(--ease)}
.toasts{position:absolute;right:20.1cqw;top:4.1cqw;z-index:7;display:grid;gap:.6cqw;width:22cqw}
.toast{position:relative;padding:.9cqw 1cqw;border-radius:.8cqw;font-size:.8cqw;animation:tin var(--base) var(--ease)}
.toast b{display:block;font:400 .86cqw var(--f-kh);color:var(--text-highlight)}
.toast span{color:var(--text-muted)}
.toast::after{content:"";position:absolute;left:1cqw;right:1cqw;bottom:.35cqw;height:.125rem;background:var(--accent-info);
transform-origin:left;animation:ttl 6s linear forwards}
.toast.out{animation:tout var(--fast) ease-in forwards}
@keyframes tin{from{transform:translateX(110%);opacity:0}}
@keyframes tout{to{transform:translateX(110%);opacity:0}}
@keyframes ttl{to{transform:scaleX(0)}}
.cmd{position:absolute;left:3.6cqw;bottom:4.6cqw;z-index:8;width:19cqw;transition:transform var(--base) var(--ease),opacity var(--base)}
.cmd.closed{transform:translateX(-120%);opacity:0;transition-duration:var(--fast)}
.cmd-head{display:inline-block;padding:.35cqw 2.4cqw .35cqw .9cqw;font:400 1cqw/1 var(--f-kh);
color:var(--text-highlight);background:linear-gradient(90deg,#1e3a6e,#0f1d38);clip-path:polygon(0 0,100% 0,88% 100%,0 100%)}
.cmd ol{position:relative;margin:.3cqw 0 0;padding:0;list-style:none}
.cmd li{position:relative;z-index:1;height:2.7cqw;margin-bottom:.35cqw;padding:0 1cqw 0 1.4cqw;display:flex;align-items:center;
justify-content:space-between;font:400 1.15cqw/1 var(--f-kh);color:var(--text-primary);
background:linear-gradient(90deg,#0f1d38f0,#13264af0);border-top:.0625rem solid #76b5ed44;clip-path:polygon(0 0,100% 0,94% 100%,0 100%)}
.cmd li small{font:500 max(.6875rem,.62cqw) var(--f-kh);color:var(--text-muted)}
.cmd li svg,.tabs button svg{width:1.4cqw;height:1.4cqw;margin-right:.45cqw;vertical-align:-.25cqw}
.cmd li.on{color:var(--surface0);background:transparent}
.cmd li.on small{color:inherit}
.cmd .sel{position:absolute;z-index:0;left:0;top:0;width:100%;height:2.7cqw;transition:transform var(--fast) var(--ease);
background:linear-gradient(90deg,#3b82f6,#76b5ed 70%,#bfe6ff);clip-path:polygon(0 0,100% 0,94% 100%,0 100%);box-shadow:inset 0 .0625rem 0 #ffffff88}
.glove{position:absolute;z-index:9;width:3.2cqw;height:2.2cqw;left:-3cqw;top:0;transition:transform var(--fast) var(--ease);
filter:drop-shadow(0 .2cqw .3cqw #00000080)}
.glove{animation:khGloveBob 1.1s ease-in-out infinite}
.glove.tap{animation:tap var(--fast) ease-out}
@keyframes tap{50%{translate:.6cqw 0}}
.cmd .sub{position:absolute;left:19.6cqw;bottom:0;width:17cqw;opacity:0;transform:translateX(-1cqw);pointer-events:none;
transition:transform var(--fast) ease-in,opacity var(--fast)}
.sub.open{opacity:1;transform:none;transition-duration:var(--base);transition-timing-function:var(--ease)}
.situation{position:absolute;left:3.6cqw;bottom:13.6cqw;z-index:8;display:flex;align-items:center;gap:.8cqw;height:2.6cqw;
padding:0 1.2cqw 0 .8cqw;font:400 1cqw var(--f-kh);color:var(--surface0);
background:linear-gradient(90deg,#f4cf70,#fff5cd);clip-path:polygon(0 0,100% 0,95% 100%,0 100%);
transform:translateX(calc(-100% - 4cqw));transition:transform var(--fast) ease-in}
.situation.on{transform:none;transition-duration:var(--base);transition-timing-function:var(--ease);animation:beckon 2.8s ease-in-out infinite}
.stage:has(.cmd:not(.closed)) .situation.on{transform:translateY(-5.4cqw)}
.situation svg{width:1.4cqw;height:1.4cqw}
.situation kbd{font-size:max(.6875rem,.6cqw)}
@keyframes beckon{50%{filter:brightness(1.15) drop-shadow(0 0 .6cqw #f4cf70)}}
.strip{position:absolute;left:27.5cqw;right:41.8cqw;bottom:.15cqw;z-index:7;margin:0;height:2.1cqw;display:flex;align-items:center;justify-content:center;
font:500 max(.6875rem,.72cqw) var(--f-kh);color:var(--text-primary);
background:linear-gradient(90deg,transparent,#0b1a36e6 20%,#0b1a36e6 80%,transparent)}
.strip span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;transition:opacity var(--fast)}
.strip:has(span:empty){background:none}
.stage:has(.cmd:not(.closed)) .strip{left:1cqw;right:19cqw}
.strip.swap span{opacity:0}
.hud{width:100%;transition:opacity var(--base),transform var(--base) var(--ease)}
.stage.zen .hud{opacity:0;transform:translateY(1cqw);transition-duration:var(--fast)}
.hud svg{display:block;width:100%;overflow:visible}
.hud dl{display:grid;grid-template-columns:auto 1fr;gap:0 .6cqw;margin:.3cqw 0;
font:500 max(.75rem,.76cqw)/1.2 var(--f-kh);color:var(--text-primary)}
.hud dd{margin:0;text-align:right;font-weight:600;color:var(--text-highlight)}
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
.panel h4{margin:0 0 1cqw;font:400 1.3cqw var(--f-kh);color:var(--text-highlight)}
.maps{display:flex;gap:1.2cqw}
.map{width:12cqw;padding:1cqw;border-radius:.8cqw;border:.0625rem solid #76b5ed44;background:#0f1d38cc;transition:transform var(--base) var(--ease),border-color var(--base)}
.map.on{transform:translateY(-.5cqw);border-color:var(--accent-gold);box-shadow:0 0 1.2cqw #f4cf7055}
.map b{display:block;font:400 1cqw var(--f-kh);}
.map svg{display:block;width:3.6cqw;height:3.6cqw;margin-bottom:.4cqw}
.map small{color:var(--text-muted);font:.7cqw var(--f-kh)}
.map i{display:flex;gap:.3cqw;height:4cqw;margin:.6cqw 0}
.map i u{flex:var(--w,1);border-radius:.25cqw;background:#76b5ed44}
.forms{display:flex;gap:1.4cqw}
.form{width:11cqw;text-align:center;padding:1cqw .6cqw;border-radius:.8cqw;border:.0625rem solid #76b5ed33;transition:transform var(--base) var(--ease),border-color var(--base)}
.form.on{transform:translateY(-.4cqw);border-color:var(--c)}
.form svg{width:5cqw;height:5cqw}
.form b{display:block;font:400 1cqw var(--f-kh);color:var(--c)}
.form small{display:block;margin-top:.3cqw;color:var(--text-muted);font-size:max(.6875rem,.66cqw);line-height:1.35}
#pause{background:color-mix(in srgb,var(--surface0) 69%,transparent)}
.pause{--ink:#243348;--rule:#68788b65;position:absolute;inset:1cqw;display:grid;grid-template-rows:auto auto 1fr auto;
padding:0;border:.0625rem solid var(--accent-muted-gold);border-radius:var(--r);overflow:hidden;color:var(--ink);
background:var(--surface-grain,none),linear-gradient(95deg,var(--light-canvas) 37%,color-mix(in srgb,var(--light-watermark) 76%,transparent)),
var(--wp,none) right center/cover no-repeat;background-blend-mode:soft-light,normal,normal;box-shadow:0 .8cqw 2.3cqw #0008}
.pause-head,.pause-footer{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:1cqw;padding:.9cqw 1.3cqw}
.pause-head{color:var(--text-primary);background:var(--surface-grain,none),linear-gradient(95deg,var(--surface0),var(--surface2));
border-bottom:.0625rem solid var(--accent-muted-gold)}
.pause-head strong{color:var(--text-highlight);font:400 1.26cqw var(--f-kh);}
.pause-footer{background:var(--light-watermark);border-top:.0625rem solid var(--rule)}
.pause-footer button{justify-self:end;border:.0625rem solid #536b8b;background:#ecf2fd;color:var(--ink);
padding:.38cqw .68cqw;cursor:pointer}
.tabs{position:relative;display:flex;gap:.62cqw;padding:.75cqw 1.3cqw .6cqw;border-bottom:.0625rem solid var(--rule)}
.tabs button{all:unset;flex:1;cursor:pointer;padding:.6cqw .35cqw;text-align:center;
color:#27394e;background:#b5bdc653;transition:color var(--fast),background-color var(--fast)}
.tabs button.on{color:var(--text-highlight);background:linear-gradient(var(--surface3),var(--surface1))}
.tabs .ul{position:absolute;left:0;bottom:-.0625rem;height:.2cqw;background:#659be3;transition:transform var(--base) var(--ease),width var(--base) var(--ease)}
.pbody{display:grid;grid-template-columns:17cqw 20cqw 1fr;grid-template-rows:auto 1fr;gap:.7cqw 1.4cqw;align-items:start;
padding:1.5cqw 1.8cqw;overflow:auto}
.pause-heading{grid-column:1/-1;padding-bottom:.7cqw}
.pause-heading h3{margin:0;color:#24344a;font:400 2.05cqw var(--f-kh);}
.pause-heading p{margin:.4cqw 0 0;color:#475971}
.pbody>*{transition:opacity var(--fast),transform var(--fast) var(--ease)}
.pbody.swap>*{opacity:0;transform:translateY(.4cqw)}
.acts{position:relative;margin:0;padding:0;list-style:none}
.acts li{position:relative;z-index:1;height:2.4cqw;margin-bottom:.32cqw;padding-left:1.3cqw;display:flex;align-items:center;
color:var(--ink);background:#8b97a333;border-left:.17cqw solid #8694a7}
.acts li.on{background:transparent;border-left-color:#bd8427}
.acts .sel{position:absolute;z-index:0;left:0;top:0;width:100%;height:2.4cqw;transition:transform var(--fast) var(--ease);
background:linear-gradient(90deg,#74abe9,#bee1f3 90%)}
.desc h5{margin:0 0 .65cqw;color:var(--ink)}
.desc p{margin:0 0 .9cqw;color:#35465d}
.desc code{display:block;padding:.75cqw;background:var(--light-desc-strip);color:var(--ink);font:max(.75rem,.76cqw) var(--f-kh);overflow-wrap:anywhere}
.work-shell{overflow:hidden;border:.0625rem solid var(--rule);border-radius:var(--r);background:var(--light-canvas)}
.work-shell h4{margin:0;padding:.65cqw .85cqw;background:linear-gradient(95deg,var(--surface1),var(--surface3));
color:var(--text-primary);}
.work{padding:.85cqw 1cqw}
.row{display:grid;grid-template-columns:10cqw 1fr auto;align-items:center;gap:.8cqw;min-height:1.8cqw;
padding:.28cqw 0;border-bottom:.0625rem solid #60768b36}
.row .meter{height:.4cqw;background:#8391a533;overflow:hidden}
.row .meter i{display:block;height:100%;width:var(--v);background:linear-gradient(90deg,var(--gauge-mp-cobalt),var(--accent-info));transition:width var(--base) var(--ease)}
.row .on{color:#235c92;font-weight:600}
.widget h3,.telemetry-card h4,.tabs button,.acts li,.desc h5,.work-shell h4{font:600 max(.75rem,.95cqw)/1.25 var(--f-kh)}
.bar-mark,.status .desk-button,.pause-footer button{font:600 max(.6875rem,.8cqw)/1.2 var(--f-kh)}
.worlds li,.clock,.status li,.pause-head,.pause-footer{font:500 max(.6875rem,.8cqw)/1.2 var(--f-kh)}
.telemetry-card p,.pause-heading p,.desc p,.work{font:400 max(.8125rem,1cqw)/1.4 var(--f-kh)}
.telemetry-card b,.row>:last-child{font-family:var(--f-kh)}
.confirm{margin-top:1cqw;padding:.7cqw;border:.0625rem solid #9b1d31;color:#8a182a;opacity:0;transition:opacity var(--fast)}
.confirm.show{opacity:1}
.confirm i{display:block;height:.125rem;margin-top:.5cqw;background:var(--state-danger);transform-origin:left}
.confirm.show i{animation:ttl 3s linear forwards}
.legend{display:grid;grid-template-columns:repeat(auto-fit,minmax(16.25rem,1fr));gap:.75rem 1.5rem;margin-top:1.125rem;font-size:.875rem;color:var(--text-muted)}
.legend p{margin:0}
.sim{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.875rem}
.stage.rm *,.stage.rm *::before,.stage.rm *::after{transition-property:opacity,color,background-color,border-color,stroke!important;animation:none!important}
@media (prefers-reduced-motion: reduce){.mote{display:none!important}.situation.on{animation:none}}
"""

WORLDS = [
    ("01 開発", [("foot · tmux", "sh", 63), ("Neovim · config.kdl", "nvim", 34)]),
    ("02 閲覧", [("librewolf · journal", "web", 61), ("foot", "sh", 34)]),
    ("03 書類", [("foot · 書類", "sh", 50), ("yazi", "yazi", 40)]),
    ("04 資料", [("zathura", "doc", 58), ("yazi", "yazi", 37)]),
    ("05 連絡", [("foot · aerc", "sh", 48)]),
]

PANES = {
    "nvim": (
        '<span class="k">layout</span> {\n  gaps <span class="g">24</span>\n'
        '  <span class="k">focus-ring</span> {\n    width <span class="g">2</span>\n'
        '    active-color <span class="s">"#f4cf70"</span>\n'
        '    inactive-color <span class="s">"#476283"</span>\n  }\n}'
    ),
    "yazi": "  library/\n  modules/\n<span class=\"g\">› theme/</span>\n  tools/\n  flake.nix\n  flake.lock\n\n<span class=\"c\">4 dirs · 2 files</span>",
    "web": "<span class=\"g\">Journal</span>  Offline Portal · /library/index.html\n\n  Electronics guide\n  Wayland desktop notes\n  NixOS reference\n  Rust reference",
    "sh": "<span class=\"s\">&gt;</span> ls ~/.config/foot\n<span class=\"c\">foot.ini</span>\n<span class=\"s\">&gt;</span> _",
    "btop": "cpu  <span class=\"g\">▁▂▁▁▃▁▁</span>  6%\nmem  <span class=\"k\">█████░░░░░</span> 5.6 / 24 GiB\nswap 0 B",
    "doc": "Wayland protocol\n\n  wlr-layer-shell-unstable-v1\n  xdg-shell\n  ext-session-lock-v1",
}

COMMANDS = {
    "起動": [
        ("端末", "foot", "foot 端末を開く。", "sh"),
        ("書類", "yazi", "Yazi で書類を閲覧。", "yazi"),
        ("閲覧", "librewolf", "LibreWolf で開始頁を開く。", "web"),
        ("記録", "library", "技術資料を検索。", "web"),
    ],
    "窓操作": [
        ("対象固定", "Super+T", "選択中の窓を対象にする。", ""),
        ("次の対象", "Super+]", "次の窓へ対象を移す。", ""),
        ("対象終了", "Super+Q", "対象の窓を閉じる。", ""),
    ],
    "作業領域": [
        ("世界地図", "Super+W", "地図から領域を選ぶ。", ""),
        ("次の領域", "Super+Down", "直下の領域へ移動。", ""),
    ],
    "機能": [
        ("一時停止", "Super+Esc", "音声・通信・機器・表示・記録・電源。", ""),
        ("作業形態", "Super+D", "間隔・通知・描画を切り替える。", ""),
    ],
}

ROOT_DESC = {
    "起動": "現在の領域で起動。",
    "窓操作": "窓の選択・移動・終了。",
    "作業領域": "領域間を移動。",
    "機能": "機器と作業環境の設定。",
}

FORMS = [
    ("base", "基本", "#c9d2e3", "標準間隔・通知有効・標準描画。"),
    ("engineering", "開発", "#f4cf70", "狭い間隔・構築通知優先・標準描画。"),
    ("research", "調査", "#76b5ed", "閲覧用の広い列・演出描画。"),
    ("focus", "集中", "#46d66d", "他の窓を暗くし通知を停止・軽量描画。"),
    ("presentation", "発表", "#fff5cd", "計器を隠し通知を保留・軽量描画。"),
]

PAUSE = [
    ("状態", [
        ("残量 · HP", "充電残量・給電元・残量15%で警告。", "upower -i /org/freedesktop/UPower/devices/battery_BAT0", "hp"),
        ("空き容量 · MP", "空き容量と交換領域を表示中に2秒ごとに取得。", "btop", "mp"),
        ("処理負荷 · 集中", "CPU・iGPU の負荷。btop で処理別に表示。", "btop", "focus"),
    ]),
    ("音声", [
        ("出力", "出力先を選択。h・l で音量調節。", "wpctl set-default 52", "audio"),
        ("操作音", "操作音は PipeWire の独立経路。消音切替可能。", "wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle", "sounds"),
    ]),
    ("通信", [
        ("Wi-Fi", "iwd の無線一覧。Enter で接続。", "iwctl station wlan0 connect home-5g", "wifi"),
        ("VPN 接続", "Tailscale に接続。", "vpn-switch on", "vpn"),
        ("VPN 切断", "VPN を切断。", "vpn-switch off", "vpn"),
    ]),
    ("機器", [
        ("接続機器", "BlueZ 登録機器。Enter で接続・切断。", "bluetoothctl connect AA:BB:CC:DD:EE:01", "bt"),
    ]),
    ("表示", [
        ("描画設定", "軽量はぼかしと背景動作を省略。演出は光粒を追加。操作は共通。", "kh-profile set balanced", "profile"),
        ("動作軽減", "移動演出を停止。色と状態の変化は維持。", "kh-profile reduced-motion on", "motion"),
    ]),
    ("記録", [
        ("世代履歴", "切替前に稼働中と以前の NixOS 世代を比較。", "nvd diff /run/booted-system /run/current-system", "gens"),
    ]),
    ("電源", [
        ("施錠", "swaylock で画面を施錠。", "loginctl lock-session", "power"),
        ("待機", "記憶を保持して待機。Enter を2回。", "systemctl suspend", "power"),
        ("終了", "電源を切る。Enter を2回。", "systemctl poweroff", "power"),
    ]),
]


def hud_svg(p: dict[str, str]) -> str:
    arc = "M 370 30 A 70 70 0 0 0 320.5 149.5 L 40 150"
    return (
        '<svg viewBox="20 29 420 155" aria-hidden="true">'
        '<defs><radialGradient id="silver" cx="40%" cy="35%"><stop offset="0" stop-color="#ffffff"/>'
        '<stop offset=".55" stop-color="#c9d2e3"/><stop offset="1" stop-color="#6d7ea8"/></radialGradient></defs>'
        f'<path d="{arc}" fill="none" stroke="#ffffff1c" stroke-width="13" stroke-linecap="round" pathLength="100"/>'
        f'<path class="g-trail" d="{arc}" fill="none" stroke="{p["stateDanger"]}" stroke-width="13" stroke-linecap="round" pathLength="100" stroke-dasharray="72 100"/>'
        f'<path class="g-hp" d="{arc}" fill="none" stroke="{p["gaugeHpEmerald"]}" stroke-width="13" stroke-linecap="round" pathLength="100" stroke-dasharray="72 100"/>'
        '<path d="M 318 176 L 110 176" fill="none" stroke="#ffffff1c" stroke-width="8" stroke-linecap="round" pathLength="100"/>'
        f'<path class="g-mp" d="M 318 176 L 110 176" fill="none" stroke="{p["gaugeMpCobalt"]}" stroke-width="8" stroke-linecap="round" pathLength="100" stroke-dasharray="77 100"/>'
        '<g class="medal" style="transform-origin:23.125rem 6.25rem">'
        '<circle cx="370" cy="100" r="52" fill="url(#silver)"/><circle cx="370" cy="100" r="44" fill="#10182b"/>'
        '<use href="#crest" x="348" y="73" width="44" height="54" color="#c9e8ff"/>'
        f'<circle class="g-focus" cx="370" cy="100" r="58" fill="none" stroke="{p["accentGold"]}" stroke-width="4" pathLength="100" stroke-dasharray="6 100" transform="rotate(-90 370 100)"/>'
        '</g></svg><dl aria-label="System gauges">'
        '<dt>HP</dt><dd id="hpNum">72% · 電池</dd><dt>MP</dt><dd id="mpNum">18.5 GiB 空き</dd>'
        '<dt>集中</dt><dd id="fcNum">6% CPU</dd><dt>形態</dt><dd id="formName">基本</dd></dl>'
    )


def world_html(index: int, name: str, wins: list[tuple[str, str, int]]) -> str:
    cols = []
    for j, (title, kind, width) in enumerate(wins):
        app, _, rest = title.partition(" · ")
        focus = " focus" if j == 0 else ""
        status = ""
        if rest == "tmux":
            status = "<footer>0:zsh* · tmux</footer>"
        elif kind == "nvim":
            status = f"<footer>NORMAL · {rest} · 1,1</footer>"
        cols.append(
            f'<article class="win{focus}" style="width:{width}%" data-title="{title}" data-kind="{kind}">'
            f"<header><b>{app}</b><span>{rest}</span></header><pre>{PANES[kind]}</pre>{status}</article>"
        )
    return f'<section class="world" data-w="{index}" aria-label="World {name}"><div class="cols">{"".join(cols)}</div></section>'


DESK_JS = """
const D=__DATA__,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const rem=v=>v/parseFloat(getComputedStyle(document.documentElement).fontSize)+'rem';
const st=$('#stage'),track=$('#track'),strip=$('#strip span'),glove=$('#cursor'),cmd=$('#cmd');
const state={mode:'desk',world:0,cmd:0,sub:-1,subIdx:0,target:null,tab:0,act:0,form:0,map:0,hp:72,mp:77,fc:6,confirm:-1,
sample:0,volume:40,
reduced:matchMedia('(prefers-reduced-motion: reduce)').matches};
const grain=document.createElement('canvas');
grain.width=grain.height=96;
const grainContext=grain.getContext('2d');
if(grainContext){
  const pixels=grainContext.createImageData(grain.width,grain.height);
  let seed=32929;
  for(let i=0;i<pixels.data.length;i+=4){
    seed=(Math.imul(seed,1664525)+1013904223)|0;
    const shade=seed<0?255:0;
    pixels.data[i]=pixels.data[i+1]=pixels.data[i+2]=shade;
    pixels.data[i+3]=(seed>>>25)%27;
  }
  grainContext.putImageData(pixels,0,0);
  st.style.setProperty('--surface-grain',`url("${grain.toDataURL()}")`);
  grain.width=512;grain.height=288;
  const warp=grainContext.createImageData(grain.width,grain.height);
  for(let i=0;i<warp.data.length;i+=4){
    const x=2*((i/4)%grain.width)/(grain.width-1)-1;
    const y=2*Math.floor(i/4/grain.width)/(grain.height-1)-1;
    warp.data[i]=128+92*x*y*y;
    warp.data[i+1]=128+52*y*x*x;
    warp.data[i+3]=255;
  }
  grainContext.putImageData(warp,0,0);
  $('#crt-map').setAttribute('href',grain.toDataURL());
  const scale=()=>$('#crt-displace').setAttribute('scale',st.offsetWidth*.035);
  scale();new ResizeObserver(scale).observe(st);
  st.classList.add('crt');
}
function say(t){strip.parentNode.classList.add('swap');setTimeout(()=>{strip.textContent=t;strip.parentNode.classList.remove('swap')},120)}
function clock(){const d=new Date(),time=d.toLocaleTimeString('en-GB',{hour:'2-digit',minute:'2-digit'}),
date=d.toLocaleDateString('ja-JP', {weekday:'short',day:'numeric',month:'short'});
$('#barClock').textContent=time;$('#barDate').textContent=date;$('#widgetClock').textContent=time;
$('#widgetSeconds').textContent=String(d.getSeconds()).padStart(2,'0');$('#widgetDate').textContent=date;
$('#pauseTime').textContent=time}
let secondHand,inView=true;
function scheduleClock(){const visible=inView&&!document.hidden;st.classList.toggle('on',visible);
clearInterval(secondHand);if(visible){clock();secondHand=setInterval(clock,1000)}}
const io=new IntersectionObserver(e=>{inView=e[0].isIntersecting;scheduleClock()});io.observe(st);
document.addEventListener('visibilitychange',scheduleClock);
function worldsBar(){const li=$$('.worlds li');li.forEach((l,i)=>l.classList.toggle('on',i===state.world));
$$('.route-point').forEach((point,i)=>point.classList.toggle('on',i===state.world));
$('#routeWorld').textContent=D.worlds[state.world].slice(3);
const a=li[state.world],pill=$('.worlds-pill');pill.style.width=rem(a.offsetWidth);pill.style.transform=`translateX(${rem(a.offsetLeft)})`}
function setWindows(visible){st.classList.toggle('with-windows',visible);track.inert=!visible;
$('.desk-widgets').inert=visible;
$('#windowsView').setAttribute('aria-pressed',visible);if(!visible){state.target=null;placeReticle()}}
function setZen(active){st.classList.toggle('zen',active);$('.telemetry').inert=active}
function travel(i){if(i===state.world||i<0||i>=D.worlds.length)return;st.classList.add('travelling');state.world=i;$('#reticle').classList.remove('on');
track.style.transform=`translateY(${-i*33.333}%)`;worldsBar();say('移動先: '+D.worlds[i]);
setTimeout(()=>{st.classList.remove('travelling');placeReticle()},420)}
function rel(el){const a=el.getBoundingClientRect(),b=st.getBoundingClientRect();return{x:a.left-b.left,y:a.top-b.top,w:a.width,h:a.height}}
function revealWindow(el){const w=el.closest('.world'),left=el.offsetLeft,right=left+2*el.offsetParent.offsetLeft+el.offsetWidth;
w.scrollLeft=Math.max(right-w.clientWidth,Math.min(w.scrollLeft,left))}
function placeReticle(){const r=$('#reticle');if(track.inert||state.target===null||state.targetWorld!==state.world){r.classList.remove('on');return}
const wins=$$('.world')[state.world].querySelectorAll('.win');
if(!wins.length){state.target=null;r.classList.remove('on');return}
state.target=Math.min(state.target,wins.length-1);
const el=wins[state.target];revealWindow(el);
const q=rel(el),c=r.querySelectorAll('i'),k=st.clientWidth/100*2.2;
const pts=[[q.x-6,q.y-6],[q.x+q.w-k+6,q.y-6],[q.x-6,q.y+q.h-k+6],[q.x+q.w-k+6,q.y+q.h-k+6]];
c.forEach((n,i)=>n.style.transform=`translate(${rem(pts[i][0])},${rem(pts[i][1])})`);
const tag=r.querySelector('span');tag.textContent='対象固定 · '+el.dataset.title;tag.style.transform=`translate(${rem(q.x+q.w-tag.offsetWidth-k-6)},${rem(q.y+6)})`;r.classList.add('on')}
function moveSel(list,sel,i){const li=list.querySelectorAll('li')[i];if(!li)return;sel.style.transform=`translateY(${rem(li.offsetTop)})`;
list.querySelectorAll('li').forEach((n,j)=>n.classList.toggle('on',j===i))}
function moveGlove(list,i){const li=list.querySelectorAll('li')[i];
glove.style.transform=`translate(${rem(list.offsetLeft+li.offsetLeft)},${rem(list.offsetTop+li.offsetTop+li.offsetHeight*.1)})`}
function renderCmd(){const root=$('#cmdList'),sub=$('#cmdSub');
moveSel(root,root.querySelector('.sel'),state.cmd);
if(state.sub>=0){moveSel(sub,sub.querySelector('.sel'),state.subIdx);moveGlove(sub,state.subIdx);
say(D.commands[D.order[state.sub]][state.subIdx][2]+'  ·  Enter')}else{moveGlove(root,state.cmd);say(D.rootDesc[D.order[state.cmd]]+' · Enter 決定')}}
function openSub(){state.sub=state.cmd;state.subIdx=0;const sub=$('#cmdSub');
sub.innerHTML='<div class="sel"></div>'+D.commands[D.order[state.sub]].map(c=>`<li>${c[0]}<small>${c[1]}</small></li>`).join('');
sub.classList.add('open');renderCmd()}
function closeSub(){state.sub=-1;$('#cmdSub').classList.remove('open');renderCmd()}
function toggleCmd(open){cmd.classList.toggle('closed',!open);state.mode=open?'cmd':'desk';if(open){loadLocalIcons(cmd);state.sub=-1;$('#cmdSub').classList.remove('open');renderCmd()}else say('')}
function toast(title,body){const t=document.createElement('div');t.className='toast glass';t.innerHTML=`<b>${title}</b><span>${body}</span>`;
if(D.forms[state.form][0]==='focus'||D.forms[state.form][0]==='presentation'){say('通知保留: '+title);return}
$('#toasts').prepend(t);setTimeout(()=>dismiss(t),6000)}
function dismiss(t){t=t||$('#toasts .toast');if(!t||t.classList.contains('out'))return;t.classList.add('out');setTimeout(()=>t.remove(),160)}
function gauges(){$('.g-hp').style.strokeDasharray=state.hp+' 100';$('.g-trail').style.strokeDasharray=state.hp+' 100';
$('#hpNum').textContent=state.hp+'% · 電池';$('.g-mp').style.strokeDasharray=state.mp+' 100';
$('#mpNum').textContent=(24*state.mp/100).toFixed(1)+' GiB 空き';$('.g-focus').style.strokeDasharray=state.fc+' 100';
$('#fcNum').textContent=state.fc+'% CPU';$('#hud').classList.toggle('low',state.hp<15);$('#bat').textContent=state.hp+'%';
$('#railCpu').textContent=state.fc+'%';$('#railCpu').style.setProperty('--arc',state.fc+'%');
$('#railMemory').textContent=(24*state.mp/100).toFixed(1)+' GiB';
$('#railBattery').textContent=state.hp+'%';for(const meter of $$('[data-rail]'))meter.style.setProperty('--v',state[meter.dataset.rail]+'%')}
const player=$('#soundPreview');
const playbackTracks=$$('.playback-progress');
function showSample(){
const name=D.samples[state.sample];$('#mediaTitle').textContent=name;$('#queueTitle').textContent=name;$('#railSample').textContent=name;
$('#mediaVolume').textContent='音量 '+state.volume;$('#barVolume').textContent=state.volume;
for(const button of $$('[data-media="play"]')){button.textContent=player.paused?'再':'止';button.setAttribute('aria-label',player.paused?'試聴再生':'試聴停止')}
}
function showPlayback(){
const seconds=Math.floor(player.currentTime);
$('#mediaElapsed').textContent=Math.floor(seconds/60)+':'+String(seconds%60).padStart(2,'0');
for(const progress of playbackTracks){progress.max=Number.isFinite(player.duration)&&player.duration>0?player.duration:1;progress.value=player.currentTime}
}
function sampleUrl(name){return '../../kingdom-hearts/Kingdom%20Hearts%20ReCollection/Sound%20Effects/Menu/'+encodeURIComponent(name)+'.wav'}
function changeVolume(delta){state.volume=Math.max(0,Math.min(100,state.volume+delta));player.volume=state.volume/100}
$$('[data-media]').forEach(button=>button.addEventListener('click',()=>{
const action=button.dataset.media;
if(action==='play'){
if(player.paused){if(!player.getAttribute('src'))player.src=sampleUrl(D.samples[state.sample]);player.volume=state.volume/100;
player.play().catch(()=>{say('音源が見つかりません。');showSample()})}
else player.pause()
}else if(action==='quieter'||action==='louder'){
changeVolume(action==='louder'?5:-5);
}else{
state.sample=(state.sample+D.samples.length+(action==='next'?1:-1))%D.samples.length;
player.pause();player.removeAttribute('src');player.load();showPlayback()
}
showSample()}));
for(const event of ['playing','pause','ended'])player.addEventListener(event,showSample);
for(const event of ['loadedmetadata','timeupdate','emptied'])player.addEventListener(event,showPlayback);
function situation(label,run){const s=$('#situation');s.querySelector('span').textContent=label;s.dataset.run=run;s.classList.add('on');toast('状況指令',label+' · Super+R')}
function runSituation(){const s=$('#situation');if(!s.classList.contains('on'))return;s.classList.remove('on');say('実行済: '+s.dataset.run)}
function lockStep(d){setWindows(true);if(state.target===null||state.targetWorld!==state.world){state.target=0;state.targetWorld=state.world}
else{const n=$$('.world')[state.world].querySelectorAll('.win').length;state.target=(state.target+d+n)%n}placeReticle()}
function still(){return state.reduced||st.classList.contains('rm')}
function spawn(kind,title){setWindows(true);const w=$$('.world')[state.world].querySelector('.cols'),wins=[...w.querySelectorAll('.win')];
const cur=w.querySelector('.win.focus')||wins[0],before=new Map(wins.map(n=>[n,n.getBoundingClientRect().left]));
wins.forEach(n=>n.classList.remove('focus'));
const a=document.createElement('article');a.className='win focus spawn';a.style.width='40%';a.dataset.title=title;a.dataset.kind=kind;
a.innerHTML=`<header><b>${title}</b></header><pre>${D.panes[kind]}</pre>`;cur?cur.after(a):w.prepend(a);
state.target=null;revealWindow(a);
if(!still())before.forEach((x,n)=>{const dx=x-n.getBoundingClientRect().left;if(dx)n.animate([{transform:`translateX(${rem(dx)})`},{transform:'none'}],{duration:420,easing:'cubic-bezier(.16,1,.3,1)'})});
placeReticle()}
function execute(){const c=D.commands[D.order[state.sub]][state.subIdx];glove.classList.remove('tap');void glove.offsetWidth;glove.classList.add('tap');
toggleCmd(false);const binding=c[1];
if(c[3]){spawn(c[3],c[1]);say('起動: '+c[1]+' · '+D.worlds[state.world]);return}
if(binding==='Super+T'){setWindows(true);state.target=0;state.targetWorld=state.world;placeReticle()}else if(binding==='Super+]')lockStep(1)
else if(binding==='Super+Q'){const t=$$('.world')[state.world].querySelectorAll('.win')[state.target??0];if(t)closeWin(t)}
else if(binding==='Super+W')overlay('map');else if(binding==='Super+Down')travel(state.world+1);
else if(binding==='Super+Esc')overlay('pause');else if(binding==='Super+D')overlay('drive')}
function closeWin(t){const rest=[...t.parentNode.querySelectorAll('.win')].filter(n=>n!==t);t.classList.add('out');state.target=null;placeReticle();
setTimeout(()=>{const before=new Map(rest.map(n=>[n,n.getBoundingClientRect().left]));t.remove();
const active=rest.find(n=>n.classList.contains('focus'))||rest[0];if(active){active.classList.add('focus');revealWindow(active)}
if(!still())before.forEach((x,n)=>{const dx=x-n.getBoundingClientRect().left;if(dx)n.animate([{transform:`translateX(${rem(dx)})`},{transform:'none'}],{duration:420,easing:'cubic-bezier(.16,1,.3,1)'})});say('終了: '+(t.dataset.title||'window'))},still()?0:140)}
let returnFocus=st;
function overlay(id){if(id&&state.mode==='desk')returnFocus=document.activeElement;
if(id==='drive')state.form2=state.form;$$('.ov').forEach(o=>{o.classList.toggle('open',o.id===id);o.inert=o.id!==id});state.mode=id||'desk';st.focus({preventScroll:true});
if(!id&&st.contains(returnFocus))returnFocus.focus({preventScroll:true});
if(id)loadLocalIcons($('#'+id));
if(id==='pause')renderPause(true);if(id==='map')renderMap();if(id==='drive')renderForms();if(!id)say('復帰: '+D.worlds[state.world])}
function renderMap(){$$('.map').forEach((m,i)=>m.classList.toggle('on',i===state.map));say('世界地図 · '+D.worlds[state.map]+' · Enter 移動')}
function renderForms(){$$('.forms .form').forEach((m,i)=>m.classList.toggle('on',i===state.form2));say(D.forms[state.form2][3])}
function drive(i){state.form=i;const f=D.forms[i];st.dataset.form=f[0];$('#formName').textContent=f[1];
const sm=$('.status .mode');sm.textContent=f[1].toUpperCase();sm.style.color=f[2];const w=$('#wash');w.style.setProperty('--wash',f[2]);w.classList.remove('go');void w.offsetWidth;w.classList.add('go');
const m=$('.medal');m.classList.remove('flash');void m.getBBox();m.classList.add('flash');
setProfile(f[0]==='research'?'cinematic':f[0]==='focus'||f[0]==='presentation'?'lightweight':'balanced');
setZen(f[0]==='presentation');overlay(null);say('作業形態: '+f[1]+'. '+f[3])}
function setProfile(p){st.dataset.profile=p;$$('[data-profile-btn]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.profileBtn===p))}
function work(kind){const P={hp:()=>row('電池',state.hp,state.hp+'%')+row('給電元',0,'電池')+row('警告残量',15,'15%'),
mp:()=>row('空き容量',state.mp,(24*state.mp/100).toFixed(1)+' GiB')+row('交換領域',2,'0.4 GiB'),focus:()=>row('CPU',state.fc,state.fc+'%')+row('iGPU',3,'3%'),
audio:()=>row('内蔵出力',state.volume,state.volume+'%',1)+row('HDMI · 画面',0,'—')+row('ヘッドホン',0,'無効'),sounds:()=>row('操作音',60,'60%',1)+row('消音',0,'否'),
wifi:()=>row('home-5g',82,'強',1)+row('lab-2g',44,'中')+row('cafe-guest',20,'弱'),vpn:()=>row('Tailscale',0,'切断中'),
bt:()=>row('鍵盤',100,'接続済',1)+row('ヘッドホン',0,'登録済'),profile:()=>Object.entries({lightweight:'軽量',balanced:'標準',cinematic:'演出'}).map(([p,n])=>row(n,0,st.dataset.profile===p?'有効':'',st.dataset.profile===p)).join(''),
motion:()=>row('動作軽減',0,st.classList.contains('rm')?'有効':'無効',st.classList.contains('rm')),
gens:()=>row('稼働中の構成',0,'現行',1)+row('起動時の構成',0,'比較元'),
power:()=>row('作業状態',0,'開錠中')+'<div class="confirm" id="confirm">3秒以内に再度 Enter。<i></i></div>'};
return (P[kind]||(()=>''))()}
function row(n,v,t,on){return `<div class="row"><span class="${on?'on':''}">${n}</span><span class="meter"><i style="--v:${v}%"></i></span><span>${t}</span></div>`}
function renderPause(fresh){const tabs=$$('.tabs button'),T=D.pause[state.tab];tabs.forEach((b,i)=>{const active=i===state.tab;
b.classList.toggle('on',active);b.setAttribute('aria-selected',active)});
const on=tabs[state.tab],ul=$('.tabs .ul');ul.style.width=rem(on.offsetWidth);ul.style.transform=`translateX(${rem(on.offsetLeft)})`;
const body=$('.pbody');const paint=()=>{const acts=$('#acts');$('#pauseTabName').textContent=T[0];
acts.innerHTML='<div class="sel"></div>'+T[1].map(a=>`<li>${a[0]}</li>`).join('');
state.act=Math.min(state.act,T[1].length-1);const a=T[1][state.act];$('#desc').innerHTML=`<h5>${a[0]}</h5><p>${a[1]}</p><code>${a[2]}</code>`;
$('#workName').textContent=a[0];$('#work').innerHTML=work(a[3]);requestAnimationFrame(()=>moveSel(acts,acts.querySelector('.sel'),state.act));body.classList.remove('swap')};
if(fresh){body.classList.add('swap');setTimeout(paint,120)}else paint();say('一時停止 · '+T[0]+' · Tab 切替 / Enter 決定 / Esc 復帰')}
function pauseEnter(){const a=D.pause[state.tab][1][state.act];
if(a[3]==='profile'){const ps=['lightweight','balanced','cinematic'];setProfile(ps[(ps.indexOf(st.dataset.profile)+1)%3]);renderPause()}
else if(a[3]==='motion'){st.classList.toggle('rm');renderPause()}
else if(a[3]==='power'&&a[2]!=='loginctl lock-session'){if(state.confirm===state.act){say(a[0]+'を確認（試作）');state.confirm=-1}
else{state.confirm=state.act;renderPause();$('#confirm').classList.add('show');setTimeout(()=>{state.confirm=-1;const c=$('#confirm');c&&c.classList.remove('show')},3000)}}
else say('実行内容: '+a[2])}
function pauseVolume(delta){if(D.pause[state.tab][1][state.act][3]!=='audio')return;changeVolume(delta);showSample();renderPause()}
const keys={desk:{' ':()=>toggleCmd(true),Escape:()=>overlay('pause'),w:()=>{state.map=state.world;overlay('map')},d:()=>overlay('drive'),
v:()=>setWindows(track.inert),t:()=>{setWindows(true);state.target=state.target===null||state.targetWorld!==state.world?0:null;state.targetWorld=state.world;placeReticle()},']':()=>lockStep(1),'[':()=>lockStep(-1),
r:runSituation,n:()=>dismiss(),h:()=>setZen(!st.classList.contains('zen')),ArrowDown:()=>travel(state.world+1),ArrowUp:()=>travel(state.world-1)},
cmd:{ArrowDown:()=>step(1),j:()=>step(1),ArrowUp:()=>step(-1),k:()=>step(-1),Enter:()=>state.sub<0?openSub():execute(),l:()=>state.sub<0?openSub():execute(),
ArrowRight:()=>state.sub<0&&openSub(),Escape:()=>state.sub<0?toggleCmd(false):closeSub(),h:()=>state.sub<0?toggleCmd(false):closeSub(),ArrowLeft:()=>state.sub>=0&&closeSub(),' ':()=>toggleCmd(false)},
map:{ArrowRight:()=>{state.map=Math.min(4,state.map+1);renderMap()},l:()=>{state.map=Math.min(4,state.map+1);renderMap()},ArrowLeft:()=>{state.map=Math.max(0,state.map-1);renderMap()},
h:()=>{state.map=Math.max(0,state.map-1);renderMap()},Enter:()=>{overlay(null);travel(state.map)},Escape:()=>overlay(null),w:()=>overlay(null)},
drive:{ArrowRight:()=>{state.form2=Math.min(4,state.form2+1);renderForms()},ArrowLeft:()=>{state.form2=Math.max(0,state.form2-1);renderForms()},
Enter:()=>drive(state.form2),Escape:()=>overlay(null),d:()=>overlay(null)},
pause:{Tab:e=>{state.tab=(state.tab+(e.shiftKey?D.pause.length-1:1))%D.pause.length;state.act=0;renderPause(true)},
ArrowDown:()=>{state.act=Math.min(D.pause[state.tab][1].length-1,state.act+1);renderPause()},j:()=>{state.act=Math.min(D.pause[state.tab][1].length-1,state.act+1);renderPause()},
ArrowUp:()=>{state.act=Math.max(0,state.act-1);renderPause()},k:()=>{state.act=Math.max(0,state.act-1);renderPause()},
h:()=>pauseVolume(-5),l:()=>pauseVolume(5),Enter:pauseEnter,Escape:()=>overlay(null)}};
for(let i=1;i<=5;i++)keys.desk[String(i)]=()=>travel(i-1);
D.order.forEach((_,i)=>keys.cmd[String(i+1)]=()=>{state.cmd=i;openSub()});
['1','2','3','4','5'].forEach((k,i)=>keys.drive[k]=()=>drive(i));
function step(d){if(state.sub>=0){const n=D.commands[D.order[state.sub]].length;state.subIdx=(state.subIdx+d+n)%n}else state.cmd=(state.cmd+d+4)%4;renderCmd()}
st.addEventListener('keydown',e=>{if(e.key==='F8'){e.preventDefault();st.classList.toggle('crt');return}
if(e.target.matches('button')&&['Enter',' '].includes(e.key))return;
const f=(keys[state.mode]||{})[e.key];if(f){e.preventDefault();f(e)}});
$$('.tabs button').forEach((b,i)=>b.addEventListener('click',()=>{state.tab=i;state.act=0;renderPause(true);st.focus()}));
$$('[data-sim]').forEach(b=>b.addEventListener('click',()=>{const k=b.dataset.sim;
if(k==='battery'){const was=state.hp;state.hp=Math.max(4,state.hp-12);gauges();if(was>=15&&state.hp<15)situation('省電力を有効化','電源設定を省電力へ変更')}
if(k==='load'){state.mp=Math.max(8,state.mp-20);state.fc=Math.min(96,state.fc+38);gauges();setTimeout(()=>{state.mp=77;state.fc=6;gauges()},2600)}
if(k==='usb'){situation('USB記憶装置を開く','マウント先 /run/media/usb を Yazi で表示')}
if(k==='build'){situation('失敗した窓へ移動','tmux 0:2 の最初のエラーを表示')}
if(k==='charge'){state.hp=72;gauges();$('#situation').classList.remove('on')}st.focus()}));
$$('[data-profile-btn]').forEach(b=>b.addEventListener('click',()=>{setProfile(b.dataset.profileBtn);st.focus()}));
$('#ambient').addEventListener('click',e=>{const p=st.dataset.ambient==='paused';st.dataset.ambient=p?'':'paused';e.target.setAttribute('aria-pressed',!p);e.target.textContent=p?'背景動作停止':'背景動作再開'});
$('#windowsView').addEventListener('click',()=>setWindows(track.inert));
$('#openCommand').addEventListener('click',()=>{st.focus();toggleCmd(true)});
$$('[data-open-pause]').forEach(button=>button.addEventListener('click',()=>overlay('pause')));
$('#closePause').addEventListener('click',()=>overlay(null));
st.addEventListener('click',e=>{if(!e.target.closest('button'))st.focus()});
clock();worldsBar();gauges();showSample();
if(location.hash==='#working')setWindows(true);
if(location.hash==='#pause')overlay('pause');
addEventListener('pagehide',()=>clearInterval(secondHand),{once:true});
addEventListener('resize',()=>{worldsBar();placeReticle();state.mode==='cmd'&&renderCmd()});
"""


def menu_icon(name: str, group: str = "Config") -> str:
    return (f'<svg viewBox="0 0 24 24" data-kh-icon="{group}/{name}.png" aria-hidden="true">'
            '<use href="#crest" width="24" height="24"/></svg>')


def render(p: dict[str, str]) -> tuple[str, str, str]:
    order = list(COMMANDS)
    data = {
        "worlds": [w for w, _ in WORLDS], "commands": COMMANDS, "order": order, "rootDesc": ROOT_DESC,
        "forms": FORMS, "pause": PAUSE, "panes": PANES, "samples": ("Menu Select", "Menu Move", "Save Point"),
    }
    motes = "".join(
        f'<i class="mote" style="--x:{(i * 37) % 100}%;--s:{0.4 + (i % 5) * 0.25}cqw;--t:{14 + (i * 7) % 11}s;--d:-{(i * 3) % 14}s"></i>'
        for i in range(22)
    )
    worlds = "".join(f'<li title="{w[3:]}">{w[:2]}</li>' for w, _ in WORLDS)
    route = "".join(
        f'<circle class="route-point" cx="{x}" cy="{y}" r="3.5"/>'
        for x, y in ((12, 74), (49, 40), (96, 25), (145, 35), (187, 74))
    )
    track = "".join(world_html(i, w, wins) for i, (w, wins) in enumerate(WORLDS))
    root = "".join(
        f"<li><span>{menu_icon(icon)}{label}</span><small>{i + 1}</small></li>"
        for i, (label, icon) in enumerate(zip(order, ("Ability", "PC Detected", "Map", "Points Mode")))
    )
    maps = "".join(
        f'<div class="map">{menu_icon(icon, "Worlds")}<b>{w}</b><i>{"".join(f"<u style=--w:{x}></u>" for _, _, x in wins)}</i>'
        f"<small>{len(wins)} 窓</small></div>"
        for (w, wins), icon in zip(WORLDS, ("Radiant Garden", "Traverse Town KH1", "Hollow Bastion", "Twilight Town", "Disney Castle"))
    )
    forms = "".join(
        f'<div class="form" style="--c:{c}"><svg viewBox="-60 -60 120 120" data-kh-icon="Forms/{icon} Form.png" aria-hidden="true">'
        f'<circle r="50" fill="none" stroke="{c}" stroke-width="5"/><circle r="38" fill="#10182b"/>'
        f'<text y="9" text-anchor="middle" fill="{c}" style="font:400 1.75rem var(--f-kh)">{n[0]}</text></svg>'
        f"<b>{n.upper()}</b><small>{d}</small></div>"
        for (_, n, c, d), icon in zip(FORMS, ("Limit", "Master", "Wisdom", "Anti", "Final"))
    )
    tabs = "".join(
        f'<button type="button" role="tab" aria-selected="false">{menu_icon(icon)}{tab}</button>'
        for (tab, _), icon in zip(PAUSE, ("Emblem", "Popups", "PC Connected", "PC Detected", "Searching", "Key Item", "Cross"))
    )
    tri = (
        '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 2 L19 18 L1 18 Z" fill="none" '
        f'stroke="{p["surface0"]}" stroke-width="2.4" stroke-linejoin="round"/></svg>'
    )
    stage = (
        '<svg width="0" height="0" aria-hidden="true" style="position:absolute"><filter id="crt-curve" '
        'x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feImage id="crt-map" '
        'width="100%" height="100%" preserveAspectRatio="none" result="map"/><feDisplacementMap id="crt-displace" '
        'in="SourceGraphic" in2="map" xChannelSelector="R" yChannelSelector="G"/>'
        '<feGaussianBlur stdDeviation=".52"/></filter><clipPath id="crt-glass" clipPathUnits="objectBoundingBox">'
        '<path d="M.032 .015Q.5 -.004 .968 .015Q.989 .015 .989 .052Q1 .5 .989 .948Q.989 .985 .968 .985'
        'Q.5 1.004 .032 .985Q.011 .985 .011 .948Q0 .5 .011 .052Q.011 .015 .032 .015Z"/>'
        '</clipPath></svg>'
        '<div class="scroller"><section class="stage on" id="stage" tabindex="0" data-profile="balanced" data-form="base" '
        'aria-label="操作試作画面。下の操作一覧を参照。">'
        f'<div class="sky" aria-hidden="true">{motes}</div>'
        f'<div class="track" id="track" inert>{track}</div>'
        '<nav class="bar" aria-label="作業状態"><div class="bar-group bar-emblem glass">'
        '<svg aria-hidden="true"><use href="#crest"/></svg><span class="bar-mark">世界</span>'
        f'<ol class="worlds"><span class="worlds-pill"></span>{worlds}</ol></div>'
        '<time class="bar-group glass clock"><b id="barClock"></b><span id="barDate"></span></time>'
        '<ul class="bar-group glass status"><li>通信 <b>wlan0</b></li><li>近接 <b>接続</b></li><li>音量 <b id="barVolume">40</b></li>'
        '<li>残量 <b id="bat">72%</b></li><li class="mode">基本</li>'
        '<li><button type="button" class="desk-button bar-action" id="windowsView" aria-pressed="false" '
        'aria-label="窓を表示" title="窓を表示 (V)"><svg viewBox="0 0 16 16" data-kh-icon="Config/PC Detected.png" aria-hidden="true">'
        '<rect x="2.5" y="3.5" width="11" height="9" rx="1" fill="none" stroke="currentColor"/>'
        '<path d="M7 4v8" stroke="currentColor"/></svg></button></li>'
        '<li><button type="button" class="desk-button bar-action" id="openCommand" aria-label="指令" '
        'title="指令 (Space)"><svg viewBox="0 0 16 16" data-kh-icon="Config/Ability.png" aria-hidden="true">'
        '<path d="M3 4h10M3 8h10M3 12h10" fill="none" stroke="currentColor"/></svg></button></li>'
        '<li><button type="button" class="desk-button" data-open-pause aria-label="一時停止">一時停止</button></li></ul></nav>'
        '<aside class="desk-widgets" aria-label="作業情報"><section class="widget clock-widget glass">'
        '<div class="widget-head"><h3>時刻</h3><small>現地時間</small></div>'
        '<time><span id="widgetClock"></span> <small id="widgetSeconds"></small></time><small id="widgetDate"></small></section>'
        '<section class="media-widget glass" aria-label="Re:Collection 音源試聴"><div class="media-controls">'
        '<button type="button" data-media="previous" aria-label="前の音源">‹</button>'
        '<button type="button" data-media="play" aria-label="試聴再生">再</button>'
        '<button type="button" data-media="next" aria-label="次の音源">›</button></div>'
        '<div class="media-readout"><small id="mediaTitle">Menu Select</small>'
        '<span class="media-elapsed" id="mediaElapsed">0:00</span><small id="mediaVolume">音量 40</small></div>'
        '<div class="media-controls"><button type="button" data-media="louder" aria-label="試聴音量を上げる">+</button>'
        '<button type="button" data-media="quieter" aria-label="試聴音量を下げる">−</button></div>'
        '<progress class="playback-progress" max="1" value="0" aria-label="試聴の進行"></progress></section>'
        '<section class="widget queue-widget glass"><div class="widget-head"><h3>音源庫</h3><small>Re:Collection</small></div>'
        '<div class="queue-body"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 16V6l10-2v10M9 16'
        'c0 3-5 4-5 1 0-2 5-3 5-1m10-2c0 3-5 4-5 1 0-2 5-3 5-1" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
        '<b id="queueTitle">Menu Select</b><small>操作音の試聴</small></div></section>'
        '<section class="widget route-widget glass"><div class="widget-head"><h3>世界航路</h3></div>'
        '<svg viewBox="0 0 200 86" aria-hidden="true"><path class="route-line" d="M12 74Q27 53 49 40T96 25Q121 24 145 35T187 74"/>'
        f'{route}</svg><div class="route-labels"><small>現在地</small><small id="routeWorld">開発</small></div></section></aside>'
        '<audio id="soundPreview" preload="none"></audio>'
        '<aside class="telemetry glass" aria-label="稼働状況"><header><h3>稼働状況</h3></header>'
        '<section class="telemetry-card processor"><h4>処理装置</h4><div class="cpu-reading"><b class="cpu-ring" id="railCpu">6%</b>'
        '<div><p>Intel Core</p><p>全核負荷</p></div></div></section>'
        '<section class="telemetry-card memory"><h4>記憶・保存</h4><p>空き容量 <b id="railMemory">18.5 GiB</b></p>'
        '<div class="rail-meter" aria-hidden="true"><i data-rail="mp"></i></div><p>Btrfs <b>使用33%</b></p>'
        '<div class="rail-meter" aria-hidden="true"><i style="--v:33%"></i></div></section>'
        '<section class="telemetry-card graphics"><h4>描画</h4><p>Intel iGPU <b>3%</b></p>'
        '<div class="rail-meter" aria-hidden="true"><i style="--v:3%"></i></div></section>'
        '<section class="telemetry-card network"><h4>通信</h4><p>無線 <b>接続済</b></p>'
        '<p>受信 0 KiB/s <b>送信 0 KiB/s</b></p></section>'
        '<section class="telemetry-card"><h4>電源</h4><p>電池駆動 <b id="railBattery">72%</b></p>'
        '<div class="rail-meter" aria-hidden="true"><i data-rail="hp"></i></div></section>'
        '<div class="hud-frame"><div class="pulse-head"><span>試聴</span><b id="railSample">Menu Select</b></div>'
        f'<div class="hud" id="hud">{hud_svg(p)}</div>'
        '<progress class="playback-progress" max="1" value="0" aria-label="操作音の再生位置"></progress>'
        '<div class="rail-pulse">'
        '<button type="button" data-media="previous" aria-label="前の音源">‹</button>'
        '<button type="button" data-media="play" aria-label="試聴再生">再</button>'
        '<button type="button" data-media="next" aria-label="次の音源">›</button></div></div></aside>'
        '<div class="reticle" id="reticle" aria-hidden="true"><i></i><i></i><i></i><i></i><span></span></div>'
        '<div class="toasts" id="toasts" aria-live="polite"></div>'
        f'<div class="situation" id="situation">{tri}<span></span><kbd>Super+R</kbd></div>'
        '<div class="cmd closed" id="cmd"><div class="cmd-head">指令</div>'
        f'<ol id="cmdList" role="menu"><div class="sel"></div>{root}</ol><ol class="sub" id="cmdSub" role="menu"></ol>'
        '<svg class="glove" id="cursor" aria-hidden="true"><use href="#glove"/></svg></div>'
        '<p class="strip" id="strip" role="status"><span></span></p>'
        f'<div class="ov" id="map" inert><div class="panel glass"><h4>世界地図</h4><div class="maps">{maps}</div></div></div>'
        f'<div class="ov" id="drive" inert><div class="panel glass"><h4>作業形態</h4><div class="forms">{forms}</div></div></div>'
        '<div class="ov" id="pause" inert><section class="panel pause" aria-label="一時停止">'
        '<header class="pause-head"><strong>一時停止</strong><time id="pauseTime"></time></header>'
        f'<div class="tabs" role="tablist" aria-label="作業設定">{tabs}<span class="ul"></span></div>'
        '<div class="pbody"><header class="pause-heading"><h3 id="pauseTabName"></h3>'
        '<p>矢印キーで項目を選択。</p></header>'
        '<ol class="acts" id="acts" aria-label="操作項目"></ol><div class="desc" id="desc"></div>'
        '<section class="work-shell"><h4 id="workName"></h4><div class="work" id="work"></div></section></div>'
        '<footer class="pause-footer"><span>Tab · 項目切替</span><span>Enter · 決定</span>'
        '<button type="button" id="closePause">復帰 · Esc</button></footer></section></div>'
        '<div class="wash" id="wash"></div></section></div>'
    )
    legend = (
        '<div class="legend">'
        '<p><kbd>Space</kbd> 指令。<kbd>上</kbd><kbd>下</kbd> または <kbd>j</kbd><kbd>k</kbd> 選択。'
        '<kbd>Enter</kbd><kbd>l</kbd> 決定。<kbd>Esc</kbd><kbd>h</kbd> 戻る。</p>'
        '<p><kbd>Esc</kbd> 一時停止。<kbd>Tab</kbd> 項目切替。電源操作は <kbd>Enter</kbd> を2回。</p>'
        '<p><kbd>v</kbd> 窓表示、<kbd>w</kbd> 世界地図。<kbd>1</kbd>–<kbd>5</kbd> または <kbd>上</kbd><kbd>下</kbd> 領域移動。</p>'
        '<p><kbd>t</kbd> 対象固定、<kbd>]</kbd><kbd>[</kbd> 対象切替、<kbd>d</kbd> 作業形態、<kbd>r</kbd> 状況指令。'
        '<kbd>n</kbd> 通知消去、<kbd>h</kbd> 計器非表示、<kbd>F8</kbd> 曲面切替。</p></div>'
        '<div class="sim" aria-label="模擬操作">'
        '<button class="btn" data-sim="battery">残量12%低下</button><button class="btn" data-sim="charge">充電</button>'
        '<button class="btn" data-sim="load">高負荷処理</button><button class="btn" data-sim="usb">USB接続</button>'
        '<button class="btn" data-sim="build">構築失敗</button>'
        '<button class="btn" data-profile-btn="lightweight" aria-pressed="false">軽量</button>'
        '<button class="btn" data-profile-btn="balanced" aria-pressed="true">標準</button>'
        '<button class="btn" data-profile-btn="cinematic" aria-pressed="false">演出</button>'
        '<button class="btn" id="ambient" aria-pressed="false">背景動作停止</button></div>'
    )
    body = f'<main class="desk-page" lang="ja"><h1>作業環境</h1><p class="lede">画面内の計測値は模擬値です。</p>{stage}{legend}</main>'
    script = DESK_JS.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    return body, DESK_CSS, script
