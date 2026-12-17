# Design quality gate

The owner set this bar on 2026-12-07 in [Decision 0022](../decisions.md#0022--universal-design--library-quality-control-gate-across-all-peers-owner-directive-2026-12-07).
It applies to every visual surface: the Quickshell shell, the theme and the offline library.
`tools/check_design.py` enforces the parts that a program can check.
[`design-quality.json`](design-quality.json) lists the surfaces, the justified 3D figures and the open violations.

## Motion

Every surface moves when its state changes. A static render cannot pass.

- Motion explains something. It acknowledges an action, shows a state change, connects a cause to its result, or keeps a layout change legible.
- A selection moves to its target. In the Command Menu the cursor slides between commands. It does not jump.
- A gauge animates its value. HP drains with a trailing damage segment, as in Kingdom Hearts II.
- A panel enters from the edge it belongs to and exits faster than it entered.
- Routine feedback takes 100 to 300 ms. Overlays and view changes take 300 to 500 ms.
- Ambient motion runs only while its surface is visible. It never runs on a hidden surface, and it belongs to the cinematic profile.
- Every HTML surface has a `prefers-reduced-motion` path. Every Quickshell surface reads the shared `reducedMotion` setting.
- Reduced motion removes travel and keeps the color, opacity and state changes that carry meaning.

## Three dimensions

A figure uses 3D only when the third axis carries information that a flat drawing loses.

- Use 3D for perpendicular vector fields, rigid-body orientation and coordinate frames in space, paths of a complex quantity against frequency, Boolean functions of three inputs, and quantities that rotate over time.
- A function of two variables stays a 2D graph: a heatmap, contours or small multiples. As a folded surface it reads worse.
- Do not use 3D for a quantity that a flat chart already shows. Do not tilt a 2D diagram for depth, and do not draw a planar scene in 3D to introduce an axis.
- Each 3D figure has a `three_d` entry in the manifest with a one-sentence reason that is true of the figure as drawn. The gate fails on any unlisted 3D figure and on any listed figure that no longer renders.
- Each 3D figure can be turned with the keyboard and carries a static drawing for reading without JavaScript.
- A 3D figure is not motion. A chapter meets the motion rule with figures that animate on their own.
- No other surface uses 3D transforms or WebGL.

## Coherence

Every element has a job that a person can name.

- A label names the action and its target, for example **Launch · Terminal**.
- A Kingdom Hearts mechanic maps to a desktop action with the same role. The mapping lives in the [interaction architecture](../proposal/kingdom-hearts-interaction-architecture.md).
- Status sits along the top edge, the Command Menu and Situation Command on the left, and notifications in the top right. Keep the center free for windows. Shell surfaces do not overlap one another. An overlay sits above windows only while it is open.
- Stack visible [dashboard cards](../proposal/kingdom-hearts-visual-design.md) from the top right in their usual order with equal gaps. The HP, MP and Focus gauges share the final card with media. When only that card is visible, it occupies the first slot. Keep the same reserved width until the last card closes.
- Every color, radius and font comes from `theme/kingdom-hearts/palette.nix`.

## References

- Kingdom Hearts titles and the Re:Collection pack under `<primary_worktree>/kingdom-hearts/` set the identity: menus, cursor, gauges, type and sound.
- [Hyper Aero](https://github.com/jotaperom/hyper-aero/blob/7a446d33397ba4d66351eae5315b8564efd60e62/assets/screenshots/desktop.png) sets the resting desktop. It shows glass panels on the edges, segmented status, an on-demand telemetry column and an open center. The project is GPL-3.0. Use it only as a visual reference and copy no code.
- [ProjectNier](https://github.com/minthiex/NierProjectLinux/blob/2dac734bf125c6ac751a3c3cb50678b443f5dbbc/docs/showcase/poster.png) sets the menu hierarchy: tabs, a list of actions, a description and a work area. It is a plain Quickshell shell under the MIT license.

## What the checker enforces

| Surface | Rule | Check |
| --- | --- | --- |
| Every HTML surface | Motion, reduced-motion path, visible-only animation frames, no network loads, no 3D | Reads only `<style>`, JavaScript `<script>` and `style=` code, with comments and `<template>` content removed. Motion is a `transition` with a positive duration (CSS variables are resolved), an `animation` with a positive duration that names a defined `@keyframes` and is not paused, a script `style.transition`, `requestAnimationFrame` or `.animate(`. Rules inside `prefers-reduced-motion: reduce`, `print` or zero-width media never count. Loads are `src`, `srcset`, `<link href>`, SVG `<image href>`, CSS `url()`, `@import`, `fetch()` and `importScripts()` over `http` or a protocol-relative `//` URL; plain links are allowed. 3D is `perspective`, `rotateX`/`rotateY`, `translateZ`, the `*3d` transforms, a three-value `rotate`, `scale` or `translate` property, `preserve-3d`, WebGL, WebGPU or Three.js. |
| Library chapters | At least one animated figure and at least the manifest share, reduced-motion path | Top-level figures count once, nested panes included. A figure is animated when a visible element inside it is the subject of a running CSS animation (not behind `:hover`, `:focus` or a similar user state, not paused, not zero length, naming a defined `@keyframes`), or it holds SVG `<animate>` with a time `begin` and a positive `dur`. A `v3d` figure never counts. A static drawing must be a visible shape, not a hidden or zero-size one. The share is an exact ceiling. |
| 3D figures | Only listed figures, each with a static drawing | Any `<figure>` whose class list holds `v3d`, in any attribute order, needs a `three_d` entry, and every entry must exist |
| Quickshell QML | Animated state changes, shared reduced-motion setting, loops bound to visibility | Comments are removed. An animation type or `Behavior`, a `reducedMotion` reference, and on every `loops: Animation.Infinite`, `loops: -1` or repeating `Timer`, its own `running:` binding that names `visible` and holds no `true`, `||`, `!false` or `?:`. Every `loops:` other than 1, every Timer `repeat:` other than `false` (qualified names included) and every `FrameAnimation` counts. String literals are removed before matching. |
| Coverage | No unchecked surface | Every `.html` file at any depth under `library/` and `docs/`, and every `.qml` file under `modules/`, is read by a rule or sits under an exclusion with a reason. The roots must exist and cannot be empty. |
| Open violations | Can only shrink | Each `pending` entry names one exact path, one rule and the exact violation details; one listed detail covers one violation. A new page, a new detail or a swapped detail fails. A fixed detail fails until its entry is removed. Editing the manifest itself is reviewed like code. |

The 77 directories below the language shelves are reference subpages. The repo's own build scripts produce all of them: `library/arm-src/build.py` and `library/go-src/build.py` generate the Arm and Go pages, `library/c-src/build.py` rewrites the cppreference pages for C and C++, and `library/rust-src/build.py` imports the pinned rust-docs archive and rewrites its rustdoc and mdBook pages. Deeper pages are not read yet; phase-24d covers them. Until then each directory has its own written exclusion, so a new directory fails the gate, and the shelves' landing pages are checked.

Run the checker:

```sh
python3 -B tools/check_design.py
```

The checker cannot judge whether a design makes sense. A fresh-context reviewer judges that from rendered screenshots against this page before integration.
