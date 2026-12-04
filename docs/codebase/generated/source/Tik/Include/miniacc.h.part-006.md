# RanSource/Tik/Include/miniacc.h — part 6

[Back to file index](miniacc.h.md)

- [L3809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3809) `#elif (ACC_CC_BORLANDC && (__BORLANDC__ >= 0x0530) && (__BORLANDC__ < 0x0550))`
- [L3811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3811) `#endif`
- [L3812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3812) `#if (ACC_0xffffffffL - ACC_UINT32_C(4294967294) != 1)`
- [L3814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3814) `#endif`
- [L3815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3815) `#if (ACC_0xffffffffL - ACC_UINT32_C(0xfffffffd) != 2)`
- [L3817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3817) `#endif`
- [L3818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3818) `#define ACCCHK_VAL 1`
- [L3819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3819) `#define ACCCHK_TMP1 ACCCHK_VAL`
- [L3820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3820) `#undef ACCCHK_VAL`
- [L3821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3821) `#define ACCCHK_VAL 2`
- [L3822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3822) `#define ACCCHK_TMP2 ACCCHK_VAL`
- [L3823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3823) `#if (ACCCHK_TMP1 != 2)`
- [L3825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3825) `#endif`
- [L3826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3826) `#if (ACCCHK_TMP2 != 2)`
- [L3828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3828) `#endif`
- [L3829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3829) `#undef ACCCHK_VAL`
- [L3830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3830) `#if (ACCCHK_TMP2)`
- [L3832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3832) `#endif`
- [L3833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3833) `#if (ACCCHK_TMP2 + 0 != 0)`
- [L3835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3835) `#endif`
- [L3836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3836) `#undef ACCCHK_TMP1`
- [L3837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3837) `#undef ACCCHK_TMP2`
- [L3838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3838) `#if 0 \|\| defined(ACCCHK_CFG_PEDANTIC)`
- [L3839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3839) `# if (ACC_ARCH_MIPS) && defined(_MIPS_SZINT)`
- [L3841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3841) `# endif`
- [L3842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3842) `# if (ACC_ARCH_MIPS) && defined(_MIPS_SZLONG)`
- [L3844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3844) `# endif`
- [L3845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3845) `# if (ACC_ARCH_MIPS) && defined(_MIPS_SZPTR)`
- [L3847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3847) `# endif`
- [L3848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3848) `#endif`
- [L3852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3852) `#if (SIZEOF_INT >= 2)`
- [L3855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3855) `#else`
- [L3857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3857) `#endif`
- [L3858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3858) `#if (SIZEOF_INT >= 4)`
- [L3861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3861) `#endif`
- [L3862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3862) `#if (SIZEOF_LONG >= 4)`
- [L3864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3864) `#endif`
- [L3865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3865) `#if (SIZEOF_LONG >= 8)`
- [L3867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3867) `#endif`
- [L3868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3868) `#if !defined(ACC_BROKEN_INTEGRAL_PROMOTION)`
- [L3871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3871) `#endif`
- [L3879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3879) `#if (ACC_CC_CILLY) && (!defined(__CILLY__) \|\| (__CILLY__ < 0x010302L))`
- [L3880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3880) `#else`
- [L3882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3882) `#endif`
- [L3883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3883) `#if defined(__cplusplus)`
- [L3885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3885) `#else`
- [L3886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3886) `# if (ACC_CC_DMC)`
- [L3887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3887) `# else`
- [L3889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3889) `# endif`
- [L3890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3890) `#endif`
- [L3891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3891) `#if defined(acc_alignof)`
- [L3895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3895) `#if defined(acc_int16e_t)`
- [L3898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3898) `#endif`
- [L3899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3899) `#if defined(acc_int32e_t)`
- [L3902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3902) `#endif`
- [L3903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3903) `#endif`
- [L3907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3907) `#if !defined(ACC_ABI_I8LP16)`
- [L3909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3909) `#endif`
- [L3911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3911) `#if (ACC_CC_CILLY) && (!defined(__CILLY__) \|\| (__CILLY__ < 0x010302L))`
- [L3912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3912) `#else`
- [L3914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3914) `#endif`
- [L3915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3915) `#if (SIZEOF_SHORT > 0)`
- [L3917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3917) `#endif`
- [L3921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3921) `#if !defined(ACC_ABI_I8LP16)`
- [L3923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3923) `#endif`
- [L3927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3927) `#if (SIZEOF_INT > 0)`
- [L3929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3929) `#endif`
- [L3934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3934) `#if !defined(ACC_ABI_I8LP16)`
- [L3936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3936) `#endif`
- [L3940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3940) `#if (SIZEOF_LONG > 0)`
- [L3942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3942) `#endif`
- [L3947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3947) `#if (SIZEOF_SIZE_T > 0)`
- [L3949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3949) `#endif`
- [L3953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3953) `#if !defined(ACC_BROKEN_SIZEOF)`
- [L3955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3955) `# if (ACC_HAVE_MM_HUGE_PTR)`
- [L3957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3957) `# endif`
- [L3958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3958) `#endif`
- [L3959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3959) `#if (SIZEOF_PTRDIFF_T > 0)`
- [L3961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3961) `#endif`
- [L3963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3963) `#if (SIZEOF_VOID_P > 0)`
- [L3966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3966) `#endif`
- [L3967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3967) `#if (ACC_HAVE_MM_HUGE_PTR)`
- [L3970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3970) `#endif`
- [L3971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3971) `#if defined(ACC_ABI_I8LP16)`
- [L3974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3974) `#else`
- [L3977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3977) `#endif`
- [L3978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3978) `#if (ACC_CC_TURBOC && (__TURBOC__ < 0x0150))`
- [L3979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3979) `#else`
- [L3981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3981) `#endif`
- [L3985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3985) `#if defined(acc_int16e_t)`
- [L3992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3992) `#if (ACC_CC_TURBOC && (__TURBOC__ < 0x0150))`
- [L3993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3993) `#else`
- [L3995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3995) `#endif`
- [L3997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3997) `#if defined(ACCCHK_CFG_PEDANTIC)`
- [L3999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L3999) `#endif`
- [L4000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4000) `#endif`
- [L4001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4001) `#if defined(acc_int32e_t)`
- [L4012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4012) `#if defined(ACCCHK_CFG_PEDANTIC)`
- [L4014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4014) `#endif`
- [L4015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4015) `#endif`
- [L4016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4016) `#if defined(acc_int32e_t)`
- [L4018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4018) `#endif`
- [L4028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4028) `#if defined(acc_int32e_t)`
- [L4030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4030) `#endif`
- [L4042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4042) `#if defined(acc_int64l_t)`
- [L4050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4050) `#if (ACC_CC_BORLANDC && (__BORLANDC__ < 0x0530))`
- [L4051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4051) `#else`
- [L4054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4054) `#endif`
- [L4057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4057) `#if (ACC_CC_GNUC && (ACC_CC_GNUC < 0x020600ul))`
- [L4059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4059) `#else`
- [L4061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4061) `#endif`
- [L4067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4067) `#endif`
- [L4068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4068) `#if !defined(__ACC_INTPTR_T_IS_POINTER)`
- [L4071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4071) `#endif`
- [L4075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4075) `#if defined(acc_word_t)`
- [L4081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4081) `#endif`
- [L4082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4082) `#if defined(ACC_INT16_C)`
- [L4086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4086) `#endif`
- [L4087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4087) `#if defined(ACC_INT32_C)`
- [L4091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4091) `#endif`
- [L4092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4092) `#if defined(ACC_INT64_C)`
- [L4093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4093) `#if (ACC_CC_BORLANDC && (__BORLANDC__ < 0x0560))`
- [L4094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4094) `#else`
- [L4097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4097) `#endif`
- [L4099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4099) `#endif`
- [L4100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4100) `#if (ACC_MM_TINY \|\| ACC_MM_SMALL \|\| ACC_MM_MEDIUM)`
- [L4103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4103) `#elif (ACC_MM_COMPACT \|\| ACC_MM_LARGE \|\| ACC_MM_HUGE)`
- [L4105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4105) `#endif`
- [L4106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4106) `#if (ACC_MM_TINY \|\| ACC_MM_SMALL \|\| ACC_MM_COMPACT)`
- [L4108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4108) `#elif (ACC_MM_MEDIUM \|\| ACC_MM_LARGE \|\| ACC_MM_HUGE)`
- [L4110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4110) `#endif`
- [L4111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4111) `#if (ACC_ABI_ILP32)`
- [L4118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4118) `#endif`
- [L4119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4119) `#if (ACC_ABI_ILP64)`
- [L4126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4126) `#endif`
- [L4127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4127) `#if (ACC_ABI_IP32L64)`
- [L4134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4134) `#endif`
- [L4135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4135) `#if (ACC_ABI_LLP64)`
- [L4142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4142) `#endif`
- [L4143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4143) `#if (ACC_ABI_LP32)`
- [L4148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4148) `#endif`
- [L4149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4149) `#if (ACC_ABI_LP64)`
- [L4156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4156) `#endif`
- [L4157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4157) `#if (ACC_ARCH_I086)`
- [L4160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4160) `#elif (ACC_ARCH_I386 \|\| ACC_ARCH_M68K)`
- [L4164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4164) `#elif (ACC_ARCH_AMD64 \|\| ACC_ARCH_IA64)`
- [L4168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4168) `#endif`
- [L4169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4169) `#if (ACC_OS_DOS32 \|\| ACC_OS_OS2 \|\| ACC_OS_WIN32)`
- [L4173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4173) `#elif (ACC_OS_WIN64)`
- [L4177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4177) `#endif`
- [L4178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4178) `#if (ACC_CC_NDPC)`
- [L4179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4179) `#elif (SIZEOF_INT > 1)`
- [L4181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4181) `#endif`
- [L4182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4182) `#if (ACC_CC_KEILC)`
- [L4183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4183) `#elif (ACC_CC_NDPC)`
- [L4184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4184) `#elif 1 && (ACC_CC_LCC \|\| ACC_CC_LCCWIN32)`
- [L4185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4185) `#elif !defined(ACC_BROKEN_INTEGRAL_PROMOTION) && (SIZEOF_INT > 1)`
- [L4187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4187) `#endif`
- [L4188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4188) `#if (ACC_CC_BORLANDC && (__BORLANDC__ >= 0x0530) && (__BORLANDC__ < 0x0560))`
- [L4190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4190) `#endif`
- [L4191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4191) `#endif`
- [L4192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4192) `#if defined(ACC_WANT_ACCLIB_UA)`
- [L4193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4193) `# undef ACC_WANT_ACCLIB_UA`
- [L4194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4194) `#define __ACCLIB_UA_CH_INCLUDED 1`
- [L4195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4195) `#if !defined(ACCLIB_PUBLIC)`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4196) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L4197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4197) `#endif`
- [L4200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4200) `#if defined(ACC_UA_GET_BE16)`
- [L4202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4202) `#else`
- [L4205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4205) `#endif`
- [L4214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4214) `#if defined(ACC_UA_GET_BE32)`
- [L4216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4216) `#else`
- [L4219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4219) `#endif`
- [L4223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4223) `#if defined(ACC_UA_SET_BE16)`
- [L4225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4225) `#else`
- [L4229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4229) `#endif`
- [L4240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4240) `#if defined(ACC_UA_SET_BE32)`
- [L4242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4242) `#else`
- [L4248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4248) `#endif`
- [L4252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4252) `#if defined(ACC_UA_GET_LE16)`
- [L4254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4254) `#else`
- [L4257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4257) `#endif`
- [L4266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4266) `#if defined(ACC_UA_GET_LE32)`
- [L4268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4268) `#else`
- [L4271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4271) `#endif`
- [L4275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4275) `#if defined(ACC_UA_SET_LE16)`
- [L4277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4277) `#else`
- [L4281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4281) `#endif`
- [L4292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4292) `#if defined(ACC_UA_SET_LE32)`
- [L4294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4294) `#else`
- [L4300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4300) `#endif`
- [L4302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4302) `#if defined(acc_int64l_t)`
- [L4305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4305) `#if defined(ACC_UA_GET_BE64)`
- [L4307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4307) `#elif defined(ACC_UA_GET_BE32)`
- [L4313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4313) `#elif (ACC_SIZEOF_LONG >= 8) \|\| (ACC_SIZEOF_SIZE_T >= 8)`
- [L4316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4316) `#else`
- [L4323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4323) `#endif`
- [L4327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4327) `#if defined(ACC_UA_SET_BE64)`
- [L4329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4329) `#elif defined(ACC_UA_SET_BE32)`
- [L4333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4333) `#elif (ACC_SIZEOF_LONG >= 8) \|\| (ACC_SIZEOF_SIZE_T >= 8)`
- [L4343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4343) `#else`
- [L4356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4356) `#endif`
- [L4358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4358) `#endif`
- [L4359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4359) `#if defined(acc_int64l_t)`
- [L4362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4362) `#if defined(ACC_UA_GET_LE64)`
- [L4364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4364) `#elif defined(ACC_UA_GET_LE32)`
- [L4370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4370) `#elif (ACC_SIZEOF_LONG >= 8) \|\| (ACC_SIZEOF_SIZE_T >= 8)`
- [L4373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4373) `#else`
- [L4380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4380) `#endif`
- [L4384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4384) `#if defined(ACC_UA_SET_LE64)`
- [L4386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4386) `#elif defined(ACC_UA_SET_LE32)`
- [L4390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4390) `#elif (ACC_SIZEOF_LONG >= 8) \|\| (ACC_SIZEOF_SIZE_T >= 8)`
- [L4400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4400) `#else`
- [L4413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4413) `#endif`
- [L4415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4415) `#endif`
- [L4416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4416) `#endif`
- [L4417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4417) `#if defined(ACC_WANT_ACCLIB_VGET)`
- [L4418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4418) `# undef ACC_WANT_ACCLIB_VGET`
- [L4419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4419) `#define __ACCLIB_VGET_CH_INCLUDED 1`
- [L4420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4420) `#if !defined(ACCLIB_PUBLIC)`
- [L4421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4421) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L4422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4422) `#endif`
- [L4423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4423) `#if !defined(ACCLIB_PUBLIC_NOINLINE)`
- [L4424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4424) `# if defined(__acc_noinline)`
- [L4425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4425) `# define ACCLIB_PUBLIC_NOINLINE(r,f) __acc_noinline r __ACCLIB_FUNCNAME(f)`
- [L4426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4426) `# else`
- [L4427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4427) `# define ACCLIB_PUBLIC_NOINLINE(r,f) r __ACCLIB_FUNCNAME(f)`
- [L4428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4428) `# endif`
- [L4429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4429) `#endif`
- [L4432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4432) `#ifndef __ACC_VGET_BODY`
- [L4433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4433) `#define __ACC_VGET_BODY(T) \`
- [L4440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4440) `#endif`
- [L4449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4449) `#if defined(acc_int64l_t)`
- [L4454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4454) `#endif`
- [L4459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4459) `#if !defined(ACC_CFG_NO_FLOAT)`
- [L4464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4464) `#endif`
- [L4465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4465) `#if !defined(ACC_CFG_NO_DOUBLE)`
- [L4470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4470) `#endif`
- [L4475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4475) `#if (ACC_ARCH_I086 && ACC_CC_TURBOC && (__TURBOC__ == 0x0295)) && !defined(__cplusplus)`
- [L4481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4481) `#else`
- [L4486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4486) `#endif`
- [L4487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4487) `#endif`
- [L4488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4488) `#if defined(ACC_WANT_ACCLIB_HMEMCPY)`
- [L4489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4489) `# undef ACC_WANT_ACCLIB_HMEMCPY`
- [L4490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4490) `#define __ACCLIB_HMEMCPY_CH_INCLUDED 1`
- [L4491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4491) `#if !defined(ACCLIB_PUBLIC)`
- [L4492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4492) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L4493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4493) `#endif`
- [L4496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4496) `#if (ACC_HAVE_MM_HUGE_PTR) \|\| !defined(HAVE_MEMCMP)`
- [L4507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4507) `#else`
- [L4509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4509) `#endif`
- [L4513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4513) `#if (ACC_HAVE_MM_HUGE_PTR) \|\| !defined(HAVE_MEMCPY)`
- [L4522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4522) `#else`
- [L4524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4524) `#endif`
- [L4528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4528) `#if (ACC_HAVE_MM_HUGE_PTR) \|\| !defined(HAVE_MEMMOVE)`
- [L4548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4548) `#else`
- [L4550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4550) `#endif`
- [L4554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4554) `#if (ACC_HAVE_MM_HUGE_PTR) \|\| !defined(HAVE_MEMSET)`
- [L4560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4560) `#else`
- [L4562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4562) `#endif`
- [L4564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4564) `#endif`
- [L4565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4565) `#if defined(ACC_WANT_ACCLIB_RAND)`
- [L4566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4566) `# undef ACC_WANT_ACCLIB_RAND`
- [L4567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4567) `#define __ACCLIB_RAND_CH_INCLUDED 1`
- [L4568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4568) `#if !defined(ACCLIB_PUBLIC)`
- [L4569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4569) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L4570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4570) `#endif`
- [L4581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4581) `#if defined(acc_int64l_t)`
- [L4599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4599) `#endif`
- [L4600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4600) `#if defined(acc_int64l_t)`
- [L4608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4608) `#if (ACC_SIZEOF_ACC_INT64L_T > 8)`
- [L4610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4610) `#endif`
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4616) `#if (ACC_SIZEOF_ACC_INT64L_T > 8)`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4618) `#endif`
- [L4621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4621) `#endif`
- [L4655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4655) `#if defined(acc_int64l_t)`
- [L4666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4666) `#if 0`
- [L4673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4673) `#endif`
- [L4694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4694) `#endif`
- [L4695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4695) `#endif`
- [L4696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4696) `#if defined(ACC_WANT_ACCLIB_RDTSC)`
- [L4697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4697) `# undef ACC_WANT_ACCLIB_RDTSC`
- [L4698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4698) `#define __ACCLIB_RDTSC_CH_INCLUDED 1`
- [L4699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4699) `#if !defined(ACCLIB_PUBLIC)`
- [L4700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4700) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L4701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4701) `#endif`
- [L4702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4702) `#if defined(acc_int32e_t)`
- [L4703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4703) `#if (ACC_OS_WIN32 && ACC_CC_PELLESC && (__POCC__ >= 290))`
- [L4706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4706) `#endif`
- [L4707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4707) `#if (ACC_ARCH_AMD64 \|\| ACC_ARCH_I386) && (ACC_ASM_SYNTAX_GNUC)`
- [L4708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4708) `#if (ACC_ARCH_AMD64 && ACC_CC_PATHSCALE)`
- [L4709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4709) `# define __ACCLIB_RDTSC_REGS : : "<string>" (t) : "<string>", "<string>", "<string>", "<string>"`
- [L4710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4710) `#elif (ACC_ARCH_AMD64 && ACC_CC_INTELC)`
- [L4711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4711) `# define __ACCLIB_RDTSC_REGS : : "<string>" (t) : "<string>", "<string>", "<string>"`
- [L4712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4712) `#elif (ACC_ARCH_AMD64)`
- [L4713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4713) `# define __ACCLIB_RDTSC_REGS : : "<string>" (t) : "<string>", "<string>", "<string>", "<string>"`
- [L4714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4714) `#elif (ACC_ARCH_I386 && ACC_CC_GNUC && (ACC_CC_GNUC < 0x020000ul))`
- [L4715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4715) `# define __ACCLIB_RDTSC_REGS : : "<string>" (t) : "<string>", "<string>"`
- [L4716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4716) `#elif (ACC_ARCH_I386 && ACC_CC_INTELC)`
- [L4717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4717) `# define __ACCLIB_RDTSC_REGS : : "<string>" (t) : "<string>", "<string>", "<string>"`
- [L4718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4718) `#elif (ACC_ARCH_I386 && ACC_CC_PATHSCALE)`
- [L4719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4719) `# define __ACCLIB_RDTSC_REGS : : "<string>" (t) : "<string>", "<string>", "<string>"`
- [L4720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4720) `#else`
- [L4721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4721) `# define __ACCLIB_RDTSC_REGS : : "<string>" (t) : "<string>", "<string>", "<string>", "<string>"`
- [L4722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4722) `#endif`
- [L4723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4723) `#endif`
- [L4726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4726) `#if (ACC_ARCH_AMD64 \|\| ACC_ARCH_I386) && (ACC_ASM_SYNTAX_GNUC)`
- [L4733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4733) `#elif (ACC_ARCH_I386) && (ACC_ASM_SYNTAX_MSC)`
- [L4738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4738) `# if (ACC_CC_MSC && (_MSC_VER < 1200))`
- [L4741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4741) `# else`
- [L4743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4743) `# endif`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4748) `#else`
- [L4750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4750) `#endif`
- [L4752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4752) `#if (ACC_OS_WIN32 && ACC_CC_PELLESC && (__POCC__ >= 290))`
- [L4754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4754) `#endif`
- [L4755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4755) `#endif`
- [L4756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4756) `#endif`
- [L4757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4757) `#if defined(ACC_WANT_ACCLIB_DOSALLOC)`
- [L4758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4758) `# undef ACC_WANT_ACCLIB_DOSALLOC`
- [L4759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4759) `#define __ACCLIB_DOSALLOC_CH_INCLUDED 1`
- [L4760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4760) `#if !defined(ACCLIB_PUBLIC)`
- [L4761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4761) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L4762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4762) `#endif`
- [L4763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4763) `#if (ACC_OS_OS216)`
- [L4766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4766) `#endif`
- [L4767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4767) `#if (ACC_OS_DOS16 \|\| ACC_OS_WIN16)`
- [L4768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4768) `#if !defined(ACC_CC_AZTECC)`
- [L4801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4801) `#endif`
- [L4802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4802) `#endif`
- [L4803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4803) `#if (ACC_OS_OS216)`
- [L4824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4824) `#endif`
- [L4825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4825) `#endif`
- [L4826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4826) `#if defined(ACC_WANT_ACCLIB_HALLOC)`
- [L4827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4827) `# undef ACC_WANT_ACCLIB_HALLOC`
- [L4828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4828) `#define __ACCLIB_HALLOC_CH_INCLUDED 1`
- [L4829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4829) `#if !defined(ACCLIB_PUBLIC)`
- [L4830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4830) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L4831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4831) `#endif`
- [L4832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4832) `#if (ACC_HAVE_MM_HUGE_PTR)`
- [L4833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4833) `#if 1 && (ACC_OS_DOS16 && defined(BLX286))`
- [L4834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4834) `# define __ACCLIB_HALLOC_USE_DAH 1`
- [L4835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4835) `#elif 1 && (ACC_OS_DOS16 && defined(DOSX286))`
- [L4836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4836) `# define __ACCLIB_HALLOC_USE_DAH 1`
- [L4837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4837) `#elif 1 && (ACC_OS_OS216)`
- [L4838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4838) `# define __ACCLIB_HALLOC_USE_DAH 1`
- [L4839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4839) `#elif 1 && (ACC_OS_WIN16)`
- [L4840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4840) `# define __ACCLIB_HALLOC_USE_GA 1`
- [L4841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4841) `#elif 1 && (ACC_OS_DOS16) && (ACC_CC_BORLANDC) && defined(__DPMI16__)`
- [L4842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4842) `# define __ACCLIB_HALLOC_USE_GA 1`
- [L4843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4843) `#endif`
- [L4844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4844) `#endif`
- [L4845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4845) `#if (__ACCLIB_HALLOC_USE_DAH)`
- [L4846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4846) `#if 0 && (ACC_OS_OS216)`
- [L4848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4848) `#else`
- [L4851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4851) `#endif`
- [L4852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4852) `#endif`
- [L4853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4853) `#if (__ACCLIB_HALLOC_USE_GA)`
- [L4854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4854) `#if 0`
- [L4855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4855) `#define STRICT 1`
- [L4857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4857) `#else`
- [L4863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4863) `#endif`
- [L4864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4864) `#endif`
- [L4870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4870) `#if 0 && defined(__palmos__)`
- [L4872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4872) `#elif !defined(ACC_HAVE_MM_HUGE_PTR)`
- [L4875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4875) `#else`
- [L4879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4879) `#if (__ACCLIB_HALLOC_USE_DAH)`
- [L4883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4883) `#elif (__ACCLIB_HALLOC_USE_GA)`
- [L4894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4894) `#elif (ACC_CC_MSC && (_MSC_VER >= 700))`
- [L4896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4896) `#elif (ACC_CC_MSC \|\| ACC_CC_WATCOMC)`
- [L4898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4898) `#elif (ACC_CC_DMC \|\| ACC_CC_SYMANTECC \|\| ACC_CC_ZORTECHC)`
- [L4900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4900) `#elif (ACC_CC_BORLANDC \|\| ACC_CC_TURBOC)`
- [L4902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4902) `#elif defined(ACC_CC_AZTECC)`
- [L4904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4904) `#else`
- [L4907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4907) `#endif`
- [L4909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4909) `#endif`
- [L4916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4916) `#if 0 && defined(__palmos__)`
- [L4918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4918) `#elif !defined(ACC_HAVE_MM_HUGE_PTR)`
- [L4920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4920) `#else`
- [L4921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4921) `#if (__ACCLIB_HALLOC_USE_DAH)`
- [L4924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4924) `#elif (__ACCLIB_HALLOC_USE_GA)`
- [L4932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4932) `#elif (ACC_CC_MSC && (_MSC_VER >= 700))`
- [L4934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4934) `#elif (ACC_CC_MSC \|\| ACC_CC_WATCOMC)`
- [L4936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4936) `#elif (ACC_CC_DMC \|\| ACC_CC_SYMANTECC \|\| ACC_CC_ZORTECHC)`
- [L4938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4938) `#elif (ACC_CC_BORLANDC \|\| ACC_CC_TURBOC)`
- [L4940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4940) `#elif defined(ACC_CC_AZTECC)`
- [L4942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4942) `#else`
- [L4944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4944) `#endif`
- [L4945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4945) `#endif`
- [L4947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4947) `#endif`
- [L4948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4948) `#if defined(ACC_WANT_ACCLIB_HFREAD)`
- [L4949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4949) `# undef ACC_WANT_ACCLIB_HFREAD`
- [L4950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4950) `#define __ACCLIB_HFREAD_CH_INCLUDED 1`
- [L4951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4951) `#if !defined(ACCLIB_PUBLIC)`
- [L4952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4952) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L4953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4953) `#endif`
- [L4957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4957) `#if (ACC_HAVE_MM_HUGE_PTR)`
- [L4958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4958) `#if (ACC_MM_TINY \|\| ACC_MM_SMALL \|\| ACC_MM_MEDIUM)`
- [L4959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4959) `#define __ACCLIB_REQUIRE_HMEMCPY_CH 1`
- [L4972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4972) `#elif (ACC_MM_COMPACT \|\| ACC_MM_LARGE \|\| ACC_MM_HUGE)`
- [L4987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4987) `#else`
- [L4989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4989) `#endif`
- [L4990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4990) `#else`
- [L4992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4992) `#endif`
- [L4997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4997) `#if (ACC_HAVE_MM_HUGE_PTR)`
- [L4998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4998) `#if (ACC_MM_TINY \|\| ACC_MM_SMALL \|\| ACC_MM_MEDIUM)`
- [L4999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4999) `#define __ACCLIB_REQUIRE_HMEMCPY_CH 1`
- [L5012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5012) `#elif (ACC_MM_COMPACT \|\| ACC_MM_LARGE \|\| ACC_MM_HUGE)`
- [L5027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5027) `#else`
- [L5029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5029) `#endif`
- [L5030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5030) `#else`
- [L5032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5032) `#endif`
- [L5034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5034) `#endif`
- [L5035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5035) `#if defined(ACC_WANT_ACCLIB_HSREAD)`
- [L5036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5036) `# undef ACC_WANT_ACCLIB_HSREAD`
- [L5037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5037) `#define __ACCLIB_HSREAD_CH_INCLUDED 1`
- [L5038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5038) `#if !defined(ACCLIB_PUBLIC)`
- [L5039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5039) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L5040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5040) `#endif`
- [L5050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5050) `#if (ACC_HAVE_MM_HUGE_PTR)`
- [L5051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5051) `# define __ACCLIB_REQUIRE_HREAD_CH 1`
- [L5053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5053) `#elif (ACC_OS_DOS32) && defined(__DJGPP__)`
- [L5055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5055) `#else`
- [L5057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5057) `#endif`
- [L5061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5061) `#if defined(EAGAIN)`
- [L5063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5063) `#endif`
- [L5064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5064) `#if defined(EINTR)`
- [L5066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5066) `#endif`
- [L5084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5084) `#if (ACC_HAVE_MM_HUGE_PTR)`
- [L5085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5085) `# define __ACCLIB_REQUIRE_HREAD_CH 1`
- [L5087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5087) `#elif (ACC_OS_DOS32) && defined(__DJGPP__)`
- [L5089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5089) `#else`
- [L5091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5091) `#endif`
- [L5095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5095) `#if defined(EAGAIN)`
- [L5097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5097) `#endif`
- [L5098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5098) `#if defined(EINTR)`
- [L5100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5100) `#endif`
- [L5109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5109) `#endif`
- [L5110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5110) `#if defined(ACC_WANT_ACCLIB_UCLOCK)`
- [L5111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5111) `# undef ACC_WANT_ACCLIB_UCLOCK`
- [L5112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5112) `#define __ACCLIB_UCLOCK_CH_INCLUDED 1`
- [L5113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5113) `#if !defined(ACCLIB_PUBLIC)`
- [L5114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5114) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L5115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5115) `#endif`
- [L5116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5116) `#if (ACC_OS_DOS16 \|\| ACC_OS_WIN16)`
- [L5117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5117) `#elif (ACC_OS_DOS32 && ACC_CC_GNUC) && defined(__DJGPP__)`
- [L5118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5118) `#elif (ACC_OS_CYGWIN \|\| ACC_OS_WIN32 \|\| ACC_OS_WIN64) && (ACC_HAVE_WINDOWS_H)`
- [L5119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5119) `# if ((ACC_CC_DMC && (__DMC__ < 0x838)) \|\| ACC_CC_LCCWIN32)`
- [L5120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5120) `# define __ACCLIB_UCLOCK_USE_CLOCK 1`
- [L5121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5121) `# else`
- [L5122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5122) `# define __ACCLIB_UCLOCK_USE_WINMM 1`
- [L5123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5123) `# if (ACC_CC_MSC && (_MSC_VER >= 1200))`
- [L5125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5125) `# define __ACCLIB_UCLOCK_NEED_WARN_POP 1`
- [L5126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5126) `# endif`
- [L5127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5127) `# if (ACC_CC_MSC && (_MSC_VER >= 900))`
- [L5129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5129) `# elif (ACC_CC_MWERKS)`
- [L5130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5130) `# define LPUINT __ACC_MMSYSTEM_H_LPUINT`
- [L5131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5131) `# endif`
- [L5132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5132) `# if 1`
- [L5134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5134) `# else`
- [L5135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5135) `# if (ACC_CC_INTELC \|\| ACC_CC_MSC \|\| ACC_CC_PELLESC)`
- [L5137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5137) `# else`
- [L5139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5139) `# endif`
- [L5140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5140) `# endif`
- [L5141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5141) `# if (ACC_CC_DMC)`
- [L5143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5143) `# elif (ACC_CC_INTELC \|\| ACC_CC_MSC \|\| ACC_CC_PELLESC)`
- [L5145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5145) `# elif (ACC_CC_MWERKS && (__MWERKS__ >= 0x3000))`
- [L5147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5147) `# elif (ACC_CC_SYMANTECC)`
- [L5149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5149) `# elif (ACC_CC_WATCOMC && (__WATCOMC__ >= 1050))`
- [L5151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5151) `# endif`
- [L5152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5152) `# endif`
- [L5153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5153) `#elif (ACC_OS_CYGWIN \|\| ACC_OS_DOS32 \|\| ACC_OS_EMX \|\| ACC_OS_OS2 \|\| ACC_OS_OS216 \|\| ACC_OS_TOS \|\| ACC_OS_WIN32 \|\| ACC_OS_WIN64)`
- [L5154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5154) `# define __ACCLIB_UCLOCK_USE_CLOCK 1`
- [L5155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5155) `#elif (ACC_OS_CONSOLE) && defined(CLOCKS_PER_SEC)`
- [L5156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5156) `# define __ACCLIB_UCLOCK_USE_CLOCK 1`
- [L5157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5157) `#elif (ACC_LIBC_ISOC90 \|\| ACC_LIBC_ISOC99) && defined(CLOCKS_PER_SEC)`
- [L5158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5158) `# define __ACCLIB_UCLOCK_USE_CLOCK 1`
- [L5159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5159) `#endif`
- [L5160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5160) `#if (__ACCLIB_UCLOCK_USE_CLOCK) && !defined(CLOCKS_PER_SEC)`
- [L5161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5161) `# if defined(CLK_TCK)`
- [L5162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5162) `# define CLOCKS_PER_SEC CLK_TCK`
- [L5163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5163) `# else`
- [L5164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5164) `# undef __ACCLIB_UCLOCK_USE_CLOCK`
- [L5165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5165) `# endif`
- [L5166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5166) `#endif`
- [L5170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5170) `#if (__ACCLIB_UCLOCK_USE_QPC)`
- [L5172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5172) `#endif`
- [L5175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5175) `#if (__ACCLIB_UCLOCK_USE_PERFCTR)`
- [L5179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5179) `#endif`
- [L5180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5180) `#if (__ACCLIB_UCLOCK_USE_QPC)`
- [L5189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5189) `#endif`
- [L5200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5200) `#if (__ACCLIB_UCLOCK_USE_PERFCTR)`
- [L5202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5202) `#endif`
- [L5207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5207) `#if (__ACCLIB_UCLOCK_USE_RDTSC)`
- [L5209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5209) `#endif`
- [L5210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5210) `#if (__ACCLIB_UCLOCK_USE_PERFCTR)`
- [L5216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5216) `#endif`
- [L5217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5217) `#if (__ACCLIB_UCLOCK_USE_QPC)`
- [L5228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5228) `#endif`
- [L5230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5230) `#if (ACC_OS_DOS16 \|\| ACC_OS_WIN16)`
- [L5231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5231) `# if (ACC_CC_AZTECC)`
- [L5233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5233) `# else`
- [L5237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5237) `# endif`
- [L5238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5238) `#elif (ACC_OS_DOS32 && ACC_CC_GNUC) && defined(__DJGPP__)`
- [L5240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5240) `#elif (__ACCLIB_UCLOCK_USE_CLOCK) && defined(acc_int64l_t)`
- [L5242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5242) `#elif (__ACCLIB_UCLOCK_USE_CLOCK)`
- [L5244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5244) `#elif (__ACCLIB_UCLOCK_USE_WINMM)`
- [L5246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5246) `#elif (__ACCLIB_UCLOCK_USE_GETRUSAGE)`
- [L5250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5250) `#elif (HAVE_GETTIMEOFDAY)`
- [L5254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5254) `#else`
- [L5256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5256) `#endif`
- [L5267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5267) `#if (__ACCLIB_UCLOCK_USE_RDTSC)`
- [L5272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5272) `#endif`
- [L5273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5273) `#if (__ACCLIB_UCLOCK_USE_PERFCTR)`
- [L5277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5277) `#endif`
- [L5278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5278) `#if (__ACCLIB_UCLOCK_USE_QPC)`
- [L5283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5283) `#endif`
- [L5284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5284) `#if (ACC_OS_DOS16 \|\| ACC_OS_WIN16)`
- [L5288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5288) `#elif (ACC_OS_DOS32 && ACC_CC_GNUC) && defined(__DJGPP__)`
- [L5291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5291) `#elif (__ACCLIB_UCLOCK_USE_CLOCK) && defined(acc_int64l_t)`
- [L5300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5300) `#elif (__ACCLIB_UCLOCK_USE_CLOCK)`
- [L5303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5303) `#elif (__ACCLIB_UCLOCK_USE_WINMM)`
- [L5306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5306) `#elif (__ACCLIB_UCLOCK_USE_GETRUSAGE)`
- [L5309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5309) `#elif (HAVE_GETTIMEOFDAY)`
- [L5312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5312) `#else`
- [L5315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5315) `#endif`
- [L5321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5321) `#if (__ACCLIB_UCLOCK_USE_PERFCTR)`
- [L5323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5323) `#endif`
- [L5328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5328) `#if defined(__ACCLIB_UCLOCK_NEED_WARN_POP)`
- [L5329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5329) `# if (ACC_CC_MSC && (_MSC_VER >= 1200))`
- [L5331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5331) `# else`
- [L5333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5333) `# endif`
- [L5334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5334) `# undef __ACCLIB_UCLOCK_NEED_WARN_POP`
- [L5335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5335) `#endif`
- [L5336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5336) `#endif`
- [L5337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5337) `#if defined(ACC_WANT_ACCLIB_MISC)`
- [L5338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5338) `# undef ACC_WANT_ACCLIB_MISC`
- [L5339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5339) `#define __ACCLIB_MISC_CH_INCLUDED 1`
- [L5340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5340) `#if !defined(ACCLIB_PUBLIC)`
- [L5341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5341) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L5342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5342) `#endif`
- [L5343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5343) `#if !defined(ACCLIB_PUBLIC_NOINLINE)`
- [L5344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5344) `# if defined(__acc_noinline)`
- [L5345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5345) `# define ACCLIB_PUBLIC_NOINLINE(r,f) __acc_noinline r __ACCLIB_FUNCNAME(f)`
- [L5346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5346) `# else`
- [L5347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5347) `# define ACCLIB_PUBLIC_NOINLINE(r,f) r __ACCLIB_FUNCNAME(f)`
- [L5348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5348) `# endif`
- [L5349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5349) `#endif`
- [L5354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5354) `#if (ACC_OS_CYGWIN)`
- [L5356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5356) `#elif (ACC_OS_EMX && defined(__RSXNT__))`
- [L5358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5358) `#elif (ACC_OS_WIN32 && ACC_CC_GNUC) && defined(__PW32__)`
- [L5360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5360) `#elif (ACC_OS_WIN32 \|\| ACC_OS_WIN64)`
- [L5361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5361) `# if (ACC_CC_PELLESC && (__POCC__ < 280))`
- [L5363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5363) `# elif (ACC_CC_WATCOMC && (__WATCOMC__ < 1000))`
- [L5365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5365) `# elif (ACC_CC_WATCOMC && (__WATCOMC__ < 1100))`
- [L5367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5367) `# else`
- [L5369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5369) `# endif`
- [L5370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5370) `#else`
- [L5372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5372) `#endif`
- [L5376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5376) `#if (ACC_OS_TOS && defined(__MINT__))`
- [L5385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5385) `#elif (ACC_OS_TOS)`
- [L5388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5388) `#elif (ACC_OS_DOS16 && (ACC_CC_AZTECC \|\| ACC_CC_PACIFICC))`
- [L5391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5391) `#elif (ACC_OS_DOS32 && ACC_CC_GNUC) && defined(__DJGPP__)`
- [L5401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5401) `#elif (ACC_OS_WIN32 && ACC_CC_GNUC) && defined(__PW32__)`
- [L5405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5405) `#elif (ACC_OS_DOS32 && ACC_CC_HIGHC)`
- [L5414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5414) `#elif (ACC_OS_WIN32 && ACC_CC_MWERKS) && defined(__MSL__)`
- [L5417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5417) `#elif (ACC_OS_CYGWIN && (ACC_CC_GNUC < 0x025a00ul))`
- [L5420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5420) `#elif (ACC_OS_CYGWIN \|\| ACC_OS_DOS16 \|\| ACC_OS_DOS32 \|\| ACC_OS_EMX \|\| ACC_OS_OS2 \|\| ACC_OS_OS216 \|\| ACC_OS_WIN16 \|\| ACC_OS_WIN32 \|\| ACC_OS_WIN64)`
- [L5422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5422) `#if !defined(ACC_CC_ZORTECHC)`
- [L5424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5424) `#endif`
- [L5430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5430) `#else`
- [L5434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5434) `#endif`
- [L5440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5440) `#if (ACC_OS_DOS16 && !defined(ACC_CC_AZTECC))`
- [L5449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5449) `#elif (ACC_OS_DOS32 && ACC_CC_WATCOMC)`
- [L5458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5458) `#elif (ACC_HAVE_WINDOWS_H)`
- [L5468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5468) `#endif`
- [L5473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5473) `#if (ACC_OS_TOS && (ACC_CC_PUREC \|\| ACC_CC_TURBOC))`
- [L5476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5476) `#elif (ACC_OS_DOS32 && ACC_CC_GNUC) && defined(__DJGPP__)`
- [L5478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5478) `#elif (ACC_OS_WIN32 && ACC_CC_GNUC) && defined(__PW32__)`
- [L5480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5480) `#elif (ACC_OS_DOS16 \|\| ACC_OS_DOS32 \|\| ACC_OS_OS2 \|\| ACC_OS_OS216 \|\| ACC_OS_WIN16 \|\| ACC_OS_WIN32 \|\| ACC_OS_WIN64)`
- [L5482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5482) `# if (ACC_CC_HIGHC \|\| ACC_CC_PACIFICC)`
- [L5484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5484) `# else`
- [L5486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5486) `# endif`
- [L5487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5487) `#else`
- [L5489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5489) `#endif`
- [L5505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5505) `#if (ACC_OS_WIN32 && ACC_CC_PELLESC && (__POCC__ >= 290))`
- [L5508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5508) `#endif`
- [L5509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5509) `#if (ACC_OS_WIN16)`
- [L5511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5511) `#endif`
- [L5514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5514) `#if (ACC_OS_WIN16)`
- [L5516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5516) `#elif (ACC_ARCH_I086)`
- [L5517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5517) `#elif (ACC_OS_WIN64) && (ACC_HAVE_WINDOWS_H)`
- [L5519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5519) `#elif defined(ACC_CFG_NO_INLINE_ASM) && (ACC_OS_WIN32) && (ACC_HAVE_WINDOWS_H)`
- [L5521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5521) `#elif (ACC_ARCH_AMD64 \|\| ACC_ARCH_I386) && (ACC_ASM_SYNTAX_GNUC)`
- [L5523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5523) `#elif (ACC_ARCH_I386) && (ACC_ASM_SYNTAX_MSC)`
- [L5525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5525) `#elif (ACC_OS_WIN32) && (ACC_HAVE_WINDOWS_H)`
- [L5527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5527) `#else`
- [L5529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5529) `#endif`
- [L5536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5536) `#if (ACC_ARCH_AMD64 \|\| ACC_ARCH_I386) && (ACC_ASM_SYNTAX_GNUC)`
- [L5540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5540) `#elif (ACC_ARCH_I386) && (ACC_ASM_SYNTAX_MSC)`
- [L5548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5548) `#else`
- [L5550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5550) `#endif`
- [L5555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5555) `#if (ACC_ARCH_AMD64) && (ACC_ASM_SYNTAX_GNUC)`
- [L5562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5562) `#elif (ACC_ARCH_I386) && (ACC_ASM_SYNTAX_GNUC)`
- [L5569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5569) `#elif (ACC_ARCH_I386) && (ACC_ASM_SYNTAX_MSC)`
- [L5580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5580) `#else`
- [L5582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5582) `#endif`
- [L5587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5587) `#if (ACC_ARCH_AMD64 \|\| ACC_ARCH_I386) && (ACC_ASM_SYNTAX_GNUC)`
- [L5592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5592) `#else`
- [L5594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5594) `#endif`
- [L5596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5596) `#if (ACC_OS_WIN32 && ACC_CC_PELLESC && (__POCC__ >= 290))`
- [L5598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5598) `#endif`
- [L5599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5599) `#endif`
- [L5600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5600) `#if defined(ACC_WANT_ACCLIB_WILDARGV)`
- [L5601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5601) `# undef ACC_WANT_ACCLIB_WILDARGV`
- [L5602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5602) `#define __ACCLIB_WILDARGV_CH_INCLUDED 1`
- [L5603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5603) `#if !defined(ACCLIB_PUBLIC)`
- [L5604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5604) `# define ACCLIB_PUBLIC(r,f) r __ACCLIB_FUNCNAME(f)`
- [L5605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5605) `#endif`
- [L5606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5606) `#if (ACC_OS_DOS16 \|\| ACC_OS216 \|\| ACC_OS_WIN16)`
- [L5607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5607) `#if 0 && (ACC_CC_MSC)`
- [L5611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5611) `#endif`
- [L5612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5612) `#endif`
- [L5613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5613) `#if (ACC_OS_WIN32 \|\| ACC_OS_WIN64)`
- [L5614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5614) `#if (ACC_CC_INTELC \|\| ACC_CC_MSC)`
- [L5618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5618) `#endif`
- [L5619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5619) `#endif`
- [L5620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5620) `#if (ACC_OS_EMX)`
- [L5621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5621) `#define __ACCLIB_HAVE_ACC_WILDARGV 1`
- [L5629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5629) `#endif`
- [L5630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5630) `#if (ACC_OS_CONSOLE_PSP) && defined(__PSPSDK_DEBUG__)`
- [L5631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5631) `#define __ACCLIB_HAVE_ACC_WILDARGV 1`
- [L5637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5637) `#endif`
- [L5638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5638) `#if !defined(__ACCLIB_HAVE_ACC_WILDARGV)`
- [L5639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5639) `#define __ACCLIB_HAVE_ACC_WILDARGV 1`
- [L5642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5642) `#if 1 && (ACC_ARCH_I086PM)`
- [L5644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5644) `#elif 1 && (ACC_ARCH_M68K && ACC_OS_TOS && ACC_CC_GNUC) && defined(__MINT__)`
- [L5648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5648) `#endif`
- [L5651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5651) `#endif`
- [L5652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5652) `#endif`


