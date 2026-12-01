# MOVZ — Move wide with zero

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/movz.html)

This instruction moves an optionally-shifted 16-bit immediate value to a register.

This instruction is used by the alias [MOV (wide immediate)](mov_movz.md).

| 31 | 30..29 | 28..23 | 22..21 | 20..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| sf | 10 (opc) | 100101 | hw | imm16 | Rd |

#### 32-bit encoding (sf == 0 && hw == 0x)

```asm
MOVZ <Wd>, #<imm>{, LSL #<shift>}
```

#### 64-bit encoding (sf == 1)

```asm
MOVZ <Xd>, #<imm>{, LSL #<shift>}
```

#### Decode (all encodings)

```asl
if sf == '0' && hw[1] == '1' then EndOfDecode(Decode_UNDEF); end;

let d : integer = UInt(Rd);
let datasize : integer{} = 32 << UInt(sf);
let imm : bits(16) = imm16;
let pos : integer{} = UInt(hw) << 4;
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<imm>`**: Is the 16-bit unsigned immediate, in the range 0 to 65535, encoded in the "imm16" field.
- **`<shift>`**: For the "32-bit" variant: is the amount by which to shift the immediate left, either 0 (the default) or 16, encoded in the "hw" field as \<shift\>/16.
- **`<shift>`**: For the "64-bit" variant: is the amount by which to shift the immediate left, either 0 (the default), 16, 32, or 48, encoded in the "hw" field as \<shift\>/16.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [MOV (wide immediate)](mov_movz.md) | `!(IsZero(imm16) && hw != '00')` |

## Operation

```asl
var result : bits(datasize) = Zeros{};

result[pos+15:pos] = imm;

X{datasize}(d) = result;
```
