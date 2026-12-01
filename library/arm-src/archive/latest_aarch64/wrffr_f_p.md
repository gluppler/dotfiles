# WRFFR — Write the first-fault register

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/wrffr_f_p.html)

This instruction reads the source predicate register, and writes the value in the register to the first-fault register (FFR). This instruction is intended to restore a saved FFR and is not recommended for general use by applications.

This instruction requires that the source predicate contains a monotonic predicate value, in which starting from bit 0 there are zero or more 1 bits, followed only by 0 bits in any remaining bit positions. If the source is not a monotonic predicate value, then the resulting value in the FFR will be **UNPREDICTABLE**. It is not possible to generate a non-monotonic value in FFR when using `SETFFR` followed by first-fault or non-fault loads.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

### SVE class (FEAT_SVE)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17..16 | 15..12 | 11..9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | 00 (opc) | 101 | 0 | 00 | 1001 | 000 | Pn | 00000 |

#### Encoding

```asm
WRFFR <Pn>.B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) then EndOfDecode(Decode_UNDEF); end;
let n : integer = UInt(Pn);
```

## Assembler Symbols

- **`<Pn>`**: Is the name of the source scalable predicate register, encoded in the "Pn" field.

## Operation

```asl
CheckNonStreamingSVEEnabled();

let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let operand : bits(PL) = P{}(n);

let hsb : integer{} = HighestSetBit(operand);
if hsb < 0 || IsOnes(operand[hsb:0]) then
    FFR{PL}() = operand;
else // not a monotonic predicate
    FFR{PL}() = ARBITRARY : bits(PL);
end;
```