## Function list
- [L2506–2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2506-L2511) `extern __acc_forceinline unsigned long __ACC_UA_GET_LE16(const void* pp)` → [`__ACC_UA_GET_LE16`](../../../symbols/77.md#sym-7780566e354e8b40b68d6fe4c7813a4190d6202a)
- [L2516–2519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2516-L2519) `extern __acc_forceinline void __ACC_UA_SET_LE16(void* pp, unsigned long v)` → [`__ACC_UA_SET_LE16`](../../../symbols/8e.md#sym-8ecd1bec1918d529b42b217ecb329aaa32ae4421)
- [L2542–2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2542-L2547) `extern __acc_forceinline unsigned long __ACC_UA_GET_LE32(const void* pp)` → [`__ACC_UA_GET_LE32`](../../../symbols/23.md#sym-23df2706f020d62d838be8449c6e7a476701838f)
- [L2552–2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2552-L2555) `extern __acc_forceinline void __ACC_UA_SET_LE32(void* pp, unsigned long v)` → [`__ACC_UA_SET_LE32`](../../../symbols/18.md#sym-1887f5867cb71435d7807f7a4b23e1172863b43e)
- [L2905–2910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2905-L2910) `extern __acc_forceinline unsigned long __ACC_UA_GET_LE16(const void* pp)` → [`__ACC_UA_GET_LE16`](../../../symbols/77.md#sym-7780566e354e8b40b68d6fe4c7813a4190d6202a)
- [L2915–2918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2915-L2918) `extern __acc_forceinline void __ACC_UA_SET_LE16(void* pp, unsigned long v)` → [`__ACC_UA_SET_LE16`](../../../symbols/8e.md#sym-8ecd1bec1918d529b42b217ecb329aaa32ae4421)
- [L2941–2946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2941-L2946) `extern __acc_forceinline unsigned long __ACC_UA_GET_LE32(const void* pp)` → [`__ACC_UA_GET_LE32`](../../../symbols/23.md#sym-23df2706f020d62d838be8449c6e7a476701838f)
- [L2951–2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2951-L2954) `extern __acc_forceinline void __ACC_UA_SET_LE32(void* pp, unsigned long v)` → [`__ACC_UA_SET_LE32`](../../../symbols/18.md#sym-1887f5867cb71435d7807f7a4b23e1172863b43e)
- [L4198–4206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4198-L4206) `ACCLIB_PUBLIC(unsigned, acc_ua_get_be16) (const acc_hvoid_p p)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4207–4211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4207-L4211) `ACCLIB_PUBLIC(acc_uint32l_t, acc_ua_get_be24) (const acc_hvoid_p p)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4212–4220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4212-L4220) `ACCLIB_PUBLIC(acc_uint32l_t, acc_ua_get_be32) (const acc_hvoid_p p)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4221–4230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4221-L4230) `ACCLIB_PUBLIC(void, acc_ua_set_be16) (acc_hvoid_p p, unsigned v)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4231–4237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4231-L4237) `ACCLIB_PUBLIC(void, acc_ua_set_be24) (acc_hvoid_p p, acc_uint32l_t v)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4238–4249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4238-L4249) `ACCLIB_PUBLIC(void, acc_ua_set_be32) (acc_hvoid_p p, acc_uint32l_t v)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4250–4258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4250-L4258) `ACCLIB_PUBLIC(unsigned, acc_ua_get_le16) (const acc_hvoid_p p)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4259–4263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4259-L4263) `ACCLIB_PUBLIC(acc_uint32l_t, acc_ua_get_le24) (const acc_hvoid_p p)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4264–4272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4264-L4272) `ACCLIB_PUBLIC(acc_uint32l_t, acc_ua_get_le32) (const acc_hvoid_p p)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4273–4282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4273-L4282) `ACCLIB_PUBLIC(void, acc_ua_set_le16) (acc_hvoid_p p, unsigned v)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4283–4289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4283-L4289) `ACCLIB_PUBLIC(void, acc_ua_set_le24) (acc_hvoid_p p, acc_uint32l_t v)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4290–4301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4290-L4301) `ACCLIB_PUBLIC(void, acc_ua_set_le32) (acc_hvoid_p p, acc_uint32l_t v)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4303–4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4303-L4324) `ACCLIB_PUBLIC(acc_uint64l_t, acc_ua_get_be64) (const acc_hvoid_p p)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4325–4357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4325-L4357) `ACCLIB_PUBLIC(void, acc_ua_set_be64) (acc_hvoid_p p, acc_uint64l_t v)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4360–4381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4360-L4381) `ACCLIB_PUBLIC(acc_uint64l_t, acc_ua_get_le64) (const acc_hvoid_p p)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4382–4414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4382-L4414) `ACCLIB_PUBLIC(void, acc_ua_set_le64) (acc_hvoid_p p, acc_uint64l_t v)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4441–4444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4441-L4444) `ACCLIB_PUBLIC_NOINLINE(int, acc_vget_int) (int v, int expr)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L4445–4448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4445-L4448) `ACCLIB_PUBLIC_NOINLINE(long, acc_vget_long) (long v, int expr)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L4450–4453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4450-L4453) `ACCLIB_PUBLIC_NOINLINE(acc_int64l_t, acc_vget_acc_int64l_t) (acc_int64l_t v, int expr)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L4455–4458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4455-L4458) `ACCLIB_PUBLIC_NOINLINE(acc_hsize_t, acc_vget_acc_hsize_t) (acc_hsize_t v, int expr)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L4460–4463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4460-L4463) `ACCLIB_PUBLIC_NOINLINE(float, acc_vget_float) (float v, int expr)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L4466–4469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4466-L4469) `ACCLIB_PUBLIC_NOINLINE(double, acc_vget_double) (double v, int expr)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L4471–4474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4471-L4474) `ACCLIB_PUBLIC_NOINLINE(acc_hvoid_p, acc_vget_acc_hvoid_p) (acc_hvoid_p v, int expr)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L4476–4480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4476-L4480) `ACCLIB_PUBLIC_NOINLINE(acc_hvoid_p, acc_vget_acc_hvoid_cp) (const acc_hvoid_p vv, int expr)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L4482–4485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4482-L4485) `ACCLIB_PUBLIC_NOINLINE(const acc_hvoid_p, acc_vget_acc_hvoid_cp) (const acc_hvoid_p v, int expr)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L4494–4510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4494-L4510) `ACCLIB_PUBLIC(int, acc_hmemcmp) (const acc_hvoid_p s1, const acc_hvoid_p s2, acc_hsize_t len)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4571–4574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4571-L4574) `ACCLIB_PUBLIC(void, acc_srand31) (acc_rand31_p r, acc_uint32l_t seed)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4575–4580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4575-L4580) `ACCLIB_PUBLIC(acc_uint32l_t, acc_rand31) (acc_rand31_p r)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4582–4586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4582-L4586) `ACCLIB_PUBLIC(void, acc_srand48) (acc_rand48_p r, acc_uint32l_t seed)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4587–4592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4587-L4592) `ACCLIB_PUBLIC(acc_uint32l_t, acc_rand48) (acc_rand48_p r)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4593–4598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4593-L4598) `ACCLIB_PUBLIC(acc_uint32l_t, acc_rand48_r32) (acc_rand48_p r)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4601–4604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4601-L4604) `ACCLIB_PUBLIC(void, acc_srand64) (acc_rand64_p r, acc_uint64l_t seed)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4605–4612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4605-L4612) `ACCLIB_PUBLIC(acc_uint32l_t, acc_rand64) (acc_rand64_p r)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4613–4620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4613-L4620) `ACCLIB_PUBLIC(acc_uint32l_t, acc_rand64_r32) (acc_rand64_p r)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4622–4631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4622-L4631) `ACCLIB_PUBLIC(void, acc_srandmt) (acc_randmt_p r, acc_uint32l_t seed)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4632–4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4632-L4635) `ACCLIB_PUBLIC(acc_uint32l_t, acc_randmt) (acc_randmt_p r)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4636–4649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4636-L4649) `ACCLIB_PUBLIC(acc_uint32l_t, acc_randmt_r32) (acc_randmt_p r)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4656–4665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4656-L4665) `ACCLIB_PUBLIC(void, acc_srandmt64) (acc_randmt64_p r, acc_uint64l_t seed)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4667–4672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4667-L4672) `ACCLIB_PUBLIC(acc_uint32l_t, acc_randmt64) (acc_randmt64_p r)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4674–4687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4674-L4687) `ACCLIB_PUBLIC(acc_uint64l_t, acc_randmt64_r64) (acc_randmt64_p r)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4724–4746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4724-L4746) `ACCLIB_PUBLIC(int, acc_tsc_read) (acc_uint32e_t* t)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4769–4784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4769-L4784) `ACCLIB_PUBLIC(void __far*, acc_dos_alloc) (unsigned long size)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4785–4800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4785-L4800) `ACCLIB_PUBLIC(int, acc_dos_free) (void __far* p)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4804–4813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4804-L4813) `ACCLIB_PUBLIC(void __far*, acc_dos_alloc) (unsigned long size)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4814–4823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4814-L4823) `ACCLIB_PUBLIC(int, acc_dos_free) (void __far* p)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4865–4911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4865-L4911) `ACCLIB_PUBLIC(acc_hvoid_p, acc_halloc) (acc_hsize_t size)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4912–4946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4912-L4946) `ACCLIB_PUBLIC(void, acc_hfree) (acc_hvoid_p p)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4954–4993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4954-L4993) `ACCLIB_PUBLIC(acc_hsize_t, acc_hfread) (void* vfp, acc_hvoid_p buf, acc_hsize_t size)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L4994–5033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4994-L5033) `ACCLIB_PUBLIC(acc_hsize_t, acc_hfwrite) (void* vfp, const acc_hvoid_p buf, acc_hsize_t size)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5041–5074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5041-L5074) `ACCLIB_PUBLIC(long, acc_safe_hread) (int fd, acc_hvoid_p buf, long size)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5075–5108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5075-L5108) `ACCLIB_PUBLIC(long, acc_safe_hwrite) (int fd, const acc_hvoid_p buf, long size)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5167–5195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5167-L5195) `ACCLIB_PUBLIC(int, acc_uclock_open) (acc_uclock_handle_p h)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5196–5204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5196-L5204) `ACCLIB_PUBLIC(int, acc_uclock_close) (acc_uclock_handle_p h)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5205–5259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5205-L5259) `ACCLIB_PUBLIC(void, acc_uclock_read) (acc_uclock_handle_p h, acc_uclock_p c)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5260–5317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5260-L5317) `ACCLIB_PUBLIC(double, acc_uclock_get_elapsed) (acc_uclock_handle_p h, const acc_uclock_p start, const acc_uclock_p stop)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5318–5327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5318-L5327) `ACCLIB_PUBLIC(int, acc_uclock_flush_cpu_cache) (acc_uclock_handle_p h, unsigned flags)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5350–5373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5350-L5373) `ACCLIB_PUBLIC(acclib_handle_t, acc_get_osfhandle) (int fd)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5374–5435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5374-L5435) `ACCLIB_PUBLIC(int, acc_set_binmode) (int fd, int binary)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5436–5470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5436-L5470) `ACCLIB_PUBLIC(int, acc_isatty) (int fd)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5471–5490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5471-L5490) `ACCLIB_PUBLIC(int, acc_mkdir) (const char* name, unsigned mode)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5491–5497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5491-L5497) `ACCLIB_PUBLIC(acc_int32l_t, acc_muldiv32) (acc_int32l_t a, acc_int32l_t b, acc_int32l_t x)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5498–5504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5498-L5504) `ACCLIB_PUBLIC(acc_uint32l_t, acc_umuldiv32) (acc_uint32l_t a, acc_uint32l_t b, acc_uint32l_t x)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5512–5530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5512-L5530) `ACCLIB_PUBLIC_NOINLINE(void, acc_debug_break) (void)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L5531–5533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5531-L5533) `ACCLIB_PUBLIC_NOINLINE(void, acc_debug_nop) (void)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L5534–5551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5534-L5551) `ACCLIB_PUBLIC_NOINLINE(int, acc_debug_align_check_query) (void)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L5585–5595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5585-L5595) `ACCLIB_PUBLIC_NOINLINE(int, acc_debug_running_on_valgrind) (void)` → [`ACCLIB_PUBLIC_NOINLINE`](../../../symbols/a6.md#sym-a6f39f3b41756a4c87e6f8a0630f2a10f2f57684)
- [L5610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5610) `ACC_EXTERN_C int __acc_cdecl _setargv(void)` → [`_setargv`](../../../symbols/2a.md#sym-2af09bebec0c07aa6df8a10fca544dd6e4c2bbcd)
- [L5617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5617) `ACC_EXTERN_C int __acc_cdecl _setargv(void)` → [`_setargv`](../../../symbols/2a.md#sym-2af09bebec0c07aa6df8a10fca544dd6e4c2bbcd)
- [L5622–5628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5622-L5628) `ACCLIB_PUBLIC(void, acc_wildargv) (int* argc, char*** argv)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5633–5636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5633-L5636) `ACCLIB_PUBLIC(void, acc_wildargv) (int* argc, char*** argv)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)
- [L5640–5650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L5640-L5650) `ACCLIB_PUBLIC(void, acc_wildargv) (int* argc, char*** argv)` → [`ACCLIB_PUBLIC`](../../../symbols/1b.md#sym-1bc44043a71dc68930ab5a788a171868de166d2d)


### __ACC_UA_GET_LE16 — [L2506–2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2506-L2511)

`extern __acc_forceinline unsigned long __ACC_UA_GET_LE16(const void* pp)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2507) **cast_expression** `(const acc_uint16e_t*) pp`
- [L2507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2507) **init_declarator** `* p = (const acc_uint16e_t*) pp`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2510) **return_statement** `return v;`


