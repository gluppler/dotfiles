# LDR (literal) — Load register (literal)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldr_lit_gen.html)

This instruction calculates an address from the PC value and an immediate offset, loads a word from memory, and writes it to a register. For information about addressing modes, see *Load/Store addressing modes*.

| 31..30 | 29..27 | 26 | 25..24 | 23..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 0x (opc) | 011 | 0 (VR) | 00 | imm19 | Rt |

#### 32-bit encoding (opc == 00)

```asm
LDR <Wt>, <label>
```

#### 64-bit encoding (opc == 01)

```asm
LDR <Xt>, <label>
```

#### Decode (all encodings)

```asl
let t : integer{} = UInt(Rt);
let size : integer{} = 4 << UInt(opc[0]);
let nontemporal : boolean = FALSE;
let tagchecked : boolean = FALSE;

let offset : bits(64) = SignExtend{}(imm19::'00');
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be loaded, encoded in the "Rt" field.
- **`<label>`**: Is the program label from which the data is to be loaded. Its offset from the address of this instruction, in the range +/-1MB, is encoded as "imm19" times 4.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be loaded, encoded in the "Rt" field.

## Operation

```asl
let address : bits(64) = PC64() + offset;
let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_LOAD, nontemporal, privileged,
                                                  tagchecked, t);

X{size * 8}(t) = Mem{size * 8}(address, accdesc);
```
