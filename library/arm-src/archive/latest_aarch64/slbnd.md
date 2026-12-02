# SLBND — Scoped release boundary

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/slbnd.html)

This instruction signals to the memory system that a corresponding instruction with Release semantics or `DMB` instruction will subsequently occur in program order, and if that corresponding instruction defines a Barrier scope with the `SLBND` instruction, then these instructions do not create a Barrier-ordered-before relationship between any Effect in program order before the `SLBND` instruction and any of the following:

- The Effect with Release semantics.
- Any Effect in program order after the DMB Effect.

### System class (FEAT_RLCS)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0111 (CRm) | 000 (op2) | 11111 |

#### Encoding

```asm
SLBND
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_RLCS) then EndOfDecode(Decode_NOP); end;
```

## Operation

```asl
Hint_ScopedReleaseBoundary();
```