### __ACC_UA_SET_LE16 — [L2516–2519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2516-L2519)

`extern __acc_forceinline void __ACC_UA_SET_LE16(void* pp, unsigned long v)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2517) **cast_expression** `(acc_uint16e_t*) pp`
- [L2517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2517) **init_declarator** `* p = (acc_uint16e_t*) pp`


### __ACC_UA_GET_LE32 — [L2542–2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2542-L2547)

`extern __acc_forceinline unsigned long __ACC_UA_GET_LE32(const void* pp)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2543) **cast_expression** `(const acc_uint32e_t*) pp`
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2543) **init_declarator** `* p = (const acc_uint32e_t*) pp`
- [L2546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2546) **return_statement** `return v;`


### __ACC_UA_SET_LE32 — [L2552–2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2552-L2555)

`extern __acc_forceinline void __ACC_UA_SET_LE32(void* pp, unsigned long v)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2553) **cast_expression** `(acc_uint32e_t*) pp`
- [L2553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2553) **init_declarator** `* p = (acc_uint32e_t*) pp`


### __ACC_UA_GET_LE16 — [L2905–2910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2905-L2910)

`extern __acc_forceinline unsigned long __ACC_UA_GET_LE16(const void* pp)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2906) **cast_expression** `(const acc_uint16e_t*) pp`
- [L2906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2906) **init_declarator** `* p = (const acc_uint16e_t*) pp`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2909) **return_statement** `return v;`


