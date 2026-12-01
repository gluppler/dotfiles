# REV — Reverse bytes

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/rev.html)

This instruction reverses the byte order in a register.

This instruction is used by the pseudo-instruction [REV64](rev64_rev.md).

| 31 | 30 | 29 | 28..21 | 20..16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1 | 0 (S) | 11010110 | 00000 (opcode2) | 0000 | 1x (opc) | Rn | Rd |

#### 32-bit encoding (sf == 0 && opc == 10)

```asm
REV <Wd>, <Wn>
```

#### 64-bit encoding (sf == 1 && opc == 11)

```asm
REV <Xd>, <Xn>
```

#### Decode (all encodings)

```asl
if opc == '11' && sf == '0' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let datasize : integer{} = 32 << UInt(sf);
let container_size : integer{} = 8 << UInt(opc);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

## Operation

```asl
let operand : bits(datasize) = X{datasize}(n);
var result : bits(datasize);

let containers : integer = datasize DIV container_size;
for c = 0 to containers-1 do
    let container : bits(container_size) = operand[c*:container_size];
    result[c*:container_size] = Reverse{container_size}(container, 8);
end;

X{datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
