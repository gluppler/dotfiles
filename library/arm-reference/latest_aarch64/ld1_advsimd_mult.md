# LD1 (multiple structures) — Load multiple single-element structures to one, two, three, or four registers

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ld1_advsimd_mult.html)

This instruction loads multiple single-element structures from memory and writes the result to one, two, three, or four SIMD&FP registers.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: No offset and Post-index

### No offset class (FEAT_AdvSIMD)

| 31 | 30 | 29..23 | 22 | 21..16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0011000 | 1 (L) | 000000 | xx1x (opcode) | size | Rn | Rt |

#### One register encoding (opcode == 0111)

```asm
LD1 { <Vt>.<T> }, [<Xn|SP>]
```

#### Two registers encoding (opcode == 1010)

```asm
LD1 { <Vt>.<T>, <Vt2>.<T> }, [<Xn|SP>]
```

#### Three registers encoding (opcode == 0110)

```asm
LD1 { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T> }, [<Xn|SP>]
```

#### Four registers encoding (opcode == 0010)

```asm
LD1 { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T>, <Vt4>.<T> }, [<Xn|SP>]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
let t : integer = UInt(Rt);
let n : integer = UInt(Rn);
let m : integer = ARBITRARY : integer;
let wback : boolean = FALSE;
let nontemporal : boolean = FALSE;
let tagchecked : boolean = wback || n != 31;
```

### Post-index class (FEAT_AdvSIMD)

| 31 | 30 | 29..23 | 22 | 21 | 20..16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0011001 | 1 (L) | 0 | Rm | xx1x (opcode) | size | Rn | Rt |

#### One register, immediate offset encoding (Rm == 11111 && opcode == 0111)

```asm
LD1 { <Vt>.<T> }, [<Xn|SP>], <imm>
```

#### One register, register offset encoding (Rm != 11111 && opcode == 0111)

```asm
LD1 { <Vt>.<T> }, [<Xn|SP>], <Xm>
```

#### Two registers, immediate offset encoding (Rm == 11111 && opcode == 1010)

```asm
LD1 { <Vt>.<T>, <Vt2>.<T> }, [<Xn|SP>], <imm>
```

#### Two registers, register offset encoding (Rm != 11111 && opcode == 1010)

```asm
LD1 { <Vt>.<T>, <Vt2>.<T> }, [<Xn|SP>], <Xm>
```

#### Three registers, immediate offset encoding (Rm == 11111 && opcode == 0110)

```asm
LD1 { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T> }, [<Xn|SP>], <imm>
```

#### Three registers, register offset encoding (Rm != 11111 && opcode == 0110)

```asm
LD1 { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T> }, [<Xn|SP>], <Xm>
```

#### Four registers, immediate offset encoding (Rm == 11111 && opcode == 0010)

```asm
LD1 { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T>, <Vt4>.<T> }, [<Xn|SP>], <imm>
```

#### Four registers, register offset encoding (Rm != 11111 && opcode == 0010)

```asm
LD1 { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T>, <Vt4>.<T> }, [<Xn|SP>], <Xm>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
let t : integer = UInt(Rt);
let n : integer = UInt(Rn);
let m : integer = UInt(Rm);
let wback : boolean = TRUE;
let nontemporal : boolean = FALSE;
let tagchecked : boolean = wback || n != 31;
```

## Assembler Symbols

- **`<Vt>`**: Is the name of the first or only SIMD&FP register to be transferred, encoded in the "Rt" field.
- **`<T>`**: Is an arrangement specifier, encoded in "(size :: Q)":

  | size | Q | \<T\> |
  | --- | --- | --- |
  | 00 | 0 | 8B |
  | 00 | 1 | 16B |
  | 01 | 0 | 4H |
  | 01 | 1 | 8H |
  | 10 | 0 | 2S |
  | 10 | 1 | 4S |
  | 11 | 0 | 1D |
  | 11 | 1 | 2D |
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Vt2>`**: Is the name of the second SIMD&FP register to be transferred, encoded as "Rt" plus 1 modulo 32.
- **`<Vt3>`**: Is the name of the third SIMD&FP register to be transferred, encoded as "Rt" plus 2 modulo 32.
- **`<Vt4>`**: Is the name of the fourth SIMD&FP register to be transferred, encoded as "Rt" plus 3 modulo 32.
- **`<imm>`**: For the "One register, immediate offset" variant: is the post-index immediate offset, encoded in "Q":

  | Q | \<imm\> |
  | --- | --- |
  | 0 | #8 |
  | 1 | #16 |
- **`<imm>`**: For the "Two registers, immediate offset" variant: is the post-index immediate offset, encoded in "Q":

  | Q | \<imm\> |
  | --- | --- |
  | 0 | #16 |
  | 1 | #32 |
- **`<imm>`**: For the "Three registers, immediate offset" variant: is the post-index immediate offset, encoded in "Q":

  | Q | \<imm\> |
  | --- | --- |
  | 0 | #24 |
  | 1 | #48 |
- **`<imm>`**: For the "Four registers, immediate offset" variant: is the post-index immediate offset, encoded in "Q":

  | Q | \<imm\> |
  | --- | --- |
  | 0 | #32 |
  | 1 | #64 |
- **`<Xm>`**: Is the 64-bit name of the general-purpose post-index register, excluding XZR, encoded in the "Rm" field.

## Shared Decode

```asl
let datasize : integer{} = 64 << UInt(Q);
let esize : integer{} = 8 << UInt(size);
let elements : integer = datasize DIV esize;

var rpt : integer;                 // number of iterations
let selem : integer = 1;           // structure elements

case opcode of
    when '0010' => rpt = 4;    // LD/ST1 (4 registers)
    when '0110' => rpt = 3;    // LD/ST1 (3 registers)
    when '1010' => rpt = 2;    // LD/ST1 (2 registers)
    when '0111' => rpt = 1;    // LD/ST1 (1 register)
    otherwise => EndOfDecode(Decode_UNDEF);
end;
```

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();

var address : bits(64);
var eaddr : bits(64);
var rval : bits(datasize);
var tt : integer;
var offs : bits(64) = Zeros{};
let ebytes : integer{} = esize DIV 8;

let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_LOAD, nontemporal,
                                                    tagchecked, privileged);
if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

for r = 0 to rpt - 1 do
    for e = 0 to elements - 1 do
        tt = (t + r) MOD 32;
        for s = 0 to selem - 1 do
            rval = V{datasize}(tt);
            eaddr = AddressIncrement(address, offs, accdesc);
            rval[e *: esize] = Mem{esize}(eaddr, accdesc);
            V{datasize}(tt) = rval;
            offs = offs + ebytes;
            tt = (tt + 1) MOD 32;
        end;
    end;
end;
if wback then
    if m != 31 then
        offs = X{64}(m);
    end;
    address = AddressAdd(address, offs, accdesc);
    if n == 31 then
        SP{64}() = address;
    else
        X{64}(n) = address;
    end;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