### __ACC_UA_SET_LE16 — [L2915–2918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2915-L2918)

`extern __acc_forceinline void __ACC_UA_SET_LE16(void* pp, unsigned long v)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2916) **cast_expression** `(acc_uint16e_t*) pp`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2916) **init_declarator** `* p = (acc_uint16e_t*) pp`


### __ACC_UA_GET_LE32 — [L2941–2946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2941-L2946)

`extern __acc_forceinline unsigned long __ACC_UA_GET_LE32(const void* pp)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2942) **cast_expression** `(const acc_uint32e_t*) pp`
- [L2942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2942) **init_declarator** `* p = (const acc_uint32e_t*) pp`
- [L2945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2945) **return_statement** `return v;`


### __ACC_UA_SET_LE32 — [L2951–2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2951-L2954)

`extern __acc_forceinline void __ACC_UA_SET_LE32(void* pp, unsigned long v)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2952) **cast_expression** `(acc_uint32e_t*) pp`
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L2952) **init_declarator** `* p = (acc_uint32e_t*) pp`


### ACCLIB_PUBLIC — [L4198–4206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4198-L4206)

`ACCLIB_PUBLIC(unsigned, acc_ua_get_be16) (const acc_hvoid_p p)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4201) **call_expression** `ACC_UA_GET_BE16(p)`
- [L4201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4201) **return_statement** `return ACC_UA_GET_BE16(p);`
- [L4203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4203) **cast_expression** `(const acc_hbyte_p) p`
- [L4203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4203) **init_declarator** `b = (const acc_hbyte_p) p`
- [L4204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4204) **binary_expression** `((unsigned)b[1]) \| ((unsigned)b[0] << 8)`
- [L4204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4204) **binary_expression** `(unsigned)b[0] << 8`
- [L4204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4204) **cast_expression** `(unsigned)b[0]`
- [L4204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4204) **cast_expression** `(unsigned)b[1]`
- [L4204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4204) **return_statement** `return ((unsigned)b[1]) \| ((unsigned)b[0] << 8);`


