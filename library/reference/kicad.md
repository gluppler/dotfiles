# KiCad schematic and board checks

On NixOS, open the board project’s `.kicad_pro` file in KiCad. The project
settings, schematic (`.kicad_sch`) and board layout (`.kicad_pcb`) belong
together. For offline work, keep any child sheets, project-specific symbol
and footprint libraries, and their library tables with the design.

## From schematic to layout

1. In the Schematic Editor, wire the symbols, give each part a unique reference and assign its footprint. Compare each symbol pin number with the corresponding footprint pad and the part datasheet. Run the Electrical Rules Checker (ERC) to find problems such as an unconnected input.
2. In the PCB Editor, open **Board Setup** and enter the board maker’s clearance, track and via limits. Use **Tools → Update PCB from Schematic** (`F8`) to bring in the footprints and their connections. Repeat this step after changing the schematic.
3. Draw a closed outline on `Edge.Cuts`, place the footprints, route the tracks and refill copper zones. Run the Design Rules Checker (DRC) and inspect its markers for clearance violations and unrouted connections. Save the board.
4. To inspect fabrication output, plot the Gerber layers and generate drill files. Open both in the Gerber Viewer and check the outline, drill alignment, copper and silkscreen.

## Repeat the checks from a terminal

From the saved project’s directory, substitute its basename for `board`.
These KiCad 10 commands write separate text reports. The parity check also
compares the layout against the schematic so a missed `F8` update is visible.

```sh
kicad-cli sch erc --exit-code-violations --output erc.rpt board.kicad_sch
kicad-cli pcb drc --schematic-parity --exit-code-violations --output drc.rpt board.kicad_pcb
```

With `--exit-code-violations`, a reported violation gives a nonzero exit
status. Read the report to identify the affected pins, pads or tracks.
For offline help matching the installed version, run `kicad-cli sch erc --help`
or `kicad-cli pcb drc --help`.

The [KiCad project tutorial](https://docs.kicad.org/10.0/en/getting_started_in_kicad/getting_started_in_kicad.html)
illustrates the editor steps. The [KiCad CLI manual](https://docs.kicad.org/10.0/en/cli/cli.html)
documents both report commands.
