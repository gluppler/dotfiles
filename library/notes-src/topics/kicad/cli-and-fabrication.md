# kicad-cli Checks & Fabrication Exports

From the saved project’s directory, substitute its basename for `board`. These KiCad 10 commands write separate text reports. The parity check also compares the layout against the schematic so a missed `F8` update is visible.

```sh
kicad-cli sch erc --exit-code-violations --output erc.rpt board.kicad_sch
kicad-cli pcb drc --schematic-parity --exit-code-violations --output drc.rpt board.kicad_pcb
```

With `--exit-code-violations`, a reported violation gives a nonzero exit status. Read the report to identify the affected pins, pads, or tracks.

## Gerber, Drill & STEP Exports

```sh
kicad-cli pcb export gerbers --output fab/ board.kicad_pcb
kicad-cli pcb export drill --output fab/ board.kicad_pcb
kicad-cli pcb export step --output fab/board.step board.kicad_pcb
```

Open both Gerbers and drill files in the Gerber Viewer and check the outline, drill alignment, copper, and silkscreen. For offline help, run `kicad-cli sch erc --help` or `kicad-cli pcb drc --help`.

- KiCad CLI manual: <https://docs.kicad.org/10.0/en/cli/cli.html>
