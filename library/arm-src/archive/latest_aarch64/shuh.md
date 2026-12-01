# SHUH — Shared update hint

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/shuh.html)

This instruction signals to the memory system that if the next instruction in program order generates an Explicit Memory Effect, then it is to a location that one or more other threads of execution are likely to subsequently update, and there is a performance benefit to ensuring subsequent updates by other threads of execution complete with minimal latency.

> #### Note
>
> This instruction might increase the latency of subsequent accesses to the location by the executing PE.

### System class (FEAT_CMH)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0110 (CRm) | 01x (op2) | 11111 |

#### Encoding

```asm
SHUH {PH}
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_CMH) then EndOfDecode(Decode_NOP); end;
let priority : boolean = op2[0] == '1';
```

## Assembler Symbols

- **`PH`**: Is a priority hint. If present, it additionally provides the same hint as the STCPH instruction, and is encoded in "op2[0]":

  | op2[0] | PH |
  | --- | --- |
  | 0 | [absent] |
  | 1 | [present] |

## Operation

```asl
Hint_SharedUpdate(priority);
```
