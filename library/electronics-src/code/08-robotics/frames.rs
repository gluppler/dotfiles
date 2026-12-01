//! Points between frames in two dimensions: rotation, homogeneous transforms, chains of them,
//! the inverse as a transpose, and why the order of transforms matters.
use std::f64::consts::PI;

type M3 = [[f64; 3]; 3];

/// Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
fn tidy(x: f64) -> f64 {
    if x.abs() < 1e-9 {
        0.0
    } else {
        x
    }
}

/// The homogeneous transform of a frame turned by `degrees` and moved by (tx, ty).
fn transform(degrees: f64, tx: f64, ty: f64) -> M3 {
    let a = degrees * PI / 180.0;
    let (c, s) = (a.cos(), a.sin());
    [[c, -s, tx], [s, c, ty], [0.0, 0.0, 1.0]]
}

fn multiply(a: &M3, b: &M3) -> M3 {
    let mut out = [[0.0; 3]; 3];
    for i in 0..3 {
        for j in 0..3 {
            let mut total = 0.0;
            for k in 0..3 {
                total += a[i][k] * b[k][j];
            }
            out[i][j] = total;
        }
    }
    out
}

/// [x0, y0, 1] = T [x1, y1, 1]
fn apply(t: &M3, x: f64, y: f64) -> (f64, f64) {
    (t[0][0] * x + t[0][1] * y + t[0][2], t[1][0] * x + t[1][1] * y + t[1][2])
}

/// R^-1 = R^T, and the move undone in the turned frame: -R^T t.
fn inverse(t: &M3) -> M3 {
    let (tx, ty) = (t[0][2], t[1][2]);
    [
        [t[0][0], t[1][0], -(t[0][0] * tx + t[1][0] * ty)],
        [t[0][1], t[1][1], -(t[0][1] * tx + t[1][1] * ty)],
        [0.0, 0.0, 1.0],
    ]
}

fn show(name: &str, t: &M3) {
    println!("{name}");
    for row in t {
        println!("  [{:8.4} {:8.4} {:8.4}]", tidy(row[0]), tidy(row[1]), tidy(row[2]));
    }
}

fn main() {
    for degrees in [0, 30, 60, 90] {
        let (x, y) = apply(&transform(degrees as f64, 6.0, 2.0), 3.0, 1.0);
        println!(
            "body frame at (6, 2) turned {degrees:2} degrees: body point (3, 1) is world ({:.4}, {:.4})",
            tidy(x),
            tidy(y)
        );
    }
    let t01 = transform(90.0, 4.0, 0.0); // frame 1 in the world: turned 90 degrees, at (4, 0)
    let t12 = transform(-45.0, 2.0, 0.0); // frame 2 in frame 1: turned -45 degrees, 2 along frame 1's x axis
    let t02 = multiply(&t01, &t12);
    show("0T2 = 0T1 1T2:", &t02);
    let (x, y) = apply(&t02, 1.0, 0.0);
    println!("frame 2's point (1, 0) in the world: ({:.4}, {:.4})", tidy(x), tidy(y));
    let (bx, by) = apply(&inverse(&t02), x, y);
    println!("and back through the inverse: ({:.4}, {:.4})", tidy(bx), tidy(by));
    show("T T^-1:", &multiply(&t02, &inverse(&t02)));
    let (turn, shift) = (transform(90.0, 0.0, 0.0), transform(0.0, 2.0, 0.0));
    let (x1, y1) = apply(&multiply(&shift, &turn), 1.0, 0.0);
    let (x2, y2) = apply(&multiply(&turn, &shift), 1.0, 0.0);
    println!("(1, 0) turned 90 degrees, then moved 2 along x: ({:.4}, {:.4})", tidy(x1), tidy(y1));
    println!("(1, 0) moved 2 along x, then turned 90 degrees: ({:.4}, {:.4})", tidy(x2), tidy(y2));
}
