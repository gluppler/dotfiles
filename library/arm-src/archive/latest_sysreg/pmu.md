# PMU

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.html)

### Attributes

PMU is a block of size: 4096 bytes

## Contents

| Offset | Name | Accessor condition | Register condition | Most permissive access |
| --- | --- | --- | --- | --- |
| `0x000 + (8 * n) for n in 30:0` | [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0x000 + (8 * n) for n in 30:0` | [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p5 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0x000 + (8 * n) for n in 30:0` | [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p5 is not implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0x0F8` | [PMCCNTR_EL0](pmu.pmccntr_el0.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0x0F8` | [PMCCNTR_EL0](pmu.pmccntr_el0.md) | When FEAT_PMUv3_EXT32 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0x100` | [PMICNTR_EL0](pmu.pmicntr_el0.md) | When FEAT_PMUv3_ICNTR is implemented | When FEAT_PMUv3_ICNTR is implemented and FEAT_PMUv3_EXT is implemented | RW |
| `0x200` | [PMPCSR[63:0]](pmu.pmpcsr.md) | When FEAT_PMUv3_EXT is implemented and FEAT_PCSRv8p2 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PCSRv8p2 is implemented | RO |
| `0x208` | [PMVCIDSR](pmu.pmvcidsr.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT64 is implemented and FEAT_PCSRv8p2 is implemented | RO |
| `0x208` | [PMCID1SR](pmu.pmcid1sr.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PCSRv8p2 is implemented | When FEAT_PMUv3_EXT32 is implemented and FEAT_PCSRv8p2 is implemented | RO |
| `0x20C` | [PMVIDSR](pmu.pmvidsr.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PCSRv8p2 is implemented | When FEAT_PMUv3_EXT32 is implemented, FEAT_PCSRv8p2 is implemented, and EL2 is implemented | RO |
| `0x220` | [PMPCSR[63:0]](pmu.pmpcsr.md) | When FEAT_PMUv3_EXT is implemented and FEAT_PCSRv8p2 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PCSRv8p2 is implemented | RO |
| `0x228` | [PMCCIDSR](pmu.pmccidsr.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT64 is implemented and FEAT_PCSRv8p2 is implemented | RO |
| `0x228` | [PMCID1SR](pmu.pmcid1sr.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PCSRv8p2 is implemented | When FEAT_PMUv3_EXT32 is implemented and FEAT_PCSRv8p2 is implemented | RO |
| `0x22C` | [PMCID2SR](pmu.pmcid2sr.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PCSRv8p2 is implemented | When FEAT_PMUv3_EXT32 is implemented and FEAT_PCSRv8p2 is implemented | RO |
| `0x400 + (8 * n) for n in 30:0` | [PMEVTYPER\<n\>_EL0[63:0]](pmu.pmevtypern_el0.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0x400 + (4 * n) for n in 30:0` | [PMEVTYPER\<n\>_EL0[31:0]](pmu.pmevtypern_el0.md) | When FEAT_PMUv3_EXT32 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0x47C` | [PMCCFILTR_EL0[31:0]](pmu.pmccfiltr_el0.md) | When FEAT_PMUv3_EXT32 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0x480` | [PMICFILTR_EL0[31:0]](pmu.pmicfiltr_el0.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3_ICNTR is implemented | When FEAT_PMUv3_ICNTR is implemented and FEAT_PMUv3_EXT is implemented | RW |
| `0x4F8` | [PMCCFILTR_EL0[63:0]](pmu.pmccfiltr_el0.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0x500` | [PMICFILTR_EL0[63:0]](pmu.pmicfiltr_el0.md) | When FEAT_PMUv3_EXT64 is implemented and FEAT_PMUv3_ICNTR is implemented | When FEAT_PMUv3_ICNTR is implemented and FEAT_PMUv3_EXT is implemented | RW |
| `0x600 + (8 * n) for n in 30:0` | [PMEVCNTSVR\<n\>_EL1](pmu.pmevcntsvrn_el1.md) | When FEAT_PMUv3_SS is implemented | When FEAT_PMUv3_SS is implemented and FEAT_PMUv3_EXT is implemented | RO |
| `0x6F8` | [PMCCNTSVR_EL1](pmu.pmccntsvr_el1.md) | When FEAT_PMUv3_SS is implemented | When FEAT_PMUv3_SS is implemented and FEAT_PMUv3_EXT is implemented | RO |
| `0x700` | [PMICNTSVR_EL1](pmu.pmicntsvr_el1.md) | When FEAT_PMUv3_SS is implemented and FEAT_PMUv3_ICNTR is implemented | When FEAT_PMUv3_ICNTR is implemented, FEAT_PMUv3_SS is implemented, and FEAT_PMUv3_EXT is implemented | RO |
| `0x800 + (4 * n) for n in 63:0` | [PMEVFILT2R\<n\>[31:0]](pmu.pmevfilt2rn.md) | When FEAT_PMUv3_EXT32 is implemented | When FEAT_PMUv3_EXT is implemented, FEAT_PMUv3 is implemented, and an implementation implements PMEVFILT2R\<n\> | RW |
| `0x800 + (8 * n) for n in 63:0` | [PMEVFILT2R\<n\>[63:0]](pmu.pmevfilt2rn.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT is implemented, FEAT_PMUv3 is implemented, and an implementation implements PMEVFILT2R\<n\> | RW |
| `0xA00 + (4 * n) for n in 30:0` | [PMEVTYPER\<n\>_EL0[63:32]](pmu.pmevtypern_el0.md) | When FEAT_PMUv3_EXT32 is implemented and (FEAT_PMUv3_TH is implemented, or FEAT_PMUv3p8 is implemented, or FEAT_PMUv3_SME is implemented) | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xA7C` | [PMCCFILTR_EL0[63:32]](pmu.pmccfiltr_el0.md) | When FEAT_PMUv3_EXT32 is implemented and (FEAT_PMUv3_TH is implemented, or FEAT_PMUv3p8 is implemented, or FEAT_PMUv3_SME is implemented) | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xA80` | [PMICFILTR_EL0[63:32]](pmu.pmicfiltr_el0.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3_ICNTR is implemented | When FEAT_PMUv3_ICNTR is implemented and FEAT_PMUv3_EXT is implemented | RW |
| `0xC00` | [PMCNTENSET_EL0](pmu.pmcntenset_el0.md) | When FEAT_PMUv3_EXT64 is implemented, or FEAT_PMUv3_ICNTR is implemented, or FEAT_PMUv3p9 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC00` | [PMCNTENSET_EL0](pmu.pmcntenset_el0.md) | When FEAT_PMUv3_EXT32 is implemented, FEAT_PMUv3_ICNTR is not implemented, and FEAT_PMUv3p9 is not implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC10` | [PMCNTEN](pmu.pmcnten.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT64 is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC20` | [PMCNTENCLR_EL0](pmu.pmcntenclr_el0.md) | When FEAT_PMUv3_EXT64 is implemented, or FEAT_PMUv3_ICNTR is implemented, or FEAT_PMUv3p9 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC20` | [PMCNTENCLR_EL0](pmu.pmcntenclr_el0.md) | When FEAT_PMUv3_EXT32 is implemented, FEAT_PMUv3_ICNTR is not implemented, and FEAT_PMUv3p9 is not implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC40` | [PMINTENSET_EL1](pmu.pmintenset_el1.md) | When FEAT_PMUv3_EXT64 is implemented, or FEAT_PMUv3_ICNTR is implemented, or FEAT_PMUv3p9 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC40` | [PMINTENSET_EL1](pmu.pmintenset_el1.md) | When FEAT_PMUv3_EXT32 is implemented, FEAT_PMUv3_ICNTR is not implemented, and FEAT_PMUv3p9 is not implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC50` | [PMINTEN](pmu.pminten.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT64 is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC60` | [PMINTENCLR_EL1](pmu.pmintenclr_el1.md) | When FEAT_PMUv3_EXT64 is implemented, or FEAT_PMUv3_ICNTR is implemented, or FEAT_PMUv3p9 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC60` | [PMINTENCLR_EL1](pmu.pmintenclr_el1.md) | When FEAT_PMUv3_EXT32 is implemented, FEAT_PMUv3_ICNTR is not implemented, and FEAT_PMUv3p9 is not implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC80` | [PMOVSCLR_EL0](pmu.pmovsclr_el0.md) | When FEAT_PMUv3_EXT64 is implemented, or FEAT_PMUv3_ICNTR is implemented, or FEAT_PMUv3p9 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC80` | [PMOVSCLR_EL0](pmu.pmovsclr_el0.md) | When FEAT_PMUv3_EXT32 is implemented, FEAT_PMUv3_ICNTR is not implemented, and FEAT_PMUv3p9 is not implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xC90` | [PMOVS](pmu.pmovs.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT64 is implemented and FEAT_PMUv3 is implemented | RW |
| `0xCA0` | [PMSWINC_EL0](pmu.pmswinc_el0.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p9 is not implemented | When FEAT_PMUv3_EXT32 is implemented, FEAT_PMUv3p9 is not implemented, and an implementation implements PMSWINC_EL0 | WO |
| `0xCA0` | [PMZR_EL0](pmu.pmzr_el0.md) | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3p9 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3p9 is implemented | WO |
| `0xCC0` | [PMOVSSET_EL0](pmu.pmovsset_el0.md) | When FEAT_PMUv3_EXT64 is implemented, or FEAT_PMUv3_ICNTR is implemented, or FEAT_PMUv3p9 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xCC0` | [PMOVSSET_EL0](pmu.pmovsset_el0.md) | When FEAT_PMUv3_EXT32 is implemented, FEAT_PMUv3_ICNTR is not implemented, and FEAT_PMUv3p9 is not implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xCE0` | [PMCGCR0](pmu.pmcgcr0.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3_ICNTR is implemented | When FEAT_PMUv3_ICNTR is implemented, FEAT_PMUv3_EXT is implemented, and FEAT_PMUv3 is implemented | RO |
| `0xCE0` | [PMCGCR0](pmu.pmcgcr0.md) | When FEAT_PMUv3_EXT64 is implemented and FEAT_PMUv3_ICNTR is implemented | When FEAT_PMUv3_ICNTR is implemented, FEAT_PMUv3_EXT is implemented, and FEAT_PMUv3 is implemented | RO |
| `0xE00` | [PMCFGR](pmu.pmcfgr.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RO |
| `0xE00` | [PMCFGR](pmu.pmcfgr.md) | When FEAT_PMUv3_EXT32 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RO |
| `0xE04` | [PMCR_EL0](pmu.pmcr_el0.md) | When FEAT_PMUv3_EXT32 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xE08` | [PMIIDR](pmu.pmiidr.md) | When FEAT_PMUv3_EXT is implemented | When (FEAT_PMUv3_EXT32 is implemented and an implementation implements PMIIDR) or FEAT_PMUv3_EXT64 is implemented | RO |
| `0xE10` | [PMCR_EL0](pmu.pmcr_el0.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RW |
| `0xE20` | [PMCEID0](pmu.pmceid0.md) | When FEAT_PMUv3_EXT32 is implemented | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3 is implemented | RO |
| `0xE24` | [PMCEID1](pmu.pmceid1.md) | When FEAT_PMUv3_EXT32 is implemented | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3 is implemented | RO |
| `0xE28` | [PMCEID2](pmu.pmceid2.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p1 is implemented | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p1 is implemented | RO |
| `0xE2C` | [PMCEID3](pmu.pmceid3.md) | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p1 is implemented | When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p1 is implemented | RO |
| `0xE30` | [PMSSCR_EL1](pmu.pmsscr_el1.md) | When FEAT_PMUv3_SS is implemented | When FEAT_PMUv3_SS is implemented and FEAT_PMUv3_EXT is implemented | RW |
| `0xE40` | [PMMIR](pmu.pmmir.md) | When FEAT_PMUv3p4 is implemented and (FEAT_PMUv3_EXT64 is implemented or FEAT_PMUv3p9 is implemented) | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3p4 is implemented | RO |
| `0xE40` | [PMMIR](pmu.pmmir.md) | When FEAT_PMUv3p4 is implemented, FEAT_PMUv3_EXT32 is implemented, and FEAT_PMUv3p9 is not implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3p4 is implemented | RO |
| `0xE50` | [PMPCSCTL](pmu.pmpcsctl.md) | When FEAT_PCSRv8p9 is implemented | When FEAT_PCSRv8p9 is implemented and FEAT_PMUv3_EXT is implemented | RW |
| `0xE58` | [PMCCR](pmu.pmccr.md) | When FEAT_PMUv3_EXTPMN is implemented | When FEAT_PMUv3_EXTPMN is implemented | RW |
| `0xF00` | [PMITCTRL](pmu.pmitctrl.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented, FEAT_PMUv3 is implemented, and an implementation implements PMITCTRL | RW |
| `0xFA8` | [PMDEVAFF](pmu.pmdevaff.md) | When FEAT_PMUv3_EXT64 is implemented | When FEAT_PMUv3_EXT64 is implemented | RO |
| `0xFA8` | [PMDEVAFF0](pmu.pmdevaff0.md) | When FEAT_PMUv3_EXT32 is implemented | When FEAT_PMUv3_EXT32 is implemented | RO |
| `0xFAC` | [PMDEVAFF1](pmu.pmdevaff1.md) | When FEAT_PMUv3_EXT32 is implemented | When FEAT_PMUv3_EXT32 is implemented | RO |
| `0xFB0` | [PMLAR](pmu.pmlar.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | WO |
| `0xFB4` | [PMLSR](pmu.pmlsr.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RO |
| `0xFB8` | [PMAUTHSTATUS](pmu.pmauthstatus.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented | RO |
| `0xFBC` | [PMDEVARCH](pmu.pmdevarch.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented | RO |
| `0xFC8` | [PMDEVID](pmu.pmdevid.md) | When FEAT_PMUv3_EXT is implemented and (Armv8.2 or FEAT_PCSRv8p2 is implemented) | When (Armv8.2 or FEAT_PCSRv8p2 is implemented) and FEAT_PMUv3_EXT is implemented | RO |
| `0xFCC` | [PMDEVTYPE](pmu.pmdevtype.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented | RO |
| `0xFD0` | [PMPIDR4](pmu.pmpidr4.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented | RO |
| `0xFD4` | [PMPIDR5](pmu.pmpidr5.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented | RO |
| `0xFD8` | [PMPIDR6](pmu.pmpidr6.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented | RO |
| `0xFDC` | [PMPIDR7](pmu.pmpidr7.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented | RO |
| `0xFE0` | [PMPIDR0](pmu.pmpidr0.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented | RO |
| `0xFE4` | [PMPIDR1](pmu.pmpidr1.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented | RO |
| `0xFE8` | [PMPIDR2](pmu.pmpidr2.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented | RO |
| `0xFEC` | [PMPIDR3](pmu.pmpidr3.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented | RO |
| `0xFF0` | [PMCIDR0](pmu.pmcidr0.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented | RO |
| `0xFF4` | [PMCIDR1](pmu.pmcidr1.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented | RO |
| `0xFF8` | [PMCIDR2](pmu.pmcidr2.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented | RO |
| `0xFFC` | [PMCIDR3](pmu.pmcidr3.md) | When FEAT_PMUv3_EXT is implemented | When FEAT_PMUv3_EXT is implemented | RO |

Direct accesses to other offsets in this block are **RES0**.
