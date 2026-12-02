# AMU

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.html)

### Attributes

AMU is a block of size: 4096 bytes

## Contents

| Offset | Name | Accessor condition | Register condition | Most permissive access |
| --- | --- | --- | --- | --- |
| `0x000 + (8 * n) for n in 3:0` | [AMEVCNTR0\<n\>](amu.amevcntr0n.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0x000 + (8 * n) for n in 3:0` | [AMEVCNTR0\<n\>](amu.amevcntr0n.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0x100 + (8 * n) for n in 15:0` | [AMEVCNTR1\<n\>](amu.amevcntr1n.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0x100 + (8 * n) for n in 15:0` | [AMEVCNTR1\<n\>](amu.amevcntr1n.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0x400 + (8 * n) for n in 3:0` | [AMEVTYPER0\<n\>](amu.amevtyper0n.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0x400 + (4 * n) for n in 3:0` | [AMEVTYPER0\<n\>](amu.amevtyper0n.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0x480 + (4 * n) for n in 15:0` | [AMEVTYPER1\<n\>](amu.amevtyper1n.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0x500 + (8 * n) for n in 15:0` | [AMEVTYPER1\<n\>](amu.amevtyper1n.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xC00` | [AMCNTENSET](amu.amcntenset.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT64 is implemented | RO |
| `0xC00` | [AMCNTENSET0](amu.amcntenset0.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT32 is implemented | RO |
| `0xC04` | [AMCNTENSET1](amu.amcntenset1.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT32 is implemented | RO |
| `0xC10` | [AMCNTEN](amu.amcnten.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT64 is implemented | RO |
| `0xC20` | [AMCNTENCLR](amu.amcntenclr.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT64 is implemented | RO |
| `0xC20` | [AMCNTENCLR0](amu.amcntenclr0.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT32 is implemented | RO |
| `0xC24` | [AMCNTENCLR1](amu.amcntenclr1.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xCE0` | [AMCGCR](amu.amcgcr.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xCE0` | [AMCGCR](amu.amcgcr.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xE00` | [AMCFGR](amu.amcfgr.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xE00` | [AMCFGR](amu.amcfgr.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xE04` | [AMCR](amu.amcr.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xE08` | [AMIIDR](amu.amiidr.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xE08` | [AMIIDR](amu.amiidr.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xE10` | [AMCR](amu.amcr.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xE40` | [AMSCR](amu.amscr.md) | When FEAT_AMU_EXTACR is implemented and FEAT_RME is not implemented | When FEAT_AMU_EXTACR is implemented and FEAT_RME is not implemented | RW |
| `0xE48` | [AMROOTCR](amu.amrootcr.md) | When FEAT_AMU_EXTACR is implemented and FEAT_RME is implemented | When FEAT_AMU_EXTACR is implemented and FEAT_RME is implemented | RW |
| `0xFA8` | [AMDEVAFF](amu.amdevaff.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT64 is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFA8` | [AMDEVAFF0](amu.amdevaff0.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT32 is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFAC` | [AMDEVAFF1](amu.amdevaff1.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT32 is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFBC` | [AMDEVARCH](amu.amdevarch.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xFBC` | [AMDEVARCH](amu.amdevarch.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xFCC` | [AMDEVTYPE](amu.amdevtype.md) | When FEAT_AMU_EXT64 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFCC` | [AMDEVTYPE](amu.amdevtype.md) | When FEAT_AMU_EXT32 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFD0` | [AMPIDR4](amu.ampidr4.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFD4` | [AMPIDR5](amu.ampidr5.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFD8` | [AMPIDR6](amu.ampidr6.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFDC` | [AMPIDR7](amu.ampidr7.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFE0` | [AMPIDR0](amu.ampidr0.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFE4` | [AMPIDR1](amu.ampidr1.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFE8` | [AMPIDR2](amu.ampidr2.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFEC` | [AMPIDR3](amu.ampidr3.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented | RO |
| `0xFF0` | [AMCIDR0](amu.amcidr0.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xFF4` | [AMCIDR1](amu.amcidr1.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xFF8` | [AMCIDR2](amu.amcidr2.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |
| `0xFFC` | [AMCIDR3](amu.amcidr3.md) | When FEAT_AMUv1 is implemented | When FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented | RO |

Direct accesses to other offsets in this block are **RES0**.
