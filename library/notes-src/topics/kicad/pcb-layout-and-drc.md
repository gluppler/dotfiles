# PCB Layout, Constraints & DRC

In the PCB Editor, open **Board Setup** and enter the board maker’s minimum clearance, track width, annular ring, and via drill limits before routing.

## Layout & Verification Checklist

1. Draw a closed board outline on `Edge.Cuts`.
2. Place connectors, mounting holes, decoupling capacitors, and crystal/RF components first.
3. Route differential pairs and controlled-impedance traces cleanly over uninterrupted ground reference planes.
4. Refill copper zones (`B`) and stitch ground vias around high-speed and RF perimeters.
5. Run the Design Rules Checker (DRC) and inspect all markers for clearance violations, silkscreen-over-pad issues, and unrouted nets. Save the board.
