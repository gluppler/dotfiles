// Dies per wafer, yield and cost. A round wafer of diameter d holds about N = pi (d/2)^2 / A - pi d / sqrt(2 A)
// dies of area A; the second term counts the partial dies lost round the edge. Random defects, D0 per unit area,
// spoil dies. With defects that cluster, the yield is Y = (1 + D0 A / alpha)^-alpha with alpha about 2; the
// Poisson model, which assumes no clustering, gives the lower Y = exp(-D0 A). Each good die costs the wafer's
// price over N Y, so the cost of a die grows faster than its area. Moore's law: the transistors on a chip
// doubled about every two years, N(t) = N0 2^((t - t0) / 2).
use std::f64::consts::PI;

fn main() {
    let (d, wafer, d0): (f64, f64, f64) = (300.0, 17000.0, 0.001);
    let areas: [f64; 5] = [25.0, 100.0, 200.0, 400.0, 800.0];
    let mut cost = [0.0f64; 5];
    println!("300 mm wafer costing 17000 dollars, 0.1 defects per square cm:");
    println!("    area   dies   yield  Poisson   good dies   dollars per good die");
    for (i, &area) in areas.iter().enumerate() {
        let dies = (PI * (d / 2.0).powf(2.0) / area - PI * d / (2.0 * area).sqrt()) as i64;
        let y = (1.0 + d0 * area / 2.0).powf(-2.0);
        let poisson = (-d0 * area).exp();
        let good = dies as f64 * y;
        cost[i] = wafer / good;
        println!("  {:4.0} mm2 {:5} {:6.1} % {:6.1} % {:10.1} {:10.2}", area, dies, y * 100.0, poisson * 100.0, good,
                 wafer / good);
    }
    let mono = (cost[4] + 120.0) / 0.99;
    let chiplets = (4.0 * cost[2] + 260.0) / 0.97;
    println!("one 800 mm2 die in a $120 package, 99 % assembly yield: {:.2} dollars", mono);
    println!("four tested 200 mm2 chiplets in a $260 package, 97 % assembly yield: {:.2} dollars", chiplets);
    println!("Moore's law, doubling every two years from 2300 transistors in 1971:");
    let mut year = 1971;
    while year <= 2021 {
        println!("  {}: {:.0}", year, 2300.0 * 2.0f64.powf((year - 1971) as f64 / 2.0));
        year += 10;
    }
}
