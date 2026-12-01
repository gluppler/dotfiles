# WFIT — Wait for interrupt with timeout

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/wfit.html)

This instruction provides a hint that the PE can enter a low-power state and remain there until either a local timeout event or a wakeup event occurs. For more information, see *Wait For Interrupt*.

As described in *Wait For Interrupt*, the execution of a `WFIT` instruction that would otherwise cause entry to a low-power state can be trapped to a higher Exception level.

### System class (FEAT_WFxT)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110001 | 0000 (CRm) | 001 (op2) | Rd |

#### Encoding

```asm
WFIT <Xt>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_WFxT) then EndOfDecode(Decode_UNDEF); end;

let d : integer = UInt(Rd);
```

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rd" field.

## Operation

```asl
let localtimeout : integer = UInt(X{64}(d));

if Halted() && ConstrainUnpredictableBool(Unpredictable_WFxTDEBUG) then
    ExecuteAsNOP();
end;

Hint_WFIT(localtimeout);
```
