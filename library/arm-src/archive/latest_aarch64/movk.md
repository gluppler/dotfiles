# MOVK — Move wide with keep

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/movk.html)

This instruction moves an optionally-shifted 16-bit immediate value into a register, keeping other bits unchanged.

| 31 | 30..29 | 28..23 | 22..21 | 20..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| sf | 11 (opc) | 100101 | hw | imm16 | Rd |

#### 32-bit encoding (sf == 0 && hw == 0x)

```asm
MOVK <Wd>, #<imm>{, LSL #<shift>}
```

#### 64-bit encoding (sf == 1)

```asm
MOVK <Xd>, #<imm>{, LSL #<shift>}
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

## Operation

```asl
var result : bits(datasize) = X{datasize}(d);

result[pos+15:pos] = imm;

X{datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
