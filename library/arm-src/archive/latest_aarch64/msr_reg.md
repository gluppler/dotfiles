# MSR (register) — Move general-purpose register to System register

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/msr_reg.html)

This instruction allows the PE to write an AArch64 System register from a general-purpose register.

| 31..29 | 28..26 | 25..22 | 21 | 20 | 19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 0 (L) | 1 | o0 | op1 | CRn | CRm | op2 | Rt |

#### Encoding

```asm
MSR (<systemreg>|S<op0>_<op1>_<Cn>_<Cm>_<op2>), <Xt>
```

#### Decode

```asl
let t : integer       = UInt(Rt);
let sys_op0 : bits(2) = '1' :: o0;
let sys_op1 : bits(3) = op1;
let sys_op2 : bits(3) = op2;
let sys_crn : bits(4) = CRn;
let sys_crm : bits(4) = CRm;
```

## Assembler Symbols

- **`<systemreg>`**: Is a System register name, encoded in "o0:op1:CRn:CRm:op2".

  The System register names are defined in *AArch64 System Register Descriptions*.
- **`<op0>`**: Is an unsigned immediate, encoded in "o0":

  | o0 | \<op0\> |
  | --- | --- |
  | 0 | 2 |
  | 1 | 3 |
- **`<op1>`**: Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the "op1" field.
- **`<Cn>`**: Is a name 'Cn', with 'n' in the range 0 to 15, encoded in the "CRn" field.
- **`<Cm>`**: Is a name 'Cm', with 'm' in the range 0 to 15, encoded in the "CRm" field.
- **`<op2>`**: Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the "op2" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rt" field.

## Operation

```asl
AArch64_SysRegWrite(sys_op0, sys_op1, sys_crn, sys_crm, sys_op2, t);
```