### ACCLIB_PUBLIC — [L4207–4211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4207-L4211)

`ACCLIB_PUBLIC(acc_uint32l_t, acc_ua_get_be24) (const acc_hvoid_p p)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4209) **cast_expression** `(const acc_hbyte_p) p`
- [L4209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4209) **init_declarator** `b = (const acc_hbyte_p) p`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4210) **binary_expression** `((acc_uint32l_t)b[2]) \| ((acc_uint32l_t)b[1] << 8)`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4210) **binary_expression** `((acc_uint32l_t)b[2]) \| ((acc_uint32l_t)b[1] << 8) \| ((acc_uint32l_t)b[0] << 16)`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4210) **binary_expression** `(acc_uint32l_t)b[0] << 16`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4210) **binary_expression** `(acc_uint32l_t)b[1] << 8`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4210) **cast_expression** `(acc_uint32l_t)b[0]`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4210) **cast_expression** `(acc_uint32l_t)b[1]`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4210) **cast_expression** `(acc_uint32l_t)b[2]`
- [L4210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4210) **return_statement** `return ((acc_uint32l_t)b[2]) \| ((acc_uint32l_t)b[1] << 8) \| ((acc_uint32l_t)b[0] << 16);`


### ACCLIB_PUBLIC — [L4212–4220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4212-L4220)

`ACCLIB_PUBLIC(acc_uint32l_t, acc_ua_get_be32) (const acc_hvoid_p p)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4215) **call_expression** `ACC_UA_GET_BE32(p)`
- [L4215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4215) **return_statement** `return ACC_UA_GET_BE32(p);`
- [L4217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4217) **cast_expression** `(const acc_hbyte_p) p`
- [L4217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4217) **init_declarator** `b = (const acc_hbyte_p) p`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4218) **binary_expression** `((acc_uint32l_t)b[3]) \| ((acc_uint32l_t)b[2] << 8)`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4218) **binary_expression** `((acc_uint32l_t)b[3]) \| ((acc_uint32l_t)b[2] << 8) \| ((acc_uint32l_t)b[1] << 16)`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4218) **binary_expression** `((acc_uint32l_t)b[3]) \| ((acc_uint32l_t)b[2] << 8) \| ((acc_uint32l_t)b[1] << 16) \| ((acc_uint32l_t)b[0] << 24)`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4218) **binary_expression** `(acc_uint32l_t)b[0] << 24`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4218) **binary_expression** `(acc_uint32l_t)b[1] << 16`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4218) **binary_expression** `(acc_uint32l_t)b[2] << 8`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4218) **cast_expression** `(acc_uint32l_t)b[0]`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4218) **cast_expression** `(acc_uint32l_t)b[1]`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4218) **cast_expression** `(acc_uint32l_t)b[2]`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4218) **cast_expression** `(acc_uint32l_t)b[3]`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4218) **return_statement** `return ((acc_uint32l_t)b[3]) \| ((acc_uint32l_t)b[2] << 8) \| ((acc_uint32l_t)b[1] << 16) \| ((acc_uint32l_t)b[0] << 24);`


