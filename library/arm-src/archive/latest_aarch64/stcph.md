# STCPH — Store concurrent priority hint

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stcph.html)

This instruction signals to the memory system that if the next instruction in program order generates an Explicit Memory Write Effect, then there is a performance benefit if that Explicit Memory Write Effect is sequenced before Memory Effects from other threads of execution in the coherence order to the same location. For atomic instructions, there is a performance benefit if the corresponding Explicit Memory Read Effect is sequenced before Memory Effects from other threads of execution in the coherence order to the same location. This includes cases in which any instruction that conditionally performs a write generates an Explicit Memory Read Effect before it is known whether the write is performed.

### System class (FEAT_CMH)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0110 (CRm) | 100 (op2) | 11111 |

#### Encoding

```asm
STCPH
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_CMH) then EndOfDecode(Decode_NOP); end;
```

## Operation

```asl
Hint_StoreConcurrentPriority();
```
