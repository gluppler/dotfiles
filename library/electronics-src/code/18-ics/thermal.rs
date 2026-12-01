// How hot a chip runs. On a board in still air, T_J = T_A + theta_JA P, where theta_JA was measured on a
// standard test board and only approximates yours. Measured from the top of a running package,
// T_J = T_T + psi_JT P: psi_JT is small because most of the heat leaves through the board, not the top, so
// using theta_JC there overstates the junction temperature. With a heatsink the path is
// theta_JC + theta_CS + theta_SA.
fn main() {
    let packages: [(&str, f64); 6] = [("SOT-23-5", 200.0), ("SOIC-8", 120.0), ("TSSOP-20", 85.0), ("LQFP-64", 50.0),
                                      ("QFN-32, pad soldered, vias", 30.0), ("BGA-256", 22.0)];
    let (ta, tmax): (f64, f64) = (50.0, 125.0);
    println!("junction temperature in 50 C air; limit 125 C");
    println!("  package                       theta_JA    0.5 W    1.5 W   most power");
    for &(name, theta) in packages.iter() {
        let mut row = format!("  {:<28}{:6.0} C/W", name, theta);
        for watts in [0.5f64, 1.5] {
            let tj = ta + theta * watts;
            if tj <= tmax {
                row += &format!(" {:6.1} C", tj);
            } else {
                row += "  too hot";
            }
        }
        println!("{} {:7.2} W", row, (tmax - ta) / theta);
    }
    let (tt, psi, thetajc, watts): (f64, f64, f64, f64) = (71.0, 0.6, 8.0, 2.5);
    println!("top of a BGA at {:.1} C losing {:.1} W: junction {:.1} C with psi_JT {:.1}; wrongly {:.1} C with theta_JC {:.0}",
             tt, watts, tt + psi * watts, psi, tt + thetajc * watts, thetajc);
    let (jc, cs, sa, w, air): (f64, f64, f64, f64, f64) = (3.0, 0.4, 8.0, 6.0, 40.0);
    println!("6 W processor with a heatsink in 40 C air: {:.1} C; with a fan making theta_SA 3 C/W: {:.1} C",
             air + w * (jc + cs + sa), air + w * (jc + cs + 3.0));
}
