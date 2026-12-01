# LDRSW (literal) — Load register signed word (literal)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldrsw_lit.html)

This instruction calculates an address from the PC value and an immediate offset, loads a word from memory, and writes it to a register. For information about addressing modes, see *Load/Store addressing modes*.

| 31..30 | 29..28 | 27 | 26 | 25 | 24 | 23..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 10 (opc) | 01 | 1 | 0 (VR) | 0 | 0 | imm19 | Rt |

#### Encoding

```asm
LDRSW <Xt>, <label>
```

#### Decode

```asl
let t : integer{} = UInt(Rt);
let nontemporal : boolean = FALSE;
let tagchecked : boolean = FALSE;

let offset : bits(64) = SignExtend{}(imm19::'00');
```

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be loaded, encoded in the "Rt" field.
- **`<label>`**: Is the program label from which the data is to be loaded. Its offset from the address of this instruction, in the range +/-1MB, is encoded as "imm19" times 4.

## Operation

```asl
let address : bits(64) = PC64() + offset;
let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_LOAD, nontemporal, privileged,
                                                  tagchecked, t);

let data : bits(32) = Mem{32}(address, accdesc);
X{64}(t) = SignExtend{64}(data);
```
