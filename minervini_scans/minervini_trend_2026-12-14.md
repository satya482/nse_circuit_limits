> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# Minervini Trend Template Scan - 2026-12-14
*Generated 2026-12-14 15:49 IST*

### Additions / Deletions vs previous run
| Additions | Deletions |
|-----------|-----------|
| [AEGISVOPAK](https://in.tradingview.com/chart/?symbol=NSE:AEGISVOPAK) | [63MOONS](https://in.tradingview.com/chart/?symbol=NSE:63MOONS) |
| [AJAXENGG](https://in.tradingview.com/chart/?symbol=NSE:AJAXENGG) | [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL) |
| [AKUMS](https://in.tradingview.com/chart/?symbol=NSE:AKUMS) | [DELTACORP](https://in.tradingview.com/chart/?symbol=NSE:DELTACORP) |
| [ALIVUS](https://in.tradingview.com/chart/?symbol=NSE:ALIVUS) | [GHCLTEXTIL](https://in.tradingview.com/chart/?symbol=NSE:GHCLTEXTIL) |
| [BALRAMCHIN](https://in.tradingview.com/chart/?symbol=NSE:BALRAMCHIN) | [GRAPHITE](https://in.tradingview.com/chart/?symbol=NSE:GRAPHITE) |
| [BALUFORGE](https://in.tradingview.com/chart/?symbol=NSE:BALUFORGE) | [HINDOILEXP](https://in.tradingview.com/chart/?symbol=NSE:HINDOILEXP) |
| [BSE](https://in.tradingview.com/chart/?symbol=NSE:BSE) | [LOTUSDEV](https://in.tradingview.com/chart/?symbol=NSE:LOTUSDEV) |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE) | [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS) |
| [LODHA](https://in.tradingview.com/chart/?symbol=NSE:LODHA) | [MOBIKWIK](https://in.tradingview.com/chart/?symbol=NSE:MOBIKWIK) |
| [MEDANTA](https://in.tradingview.com/chart/?symbol=NSE:MEDANTA) | [RADICO](https://in.tradingview.com/chart/?symbol=NSE:RADICO) |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP) | [RAYMOND](https://in.tradingview.com/chart/?symbol=NSE:RAYMOND) |
| [MMFL](https://in.tradingview.com/chart/?symbol=NSE:MMFL) | [ROSSTECH](https://in.tradingview.com/chart/?symbol=NSE:ROSSTECH) |
| [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST) | [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY) |
| [NRBBEARING](https://in.tradingview.com/chart/?symbol=NSE:NRBBEARING) | [SOLARA](https://in.tradingview.com/chart/?symbol=NSE:SOLARA) |
| [RBA](https://in.tradingview.com/chart/?symbol=NSE:RBA) | [SOUTHBANK](https://in.tradingview.com/chart/?symbol=NSE:SOUTHBANK) |
| [ROTO](https://in.tradingview.com/chart/?symbol=NSE:ROTO) | [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA) |
| [SETL](https://in.tradingview.com/chart/?symbol=NSE:SETL) | [TVSMOTOR](https://in.tradingview.com/chart/?symbol=NSE:TVSMOTOR) |
| [SHILPAMED](https://in.tradingview.com/chart/?symbol=NSE:SHILPAMED) | [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH) |
| [SHRIPISTON](https://in.tradingview.com/chart/?symbol=NSE:SHRIPISTON) | [VIJAYA](https://in.tradingview.com/chart/?symbol=NSE:VIJAYA) |
| [SPORTKING](https://in.tradingview.com/chart/?symbol=NSE:SPORTKING) |  |
| [TIPSMUSIC](https://in.tradingview.com/chart/?symbol=NSE:TIPSMUSIC) |  |

### Scan definition
| Filter | Value |
|--------|-------|
| Exchange | NSE common equity |
| Price | > Rs 50 |
| Market cap | Rs 1,000 Cr - Rs 5 Lakh Cr |
| Criteria (all must pass) | close > SMA50 > SMA150 > SMA200 stack, SMA200 rising 21d, close within 25% of 52wk high, close >= 30% above 52wk low, RS gate |
| RS gate | Daily RS Line > Weekly RS EMA9, Weekly RS EMA9 rising (RS = close/NIFTY MIDSML 400 x 1000) |
| Age | Consecutive trading days all 9 checks (incl. RS gate) have held true together, capped at 400d |
| Float gate | AVOID dropped from scan, SAFE/CAUTION shown under symbol (float_gate.py) |
| Symbol tags | trap - liq (avg10Cr-todayCr) - CMF - DEL% |

---

**Qualifying: 130**

### Trend Template Qualifiers

**TradingView watchlist** *(sectioned by trend age — paste into TV import)*
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###<2 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:360ONE,NSE:AEGISLOG,NSE:AKUMS,NSE:ALIVUS,NSE:ANGELONE,NSE:ARFIN,NSE:AVALON,NSE:AZAD,NSE:BALUFORGE,NSE:BANCOINDIA,NSE:BBOX,NSE:BSE,NSE:CENTUM,NSE:CGCL,NSE:CYIENT,NSE:DIACABS,NSE:EMCURE,NSE:GMMPFAUDLR,NSE:ITCHOTELS,NSE:LODHA,NSE:MARICO,NSE:MARINE,NSE:MINDACORP,NSE:MOTHERSON,NSE:NAUKRI,NSE:NRBBEARING,NSE:NYKAA,NSE:PERSISTENT,NSE:PNB,NSE:PRIVISCL,NSE:PWL,NSE:RBA,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:ROTO,NSE:SETL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARINDS,NSE:SYRMA,NSE:TIPSMUSIC,NSE:ZYDUSLIFE,###2-4 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AEGISVOPAK,NSE:AETHER,NSE:AJAXENGG,NSE:ASTRAMICRO,NSE:BAJAJHLDNG,NSE:BALRAMCHIN,NSE:BEML,NSE:COHANCE,NSE:CPPLUS,NSE:CRAFTSMAN,NSE:FILATEX,NSE:GESHIP,NSE:GREAVESCOT,NSE:GROWW,NSE:HAL,NSE:HIKAL,NSE:IGIL,NSE:INOXINDIA,NSE:NELCAST,NSE:NEULANDLAB,NSE:ONEPOINT,NSE:PARAGMILK,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:PRESTIGE,NSE:QPOWER,NSE:SPORTKING,NSE:UNOMINDA,NSE:WOCKPHARMA,###1-2 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AARTIDRUGS,NSE:AARTIPHARM,NSE:ABCAPITAL,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:ARIS,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BOSCHLTD,NSE:COFORGE,NSE:DIVISLAB,NSE:DLF,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GAIL,NSE:GLAND,NSE:GLENMARK,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INDHOTEL,NSE:INDIGO,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:LUMAXTECH,NSE:MAHABANK,NSE:MANAKCOAT,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MMFL,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:NEOGEN,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA,NSE:URBANCO,###2-3 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ABDL,NSE:CUPID,NSE:PVRINOX,NSE:SHYAMMETL,###3-6 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:GCSL,NSE:RATNAVEER,NSE:SBC,NSE:SHREEJISPG,NSE:WELSPUNLIV,###6+ MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:LAURUSLABS
```

| Symbol | Close | %off 52wk-high | %above 52wk-low | Age | SMA stack | RS gate | Day chg% |
|--------|------:|----------------:|------------------:|----:|:---------:|:-------:|--------:|
| [LODHA](https://in.tradingview.com/chart/?symbol=NSE:LODHA)<br><sub>✓ SAFE . →210Cr · 369Cr . ↓CMF5d</sub> | 1255.00 | -4.7% | +85.4% | 0d | SMA-OK | RS-OK | +4.40% |
| [TIPSMUSIC](https://in.tradingview.com/chart/?symbol=NSE:TIPSMUSIC)<br><sub>✓ SAFE . ↗37Cr · 218Cr . ↓CMF0d</sub> | 789.00 | -5.3% | +60.7% | 0d | SMA-OK | RS-OK | +2.47% |
| [SHILPAMED](https://in.tradingview.com/chart/?symbol=NSE:SHILPAMED)<br><sub>✓ SAFE . →82Cr · 206Cr . ↓CMF30d</sub> | 960.00 | -10.6% | +259.6% | 0d | SMA-OK | RS-OK | +7.99% |
| [BALUFORGE](https://in.tradingview.com/chart/?symbol=NSE:BALUFORGE)<br><sub>✓ SAFE . →49Cr · 171Cr . ↑CMF0d</sub> | 526.50 | -19.4% | +47.8% | 0d | SMA-OK | RS-OK | +2.73% |
| [ALIVUS](https://in.tradingview.com/chart/?symbol=NSE:ALIVUS)<br><sub>✓ SAFE . →33Cr · 47Cr . ↓CMF23d</sub> | 1425.00 | -8.6% | +65.7% | 0d | SMA-OK | RS-OK | +2.74% |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE)<br><sub>✓ SAFE . ↗240Cr · 45Cr . ↓CMF8d</sub> | 2222.00 | -5.9% | +62.8% | 0d | SMA-OK | RS-OK | +2.40% |
| [SHRIPISTON](https://in.tradingview.com/chart/?symbol=NSE:SHRIPISTON)<br><sub>✓ SAFE . ↗33Cr · 43Cr . ↑CMF9d</sub> | 4370.00 | -8.0% | +64.5% | 0d | SMA-OK | RS-OK | +0.92% |
| [BSE](https://in.tradingview.com/chart/?symbol=NSE:BSE)<br><sub>✓ SAFE . →1320Cr · 1421Cr . ↓CMF2d</sub> | 4110.30 | -6.7% | +59.4% | 1d | SMA-OK | RS-OK | +0.79% |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP)<br><sub>✓ SAFE . ↗72Cr · 526Cr . ↑CMF0d</sub> | 777.10 | 0.0% | +61.6% | 1d | SMA-OK | RS-OK | +7.48% |
| [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON)<br><sub>✓ SAFE . →328Cr · 355Cr . ↓CMF2d</sub> | 166.56 | -3.7% | +58.5% | 1d | SMA-OK | RS-OK | -1.59% |
| [CGCL](https://in.tradingview.com/chart/?symbol=NSE:CGCL)<br><sub>✓ SAFE . →154Cr · 224Cr . ↑CMF0d</sub> | 249.70 | -10.8% | +64.3% | 1d | SMA-OK | RS-OK | +1.63% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>✓ SAFE . →165Cr · 121Cr . ↑CMF30d</sub> | 368.55 | -3.2% | +57.0% | 1d | SMA-OK | RS-OK | -1.72% |
| [ROLEXRINGS](https://in.tradingview.com/chart/?symbol=NSE:ROLEXRINGS)<br><sub>✓ SAFE . ↗50Cr · 77Cr . ↓CMF6d</sub> | 199.41 | -8.6% | +79.6% | 1d | SMA-OK | RS-OK | -0.23% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>✓ SAFE . →142Cr · 70Cr . ↑CMF3d</sub> | 1253.00 | -0.2% | +45.6% | 1d | SMA-OK | RS-OK | -0.15% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>✓ SAFE . ↗118Cr · 68Cr . ↓CMF30d</sub> | 4460.10 | -9.4% | +113.1% | 1d | SMA-OK | RS-OK | +2.89% |
| [AVALON](https://in.tradingview.com/chart/?symbol=NSE:AVALON)<br><sub>✓ SAFE . ↘59Cr · 42Cr . ↑CMF5d</sub> | 2182.60 | -14.0% | +174.9% | 1d | SMA-OK | RS-OK | +2.49% |
| [NAUKRI](https://in.tradingview.com/chart/?symbol=NSE:NAUKRI)<br><sub>✓ SAFE . →142Cr · 38Cr . ↓CMF1d</sub> | 1268.50 | -8.0% | +37.0% | 1d | SMA-OK | RS-OK | -0.49% |
| [RBA](https://in.tradingview.com/chart/?symbol=NSE:RBA)<br><sub>✓ SAFE . ↗33Cr · 35Cr . ↓CMF8d</sub> | 97.47 | -8.4% | +70.2% | 1d | SMA-OK | RS-OK | +2.17% |
| [360ONE](https://in.tradingview.com/chart/?symbol=NSE:360ONE)<br><sub>⚠ CAUTION . ↘93Cr · 75Cr . ↑CMF19d</sub> | 1280.00 | 0.0% | +37.7% | 2d | SMA-OK | RS-OK | +1.25% |
| [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA)<br><sub>✓ SAFE . ↗192Cr · 98Cr . ↑CMF1d</sub> | 773.80 | -1.3% | +53.4% | 3d | SMA-OK | RS-OK | -1.30% |
| [AZAD](https://in.tradingview.com/chart/?symbol=NSE:AZAD)<br><sub>✓ SAFE . ↘147Cr · 50Cr . ↑CMF1d</sub> | 2703.00 | -11.7% | +97.8% | 5d | SMA-OK | RS-OK | -0.07% |
| [BBOX](https://in.tradingview.com/chart/?symbol=NSE:BBOX)<br><sub>✓ SAFE . ↗379Cr · 432Cr . ↓CMF0d</sub> | 1054.05 | -6.2% | +135.7% | 6d | SMA-OK | RS-OK | -2.29% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>✓ SAFE . ↗231Cr · 197Cr . ↑CMF20d</sub> | 415.40 | -2.9% | +43.9% | 6d | SMA-OK | RS-OK | -0.22% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>✓ SAFE . ↘196Cr · 152Cr . ↓CMF1d</sub> | 19840.00 | -11.6% | +68.5% | 6d | SMA-OK | RS-OK | -0.60% |
| [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR)<br><sub>✓ SAFE . ↗102Cr · 119Cr . ↑CMF9d</sub> | 1571.30 | 0.0% | +112.9% | 6d | SMA-OK | RS-OK | +3.37% |
| [PERSISTENT](https://in.tradingview.com/chart/?symbol=NSE:PERSISTENT)<br><sub>✓ SAFE . ↘247Cr · 118Cr . ↑CMF30d</sub> | 6372.50 | -2.9% | +48.2% | 6d | SMA-OK | RS-OK | +0.05% |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA)<br><sub>✓ SAFE . →185Cr · 109Cr . ↑CMF9d</sub> | 1661.00 | -6.8% | +159.5% | 6d | SMA-OK | RS-OK | +1.29% |
| [ITCHOTELS](https://in.tradingview.com/chart/?symbol=NSE:ITCHOTELS)<br><sub>✓ SAFE . ↘193Cr · 74Cr . ↓CMF30d</sub> | 202.97 | -1.2% | +47.2% | 6d | SMA-OK | RS-OK | +0.02% |
| [SETL](https://in.tradingview.com/chart/?symbol=NSE:SETL)<br><sub>✓ SAFE . ↗26Cr · 64Cr . ↑CMF6d</sub> | 437.55 | -6.5% | +314.2% | 6d | SMA-OK | RS-OK | +6.77% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>✓ SAFE . →106Cr · 64Cr . ↓CMF10d</sub> | 415.50 | -0.6% | +252.3% | 6d | SMA-OK | RS-OK | -0.60% |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL)<br><sub>✓ SAFE . ↘146Cr · 59Cr . ↑CMF3d</sub> | 146.08 | -5.1% | +83.6% | 6d | SMA-OK | RS-OK | +0.08% |
| [PRIVISCL](https://in.tradingview.com/chart/?symbol=NSE:PRIVISCL)<br><sub>✓ SAFE . →48Cr · 54Cr . ↑CMF11d</sub> | 3926.00 | 0.0% | +50.1% | 6d | SMA-OK | RS-OK | +1.10% |
| [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN)<br><sub>✓ SAFE . ↗34Cr · 35Cr . ↑CMF16d</sub> | 120.65 | 0.0% | +95.4% | 6d | SMA-OK | RS-OK | +0.63% |
| [NRBBEARING](https://in.tradingview.com/chart/?symbol=NSE:NRBBEARING)<br><sub>✓ SAFE . →25Cr · 28Cr . ↑CMF6d</sub> | 518.00 | -4.5% | +139.6% | 6d | SMA-OK | RS-OK | +2.78% |
| [PNB](https://in.tradingview.com/chart/?symbol=NSE:PNB)<br><sub>✓ SAFE . ↘391Cr · 376Cr . ↑CMF30d</sub> | 144.18 | -7.2% | +49.1% | 7d | SMA-OK | RS-OK | -4.48% |
| [ANGELONE](https://in.tradingview.com/chart/?symbol=NSE:ANGELONE)<br><sub>✓ SAFE . ↘400Cr · 1134Cr . ↓CMF18d</sub> | 406.00 | 0.0% | +90.5% | 8d | SMA-OK | RS-OK | +4.84% |
| [ROTO](https://in.tradingview.com/chart/?symbol=NSE:ROTO)<br><sub>✓ SAFE . ↗56Cr · 480Cr . ↑CMF0d</sub> | 82.60 | 0.0% | +71.8% | 8d | SMA-OK | RS-OK | +10.80% |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT)<br><sub>✓ SAFE . ↗187Cr · 81Cr . ↑CMF9d</sub> | 1476.80 | 0.0% | +96.2% | 8d | SMA-OK | RS-OK | +2.83% |
| [AEGISLOG](https://in.tradingview.com/chart/?symbol=NSE:AEGISLOG)<br><sub>✓ SAFE . →113Cr · 104Cr . ↑CMF30d</sub> | 1371.00 | -7.9% | +133.2% | 9d | SMA-OK | RS-OK | -2.11% |
| [MARINE](https://in.tradingview.com/chart/?symbol=NSE:MARINE)<br><sub>↗52Cr · 41Cr . ↑CMF6d</sub> | 468.50 | -2.2% | +208.8% | 9d | SMA-OK | RS-OK | +1.19% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>✓ SAFE . →175Cr · 119Cr . ↑CMF30d</sub> | 937.15 | -1.5% | +30.0% | 10d | SMA-OK | RS-OK | -1.48% |
| [AKUMS](https://in.tradingview.com/chart/?symbol=NSE:AKUMS)<br><sub>✓ SAFE . ↗42Cr · 49Cr . ↑CMF6d</sub> | 870.50 | -4.4% | +108.1% | 10d | SMA-OK | RS-OK | -3.46% |
| [NEULANDLAB](https://in.tradingview.com/chart/?symbol=NSE:NEULANDLAB)<br><sub>✓ SAFE . →113Cr · 260Cr . ↑CMF30d</sub> | 23055.00 | -3.9% | +99.5% | 11d | SMA-OK | RS-OK | +5.42% |
| [HAL](https://in.tradingview.com/chart/?symbol=NSE:HAL)<br><sub>✓ SAFE . →574Cr · 219Cr . ↑CMF30d</sub> | 5465.00 | -0.5% | +56.7% | 11d | SMA-OK | RS-OK | -0.36% |
| [HIKAL](https://in.tradingview.com/chart/?symbol=NSE:HIKAL)<br><sub>✓ SAFE . ↗113Cr · 150Cr . ↑CMF1d</sub> | 247.00 | -3.6% | +67.9% | 11d | SMA-OK | RS-OK | -2.81% |
| [PARAS](https://in.tradingview.com/chart/?symbol=NSE:PARAS)<br><sub>✓ SAFE . ↗587Cr · 139Cr . ↓CMF6d</sub> | 1495.00 | -2.5% | +155.7% | 11d | SMA-OK | RS-OK | -2.43% |
| [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE)<br><sub>✓ SAFE . ↘108Cr · 97Cr . ↑CMF30d</sub> | 1795.00 | -5.1% | +59.3% | 11d | SMA-OK | RS-OK | +2.34% |
| [CPPLUS](https://in.tradingview.com/chart/?symbol=NSE:CPPLUS)<br><sub>✓ SAFE . →79Cr · 80Cr . ↑CMF4d</sub> | 4420.00 | -2.5% | +222.4% | 11d | SMA-OK | RS-OK | +3.27% |
| [GESHIP](https://in.tradingview.com/chart/?symbol=NSE:GESHIP)<br><sub>✓ SAFE . ↗117Cr · 71Cr . ↑CMF6d</sub> | 1648.00 | -4.4% | +53.8% | 11d | SMA-OK | RS-OK | +3.91% |
| [ASTRAMICRO](https://in.tradingview.com/chart/?symbol=NSE:ASTRAMICRO)<br><sub>✓ SAFE . ↗78Cr · 66Cr . ↓CMF2d</sub> | 1764.00 | -5.2% | +106.1% | 11d | SMA-OK | RS-OK | -1.67% |
| [ONEPOINT](https://in.tradingview.com/chart/?symbol=NSE:ONEPOINT)<br><sub>✓ SAFE . →31Cr · 59Cr . ↑CMF3d</sub> | 94.02 | 0.0% | +127.2% | 11d | SMA-OK | RS-OK | +2.75% |
| [BALRAMCHIN](https://in.tradingview.com/chart/?symbol=NSE:BALRAMCHIN)<br><sub>✓ SAFE . ↗113Cr · 41Cr . ↑CMF3d</sub> | 694.95 | -9.4% | +74.7% | 11d | SMA-OK | RS-OK | +0.35% |
| [AETHER](https://in.tradingview.com/chart/?symbol=NSE:AETHER)<br><sub>✓ SAFE . ↗84Cr · 29Cr . ↑CMF17d</sub> | 1925.00 | -2.4% | +135.9% | 11d | SMA-OK | RS-OK | +0.36% |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER)<br><sub>✓ SAFE . ↘47Cr · 34Cr . ↑CMF7d</sub> | 1645.00 | -5.9% | +176.4% | 12d | SMA-OK | RS-OK | -3.86% |
| [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST)<br><sub>✓ SAFE . ↗97Cr · 275Cr . ↑CMF3d</sub> | 200.75 | 0.0% | +127.6% | 15d | SMA-OK | RS-OK | +6.28% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>✓ SAFE . ↗204Cr · 181Cr . ↑CMF7d</sub> | 541.80 | -5.6% | +93.6% | 15d | SMA-OK | RS-OK | -5.61% |
| [SPORTKING](https://in.tradingview.com/chart/?symbol=NSE:SPORTKING)<br><sub>✓ SAFE . →29Cr · 179Cr . ↑CMF11d</sub> | 250.40 | -6.7% | +214.2% | 15d | SMA-OK | RS-OK | +4.16% |
| [WOCKPHARMA](https://in.tradingview.com/chart/?symbol=NSE:WOCKPHARMA)<br><sub>✓ SAFE . ↗350Cr · 179Cr . ↑CMF25d</sub> | 2318.00 | -6.9% | +110.7% | 15d | SMA-OK | RS-OK | -0.59% |
| [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG)<br><sub>⚠ CAUTION . ↗100Cr · 98Cr . ↑CMF1d</sub> | 12062.00 | -4.6% | +37.9% | 15d | SMA-OK | RS-OK | -1.35% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>✓ SAFE . ↘61Cr · 59Cr . ↑CMF17d</sub> | 2376.00 | -0.0% | +121.4% | 15d | SMA-OK | RS-OK | +1.68% |
| [AJAXENGG](https://in.tradingview.com/chart/?symbol=NSE:AJAXENGG)<br><sub>✓ SAFE . ↘5Cr · 33Cr . ↑CMF21d</sub> | 652.60 | 0.0% | +61.5% | 15d | SMA-OK | RS-OK | +6.63% |
| [GROWW](https://in.tradingview.com/chart/?symbol=NSE:GROWW)<br><sub>✓ SAFE . ↘576Cr · 490Cr . ↓CMF5d</sub> | 234.42 | -2.8% | +64.0% | 17d | SMA-OK | RS-OK | -0.67% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>✓ SAFE . →136Cr · 168Cr . ↑CMF29d</sub> | 1417.00 | -1.6% | +39.9% | 18d | SMA-OK | RS-OK | -1.33% |
| [PETRONET](https://in.tradingview.com/chart/?symbol=NSE:PETRONET)<br><sub>✓ SAFE . →103Cr · 69Cr . ↑CMF30d</sub> | 344.95 | -0.4% | +44.9% | 18d | SMA-OK | RS-OK | +0.10% |
| [POONAWALLA](https://in.tradingview.com/chart/?symbol=NSE:POONAWALLA)<br><sub>✓ SAFE . ↘75Cr · 67Cr . ↑CMF30d</sub> | 516.00 | -0.9% | +40.1% | 18d | SMA-OK | RS-OK | +1.78% |
| [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL)<br><sub>✓ SAFE . ↗94Cr · 39Cr . ↑CMF3d</sub> | 463.00 | -7.4% | +59.1% | 19d | SMA-OK | RS-OK | -2.32% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>✓ SAFE . ↘159Cr · 171Cr . ↑CMF30d</sub> | 359.50 | 0.0% | +198.1% | 20d | SMA-OK | RS-OK | +5.29% |
| [BEML](https://in.tradingview.com/chart/?symbol=NSE:BEML)<br><sub>✓ SAFE . ↘227Cr · 87Cr . ↑CMF11d</sub> | 2294.70 | -6.8% | +67.6% | 20d | SMA-OK | RS-OK | -2.35% |
| [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN)<br><sub>✓ SAFE . →67Cr · 54Cr . ↑CMF30d</sub> | 13325.00 | -2.0% | +103.5% | 20d | SMA-OK | RS-OK | -2.01% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>✓ SAFE . ↗128Cr · 34Cr . ↓CMF0d</sub> | 365.00 | -2.9% | +102.9% | 20d | SMA-OK | RS-OK | -2.93% |
| [FILATEX](https://in.tradingview.com/chart/?symbol=NSE:FILATEX)<br><sub>✓ SAFE . ↘29Cr · 30Cr . ↓CMF18d</sub> | 111.89 | -6.0% | +203.2% | 20d | SMA-OK | RS-OK | -3.96% |
| [AEGISVOPAK](https://in.tradingview.com/chart/?symbol=NSE:AEGISVOPAK)<br><sub>✓ SAFE . ↗28Cr · 25Cr . ↑CMF20d</sub> | 311.70 | -2.1% | +92.8% | 20d | SMA-OK | RS-OK | -0.13% |
| [INDIGO](https://in.tradingview.com/chart/?symbol=NSE:INDIGO)<br><sub>✓ SAFE . ↘377Cr · 397Cr . ↓CMF2d</sub> | 5742.50 | -1.0% | +45.6% | 22d | SMA-OK | RS-OK | -1.03% |
| [URBANCO](https://in.tradingview.com/chart/?symbol=NSE:URBANCO)<br><sub>✓ SAFE . ↘233Cr · 200Cr . ↑CMF21d</sub> | 192.00 | -2.7% | +86.4% | 23d | SMA-OK | RS-OK | +1.32% |
| [MANAKCOAT](https://in.tradingview.com/chart/?symbol=NSE:MANAKCOAT)<br><sub>✓ SAFE . ↗69Cr · 338Cr . ↑CMF0d</sub> | 194.12 | 0.0% | +100.7% | 24d | SMA-OK | RS-OK | +12.66% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>✓ SAFE . ↗65Cr · 326Cr . ↑CMF0d</sub> | 1095.20 | 0.0% | +69.4% | 24d | SMA-OK | RS-OK | +6.33% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>✓ SAFE . →784Cr · 329Cr . ↑CMF25d</sub> | 688.00 | -3.2% | +108.0% | 25d | SMA-OK | RS-OK | -0.32% |
| [DLF](https://in.tradingview.com/chart/?symbol=NSE:DLF)<br><sub>✓ SAFE . ↘184Cr · 306Cr . ↑CMF28d</sub> | 798.90 | -1.4% | +58.5% | 25d | SMA-OK | RS-OK | -0.01% |
| [SHALPAINTS](https://in.tradingview.com/chart/?symbol=NSE:SHALPAINTS)<br><sub>✓ SAFE . ↗219Cr · 249Cr . ↓CMF14d</sub> | 139.10 | 0.0% | +285.5% | 25d | SMA-OK | RS-OK | +3.18% |
| [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA)<br><sub>✓ SAFE . ↘138Cr · 241Cr . ↑CMF23d</sub> | 652.55 | 0.0% | +175.2% | 25d | SMA-OK | RS-OK | +5.90% |
| [MOTILALOFS](https://in.tradingview.com/chart/?symbol=NSE:MOTILALOFS)<br><sub>✓ SAFE . →177Cr · 225Cr . ↑CMF26d</sub> | 1307.00 | 0.0% | +108.1% | 25d | SMA-OK | RS-OK | +1.44% |
| [RKFORGE](https://in.tradingview.com/chart/?symbol=NSE:RKFORGE)<br><sub>✓ SAFE . →62Cr · 71Cr . ↑CMF0d</sub> | 850.00 | 0.0% | +83.7% | 25d | SMA-OK | RS-OK | +1.44% |
| [MEDANTA](https://in.tradingview.com/chart/?symbol=NSE:MEDANTA)<br><sub>✓ SAFE . ↗51Cr · 67Cr . ↑CMF6d</sub> | 1523.40 | -0.3% | +58.5% | 25d | SMA-OK | RS-OK | +2.17% |
| [ENGINERSIN](https://in.tradingview.com/chart/?symbol=NSE:ENGINERSIN)<br><sub>✓ SAFE . ↗114Cr · 59Cr . ↓CMF9d</sub> | 307.50 | -3.3% | +86.9% | 25d | SMA-OK | RS-OK | -0.10% |
| [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON)<br><sub>✓ SAFE . ↘33Cr · 41Cr . ↑CMF30d</sub> | 1999.00 | 0.0% | +224.9% | 25d | SMA-OK | RS-OK | +0.86% |
| [NEOGEN](https://in.tradingview.com/chart/?symbol=NSE:NEOGEN)<br><sub>✓ SAFE . ↘34Cr · 38Cr . ↑CMF21d</sub> | 2780.00 | -8.6% | +183.7% | 25d | SMA-OK | RS-OK | -3.30% |
| [JYOTICNC](https://in.tradingview.com/chart/?symbol=NSE:JYOTICNC)<br><sub>✓ SAFE . ↗85Cr · 38Cr . ↑CMF28d</sub> | 1177.00 | -1.2% | +101.0% | 25d | SMA-OK | RS-OK | -1.18% |
| [MMFL](https://in.tradingview.com/chart/?symbol=NSE:MMFL)<br><sub>✓ SAFE . ↗18Cr · 24Cr . ↓CMF0d</sub> | 724.95 | 0.0% | +106.6% | 25d | SMA-OK | RS-OK | +2.90% |
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE)<br><sub>✓ SAFE . ↘30Cr · 23Cr . ↑CMF12d</sub> | 1339.20 | -1.3% | +78.8% | 25d | SMA-OK | RS-OK | +0.84% |
| [MAHABANK](https://in.tradingview.com/chart/?symbol=NSE:MAHABANK)<br><sub>✓ SAFE . →289Cr · 311Cr . ↑CMF30d</sub> | 103.98 | -2.9% | +85.0% | 27d | SMA-OK | RS-OK | -2.95% |
| [ABCAPITAL](https://in.tradingview.com/chart/?symbol=NSE:ABCAPITAL)<br><sub>✓ SAFE . →112Cr · 51Cr . ↑CMF26d</sub> | 412.40 | -3.5% | +41.1% | 27d | SMA-OK | RS-OK | -0.39% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>✓ SAFE . ↘53Cr · 36Cr . ↑CMF21d</sub> | 526.60 | -5.1% | +105.5% | 27d | SMA-OK | RS-OK | +0.12% |
| [MANKIND](https://in.tradingview.com/chart/?symbol=NSE:MANKIND)<br><sub>✓ SAFE . ↘101Cr · 142Cr . ↑CMF12d</sub> | 2814.00 | 0.0% | +46.0% | 28d | SMA-OK | RS-OK | +2.33% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>✓ SAFE . ↗127Cr · 61Cr . ↑CMF30d</sub> | 5590.00 | -1.3% | +88.2% | 28d | SMA-OK | RS-OK | -1.27% |
| [ANTHEM](https://in.tradingview.com/chart/?symbol=NSE:ANTHEM)<br><sub>✓ SAFE . ↗172Cr · 54Cr . ↓CMF4d</sub> | 1027.00 | -6.9% | +74.7% | 28d | SMA-OK | RS-OK | +0.21% |
| [MCX](https://in.tradingview.com/chart/?symbol=NSE:MCX)<br><sub>✓ SAFE . ↘799Cr · 761Cr . ↑CMF30d</sub> | 4113.30 | -0.3% | +108.5% | 29d | SMA-OK | RS-OK | +0.24% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>✓ SAFE . ↗243Cr · 386Cr . ↑CMF30d</sub> | 2941.00 | -3.8% | +53.1% | 30d | SMA-OK | RS-OK | -2.77% |
| [GAIL](https://in.tradingview.com/chart/?symbol=NSE:GAIL)<br><sub>✓ SAFE . →256Cr · 195Cr . ↑CMF28d</sub> | 199.20 | -1.1% | +47.1% | 30d | SMA-OK | RS-OK | -0.85% |
| [SANSERA](https://in.tradingview.com/chart/?symbol=NSE:SANSERA)<br><sub>✓ SAFE . →99Cr · 78Cr . ↑CMF23d</sub> | 5371.00 | -0.9% | +229.6% | 30d | SMA-OK | RS-OK | -0.82% |
| [AARTIDRUGS](https://in.tradingview.com/chart/?symbol=NSE:AARTIDRUGS)<br><sub>✓ SAFE . ↗46Cr · 50Cr . ↓CMF3d</sub> | 548.95 | 0.0% | +71.7% | 30d | SMA-OK | RS-OK | +0.36% |
| [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL)<br><sub>✓ SAFE . ↘49Cr · 41Cr . ↑CMF30d</sub> | 693.50 | -0.5% | +208.9% | 30d | SMA-OK | RS-OK | +1.09% |
| [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN)<br><sub>✓ SAFE . →41Cr · 25Cr . ↓CMF1d</sub> | 701.05 | -1.0% | +65.5% | 30d | SMA-OK | RS-OK | +0.87% |
| [NAVINFLUOR](https://in.tradingview.com/chart/?symbol=NSE:NAVINFLUOR)<br><sub>✓ SAFE . ↘224Cr · 220Cr . ↑CMF30d</sub> | 11710.00 | 0.0% | +110.5% | 31d | SMA-OK | RS-OK | +2.36% |
| [AUROPHARMA](https://in.tradingview.com/chart/?symbol=NSE:AUROPHARMA)<br><sub>✓ SAFE . →228Cr · 186Cr . ↑CMF30d</sub> | 1900.00 | -0.5% | +69.4% | 31d | SMA-OK | RS-OK | -0.52% |
| [SAILIFE](https://in.tradingview.com/chart/?symbol=NSE:SAILIFE)<br><sub>✓ SAFE . →181Cr · 157Cr . ↓CMF0d . DEL71%(T-1)</sub> | 2035.00 | 0.0% | +156.0% | 31d | SMA-OK | RS-OK | +0.63% |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL)<br><sub>✓ SAFE . ↘48Cr · 56Cr . ↓CMF12d</sub> | 1250.00 | -0.1% | +54.1% | 31d | SMA-OK | RS-OK | +0.42% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>✓ SAFE . →151Cr · 108Cr . ↓CMF3d</sub> | 2324.30 | -0.3% | +57.3% | 32d | SMA-OK | RS-OK | +1.24% |
| [BOSCHLTD](https://in.tradingview.com/chart/?symbol=NSE:BOSCHLTD)<br><sub>✓ SAFE . ↗320Cr · 440Cr . ↑CMF30d</sub> | 57450.00 | 0.0% | +99.9% | 33d | SMA-OK | RS-OK | +1.05% |
| [PPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:PPLPHARMA)<br><sub>✓ SAFE . ↘133Cr · 106Cr . ↑CMF30d</sub> | 265.00 | 0.0% | +98.8% | 33d | SMA-OK | RS-OK | +1.49% |
| [LUMAXTECH](https://in.tradingview.com/chart/?symbol=NSE:LUMAXTECH)<br><sub>✓ SAFE . ↘27Cr · 28Cr . ↓CMF2d</sub> | 2427.00 | -2.9% | +88.5% | 33d | SMA-OK | RS-OK | +1.00% |
| [DIVISLAB](https://in.tradingview.com/chart/?symbol=NSE:DIVISLAB)<br><sub>✓ SAFE . ↘717Cr · 443Cr . ↑CMF30d</sub> | 12821.00 | -0.2% | +120.3% | 34d | SMA-OK | RS-OK | +0.88% |
| [SONACOMS](https://in.tradingview.com/chart/?symbol=NSE:SONACOMS)<br><sub>✓ SAFE . ↘170Cr · 246Cr . ↑CMF30d</sub> | 978.00 | -0.6% | +120.0% | 34d | SMA-OK | RS-OK | -0.61% |
| [ARIS](https://in.tradingview.com/chart/?symbol=NSE:ARIS)<br><sub>✓ SAFE . ↘49Cr · 118Cr . ↑CMF30d</sub> | 216.00 | 0.0% | +156.6% | 34d | SMA-OK | RS-OK | +5.78% |
| [GLAND](https://in.tradingview.com/chart/?symbol=NSE:GLAND)<br><sub>⚠ CAUTION . ↘72Cr · 95Cr . ↓CMF1d</sub> | 3330.10 | -5.0% | +108.5% | 34d | SMA-OK | RS-OK | +0.06% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>✓ SAFE . ↗89Cr · 87Cr . ↑CMF0d</sub> | 1219.00 | 0.0% | +105.9% | 34d | SMA-OK | RS-OK | +2.84% |
| [ETERNAL](https://in.tradingview.com/chart/?symbol=NSE:ETERNAL)<br><sub>⚠ CAUTION . →931Cr · 664Cr . ↑CMF30d</sub> | 404.90 | -0.6% | +87.7% | 35d | SMA-OK | RS-OK | -0.56% |
| [ATHERENERG](https://in.tradingview.com/chart/?symbol=NSE:ATHERENERG)<br><sub>✓ SAFE . ↘284Cr · 278Cr . ↓CMF1d</sub> | 2016.40 | -0.6% | +235.3% | 35d | SMA-OK | RS-OK | -0.13% |
| [ACUTAAS](https://in.tradingview.com/chart/?symbol=NSE:ACUTAAS)<br><sub>✓ SAFE . →164Cr · 124Cr . ↑CMF9d</sub> | 4286.70 | -1.3% | +167.5% | 35d | SMA-OK | RS-OK | +0.63% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>✓ SAFE . ↘557Cr · 395Cr . ↑CMF30d</sub> | 2281.20 | 0.0% | +112.4% | 37d | SMA-OK | RS-OK | +1.13% |
| [INDHOTEL](https://in.tradingview.com/chart/?symbol=NSE:INDHOTEL)<br><sub>✓ SAFE . ↘270Cr · 293Cr . ↑CMF30d</sub> | 915.80 | -0.6% | +60.4% | 37d | SMA-OK | RS-OK | -0.56% |
| [SHYAMMETL](https://in.tradingview.com/chart/?symbol=NSE:SHYAMMETL)<br><sub>✓ SAFE . ↗39Cr · 29Cr . ↓CMF5d . DEL76%(T-1)</sub> | 1318.10 | -5.2% | +73.1% | 48d | SMA-OK | RS-OK | -2.87% |
| [PVRINOX](https://in.tradingview.com/chart/?symbol=NSE:PVRINOX)<br><sub>✓ SAFE . →107Cr · 91Cr . ↓CMF9d</sub> | 1687.00 | -1.6% | +83.6% | 51d | SMA-OK | RS-OK | +2.85% |
| [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL)<br><sub>✓ SAFE . ↘46Cr · 24Cr . ↑CMF17d</sub> | 817.05 | -9.0% | +112.7% | 52d | SMA-OK | RS-OK | -0.37% |
| [CUPID](https://in.tradingview.com/chart/?symbol=NSE:CUPID)<br><sub>✓ SAFE . ↗687Cr · 928Cr . ↑CMF21d</sub> | 438.95 | -6.7% | +482.9% | 56d | SMA-OK | RS-OK | -5.73% |
| [GCSL](https://in.tradingview.com/chart/?symbol=NSE:GCSL)<br><sub>✓ SAFE . ↗31Cr · 40Cr . ↑CMF6d</sub> | 904.95 | 0.0% | +221.3% | 64d | SMA-OK | RS-OK | +1.33% |
| [SHREEJISPG](https://in.tradingview.com/chart/?symbol=NSE:SHREEJISPG)<br><sub>✓ SAFE . ↗81Cr · 251Cr . ↓CMF7d</sub> | 900.45 | -3.1% | +193.9% | 71d | SMA-OK | RS-OK | -2.34% |
| [SBC](https://in.tradingview.com/chart/?symbol=NSE:SBC)<br><sub>✓ SAFE . →112Cr · 200Cr . ↑CMF0d</sub> | 81.00 | 0.0% | +198.9% | 72d | SMA-OK | RS-OK | +7.07% |
| [WELSPUNLIV](https://in.tradingview.com/chart/?symbol=NSE:WELSPUNLIV)<br><sub>✓ SAFE . ↘76Cr · 76Cr . ↑CMF30d</sub> | 283.85 | -2.5% | +162.0% | 87d | SMA-OK | RS-OK | -0.37% |
| [RATNAVEER](https://in.tradingview.com/chart/?symbol=NSE:RATNAVEER)<br><sub>✓ SAFE . ↗250Cr · 261Cr . ↑CMF9d</sub> | 517.20 | 0.0% | +293.9% | 99d | SMA-OK | RS-OK | +8.88% |
| [LAURUSLABS](https://in.tradingview.com/chart/?symbol=NSE:LAURUSLABS)<br><sub>✓ SAFE . ↘590Cr · 499Cr . ↑CMF30d</sub> | 2770.00 | 0.0% | +197.8% | 149d | SMA-OK | RS-OK | +1.71% |

### By Trend Age

**<2 WEEKS** (42)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:360ONE,NSE:AEGISLOG,NSE:AKUMS,NSE:ALIVUS,NSE:ANGELONE,NSE:ARFIN,NSE:AVALON,NSE:AZAD,NSE:BALUFORGE,NSE:BANCOINDIA,NSE:BBOX,NSE:BSE,NSE:CENTUM,NSE:CGCL,NSE:CYIENT,NSE:DIACABS,NSE:EMCURE,NSE:GMMPFAUDLR,NSE:ITCHOTELS,NSE:LODHA,NSE:MARICO,NSE:MARINE,NSE:MINDACORP,NSE:MOTHERSON,NSE:NAUKRI,NSE:NRBBEARING,NSE:NYKAA,NSE:PERSISTENT,NSE:PNB,NSE:PRIVISCL,NSE:PWL,NSE:RBA,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:ROTO,NSE:SETL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARINDS,NSE:SYRMA,NSE:TIPSMUSIC,NSE:ZYDUSLIFE
```

**2-4 WEEKS** (30)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AEGISVOPAK,NSE:AETHER,NSE:AJAXENGG,NSE:ASTRAMICRO,NSE:BAJAJHLDNG,NSE:BALRAMCHIN,NSE:BEML,NSE:COHANCE,NSE:CPPLUS,NSE:CRAFTSMAN,NSE:FILATEX,NSE:GESHIP,NSE:GREAVESCOT,NSE:GROWW,NSE:HAL,NSE:HIKAL,NSE:IGIL,NSE:INOXINDIA,NSE:NELCAST,NSE:NEULANDLAB,NSE:ONEPOINT,NSE:PARAGMILK,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:PRESTIGE,NSE:QPOWER,NSE:SPORTKING,NSE:UNOMINDA,NSE:WOCKPHARMA
```

**1-2 MONTHS** (48)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AARTIDRUGS,NSE:AARTIPHARM,NSE:ABCAPITAL,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:ARIS,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BOSCHLTD,NSE:COFORGE,NSE:DIVISLAB,NSE:DLF,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GAIL,NSE:GLAND,NSE:GLENMARK,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INDHOTEL,NSE:INDIGO,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:LUMAXTECH,NSE:MAHABANK,NSE:MANAKCOAT,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MMFL,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:NEOGEN,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA,NSE:URBANCO
```

**2-3 MONTHS** (4)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ABDL,NSE:CUPID,NSE:PVRINOX,NSE:SHYAMMETL
```

**3-6 MONTHS** (5)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:GCSL,NSE:RATNAVEER,NSE:SBC,NSE:SHREEJISPG,NSE:WELSPUNLIV
```

**6+ MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LAURUSLABS
```
---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
