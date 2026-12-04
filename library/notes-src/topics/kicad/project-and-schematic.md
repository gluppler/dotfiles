# Project Structure & Schematic ERC

On NixOS, open the board project’s `.kicad_pro` file in KiCad. The project settings, schematic (`.kicad_sch`), and board layout (`.kicad_pcb`) belong together. For offline work, keep any child sheets, project-specific symbol and footprint libraries, and their library tables (`sym-lib-table`, `fp-lib-table`) with the design.

## From Schematic to Layout

1. In the Schematic Editor, wire the symbols, give each part a unique reference, and assign its footprint.
2. Compare each symbol pin number with the corresponding footprint pad and the part datasheet.
3. Run the Electrical Rules Checker (ERC) to find problems such as an unconnected input or conflicting power pins.
4. Use **Tools → Update PCB from Schematic** (`F8`) to bring footprints and nets into the PCB Editor. Repeat `F8` after every schematic change.

## References

- KiCad project tutorial: <https://docs.kicad.org/10.0/en/getting_started_in_kicad/getting_started_in_kicad.html>