### ACCLIB_PUBLIC — [L4221–4230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4221-L4230)

`ACCLIB_PUBLIC(void, acc_ua_set_be16) (acc_hvoid_p p, unsigned v)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4224) **call_expression** `ACC_UA_SET_BE16(p, v)`
- [L4226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4226) **cast_expression** `(acc_hbyte_p) p`
- [L4226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4226) **init_declarator** `b = (acc_hbyte_p) p`
- [L4227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4227) **assignment_expression** `b[1] = (unsigned char) ((v >> 0) & 0xff)`
- [L4227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4227) **binary_expression** `(v >> 0) & 0xff`
- [L4227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4227) **binary_expression** `v >> 0`
- [L4227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4227) **cast_expression** `(unsigned char) ((v >> 0) & 0xff)`
- [L4228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4228) **assignment_expression** `b[0] = (unsigned char) ((v >> 8) & 0xff)`
- [L4228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4228) **binary_expression** `(v >> 8) & 0xff`
- [L4228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4228) **binary_expression** `v >> 8`
- [L4228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4228) **cast_expression** `(unsigned char) ((v >> 8) & 0xff)`


### ACCLIB_PUBLIC — [L4231–4237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4231-L4237)

`ACCLIB_PUBLIC(void, acc_ua_set_be24) (acc_hvoid_p p, acc_uint32l_t v)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4233) **cast_expression** `(acc_hbyte_p) p`
- [L4233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4233) **init_declarator** `b = (acc_hbyte_p) p`
- [L4234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4234) **assignment_expression** `b[2] = (unsigned char) ((v >> 0) & 0xff)`
- [L4234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4234) **binary_expression** `(v >> 0) & 0xff`
- [L4234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4234) **binary_expression** `v >> 0`
- [L4234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4234) **cast_expression** `(unsigned char) ((v >> 0) & 0xff)`
- [L4235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4235) **assignment_expression** `b[1] = (unsigned char) ((v >> 8) & 0xff)`
- [L4235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4235) **binary_expression** `(v >> 8) & 0xff`
- [L4235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4235) **binary_expression** `v >> 8`
- [L4235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4235) **cast_expression** `(unsigned char) ((v >> 8) & 0xff)`
- [L4236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4236) **assignment_expression** `b[0] = (unsigned char) ((v >> 16) & 0xff)`
- [L4236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4236) **binary_expression** `(v >> 16) & 0xff`
- [L4236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4236) **binary_expression** `v >> 16`
- [L4236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4236) **cast_expression** `(unsigned char) ((v >> 16) & 0xff)`


