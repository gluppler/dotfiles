// A SEC-DED Hamming code: single error correcting, double error detecting. Eight data bits sit at positions 3, 5,
// 6, 7, 9, 10, 11 and 12 of a codeword; the check bit at position 1, 2, 4 or 8 makes even the parity of every
// position with that bit set in its number. On reading, the XOR of the numbers of all positions holding a 1 is
// the syndrome: zero if nothing changed, otherwise the number of the flipped bit. An overall parity bit at
// position 0 tells one error (parity wrong) from two (parity right, syndrome not zero), which can be detected
// but not corrected. A k-bit word needs r check bits with 2^r >= k + r + 1, plus the parity bit. The Verilog
// modules secded_enc and secded_dec are the hardware: XOR trees.
const DATA: [u32; 8] = [3, 5, 6, 7, 9, 10, 11, 12];

fn encode(d: u32) -> u32 {
    let mut c = 0u32;
    for (k, pos) in DATA.iter().enumerate() {
        if d >> k & 1 == 1 {
            c |= 1 << pos;
        }
    }
    for p in [1u32, 2, 4, 8] {
        let mut bit = 0;
        for i in 1..13 {
            if i & p != 0 && c >> i & 1 == 1 {
                bit ^= 1;
            }
        }
        c |= bit << p;
    }
    let mut bit = 0;
    for i in 1..13 {
        bit ^= c >> i & 1;
    }
    c | bit
}

fn decode(mut c: u32) -> (u32, u32, u32, String) {
    let (mut s, mut parity) = (0u32, 0u32);
    for i in 0..13 {
        if c >> i & 1 == 1 {
            parity ^= 1;
            s ^= i;
        }
    }
    let status = if parity == 1 && s <= 12 {
        c ^= 1 << s;
        format!("corrected bit {}", s)
    } else if parity == 1 {
        "uncorrectable".to_string()
    } else if s != 0 {
        "double error".to_string()
    } else {
        "ok".to_string()
    };
    let mut d = 0;
    for (k, pos) in DATA.iter().enumerate() {
        d |= (c >> pos & 1) << k;
    }
    (d, s, parity, status)
}

fn main() {
    let code = encode(0xA5);
    println!("data a5 -> codeword {:013b} (bit 12 on the left)", code);
    println!("change                 codeword       syndrome  parity  result");
    let cases: [(&str, u32); 7] = [("none", 0), ("bit 0, the parity bit", 1), ("bit 3, data bit 0", 1 << 3),
                                   ("bit 8, a check bit", 1 << 8), ("bit 12, data bit 7", 1 << 12),
                                   ("bits 3 and 5", 1 << 3 | 1 << 5), ("bits 1 and 2", 1 << 1 | 1 << 2)];
    for (name, flips) in cases {
        let (d, s, parity, status) = decode(code ^ flips);
        println!("{:<23}{:013b}{:10}{:8}  {}, data {:02x}", name, code ^ flips, s, parity, status, d);
    }
    let (mut fixed, mut caught) = (0, 0);
    for d in 0..256u32 {
        let c = encode(d);
        for i in 0..13 {
            if decode(c ^ 1 << i).0 == d {
                fixed += 1;
            }
            for j in i + 1..13 {
                if decode(c ^ 1 << i ^ 1 << j).3 == "double error" {
                    caught += 1;
                }
            }
        }
    }
    println!("all 256 bytes: {} of {} single errors corrected, {} of {} double errors detected", fixed, 256 * 13,
             caught, 256 * 78);
    println!("data bits  check bits  codeword  overhead %");
    let mut k = 8;
    while k <= 256 {
        let mut r = 1;
        while 1 << r < k + r + 1 {
            r += 1;
        }
        println!("{:9}{:12}{:10}{:12.1}", k, r + 1, k + r + 1, (r + 1) as f64 * 100.0 / k as f64);
        k *= 2;
    }
}
