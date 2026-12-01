//! A* and Dijkstra's algorithm on the grid in the figure: the path, its length, and how many
//! cells each expands. With h = 0, A* is Dijkstra's algorithm.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

const MAP: [&str; 13] = [
    ".....................",
    ".....................",
    "......#####..........",
    "..........#..........",
    "..........#....#.....",
    "..........#....#.....",
    "S.........#....#....G",
    "..........#....#.....",
    "..........#....#.....",
    "..........#..........",
    "......#####..........",
    ".....................",
    ".....................",
];
const W: i32 = 21;
const H: i32 = 13;

fn cell(x: i32, y: i32) -> u8 {
    MAP[y as usize].as_bytes()[x as usize]
}

fn find(c: u8) -> (i32, i32) {
    for y in 0..H {
        for x in 0..W {
            if cell(x, y) == c {
                return (x, y);
            }
        }
    }
    unreachable!()
}

/// Returns the path length, the cells expanded, and a picture: + expanded, * on the path.
fn search(use_h: bool) -> (i32, i32, Vec<String>) {
    let ((sx, sy), (gx, gy)) = (find(b'S'), find(b'G'));
    // Manhattan distance to the goal, or 0 for Dijkstra.
    let h = |x: i32, y: i32| if use_h { (x - gx).abs() + (y - gy).abs() } else { 0 };
    let at = |x: i32, y: i32| (y * W + x) as usize;
    let mut cost = vec![1_000_000; (W * H) as usize];
    let mut came = vec![(0, 0); (W * H) as usize];
    let mut closed = vec![false; (W * H) as usize];
    cost[at(sx, sy)] = 0;
    // (f, h, x, y): the lowest f first, then the lowest h.
    let mut frontier = BinaryHeap::from([Reverse((h(sx, sy), h(sx, sy), sx, sy))]);
    let mut expanded = 0;
    while let Some(Reverse((_, _, x, y))) = frontier.pop() {
        if closed[at(x, y)] {
            continue; // already expanded by a cheaper route
        }
        closed[at(x, y)] = true;
        expanded += 1;
        if (x, y) == (gx, gy) {
            break;
        }
        for (nx, ny) in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)] {
            if (0..W).contains(&nx) && (0..H).contains(&ny) && cell(nx, ny) != b'#' && cost[at(x, y)] + 1 < cost[at(nx, ny)]
            {
                cost[at(nx, ny)] = cost[at(x, y)] + 1;
                came[at(nx, ny)] = (x, y);
                frontier.push(Reverse((cost[at(nx, ny)] + h(nx, ny), h(nx, ny), nx, ny)));
            }
        }
    }
    let mut picture: Vec<Vec<u8>> =
        (0..H).map(|y| (0..W).map(|x| if closed[at(x, y)] { b'+' } else { cell(x, y) }).collect()).collect();
    let (mut x, mut y) = came[at(gx, gy)];
    while (x, y) != (sx, sy) {
        picture[y as usize][x as usize] = b'*';
        (x, y) = came[at(x, y)];
    }
    picture[sy as usize][sx as usize] = b'S';
    picture[gy as usize][gx as usize] = b'G';
    let rows = picture.into_iter().map(|row| String::from_utf8(row).unwrap()).collect();
    (cost[at(gx, gy)], expanded, rows)
}

fn main() {
    let (length, dijkstra, left) = search(false);
    println!("Dijkstra (h = 0): path of {length} steps, {dijkstra} cells expanded");
    let (length, astar, right) = search(true);
    println!("A* (Manhattan):   path of {length} steps, {astar} cells expanded");
    for y in 0..H as usize {
        println!("{}   {}", left[y], right[y]);
    }
}