### ACCLIB_PUBLIC — [L4238–4249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4238-L4249)

`ACCLIB_PUBLIC(void, acc_ua_set_be32) (acc_hvoid_p p, acc_uint32l_t v)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4241) **call_expression** `ACC_UA_SET_BE32(p, v)`
- [L4243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4243) **cast_expression** `(acc_hbyte_p) p`
- [L4243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4243) **init_declarator** `b = (acc_hbyte_p) p`
- [L4244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4244) **assignment_expression** `b[3] = (unsigned char) ((v >> 0) & 0xff)`
- [L4244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4244) **binary_expression** `(v >> 0) & 0xff`
- [L4244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4244) **binary_expression** `v >> 0`
- [L4244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4244) **cast_expression** `(unsigned char) ((v >> 0) & 0xff)`
- [L4245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4245) **assignment_expression** `b[2] = (unsigned char) ((v >> 8) & 0xff)`
- [L4245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4245) **binary_expression** `(v >> 8) & 0xff`
- [L4245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4245) **binary_expression** `v >> 8`
- [L4245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4245) **cast_expression** `(unsigned char) ((v >> 8) & 0xff)`
- [L4246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4246) **assignment_expression** `b[1] = (unsigned char) ((v >> 16) & 0xff)`
- [L4246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4246) **binary_expression** `(v >> 16) & 0xff`
- [L4246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4246) **binary_expression** `v >> 16`
- [L4246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4246) **cast_expression** `(unsigned char) ((v >> 16) & 0xff)`
- [L4247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4247) **assignment_expression** `b[0] = (unsigned char) ((v >> 24) & 0xff)`
- [L4247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4247) **binary_expression** `(v >> 24) & 0xff`
- [L4247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4247) **binary_expression** `v >> 24`
- [L4247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4247) **cast_expression** `(unsigned char) ((v >> 24) & 0xff)`


### ACCLIB_PUBLIC — [L4250–4258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4250-L4258)

`ACCLIB_PUBLIC(unsigned, acc_ua_get_le16) (const acc_hvoid_p p)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4253) **call_expression** `ACC_UA_GET_LE16(p)`
- [L4253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4253) **return_statement** `return ACC_UA_GET_LE16(p);`
- [L4255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4255) **cast_expression** `(const acc_hbyte_p) p`
- [L4255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4255) **init_declarator** `b = (const acc_hbyte_p) p`
- [L4256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4256) **binary_expression** `((unsigned)b[0]) \| ((unsigned)b[1] << 8)`
- [L4256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4256) **binary_expression** `(unsigned)b[1] << 8`
- [L4256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4256) **cast_expression** `(unsigned)b[0]`
- [L4256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4256) **cast_expression** `(unsigned)b[1]`
- [L4256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4256) **return_statement** `return ((unsigned)b[0]) \| ((unsigned)b[1] << 8);`


