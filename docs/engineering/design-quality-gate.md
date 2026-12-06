# Design quality gate

The owner set this bar on 2026-12-07 in [Decision 0022](../decisions.md#0022--design-quality-gate-dynamic-motion-justified-3d-and-coherent-composition-owner-directive-2026-12-07).
It applies to every visual surface: the desktop mockups, the Quickshell shell, the theme and the offline library.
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
- The desktop keeps one composition. Status sits on the top edge, the Command Menu and Situation Command on the left edge, the HP, MP and Focus gauges in the bottom right, notifications in the top right, and the center stays free for windows. Shell surfaces do not overlap one another. An overlay sits above windows only while it is open.
- Every color, radius and font comes from `theme/kingdom-hearts/palette.nix`.

## References

- Kingdom Hearts titles and the Re:Collection pack under `<primary_worktree>/kingdom-hearts/` set the identity: menus, cursor, gauges, type and sound.
- [Hyper Aero](https://github.com/jotaperom/hyper-aero/blob/7a446d33397ba4d66351eae5315b8564efd60e62/assets/screenshots/desktop.png) sets the resting desktop. It shows glass panels on the edges, segmented status, an on-demand telemetry column and an open center. The project is GPL-3.0. Use it only as a visual reference and copy no code.
- [ProjectNier](https://github.com/minthiex/NierProjectLinux/blob/2dac734bf125c6ac751a3c3cb50678b443f5dbbc/docs/showcase/poster.png) sets the menu hierarchy: tabs, a list of actions, a description and a work area. It is a plain Quickshell shell under the MIT license.

## What the checker enforces

| Surface | Rule | Check |
| --- | --- | --- |
| Every HTML surface | Motion, reduced-motion path, visible-only animation frames, no network loads, no 3D | Reads only `<style>`, `<script>` and `style=` code with comments removed. Motion is `@keyframes`, a `transition` or `animation` other than `none` or zero, `requestAnimationFrame` or `.animate(`, found outside the `prefers-reduced-motion` block. Loads are `src`, `<link href>`, CSS `url()` and `@import` over `http`; plain links are allowed. 3D is `perspective`, `rotateX`/`rotateY`, `translateZ`, the `*3d` transforms, `preserve-3d`, WebGL or Three.js. |
| Library chapters | At least one animated figure and at least the manifest share, reduced-motion path | Top-level figures count once, nested panes included. A figure is animated when an element inside it is the subject of a running CSS animation, or it holds SVG `<animate>` that starts on its own. A 3D viewer does not count. The share is an exact ceiling. |
| 3D figures | Only listed figures, each with a static drawing | Any `<figure>` whose class list holds `v3d`, in any attribute order, needs a `three_d` entry, and every entry must exist |
| Quickshell QML | Animated state changes, shared reduced-motion setting, loops bound to visibility | Comments are removed. An animation type or `Behavior`, a `reducedMotion` reference, and on every `loops: Animation.Infinite`, `loops: -1` or repeating `Timer`, its own `running:` binding that is not a literal `true` |
| Coverage | No unchecked surface | Every page directly under a `library/` or `docs/` directory, and every `.qml` file under `modules/`, is checked, exempted or excluded with a reason |
| Open violations | Can only shrink | Each `pending` entry names one exact path, one rule and the exact violation details. A new page, a new detail or a swapped detail fails. A fixed detail fails until its entry is removed. |

The library shelves are checked at their top level. Deeper pages, such as the per-instruction pages of `arm-reference/` and the generated pages of `rust-reference/`, are not read yet; phase-24d covers them.

Run the checker:

```sh
python3 -B tools/check_design.py
```

The checker cannot judge whether a design makes sense. A fresh-context reviewer judges that from rendered screenshots against this page before integration.
