# STSHH — Store shared hint

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stshh.html)

This instruction signals to the memory system that if the next instruction in program order generates an explicit write effect, then it is to a location that one or more other threads of execution will observe, and there is a performance benefit to ensuring that the updated value from the write to that location propagates to those other observers with minimal latency.

The thread of execution on the other observers might be polling the location using load or Load-Exclusive instructions, or may have executed a `PRFM IR` instruction targeting the location.

### System class (FEAT_PCDPHINT)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0110 (CRm) | 00x (op2) | 11111 |

#### Encoding

```asm
STSHH <policy>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_PCDPHINT) then EndOfDecode(Decode_NOP); end;
let stream : boolean = op2[0] == '1';
```

## Assembler Symbols

- **`<policy>`**: \<policy\> is one of:

  - **KEEP**: Signals to the memory system that there may be a performance benefit to retaining the updated location in the local cache of the updating PE.
  - **STRM**: Signals to the memory system that there may be a performance benefit to ensuring the updated location is not retained in the local cache of the updating PE.

  | op2[0] | \<policy\> |
  | --- | --- |
  | 0 | KEEP |
  | 1 | STRM |

## Operation

```asl
Hint_StoreShared(stream);
```