### ACCLIB_PUBLIC — [L4259–4263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4259-L4263)

`ACCLIB_PUBLIC(acc_uint32l_t, acc_ua_get_le24) (const acc_hvoid_p p)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4261) **cast_expression** `(const acc_hbyte_p) p`
- [L4261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4261) **init_declarator** `b = (const acc_hbyte_p) p`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4262) **binary_expression** `((acc_uint32l_t)b[0]) \| ((acc_uint32l_t)b[1] << 8)`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4262) **binary_expression** `((acc_uint32l_t)b[0]) \| ((acc_uint32l_t)b[1] << 8) \| ((acc_uint32l_t)b[2] << 16)`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4262) **binary_expression** `(acc_uint32l_t)b[1] << 8`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4262) **binary_expression** `(acc_uint32l_t)b[2] << 16`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4262) **cast_expression** `(acc_uint32l_t)b[0]`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4262) **cast_expression** `(acc_uint32l_t)b[1]`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4262) **cast_expression** `(acc_uint32l_t)b[2]`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4262) **return_statement** `return ((acc_uint32l_t)b[0]) \| ((acc_uint32l_t)b[1] << 8) \| ((acc_uint32l_t)b[2] << 16);`


### ACCLIB_PUBLIC — [L4264–4272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4264-L4272)

`ACCLIB_PUBLIC(acc_uint32l_t, acc_ua_get_le32) (const acc_hvoid_p p)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4267) **call_expression** `ACC_UA_GET_LE32(p)`
- [L4267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4267) **return_statement** `return ACC_UA_GET_LE32(p);`
- [L4269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4269) **cast_expression** `(const acc_hbyte_p) p`
- [L4269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4269) **init_declarator** `b = (const acc_hbyte_p) p`
- [L4270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4270) **binary_expression** `((acc_uint32l_t)b[0]) \| ((acc_uint32l_t)b[1] << 8)`
- [L4270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4270) **binary_expression** `((acc_uint32l_t)b[0]) \| ((acc_uint32l_t)b[1] << 8) \| ((acc_uint32l_t)b[2] << 16)`
- [L4270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4270) **binary_expression** `((acc_uint32l_t)b[0]) \| ((acc_uint32l_t)b[1] << 8) \| ((acc_uint32l_t)b[2] << 16) \| ((acc_uint32l_t)b[3] << 24)`
- [L4270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4270) **binary_expression** `(acc_uint32l_t)b[1] << 8`
- [L4270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4270) **binary_expression** `(acc_uint32l_t)b[2] << 16`
- [L4270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4270) **binary_expression** `(acc_uint32l_t)b[3] << 24`
- [L4270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4270) **cast_expression** `(acc_uint32l_t)b[0]`
- [L4270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4270) **cast_expression** `(acc_uint32l_t)b[1]`
- [L4270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4270) **cast_expression** `(acc_uint32l_t)b[2]`
- [L4270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4270) **cast_expression** `(acc_uint32l_t)b[3]`
- [L4270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4270) **return_statement** `return ((acc_uint32l_t)b[0]) \| ((acc_uint32l_t)b[1] << 8) \| ((acc_uint32l_t)b[2] << 16) \| ((acc_uint32l_t)b[3] << 24);`


### ACCLIB_PUBLIC — [L4273–4282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4273-L4282)

`ACCLIB_PUBLIC(void, acc_ua_set_le16) (acc_hvoid_p p, unsigned v)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4276) **call_expression** `ACC_UA_SET_LE16(p, v)`
- [L4278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4278) **cast_expression** `(acc_hbyte_p) p`
- [L4278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4278) **init_declarator** `b = (acc_hbyte_p) p`
- [L4279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4279) **assignment_expression** `b[0] = (unsigned char) ((v >> 0) & 0xff)`
- [L4279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4279) **binary_expression** `(v >> 0) & 0xff`
- [L4279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4279) **binary_expression** `v >> 0`
- [L4279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4279) **cast_expression** `(unsigned char) ((v >> 0) & 0xff)`
- [L4280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4280) **assignment_expression** `b[1] = (unsigned char) ((v >> 8) & 0xff)`
- [L4280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4280) **binary_expression** `(v >> 8) & 0xff`
- [L4280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4280) **binary_expression** `v >> 8`
- [L4280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4280) **cast_expression** `(unsigned char) ((v >> 8) & 0xff)`


### ACCLIB_PUBLIC — [L4283–4289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4283-L4289)

`ACCLIB_PUBLIC(void, acc_ua_set_le24) (acc_hvoid_p p, acc_uint32l_t v)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4285) **cast_expression** `(acc_hbyte_p) p`
- [L4285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4285) **init_declarator** `b = (acc_hbyte_p) p`
- [L4286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4286) **assignment_expression** `b[0] = (unsigned char) ((v >> 0) & 0xff)`
- [L4286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4286) **binary_expression** `(v >> 0) & 0xff`
- [L4286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4286) **binary_expression** `v >> 0`
- [L4286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4286) **cast_expression** `(unsigned char) ((v >> 0) & 0xff)`
- [L4287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4287) **assignment_expression** `b[1] = (unsigned char) ((v >> 8) & 0xff)`
- [L4287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4287) **binary_expression** `(v >> 8) & 0xff`
- [L4287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4287) **binary_expression** `v >> 8`
- [L4287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4287) **cast_expression** `(unsigned char) ((v >> 8) & 0xff)`
- [L4288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4288) **assignment_expression** `b[2] = (unsigned char) ((v >> 16) & 0xff)`
- [L4288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4288) **binary_expression** `(v >> 16) & 0xff`
- [L4288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4288) **binary_expression** `v >> 16`
- [L4288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4288) **cast_expression** `(unsigned char) ((v >> 16) & 0xff)`


### ACCLIB_PUBLIC — [L4290–4301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4290-L4301)

`ACCLIB_PUBLIC(void, acc_ua_set_le32) (acc_hvoid_p p, acc_uint32l_t v)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4293) **call_expression** `ACC_UA_SET_LE32(p, v)`
- [L4295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4295) **cast_expression** `(acc_hbyte_p) p`
- [L4295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4295) **init_declarator** `b = (acc_hbyte_p) p`
- [L4296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4296) **assignment_expression** `b[0] = (unsigned char) ((v >> 0) & 0xff)`
- [L4296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4296) **binary_expression** `(v >> 0) & 0xff`
- [L4296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4296) **binary_expression** `v >> 0`
- [L4296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4296) **cast_expression** `(unsigned char) ((v >> 0) & 0xff)`
- [L4297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4297) **assignment_expression** `b[1] = (unsigned char) ((v >> 8) & 0xff)`
- [L4297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4297) **binary_expression** `(v >> 8) & 0xff`
- [L4297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4297) **binary_expression** `v >> 8`
- [L4297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4297) **cast_expression** `(unsigned char) ((v >> 8) & 0xff)`
- [L4298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4298) **assignment_expression** `b[2] = (unsigned char) ((v >> 16) & 0xff)`
- [L4298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4298) **binary_expression** `(v >> 16) & 0xff`
- [L4298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4298) **binary_expression** `v >> 16`
- [L4298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4298) **cast_expression** `(unsigned char) ((v >> 16) & 0xff)`
- [L4299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4299) **assignment_expression** `b[3] = (unsigned char) ((v >> 24) & 0xff)`
- [L4299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4299) **binary_expression** `(v >> 24) & 0xff`
- [L4299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4299) **binary_expression** `v >> 24`
- [L4299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4299) **cast_expression** `(unsigned char) ((v >> 24) & 0xff)`


### ACCLIB_PUBLIC — [L4303–4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4303-L4324)

`ACCLIB_PUBLIC(acc_uint64l_t, acc_ua_get_be64) (const acc_hvoid_p p)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4306) **call_expression** `ACC_UA_GET_BE64(p)`
- [L4306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4306) **return_statement** `return ACC_UA_GET_BE64(p);`
- [L4308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4308) **cast_expression** `(const acc_hbyte_p) p`
- [L4308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4308) **init_declarator** `b = (const acc_hbyte_p) p`
- [L4310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4310) **assignment_expression** `v1 = ACC_UA_GET_BE32(b + 0)`
- [L4310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4310) **binary_expression** `b + 0`
- [L4310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4310) **call_expression** `ACC_UA_GET_BE32(b + 0)`
- [L4311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4311) **assignment_expression** `v0 = ACC_UA_GET_BE32(b + 4)`
- [L4311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4311) **binary_expression** `b + 4`
- [L4311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4311) **call_expression** `ACC_UA_GET_BE32(b + 4)`
- [L4312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4312) **binary_expression** `((acc_uint64l_t)v0) \| ((acc_uint64l_t)v1 << 32)`
- [L4312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4312) **binary_expression** `(acc_uint64l_t)v1 << 32`
- [L4312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4312) **cast_expression** `(acc_uint64l_t)v0`
- [L4312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4312) **cast_expression** `(acc_uint64l_t)v1`
- [L4312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4312) **return_statement** `return ((acc_uint64l_t)v0) \| ((acc_uint64l_t)v1 << 32);`
- [L4313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4313) **binary_expression** `(ACC_SIZEOF_LONG >= 8) \|\| (ACC_SIZEOF_SIZE_T >= 8)`
- [L4313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4313) **binary_expression** `ACC_SIZEOF_LONG >= 8`
- [L4313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h#L4313) **binary_expression** `ACC_SIZEOF_SIZE_T >= 8`
