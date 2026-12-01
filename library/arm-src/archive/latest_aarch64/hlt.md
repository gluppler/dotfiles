# HLT — Halt instruction

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/hlt.html)

This instruction can generate a Halt Instruction debug event, which causes entry into Debug state.

Within a guarded memory region, while *PSTATE*.BTYPE != 0b00, an `HLT` instruction that would cause entry into Debug state will not generate a Branch Target exception and will cause entry into Debug state as normal. For more information, see *PSTATE.BTYPE*.

| 31..29 | 28..26 | 25..24 | 23..21 | 20..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 00 | 010 (opc) | imm16 | 000 (op2) | 00 (LL) |

#### Encoding

```asm
HLT #<imm>
```

#### Decode

```asl
if EDSCR().HDE == '0' || !HaltingAllowed() then
    EndOfDecode(Decode_UNDEF);
elsif IsFeatureImplemented(FEAT_BTI) then
    SetBTypeCompatible(TRUE);
end;
```

## Assembler Symbols

- **`<imm>`**: Is a 16-bit unsigned immediate, in the range 0 to 65535, encoded in the "imm16" field.

## Operation

```asl
let is_async : boolean = FALSE;
let fault : FaultRecord = NoFault();
Halt(DebugHalt_HaltInstruction, is_async, fault);
```
