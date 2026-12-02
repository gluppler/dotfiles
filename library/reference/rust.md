# Rust: errors and closures

`checked_add` returns `None` on overflow. Converting that to a `Result` gives the
caller an error it can propagate with `?`.

```rust
fn increment(value: u32) -> Result<u32, &'static str> {
    value.checked_add(1).ok_or("counter overflow")
}

fn visit(values: &[u32], mut callback: impl FnMut(u32)) {
    for &value in values {
        callback(value);
    }
}

fn main() -> Result<(), &'static str> {
    let next = increment(41)?;
    let mut total = 0;
    visit(&[next, 8], |value| total += value);
    assert_eq!(total, 50);
    Ok(())
}
```

`FnMut` permits the closure to update captured state. The callback runs before
`visit` returns; this example does not store it or move it to another thread.

Run this example from a shell with Rust using `rustc example.rs -o example`
and `./example`. The offline library pins the Rust HTML documentation as
`doc-rust-docs` in `library/sources.lock`. In an extracted copy, open
`share/doc/rust/html/index.html` under the archive's `rust-docs/` component.
Choose **Standard Library** for API signatures or **The Rust Programming
Language** for ownership, traits and error handling.

For firmware, see the [embedded development guide](embedded.md) for target
selection and testing host-side logic.
