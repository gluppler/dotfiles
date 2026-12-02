# Electronics guide: coverage and gaps

> **Superseded on 2026-12-01.** The owner's original library requests were found and are quoted in
> [library/REQUIREMENTS.md](../../library/REQUIREMENTS.md); contents and gaps are in
> [library/INVENTORY.md](../../library/INVENTORY.md). This page is kept as the earlier analysis.

* **Date:** 2026-12-01
* **Status:** Draft for the owner. The chapter list in "Proposed additions" needs the owner's confirmation before any writing starts.

## What the owner expected

Owner, 2026-12-01: "im not sure if the offline docs cover the full electrical
engineering content i asked for like the black magic smith chart etc".

The original topic request is not recorded anywhere this project can read.
`freebsd-dotfiles/docs/PLANS.md` lines 313-317 only summarise the guide ("from
DC circuits through signals, control and robotics to PCBs and badges"). The
words "Smith chart" and "black magic" do not appear in the freebsd or linux
project plans, in this account's earlier Claude sessions for those projects,
or in the Codex prompt history. So the guide was never briefed on them.

"Black magic" most likely refers to Howard Johnson and Martin Graham's *High-Speed
Digital Design: A Handbook of Black Magic*: signal integrity on fast digital
boards. Together with the Smith chart it points at RF and high-speed design.
*Needs the owner's confirmation.*

## What the guide covers today

Section headings from the 13 generated pages:

| Chapter | Sections |
| --- | --- |
| 01 Symbols | Every common schematic symbol with its reference letter |
| 02 DC | Ohm, Kirchhoff, series/parallel, dividers, Thévenin/Norton, superposition, node analysis, maximum power transfer, real sources |
| 03 AC | Capacitors, inductors, time constants, sine waves, phasors and impedance, RC filters and Bode plots, second-order circuits and resonance, AC power |
| 04 Semiconductors | PN junction, diodes, rectifiers, BJTs, MOSFETs, CMOS inverter, H-bridge |
| 05 Op-amps | Feedback, inverting and non-inverting, sums, integrators, active filters, comparators and Schmitt triggers, real op-amps, sensors |
| 06 Digital | Logic levels, gates, Boolean algebra, Karnaugh maps, binary arithmetic, muxes, latches and flip-flops, counters, state machines |
| 07 Signals and control | PWM, square-wave spectra, sampling and aliasing, ADCs, smoothing, transfer functions and stability, feedback, PID |
| 08 Robotics | Rotations, arm kinematics, Jacobians and singularities, odometry, DC motors, encoders, servos and steppers, sensor fusion, Kalman filter, A* |
| 09 Interfaces | Pins, debouncing, level shifting, UART, I2C, SPI, regulators, batteries and sleep, decoupling and clocks, input protection, sensors |
| 10 PCB | Stack-ups, track width, return currents, decoupling placement, controlled impedance, footprints, design rules, fab files, bring-up |
| 11 Badges | Board art, add-ons, Tildagon hexpansions, charlieplexing, addressable LEDs, key matrices, touch pads, lithium charging, projects |
| 12 Formulas | Every named equation, linked to where it is explained |

## Missing

Searched over the text of all 13 pages on 2026-12-01. Zero hits unless noted.

| Area | Missing topics |
| --- | --- |
| Transmission lines and the Smith chart | Smith chart; reflection coefficient; VSWR and return loss; standing waves; telegrapher's equations; stubs and quarter-wave transformers. Transmission lines appear only as a rule of thumb inside "Controlled impedance" |
| RF | dB, dBm and link budgets as a topic (dB appears 3 times); L-network and other matching; S-parameters; antennas (2 passing mentions); mixers; PLLs and oscillators (2 mentions); RF filters; noise figure |
| High-speed signal integrity ("black magic") | Rise time and bandwidth; reflections and termination schemes; ringing; crosstalk; ground bounce; eye diagrams; skin effect and dielectric loss; differential pairs; power-distribution impedance |
| Signals and systems mathematics | Fourier series and transform; Laplace; z-transform; convolution; FIR and IIR digital filters |
| Power conversion | Buck and boost converters in depth (1-2 mentions); inductor and capacitor selection; efficiency; thermal design |
| EMC and ESD | Only "Protecting inputs" exists |
| Measurement | Oscilloscope use and probing; logic analyser; multimeter; function generator; spectrum analyser and SDR |
| Hardware hacking | Finding UART consoles on devices; JTAG and SWD discovery and debugging; SPI and I2C flash and EEPROM dumping; bus sniffing with a logic analyser; fault injection (voltage and clock glitching); power-analysis side channels; firmware extraction and analysis; CAN bus |
| Digital design | FPGAs and HDL; setup and hold timing; metastability; clock domain crossing |
| Practice | No quizzes, worked exercises, tests or exams in any chapter (see the historical audit) |

## Proposed additions (to confirm)

Each chapter is drawn and animated like the existing ones. Each gets
questions, worked answers, hints and a timed exam once the practice layer
works.

1. **Transmission lines**: waves on a line, Z0, reflections, standing waves, VSWR, return loss, termination.
2. **The Smith chart**: an interactive chart. Drag a load impedance and watch the reflection coefficient, VSWR and admittance; step through L-network and stub matching. This is what `runtime.js` was built to support.
3. **RF building blocks**: dB and dBm, link budgets, S-parameters, matching networks, antennas, oscillators, PLLs, mixers, noise.
4. **High-speed signal integrity**: rise time and bandwidth, reflections and termination, crosstalk, ground bounce, eye diagrams, losses, differential pairs, power distribution.
5. **Signals and systems**: Fourier, Laplace, z-transform, convolution, FIR and IIR filters.
6. **Power conversion**: buck, boost, buck-boost, component selection, efficiency, thermal limits.
7. **EMC and ESD**.
8. **Measurement**: oscilloscope, probes, logic analyser, multimeter, function generator, spectrum analyser, SDR.
9. **Hardware hacking** (on your own devices or with permission): UART and JTAG/SWD discovery, flash and EEPROM dumping, bus sniffing, glitching, side channels, firmware extraction.
10. **Digital design**: FPGA basics, HDL, timing, metastability, clock domains.

Existing chapters stay as they are; the formula sheet gains every new named equation.

## Books the owner already has

`/Users/gluppler/Downloads/dotfiles-project/` holds a personal copy of *The
Art of Electronics* (3rd edition) and its two index PDFs. Copyrighted books
like this, and *High-Speed Digital Design* if the owner owns it, stay out of
Git. The proposal's library module can list PDFs from a local folder on each
machine instead.
