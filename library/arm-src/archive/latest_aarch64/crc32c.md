# CRC32CB, CRC32CH, CRC32CW, CRC32CX — CRC32C checksum

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/crc32c.html)

This instruction performs a cyclic redundancy check (CRC) calculation on a value held in a general-purpose register. It takes an input CRC value in the first source operand, performs a CRC on the input value in the second source operand, and returns the output CRC value. The second source operand can be 8, 16, 32, or 64 bits. To align with common usage, the bit order of the values is reversed as part of the operation, and the polynomial 0x1EDC6F41 is used for the CRC calculation.

In an Armv8.0 implementation, this is an **OPTIONAL** instruction. From Armv8.1, it is mandatory for all implementations to implement this instruction.

> #### Note
>
> ID_AA64ISAR0_EL1.CRC32 indicates whether this instruction is supported.

### CRC class (FEAT_CRC32)

| 31 | 30 | 29 | 28..21 | 20..16 | 15..13 | 12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 | 0 (S) | 11010110 | Rm | 010 | 1 (C) | sz | Rn | Rd |

#### CRC32CB encoding (sf == 0 && sz == 00)

```asm
CRC32CB <Wd>, <Wn>, <Wm>
```

#### CRC32CH encoding (sf == 0 && sz == 01)

```asm
CRC32CH <Wd>, <Wn>, <Wm>
```

#### CRC32CW encoding (sf == 0 && sz == 10)

```asm
CRC32CW <Wd>, <Wn>, <Wm>
```

#### CRC32CX encoding (sf == 1 && sz == 11)

```asm
CRC32CX <Wd>, <Wn>, <Xm>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_CRC32) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
if sf == '1' && sz != '11' then EndOfDecode(Decode_UNDEF); end;
if sf == '0' && sz == '11' then EndOfDecode(Decode_UNDEF); end;
let size : integer{} = 8 << UInt(sz);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose accumulator output register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose accumulator input register, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the general-purpose data source register, encoded in the "Rm" field.
- **`<Xm>`**: Is the 64-bit name of the general-purpose data source register, encoded in the "Rm" field.

## Operation

```asl
let acc : bits(32) = X{32}(n);       // accumulator
let val : bits(size) = X{size}(m);   // input value
let poly : bits(32) = 0x1EDC6F41[:32];

let tempacc : bits(32+size) = BitReverse{32}(acc)::Zeros{size};
let tempval : bits(size+32) = BitReverse{size}(val)::Zeros{32};

// Poly32Mod2 on a bitstring does a polynomial Modulus over {0,1} operation
X{32}(d) = BitReverse{32}(Poly32Mod2{32+size}(tempacc XOR tempval, poly));
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
