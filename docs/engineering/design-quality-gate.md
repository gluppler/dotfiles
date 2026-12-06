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

- Use 3D for perpendicular vector fields, rigid-body orientation and coordinate frames, functions of two variables, Boolean functions of three inputs, and quantities that rotate over time.
- Do not use 3D for a quantity that a flat chart already shows. Do not tilt a 2D diagram for depth.
- Each 3D figure has a `three_d` entry in the manifest with a one-sentence reason. The gate fails on any unlisted 3D figure and on any listed figure that no longer renders.
- Each 3D figure renders on demand and can be turned with the keyboard. It has a flat fallback without JavaScript.
- The desktop shell uses no 3D.

## Coherence

Every element has a job that a person can name.

- A label names the action and its target, for example **Attack · Terminal**.
- A Kingdom Hearts mechanic maps to a desktop action with the same role. The mapping lives in the [interaction architecture](../proposal/kingdom-hearts-interaction-architecture.md).
- The desktop keeps one composition. Status sits on the top edge, commands sit on the left edge, telemetry opens on demand on the right edge, and the center stays free for windows. Surfaces do not overlap.
- Every color, radius and font comes from `theme/kingdom-hearts/palette.nix`.

## References

- Kingdom Hearts titles and the Re:Collection pack under `<primary_worktree>/kingdom-hearts/` set the identity: menus, cursor, gauges, type and sound.
- [Hyper Aero](https://github.com/jotaperom/hyper-aero/blob/7a446d33397ba4d66351eae5315b8564efd60e62/assets/screenshots/desktop.png) sets the resting desktop. It shows glass panels on the edges, segmented status, an on-demand telemetry column and an open center. The project is GPL-3.0. Use it only as a visual reference and copy no code.
- [ProjectNier](https://github.com/minthiex/NierProjectLinux/blob/2dac734bf125c6ac751a3c3cb50678b443f5dbbc/docs/showcase/poster.png) sets the menu hierarchy: tabs, a list of actions, a description and a work area. It is a plain Quickshell shell under the MIT license.

## What the checker enforces

| Surface | Rule | Check |
| --- | --- | --- |
| HTML mockups | Motion, reduced-motion path, no network fetches, no 3D | `@keyframes`, `transition` or `requestAnimationFrame`. `prefers-reduced-motion`. No `http` sources. |
| Library chapters | At least one animated figure, at least 25% of figures animated, reduced-motion path | A figure counts when it holds an element whose class has a CSS animation, an SVG `<animate>`, or a `v3d` viewer |
| Library 3D | Only figures in the `three_d` list | Every `<figure class="v3d">` id is listed with a reason, and every listed id exists |
| Quickshell QML | Animated state changes, shared reduced-motion setting, loops bound to visibility | An animation type or `Behavior`, a reference to `reducedMotion`, and `running:` on every infinite loop |

Run the checker:

```sh
python3 -B tools/check_design.py
```

The checker cannot judge whether a design makes sense. A fresh-context reviewer judges that from rendered screenshots against this page before integration.
