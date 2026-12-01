# PACIASPPC — Pointer Authentication Code for return address, using key A

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/paciasppc.html)

This instruction calculates and inserts a Pointer Authentication Code for an instruction address, using two modifiers and key A.

The address is in X30.

The first modifier is in SP.

The second modifier is the value of PC.

A `PACIASPPC` instruction has an implicit `BTI` instruction. The implicit `BTI` instruction of a `PACIASPPC` instruction is always compatible with *PSTATE*.BTYPE == 0b01 and *PSTATE*.BTYPE == 0b10. Controls in *SCTLR_ELx* configure whether the implicit `BTI` instruction of a `PACIASPPC` instruction is compatible with *PSTATE*.BTYPE == 0b11. For more information, see *PSTATE.BTYPE*.

### Integer class (FEAT_PAuth_LR)

| 31 | 30 | 29 | 28 | 27..25 | 24..21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 1 | 0 (S) | 1 | 101 | 0110 | 00001 (opcode2) | 101000 (opcode) | 11111 (Rn) | 11110 (Rd) |

#### Encoding

```asm
PACIASPPC
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_PAuth_LR) then EndOfDecode(Decode_UNDEF); end;

let d : integer = 30;
if IsFeatureImplemented(FEAT_BTI) then
    // Check for branch target compatibility between PSTATE.BTYPE
    // and implicit branch target of PACIxSPPC instruction.
    let pacinst : PACInstType = PACIxSPPC;
    SetBTypeCompatible(BTypeCompatible_PAC(pacinst));
end;
```

## Operation

```asl
X{64}(d) = AddPACIA2(X{64}(d), SP{64}(), PC64());
```
