# USDOT (by element) — Dot product with unsigned and signed integers (vector, by element)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/usdot_advsimd_elt.html)

This instruction performs the dot product of the four unsigned 8-bit integer values in each 32-bit element of the first source register with the four signed 8-bit integer values in an indexed 32-bit element of the second source register, accumulating the result into the corresponding 32-bit element of the destination register.

From Armv8.2 to Armv8.5, this is an **OPTIONAL** instruction. From Armv8.6 it is mandatory for implementations that include Advanced SIMD to support it. ID_AA64ISAR1_EL1.I8MM indicates whether this instruction is supported.

### Vector class (FEAT_I8MM)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23 | 22 | 21 | 20 | 19..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0 (U) | 0 | 111 | 1 | 1 (US) | 0 | L | M | Rm | 1111 (opcode) | H | 0 | Rn | Rd |

#### Encoding

```asm
USDOT <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.4B[<index>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_I8MM) then EndOfDecode(Decode_UNDEF); end;
let n : integer = UInt(Rn);
let m : integer = UInt(M::Rm);
let d : integer = UInt(Rd);
let i : integer = UInt(H::L);
let datasize : integer{} = 64 << UInt(Q);
let elements : integer = datasize DIV 32;
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP third source and destination register, encoded in the "Rd" field.
- **`<Ta>`**: Is an arrangement specifier, encoded in "Q":

  | Q | \<Ta\> |
  | --- | --- |
  | 0 | 2S |
  | 1 | 4S |
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Tb>`**: Is an arrangement specifier, encoded in "Q":

  | Q | \<Tb\> |
  | --- | --- |
  | 0 | 8B |
  | 1 | 16B |
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "M:Rm" fields.
- **`<index>`**: Is the immediate index of a group of four 8-bit values, in the range 0 to 3, encoded in the "H:L" fields.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand1 : bits(datasize) = V{}(n);
let operand2 : bits(128) = V{}(m);
let operand3 : bits(datasize) = V{}(d);
var result : bits(datasize);

for e = 0 to elements-1 do
    var res : bits(32) = operand3[e*:32];
    for b = 0 to 3 do
        let element1 : integer = UInt(operand1[(4 * e + b)*:8]);
        let element2 : integer = SInt(operand2[(4 * i + b)*:8]);
        res = res + element1 * element2;
    end;
    result[e*:32] = res;
end;
V{datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
