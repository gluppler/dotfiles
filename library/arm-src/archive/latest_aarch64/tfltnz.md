# TFLTNZ — Test bit and fault if nonzero

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/tfltnz.html)

This instruction compares the value of a bit in a general-purpose register with zero, and conditionally generates a Conditional fault exception if the comparison is not equal. This instruction does not affect condition flags.

### Fault class (FEAT_CFLT)

| 31 | 30..29 | 28..26 | 25..24 | 23..19 | 18..12 | 11..10 | 9..6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| b5 | 11 | 101 | 10 | b40 | 0000000 | imm2 | 1001 | 1 (op) | Rt |

#### Encoding

```asm
TFLTNZ #<reason>, <R><t>, #<imm>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_CFLT) then EndOfDecode(Decode_UNDEF); end;

let datasize : integer{} = 32 << UInt(b5);
let t : integer = UInt(Rt);
let bit_pos : integer = UInt(b5::b40);
let reason : bits(16) = ZeroExtend{}(imm2);
```

## Assembler Symbols

- **`<reason>`**: Is a 2-bit unsigned immediate, in the range 0 to 3, encoded in the "imm2" field.
- **`<R>`**: Is a width specifier, encoded in "b5":

  | b5 | \<R\> |
  | --- | --- |
  | 0 | W |
  | 1 | X |

  In assembler source code an 'X' specifier is always permitted, but a 'W' specifier is permitted only when the bit number is less than 32.
- **`<t>`**: Is the number [0-30] of the general-purpose register to be tested or the name ZR (31), encoded in the "Rt" field.
- **`<imm>`**: Is the bit number to be tested, in the range 0 to 63, encoded in "b5:b40".

## Operation

```asl
CheckCFLTEnabled();

let operand : bits(datasize) = X{}(t);

if operand[bit_pos] != '0' then
    let isflt : boolean = FALSE;
    AArch64_ConditionalFault(isflt, reason);
end;
```
