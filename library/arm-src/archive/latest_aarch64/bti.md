# BTI — Branch target identification

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bti.html)

This instruction is used to guard against the execution of instructions that are not the intended target of a branch.

Outside of a guarded memory region, a `BTI` instruction executes as a `NOP`. Within a guarded memory region, while *PSTATE*.BTYPE != 0b00, a `BTI` instruction compatible with the current value of PSTATE.BTYPE will not generate a Branch Target Exception and will allow execution of subsequent instructions within the memory region. For more information, see *PSTATE.BTYPE*.

The operand \<targets\> passed to a `BTI` instruction determines the values of *PSTATE*.BTYPE that the `BTI` instruction is compatible with.

### System class (FEAT_BTI)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0100 (CRm) | xx0 (op2) | 11111 |

#### Encoding

```asm
BTI {<targets>}
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_BTI) then EndOfDecode(Decode_NOP); end;

// Check branch target compatibility between BTI instruction and PSTATE.BTYPE
SetBTypeCompatible(BTypeCompatible_BTI(op2[2:1]));
```

## Assembler Symbols

- **`<targets>`**: Is the type of indirection, encoded in "op2[2:1]":

  | op2[2:1] | \<targets\> |
  | --- | --- |
  | 00 | [absent] |
  | 01 | c |
  | 10 | j |
  | 11 | jc |

## Operation

```asl
SetBTypeNext('00');
```
