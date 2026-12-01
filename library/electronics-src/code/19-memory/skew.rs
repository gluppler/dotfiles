// Inside a DDR byte lane each data bit is captured by the lane's strobe, so the bits must arrive together. A bit
// lasts one unit interval, UI = 1 / transfer rate; suppose the board may spend a tenth of it on differences
// between the lengths of a lane's traces. Signals travel at c / sqrt(er_eff): about 6.7 ps per mm buried in FR-4
// stripline (er 4.0) and 5.8 ps per mm on outer-layer microstrip (er_eff 3.0). The allowed difference in length is
// the budget divided by the delay per mm; one whole bit is UI / delay long on the board.
fn main() {
    let c = 0.299792458;
    let (strip, micro): (f64, f64) = (4.0f64.sqrt() / c, 3.0f64.sqrt() / c);
    println!("delay: stripline {:.3} ps/mm, microstrip {:.3} ps/mm; budget 10 % of a UI", strip, micro);
    println!("part        UI ps  budget ps  stripline mm  microstrip mm  mils  one bit, mm");
    let parts = [("DDR3-1600", 1600.0), ("DDR4-2400", 2400.0), ("DDR4-3200", 3200.0), ("DDR5-4800", 4800.0),
                 ("DDR5-6400", 6400.0), ("LPDDR5-8533", 8533.0)];
    for (name, rate) in parts {
        let ui: f64 = 1e6 / rate;
        let budget = ui / 10.0;
        println!("{:<11}{:7.2}{:11.3}{:14.2}{:15.2}{:6.0}{:13.1}", name, ui, budget, budget / strip, budget / micro,
                 budget / strip / 0.0254, ui / strip);
    }
}
