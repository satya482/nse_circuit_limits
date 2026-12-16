> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# Minervini Trend Template Scan - 2026-12-16
*Generated 2026-12-16 15:50 IST*

### Additions / Deletions vs previous run
| Additions | Deletions |
|-----------|-----------|
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE) | [63MOONS](https://in.tradingview.com/chart/?symbol=NSE:63MOONS) |
| [AJAXENGG](https://in.tradingview.com/chart/?symbol=NSE:AJAXENGG) | [AGARWALEYE](https://in.tradingview.com/chart/?symbol=NSE:AGARWALEYE) |
| [ARROWGREEN](https://in.tradingview.com/chart/?symbol=NSE:ARROWGREEN) | [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN) |
| [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA) | [ARIS](https://in.tradingview.com/chart/?symbol=NSE:ARIS) |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE) | [AVALON](https://in.tradingview.com/chart/?symbol=NSE:AVALON) |
| [FSL](https://in.tradingview.com/chart/?symbol=NSE:FSL) | [BALUFORGE](https://in.tradingview.com/chart/?symbol=NSE:BALUFORGE) |
| [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN) | [DALMIASUG](https://in.tradingview.com/chart/?symbol=NSE:DALMIASUG) |
| [JAYKAY](https://in.tradingview.com/chart/?symbol=NSE:JAYKAY) | [LUMAXTECH](https://in.tradingview.com/chart/?symbol=NSE:LUMAXTECH) |
| [KOLTEPATIL](https://in.tradingview.com/chart/?symbol=NSE:KOLTEPATIL) | [MAHABANK](https://in.tradingview.com/chart/?symbol=NSE:MAHABANK) |
| [LOTUSDEV](https://in.tradingview.com/chart/?symbol=NSE:LOTUSDEV) | [QUADFUTURE](https://in.tradingview.com/chart/?symbol=NSE:QUADFUTURE) |
| [MENONBE](https://in.tradingview.com/chart/?symbol=NSE:MENONBE) | [SBCL](https://in.tradingview.com/chart/?symbol=NSE:SBCL) |
| [NRBBEARING](https://in.tradingview.com/chart/?symbol=NSE:NRBBEARING) | [SHREEJISPG](https://in.tradingview.com/chart/?symbol=NSE:SHREEJISPG) |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL) | [THOMASCOOK](https://in.tradingview.com/chart/?symbol=NSE:THOMASCOOK) |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER) | [TVSMOTOR](https://in.tradingview.com/chart/?symbol=NSE:TVSMOTOR) |
| [RAYMOND](https://in.tradingview.com/chart/?symbol=NSE:RAYMOND) |  |
| [RPEL](https://in.tradingview.com/chart/?symbol=NSE:RPEL) |  |
| [SAMBHV](https://in.tradingview.com/chart/?symbol=NSE:SAMBHV) |  |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY) |  |
| [SUDEEPPHRM](https://in.tradingview.com/chart/?symbol=NSE:SUDEEPPHRM) |  |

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

**Qualifying: 135**

### Trend Template Qualifiers

**TradingView watchlist** *(sectioned by trend age — paste into TV import)*
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###<2 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:360ONE,NSE:ANGELONE,NSE:ARROWGREEN,NSE:AZAD,NSE:BANCOINDIA,NSE:BBOX,NSE:BHEL,NSE:BLUESTONE,NSE:BSE,NSE:CENTUM,NSE:CGCL,NSE:CYIENT,NSE:DIACABS,NSE:EMCURE,NSE:FSL,NSE:GALAPREC,NSE:GMMPFAUDLR,NSE:HLEGLAS,NSE:ITCHOTELS,NSE:JAYKAY,NSE:KOLTEPATIL,NSE:LALPATHLAB,NSE:LENSKART,NSE:LGEINDIA,NSE:LODHA,NSE:LOTUSDEV,NSE:MENONBE,NSE:MINDACORP,NSE:MOTHERSON,NSE:NAUKRI,NSE:NRBBEARING,NSE:NYKAA,NSE:PERSISTENT,NSE:PNB,NSE:PRIVISCL,NSE:PTCIL,NSE:PWL,NSE:RBA,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:ROTO,NSE:SETL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARA,NSE:SOLARINDS,NSE:SUDEEPPHRM,NSE:SYRMA,NSE:TFCILTD,NSE:TORNTPHARM,NSE:ZYDUSLIFE,###2-4 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AEGISLOG,NSE:AETHER,NSE:AJAXENGG,NSE:AKUMS,NSE:ASTRAMICRO,NSE:BAJAJHLDNG,NSE:COHANCE,NSE:CPPLUS,NSE:GLAXO,NSE:GROWW,NSE:HAL,NSE:IGIL,NSE:INOXINDIA,NSE:KOPRAN,NSE:LTTS,NSE:MARICO,NSE:MARINE,NSE:NELCAST,NSE:NEULANDLAB,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:PRESTIGE,NSE:QPOWER,NSE:SAMBHV,NSE:SHAILY,NSE:UNOMINDA,NSE:WOCKPHARMA,###1-2 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AARTIPHARM,NSE:ABCAPITAL,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BEML,NSE:BOSCHLTD,NSE:COFORGE,NSE:CRAFTSMAN,NSE:DIVISLAB,NSE:DLF,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GLAND,NSE:GLENMARK,NSE:GREAVESCOT,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INDHOTEL,NSE:INDIGO,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:MANAKCOAT,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:PARAGMILK,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:RKFORGE,NSE:RPEL,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA,NSE:URBANCO,###2-3 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ABDL,NSE:CUPID,NSE:PVRINOX,###3-6 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:GCSL,NSE:RATNAVEER,NSE:RAYMOND,NSE:SBC,NSE:THELEELA,NSE:WELSPUNLIV,###6+ MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:LAURUSLABS
```

| Symbol | Close | %off 52wk-high | %above 52wk-low | Age | SMA stack | RS gate | Day chg% |
|--------|------:|----------------:|------------------:|----:|:---------:|:-------:|--------:|
| [ARROWGREEN](https://in.tradingview.com/chart/?symbol=NSE:ARROWGREEN)<br><sub>✓ SAFE . ↗39Cr · 374Cr . ↑CMF0d</sub> | 764.00 | -16.3% | +120.9% | 0d | SMA-OK | RS-OK | +14.72% |
| [LENSKART](https://in.tradingview.com/chart/?symbol=NSE:LENSKART)<br><sub>✓ SAFE . ↘242Cr · 291Cr . ↓CMF16d</sub> | 720.20 | -3.2% | +78.1% | 0d | SMA-OK | RS-OK | -0.94% |
| [TFCILTD](https://in.tradingview.com/chart/?symbol=NSE:TFCILTD)<br><sub>✓ SAFE . →137Cr · 249Cr . ↑CMF30d</sub> | 166.46 | -5.6% | +201.3% | 0d | SMA-OK | RS-OK | -3.28% |
| [LGEINDIA](https://in.tradingview.com/chart/?symbol=NSE:LGEINDIA)<br><sub>✓ SAFE . ↘92Cr · 188Cr . ↓CMF24d</sub> | 1776.60 | -2.3% | +34.7% | 0d | SMA-OK | RS-OK | +0.70% |
| [LODHA](https://in.tradingview.com/chart/?symbol=NSE:LODHA)<br><sub>✓ SAFE . ↘186Cr · 123Cr . ↓CMF7d</sub> | 1242.10 | -5.6% | +83.5% | 0d | SMA-OK | RS-OK | -0.81% |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL)<br><sub>✓ SAFE . ↗132Cr · 106Cr . ↑CMF4d</sub> | 25300.00 | -8.4% | +71.8% | 0d | SMA-OK | RS-OK | +1.81% |
| [SHRIPISTON](https://in.tradingview.com/chart/?symbol=NSE:SHRIPISTON)<br><sub>✓ SAFE . ↗73Cr · 98Cr . ↑CMF11d</sub> | 4626.00 | -2.6% | +74.1% | 0d | SMA-OK | RS-OK | -2.01% |
| [HLEGLAS](https://in.tradingview.com/chart/?symbol=NSE:HLEGLAS)<br><sub>✓ SAFE . ↗17Cr · 54Cr . ↑CMF1d</sub> | 498.30 | 0.0% | +98.5% | 0d | SMA-OK | RS-OK | +4.92% |
| [LALPATHLAB](https://in.tradingview.com/chart/?symbol=NSE:LALPATHLAB)<br><sub>✓ SAFE . ↗82Cr · 54Cr . ↓CMF16d</sub> | 2039.80 | -0.0% | +56.0% | 0d | SMA-OK | RS-OK | -0.01% |
| [SHILPAMED](https://in.tradingview.com/chart/?symbol=NSE:SHILPAMED)<br><sub>✓ SAFE . ↗87Cr · 51Cr . ↓CMF30d</sub> | 963.00 | -10.3% | +260.7% | 0d | SMA-OK | RS-OK | -0.93% |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE)<br><sub>✓ SAFE . ↘50Cr · 27Cr . ↓CMF10d</sub> | 2178.80 | -7.7% | +59.7% | 0d | SMA-OK | RS-OK | -1.98% |
| [BLUESTONE](https://in.tradingview.com/chart/?symbol=NSE:BLUESTONE)<br><sub>✓ SAFE . →33Cr · 27Cr . ↑CMF2d</sub> | 734.70 | -21.0% | +82.1% | 0d | SMA-OK | RS-OK | -1.38% |
| [LOTUSDEV](https://in.tradingview.com/chart/?symbol=NSE:LOTUSDEV)<br><sub>✓ SAFE . ↗45Cr · 108Cr . ↑CMF0d</sub> | 239.29 | -3.5% | +132.7% | 1d | SMA-OK | RS-OK | +2.66% |
| [TORNTPHARM](https://in.tradingview.com/chart/?symbol=NSE:TORNTPHARM)<br><sub>⚠ CAUTION . ↘155Cr · 284Cr . ↑CMF30d</sub> | 5166.00 | -0.2% | +37.4% | 2d | SMA-OK | RS-OK | +1.05% |
| [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON)<br><sub>✓ SAFE . ↗461Cr · 958Cr . ↓CMF4d</sub> | 167.95 | -2.9% | +59.8% | 3d | SMA-OK | RS-OK | -0.62% |
| [BSE](https://in.tradingview.com/chart/?symbol=NSE:BSE)<br><sub>✓ SAFE . ↘1160Cr · 626Cr . ↑CMF0d</sub> | 4030.00 | -8.5% | +56.3% | 3d | SMA-OK | RS-OK | -0.57% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>✓ SAFE . ↗144Cr · 171Cr . ↓CMF30d</sub> | 4725.00 | -4.0% | +125.8% | 3d | SMA-OK | RS-OK | +3.73% |
| [GALAPREC](https://in.tradingview.com/chart/?symbol=NSE:GALAPREC)<br><sub>✓ SAFE . ↗92Cr · 143Cr . ↑CMF1d</sub> | 1400.00 | -2.4% | +103.1% | 3d | SMA-OK | RS-OK | -2.43% |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP)<br><sub>✓ SAFE . ↗105Cr · 139Cr . ↑CMF2d</sub> | 804.00 | 0.0% | +67.2% | 3d | SMA-OK | RS-OK | +2.00% |
| [SOLARA](https://in.tradingview.com/chart/?symbol=NSE:SOLARA)<br><sub>✓ SAFE . ↗29Cr · 134Cr . ↑CMF1d</sub> | 741.00 | -1.6% | +74.1% | 3d | SMA-OK | RS-OK | +6.04% |
| [CGCL](https://in.tradingview.com/chart/?symbol=NSE:CGCL)<br><sub>✓ SAFE . →158Cr · 129Cr . ↑CMF2d</sub> | 247.20 | -11.7% | +62.7% | 3d | SMA-OK | RS-OK | -2.10% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>✓ SAFE . ↘155Cr · 98Cr . ↑CMF30d</sub> | 374.50 | -1.7% | +59.6% | 3d | SMA-OK | RS-OK | -0.53% |
| [JAYKAY](https://in.tradingview.com/chart/?symbol=NSE:JAYKAY)<br><sub>✓ SAFE . ↗22Cr · 72Cr . ↑CMF0d</sub> | 222.80 | -15.4% | +88.3% | 3d | SMA-OK | RS-OK | +9.07% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>✓ SAFE . →138Cr · 69Cr . ↑CMF5d</sub> | 1253.30 | -1.3% | +45.6% | 3d | SMA-OK | RS-OK | -1.25% |
| [NAUKRI](https://in.tradingview.com/chart/?symbol=NSE:NAUKRI)<br><sub>✓ SAFE . →137Cr · 57Cr . ↑CMF1d</sub> | 1260.60 | -8.5% | +36.1% | 3d | SMA-OK | RS-OK | -2.51% |
| [FSL](https://in.tradingview.com/chart/?symbol=NSE:FSL)<br><sub>✓ SAFE . ↘31Cr · 51Cr . ↑CMF0d</sub> | 299.00 | -14.2% | +46.3% | 3d | SMA-OK | RS-OK | +2.82% |
| [ROLEXRINGS](https://in.tradingview.com/chart/?symbol=NSE:ROLEXRINGS)<br><sub>✓ SAFE . ↗58Cr · 39Cr . ↓CMF8d</sub> | 205.00 | -6.1% | +84.7% | 3d | SMA-OK | RS-OK | +0.49% |
| [RBA](https://in.tradingview.com/chart/?symbol=NSE:RBA)<br><sub>✓ SAFE . ↗34Cr · 25Cr . ↓CMF10d</sub> | 93.00 | -12.6% | +62.4% | 3d | SMA-OK | RS-OK | -3.11% |
| [360ONE](https://in.tradingview.com/chart/?symbol=NSE:360ONE)<br><sub>⚠ CAUTION . →99Cr · 67Cr . ↑CMF21d</sub> | 1243.50 | -2.9% | +33.8% | 4d | SMA-OK | RS-OK | -2.09% |
| [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA)<br><sub>✓ SAFE . ↗184Cr · 28Cr . ↑CMF3d</sub> | 731.65 | -6.7% | +45.1% | 5d | SMA-OK | RS-OK | -5.10% |
| [AZAD](https://in.tradingview.com/chart/?symbol=NSE:AZAD)<br><sub>✓ SAFE . ↘129Cr · 97Cr . ↑CMF3d</sub> | 2677.70 | -12.6% | +96.0% | 7d | SMA-OK | RS-OK | -1.41% |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL)<br><sub>✓ SAFE . →345Cr · 623Cr . ↑CMF1d</sub> | 448.25 | -3.4% | +84.8% | 8d | SMA-OK | RS-OK | +3.28% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>✓ SAFE . ↘196Cr · 246Cr . ↓CMF0d</sub> | 19990.00 | -11.0% | +69.8% | 8d | SMA-OK | RS-OK | -0.15% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>✓ SAFE . ↗228Cr · 194Cr . ↑CMF22d</sub> | 405.45 | -5.3% | +40.5% | 8d | SMA-OK | RS-OK | -2.40% |
| [PERSISTENT](https://in.tradingview.com/chart/?symbol=NSE:PERSISTENT)<br><sub>✓ SAFE . ↘240Cr · 176Cr . ↑CMF30d</sub> | 6292.00 | -4.1% | +46.4% | 8d | SMA-OK | RS-OK | -2.26% |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA)<br><sub>✓ SAFE . →173Cr · 147Cr . ↑CMF11d</sub> | 1595.00 | -10.5% | +149.2% | 8d | SMA-OK | RS-OK | -1.05% |
| [BBOX](https://in.tradingview.com/chart/?symbol=NSE:BBOX)<br><sub>✓ SAFE . ↗370Cr · 126Cr . ↓CMF2d</sub> | 1040.00 | -7.5% | +132.6% | 8d | SMA-OK | RS-OK | +1.71% |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL)<br><sub>✓ SAFE . ↘137Cr · 88Cr . ↑CMF5d</sub> | 139.95 | -9.1% | +75.9% | 8d | SMA-OK | RS-OK | -3.81% |
| [KOLTEPATIL](https://in.tradingview.com/chart/?symbol=NSE:KOLTEPATIL)<br><sub>✓ SAFE . ↗41Cr · 77Cr . ↓CMF9d</sub> | 499.10 | -3.4% | +68.7% | 8d | SMA-OK | RS-OK | +6.87% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>✓ SAFE . →93Cr · 70Cr . ↑CMF1d</sub> | 413.35 | -1.1% | +250.5% | 8d | SMA-OK | RS-OK | +0.17% |
| [ITCHOTELS](https://in.tradingview.com/chart/?symbol=NSE:ITCHOTELS)<br><sub>✓ SAFE . ↘116Cr · 52Cr . ↓CMF30d</sub> | 201.25 | -0.8% | +46.0% | 8d | SMA-OK | RS-OK | +0.09% |
| [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR)<br><sub>✓ SAFE . ↘57Cr · 43Cr . ↑CMF11d</sub> | 1545.00 | -2.7% | +109.3% | 8d | SMA-OK | RS-OK | -2.71% |
| [PRIVISCL](https://in.tradingview.com/chart/?symbol=NSE:PRIVISCL)<br><sub>✓ SAFE . →53Cr · 32Cr . ↑CMF13d</sub> | 3940.00 | -0.5% | +50.6% | 8d | SMA-OK | RS-OK | -0.45% |
| [SETL](https://in.tradingview.com/chart/?symbol=NSE:SETL)<br><sub>✓ SAFE . ↗34Cr · 30Cr . ↑CMF8d</sub> | 456.05 | -2.6% | +331.7% | 8d | SMA-OK | RS-OK | -2.01% |
| [MENONBE](https://in.tradingview.com/chart/?symbol=NSE:MENONBE)<br><sub>✓ SAFE . →13Cr · 30Cr . ↑CMF1d</sub> | 401.40 | 0.0% | +291.0% | 8d | SMA-OK | RS-OK | +3.86% |
| [NRBBEARING](https://in.tradingview.com/chart/?symbol=NSE:NRBBEARING)<br><sub>✓ SAFE . →23Cr · 25Cr . ↑CMF8d</sub> | 536.50 | -1.1% | +148.1% | 8d | SMA-OK | RS-OK | +1.42% |
| [PNB](https://in.tradingview.com/chart/?symbol=NSE:PNB)<br><sub>✓ SAFE . ↘364Cr · 391Cr . ↑CMF30d</sub> | 143.01 | -7.9% | +47.9% | 9d | SMA-OK | RS-OK | -1.70% |
| [SUDEEPPHRM](https://in.tradingview.com/chart/?symbol=NSE:SUDEEPPHRM)<br><sub>✓ SAFE . ↗58Cr · 48Cr . ↑CMF30d</sub> | 1575.00 | -2.7% | +197.2% | 9d | SMA-OK | RS-OK | +6.06% |
| [ANGELONE](https://in.tradingview.com/chart/?symbol=NSE:ANGELONE)<br><sub>✓ SAFE . ↘380Cr · 176Cr . ↑CMF0d</sub> | 393.45 | -3.1% | +84.7% | 10d | SMA-OK | RS-OK | -1.44% |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT)<br><sub>✓ SAFE . ↗191Cr · 127Cr . ↑CMF11d</sub> | 1450.30 | -1.8% | +92.6% | 10d | SMA-OK | RS-OK | +2.97% |
| [ROTO](https://in.tradingview.com/chart/?symbol=NSE:ROTO)<br><sub>✓ SAFE . ↗69Cr · 37Cr . ↑CMF2d</sub> | 80.55 | -2.5% | +67.6% | 10d | SMA-OK | RS-OK | +0.29% |
| [MARINE](https://in.tradingview.com/chart/?symbol=NSE:MARINE)<br><sub>↗67Cr · 258Cr . ↓CMF0d</sub> | 440.00 | -8.1% | +190.0% | 11d | SMA-OK | RS-OK | -6.38% |
| [AEGISLOG](https://in.tradingview.com/chart/?symbol=NSE:AEGISLOG)<br><sub>✓ SAFE . ↘82Cr · 75Cr . ↑CMF30d</sub> | 1343.00 | -9.8% | +128.4% | 11d | SMA-OK | RS-OK | -2.11% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>✓ SAFE . ↘165Cr · 68Cr . ↑CMF30d</sub> | 952.50 | -0.3% | +32.2% | 12d | SMA-OK | RS-OK | -0.26% |
| [AKUMS](https://in.tradingview.com/chart/?symbol=NSE:AKUMS)<br><sub>✓ SAFE . ↗44Cr · 37Cr . ↑CMF8d</sub> | 888.00 | -2.5% | +111.6% | 12d | SMA-OK | RS-OK | -0.78% |
| [PARAS](https://in.tradingview.com/chart/?symbol=NSE:PARAS)<br><sub>✓ SAFE . ↗600Cr · 394Cr . ↓CMF8d</sub> | 1518.00 | -1.0% | +159.7% | 13d | SMA-OK | RS-OK | +5.12% |
| [HAL](https://in.tradingview.com/chart/?symbol=NSE:HAL)<br><sub>✓ SAFE . ↘419Cr · 248Cr . ↑CMF30d</sub> | 5485.00 | -0.3% | +57.3% | 13d | SMA-OK | RS-OK | -0.25% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>✓ SAFE . ↘42Cr · 119Cr . ↑CMF14d</sub> | 3467.00 | -2.9% | +90.3% | 13d | SMA-OK | RS-OK | -1.97% |
| [ASTRAMICRO](https://in.tradingview.com/chart/?symbol=NSE:ASTRAMICRO)<br><sub>✓ SAFE . ↗85Cr · 102Cr . ↑CMF0d</sub> | 1764.00 | -5.2% | +106.1% | 13d | SMA-OK | RS-OK | +2.68% |
| [NEULANDLAB](https://in.tradingview.com/chart/?symbol=NSE:NEULANDLAB)<br><sub>✓ SAFE . ↗123Cr · 92Cr . ↑CMF30d</sub> | 22820.00 | -4.9% | +97.5% | 13d | SMA-OK | RS-OK | -2.14% |
| [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE)<br><sub>✓ SAFE . ↘91Cr · 64Cr . ↑CMF30d</sub> | 1730.00 | -8.6% | +53.6% | 13d | SMA-OK | RS-OK | -0.86% |
| [KOPRAN](https://in.tradingview.com/chart/?symbol=NSE:KOPRAN)<br><sub>✓ SAFE . ↘29Cr · 51Cr . ↑CMF30d</sub> | 306.05 | 0.0% | +183.3% | 13d | SMA-OK | RS-OK | +1.81% |
| [CPPLUS](https://in.tradingview.com/chart/?symbol=NSE:CPPLUS)<br><sub>✓ SAFE . →77Cr · 44Cr . ↑CMF6d</sub> | 4340.00 | -4.3% | +216.5% | 13d | SMA-OK | RS-OK | -1.81% |
| [AETHER](https://in.tradingview.com/chart/?symbol=NSE:AETHER)<br><sub>✓ SAFE . ↘57Cr · 40Cr . ↑CMF19d</sub> | 1918.00 | -2.8% | +130.3% | 13d | SMA-OK | RS-OK | +1.37% |
| [SAMBHV](https://in.tradingview.com/chart/?symbol=NSE:SAMBHV)<br><sub>✓ SAFE . ↘24Cr · 23Cr . ↑CMF16d</sub> | 182.10 | -2.3% | +121.3% | 13d | SMA-OK | RS-OK | -0.98% |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER)<br><sub>✓ SAFE . ↘43Cr · 28Cr . ↓CMF0d</sub> | 1629.90 | -6.8% | +173.9% | 14d | SMA-OK | RS-OK | -0.19% |
| [GLAXO](https://in.tradingview.com/chart/?symbol=NSE:GLAXO)<br><sub>⚠ CAUTION . ↘22Cr · 29Cr . ↓CMF5d</sub> | 2806.30 | -9.7% | +33.4% | 15d | SMA-OK | RS-OK | -1.66% |
| [WOCKPHARMA](https://in.tradingview.com/chart/?symbol=NSE:WOCKPHARMA)<br><sub>✓ SAFE . →297Cr · 239Cr . ↑CMF27d</sub> | 2254.60 | -9.5% | +104.9% | 17d | SMA-OK | RS-OK | -3.61% |
| [AJAXENGG](https://in.tradingview.com/chart/?symbol=NSE:AJAXENGG)<br><sub>✓ SAFE . ↗13Cr · 76Cr . ↑CMF22d</sub> | 673.00 | 0.0% | +66.5% | 17d | SMA-OK | RS-OK | +1.43% |
| [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST)<br><sub>✓ SAFE . ↗104Cr · 56Cr . ↑CMF5d</sub> | 211.00 | 0.0% | +139.3% | 17d | SMA-OK | RS-OK | +3.94% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>✓ SAFE . ↗201Cr · 54Cr . ↑CMF9d</sub> | 542.20 | -5.5% | +93.7% | 17d | SMA-OK | RS-OK | -0.29% |
| [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG)<br><sub>⚠ CAUTION . →84Cr · 41Cr . ↓CMF1d</sub> | 11750.00 | -7.1% | +34.3% | 17d | SMA-OK | RS-OK | -1.34% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>✓ SAFE . ↘55Cr · 31Cr . ↑CMF19d</sub> | 2390.00 | -0.4% | +122.7% | 17d | SMA-OK | RS-OK | -0.38% |
| [GROWW](https://in.tradingview.com/chart/?symbol=NSE:GROWW)<br><sub>✓ SAFE . ↘554Cr · 502Cr . ↓CMF7d</sub> | 235.00 | -2.5% | +64.4% | 19d | SMA-OK | RS-OK | +0.43% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>✓ SAFE . →146Cr · 94Cr . ↓CMF0d</sub> | 1444.00 | -0.1% | +42.5% | 20d | SMA-OK | RS-OK | -0.12% |
| [PETRONET](https://in.tradingview.com/chart/?symbol=NSE:PETRONET)<br><sub>✓ SAFE . →102Cr · 67Cr . ↑CMF30d</sub> | 328.55 | -5.2% | +38.0% | 20d | SMA-OK | RS-OK | -1.32% |
| [POONAWALLA](https://in.tradingview.com/chart/?symbol=NSE:POONAWALLA)<br><sub>✓ SAFE . ↘73Cr · 57Cr . ↑CMF30d</sub> | 521.25 | -0.7% | +41.5% | 20d | SMA-OK | RS-OK | -0.71% |
| [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS)<br><sub>✓ SAFE . →49Cr · 39Cr . ↑CMF11d</sub> | 4496.00 | -4.3% | +47.5% | 20d | SMA-OK | RS-OK | +0.27% |
| [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL)<br><sub>✓ SAFE . ↘66Cr · 87Cr . ↑CMF5d</sub> | 450.65 | -9.9% | +54.9% | 21d | SMA-OK | RS-OK | -4.12% |
| [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN)<br><sub>✓ SAFE . →73Cr · 145Cr . ↑CMF30d</sub> | 13356.00 | -1.8% | +104.0% | 22d | SMA-OK | RS-OK | +3.14% |
| [BEML](https://in.tradingview.com/chart/?symbol=NSE:BEML)<br><sub>✓ SAFE . ↘230Cr · 110Cr . ↑CMF13d</sub> | 2347.00 | -4.6% | +71.4% | 22d | SMA-OK | RS-OK | -0.80% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>✓ SAFE . ↘121Cr · 78Cr . ↑CMF30d</sub> | 355.40 | -1.1% | +194.7% | 22d | SMA-OK | RS-OK | +0.87% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>✓ SAFE . ↗123Cr · 27Cr . ↓CMF2d</sub> | 368.45 | -2.0% | +104.9% | 22d | SMA-OK | RS-OK | -0.98% |
| [INDIGO](https://in.tradingview.com/chart/?symbol=NSE:INDIGO)<br><sub>✓ SAFE . ↘372Cr · 275Cr . ↑CMF0d</sub> | 5791.00 | -0.2% | +46.8% | 24d | SMA-OK | RS-OK | +0.10% |
| [URBANCO](https://in.tradingview.com/chart/?symbol=NSE:URBANCO)<br><sub>✓ SAFE . ↘204Cr · 86Cr . ↑CMF23d</sub> | 192.85 | -2.3% | +87.2% | 25d | SMA-OK | RS-OK | -0.34% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>✓ SAFE . ↗64Cr · 35Cr . ↓CMF1d</sub> | 1084.00 | -1.3% | +67.7% | 26d | SMA-OK | RS-OK | -1.28% |
| [MANAKCOAT](https://in.tradingview.com/chart/?symbol=NSE:MANAKCOAT)<br><sub>✓ SAFE . ↗97Cr · 22Cr . ↑CMF2d</sub> | 195.00 | -2.8% | +101.6% | 26d | SMA-OK | RS-OK | -2.85% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>✓ SAFE . ↘635Cr · 392Cr . ↑CMF27d</sub> | 702.80 | -1.1% | +112.5% | 27d | SMA-OK | RS-OK | -0.59% |
| [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA)<br><sub>✓ SAFE . →174Cr · 243Cr . ↑CMF25d</sub> | 717.00 | 0.0% | +202.3% | 27d | SMA-OK | RS-OK | +3.02% |
| [SHALPAINTS](https://in.tradingview.com/chart/?symbol=NSE:SHALPAINTS)<br><sub>✓ SAFE . ↗226Cr · 233Cr . ↓CMF16d</sub> | 147.25 | 0.0% | +308.1% | 27d | SMA-OK | RS-OK | +4.34% |
| [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON)<br><sub>✓ SAFE . →50Cr · 181Cr . ↑CMF30d</sub> | 2148.00 | 0.0% | +240.8% | 27d | SMA-OK | RS-OK | +3.86% |
| [DLF](https://in.tradingview.com/chart/?symbol=NSE:DLF)<br><sub>✓ SAFE . ↘181Cr · 139Cr . ↑CMF30d</sub> | 796.70 | -1.8% | +58.0% | 27d | SMA-OK | RS-OK | -1.76% |
| [MOTILALOFS](https://in.tradingview.com/chart/?symbol=NSE:MOTILALOFS)<br><sub>✓ SAFE . →183Cr · 115Cr . ↑CMF28d</sub> | 1257.90 | -3.8% | +100.2% | 27d | SMA-OK | RS-OK | -3.46% |
| [RKFORGE](https://in.tradingview.com/chart/?symbol=NSE:RKFORGE)<br><sub>✓ SAFE . ↗98Cr · 92Cr . ↑CMF2d</sub> | 906.70 | -0.4% | +96.0% | 27d | SMA-OK | RS-OK | -0.42% |
| [JYOTICNC](https://in.tradingview.com/chart/?symbol=NSE:JYOTICNC)<br><sub>✓ SAFE . →68Cr · 63Cr . ↑CMF30d</sub> | 1130.60 | -5.1% | +93.1% | 27d | SMA-OK | RS-OK | -2.53% |
| [ENGINERSIN](https://in.tradingview.com/chart/?symbol=NSE:ENGINERSIN)<br><sub>✓ SAFE . ↗101Cr · 56Cr . ↓CMF11d</sub> | 301.00 | -5.4% | +82.9% | 27d | SMA-OK | RS-OK | +0.10% |
| [MEDANTA](https://in.tradingview.com/chart/?symbol=NSE:MEDANTA)<br><sub>✓ SAFE . ↗55Cr · 44Cr . ↓CMF0d</sub> | 1499.90 | -1.9% | +56.1% | 27d | SMA-OK | RS-OK | -1.65% |
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE)<br><sub>✓ SAFE . ↘26Cr · 36Cr . ↑CMF14d</sub> | 1320.00 | -2.7% | +76.2% | 27d | SMA-OK | RS-OK | -0.98% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>✓ SAFE . ↘56Cr · 101Cr . ↑CMF23d</sub> | 533.90 | -3.7% | +108.3% | 29d | SMA-OK | RS-OK | +1.31% |
| [ABCAPITAL](https://in.tradingview.com/chart/?symbol=NSE:ABCAPITAL)<br><sub>✓ SAFE . ↘88Cr · 61Cr . ↑CMF28d</sub> | 407.90 | -4.5% | +39.6% | 29d | SMA-OK | RS-OK | -1.01% |
| [MANKIND](https://in.tradingview.com/chart/?symbol=NSE:MANKIND)<br><sub>✓ SAFE . →108Cr · 118Cr . ↑CMF14d</sub> | 2815.80 | -0.6% | +46.1% | 30d | SMA-OK | RS-OK | -0.65% |
| [ANTHEM](https://in.tradingview.com/chart/?symbol=NSE:ANTHEM)<br><sub>✓ SAFE . ↗173Cr · 55Cr . ↓CMF6d</sub> | 1024.00 | -7.2% | +74.2% | 30d | SMA-OK | RS-OK | -1.24% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>✓ SAFE . ↗130Cr · 40Cr . ↑CMF30d</sub> | 5501.00 | -2.8% | +85.2% | 30d | SMA-OK | RS-OK | -1.04% |
| [MCX](https://in.tradingview.com/chart/?symbol=NSE:MCX)<br><sub>✓ SAFE . ↘792Cr · 708Cr . ↑CMF30d</sub> | 3959.90 | -4.0% | +100.7% | 31d | SMA-OK | RS-OK | -0.25% |
| [RPEL](https://in.tradingview.com/chart/?symbol=NSE:RPEL)<br><sub>✓ SAFE . →16Cr · 32Cr . ↑CMF30d</sub> | 1980.00 | -8.2% | +249.6% | 31d | SMA-OK | RS-OK | -5.51% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>✓ SAFE . ↗290Cr · 547Cr . ↑CMF30d</sub> | 3129.90 | 0.0% | +63.0% | 32d | SMA-OK | RS-OK | +1.29% |
| [SANSERA](https://in.tradingview.com/chart/?symbol=NSE:SANSERA)<br><sub>✓ SAFE . ↗135Cr · 396Cr . ↑CMF25d</sub> | 5290.00 | -2.4% | +221.3% | 32d | SMA-OK | RS-OK | -2.40% |
| [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN)<br><sub>✓ SAFE . →37Cr · 36Cr . ↓CMF3d</sub> | 683.30 | -3.5% | +61.3% | 32d | SMA-OK | RS-OK | -2.39% |
| [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL)<br><sub>✓ SAFE . ↘41Cr · 26Cr . ↑CMF30d</sub> | 674.30 | -3.3% | +200.4% | 32d | SMA-OK | RS-OK | -0.70% |
| [NAVINFLUOR](https://in.tradingview.com/chart/?symbol=NSE:NAVINFLUOR)<br><sub>✓ SAFE . →230Cr · 197Cr . ↑CMF30d</sub> | 11680.00 | -0.8% | +105.0% | 33d | SMA-OK | RS-OK | -0.82% |
| [SAILIFE](https://in.tradingview.com/chart/?symbol=NSE:SAILIFE)<br><sub>✓ SAFE . ↗200Cr · 156Cr . ↑CMF1d</sub> | 2069.00 | 0.0% | +160.3% | 33d | SMA-OK | RS-OK | +0.05% |
| [AUROPHARMA](https://in.tradingview.com/chart/?symbol=NSE:AUROPHARMA)<br><sub>✓ SAFE . →202Cr · 142Cr . ↑CMF30d</sub> | 1875.00 | -2.3% | +67.2% | 33d | SMA-OK | RS-OK | -2.29% |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL)<br><sub>✓ SAFE . ↘51Cr · 41Cr . ↓CMF14d</sub> | 1242.80 | -0.7% | +53.3% | 33d | SMA-OK | RS-OK | +0.15% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>✓ SAFE . ↘106Cr · 76Cr . ↓CMF5d</sub> | 2285.90 | -2.0% | +54.7% | 34d | SMA-OK | RS-OK | -1.60% |
| [BOSCHLTD](https://in.tradingview.com/chart/?symbol=NSE:BOSCHLTD)<br><sub>✓ SAFE . →304Cr · 273Cr . ↑CMF30d</sub> | 57700.00 | -1.0% | +100.7% | 35d | SMA-OK | RS-OK | -1.00% |
| [PPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:PPLPHARMA)<br><sub>✓ SAFE . ↘137Cr · 115Cr . ↑CMF30d</sub> | 268.40 | -1.9% | +101.4% | 35d | SMA-OK | RS-OK | -1.90% |
| [DIVISLAB](https://in.tradingview.com/chart/?symbol=NSE:DIVISLAB)<br><sub>✓ SAFE . ↘665Cr · 628Cr . ↑CMF30d</sub> | 12579.00 | -2.5% | +116.1% | 36d | SMA-OK | RS-OK | -2.49% |
| [SONACOMS](https://in.tradingview.com/chart/?symbol=NSE:SONACOMS)<br><sub>✓ SAFE . ↘174Cr · 162Cr . ↑CMF30d</sub> | 981.00 | -1.7% | +120.7% | 36d | SMA-OK | RS-OK | -1.70% |
| [GLAND](https://in.tradingview.com/chart/?symbol=NSE:GLAND)<br><sub>⚠ CAUTION . →78Cr · 72Cr . ↓CMF3d</sub> | 3323.00 | -5.2% | +108.1% | 36d | SMA-OK | RS-OK | -0.61% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>✓ SAFE . ↗81Cr · 50Cr . ↑CMF2d</sub> | 1140.00 | -6.5% | +92.6% | 36d | SMA-OK | RS-OK | -3.55% |
| [ETERNAL](https://in.tradingview.com/chart/?symbol=NSE:ETERNAL)<br><sub>⚠ CAUTION . →933Cr · 833Cr . ↑CMF30d</sub> | 407.70 | -0.4% | +89.0% | 37d | SMA-OK | RS-OK | -0.44% |
| [ATHERENERG](https://in.tradingview.com/chart/?symbol=NSE:ATHERENERG)<br><sub>✓ SAFE . →294Cr · 345Cr . ↑CMF1d</sub> | 2047.10 | -0.3% | +240.4% | 37d | SMA-OK | RS-OK | -0.35% |
| [ACUTAAS](https://in.tradingview.com/chart/?symbol=NSE:ACUTAAS)<br><sub>✓ SAFE . →160Cr · 97Cr . ↑CMF11d</sub> | 4194.00 | -3.4% | +161.7% | 37d | SMA-OK | RS-OK | +0.09% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>✓ SAFE . ↘498Cr · 317Cr . ↑CMF30d</sub> | 2256.00 | -1.7% | +110.1% | 39d | SMA-OK | RS-OK | -1.70% |
| [INDHOTEL](https://in.tradingview.com/chart/?symbol=NSE:INDHOTEL)<br><sub>✓ SAFE . ↘253Cr · 219Cr . ↑CMF30d</sub> | 907.00 | -1.5% | +58.9% | 39d | SMA-OK | RS-OK | -0.30% |
| [PVRINOX](https://in.tradingview.com/chart/?symbol=NSE:PVRINOX)<br><sub>✓ SAFE . ↘107Cr · 191Cr . ↓CMF11d</sub> | 1720.00 | 0.0% | +87.2% | 53d | SMA-OK | RS-OK | +3.30% |
| [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL)<br><sub>✓ SAFE . ↘40Cr · 35Cr . ↑CMF0d</sub> | 834.00 | -7.1% | +117.1% | 54d | SMA-OK | RS-OK | +3.80% |
| [CUPID](https://in.tradingview.com/chart/?symbol=NSE:CUPID)<br><sub>✓ SAFE . ↗746Cr · 482Cr . ↑CMF23d</sub> | 443.10 | -5.8% | +488.4% | 58d | SMA-OK | RS-OK | -0.20% |
| [GCSL](https://in.tradingview.com/chart/?symbol=NSE:GCSL)<br><sub>✓ SAFE . ↗33Cr · 33Cr . ↑CMF8d</sub> | 893.95 | -1.2% | +217.4% | 66d | SMA-OK | RS-OK | -0.73% |
| [SBC](https://in.tradingview.com/chart/?symbol=NSE:SBC)<br><sub>✓ SAFE . →114Cr · 142Cr . ↑CMF2d</sub> | 83.00 | 0.0% | +203.6% | 74d | SMA-OK | RS-OK | +1.79% |
| [RAYMOND](https://in.tradingview.com/chart/?symbol=NSE:RAYMOND)<br><sub>✓ SAFE . →95Cr · 29Cr . ↑CMF19d</sub> | 1273.00 | -8.5% | +295.5% | 80d | SMA-OK | RS-OK | -3.71% |
| [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA)<br><sub>✓ SAFE . ↘39Cr · 73Cr . ↑CMF4d</sub> | 770.90 | 0.0% | +97.4% | 83d | SMA-OK | RS-OK | +2.19% |
| [WELSPUNLIV](https://in.tradingview.com/chart/?symbol=NSE:WELSPUNLIV)<br><sub>✓ SAFE . ↘112Cr · 70Cr . ↓CMF0d</sub> | 286.40 | -1.6% | +164.4% | 89d | SMA-OK | RS-OK | -1.50% |
| [RATNAVEER](https://in.tradingview.com/chart/?symbol=NSE:RATNAVEER)<br><sub>✓ SAFE . ↘122Cr · 53Cr . ↑CMF11d</sub> | 514.50 | -0.5% | +291.9% | 101d | SMA-OK | RS-OK | -0.10% |
| [LAURUSLABS](https://in.tradingview.com/chart/?symbol=NSE:LAURUSLABS)<br><sub>✓ SAFE . →566Cr · 780Cr . ↑CMF30d</sub> | 2668.00 | -5.7% | +186.8% | 149d | SMA-OK | RS-OK | -5.72% |

### By Trend Age

**<2 WEEKS** (51)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:360ONE,NSE:ANGELONE,NSE:ARROWGREEN,NSE:AZAD,NSE:BANCOINDIA,NSE:BBOX,NSE:BHEL,NSE:BLUESTONE,NSE:BSE,NSE:CENTUM,NSE:CGCL,NSE:CYIENT,NSE:DIACABS,NSE:EMCURE,NSE:FSL,NSE:GALAPREC,NSE:GMMPFAUDLR,NSE:HLEGLAS,NSE:ITCHOTELS,NSE:JAYKAY,NSE:KOLTEPATIL,NSE:LALPATHLAB,NSE:LENSKART,NSE:LGEINDIA,NSE:LODHA,NSE:LOTUSDEV,NSE:MENONBE,NSE:MINDACORP,NSE:MOTHERSON,NSE:NAUKRI,NSE:NRBBEARING,NSE:NYKAA,NSE:PERSISTENT,NSE:PNB,NSE:PRIVISCL,NSE:PTCIL,NSE:PWL,NSE:RBA,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:ROTO,NSE:SETL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARA,NSE:SOLARINDS,NSE:SUDEEPPHRM,NSE:SYRMA,NSE:TFCILTD,NSE:TORNTPHARM,NSE:ZYDUSLIFE
```

**2-4 WEEKS** (28)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AEGISLOG,NSE:AETHER,NSE:AJAXENGG,NSE:AKUMS,NSE:ASTRAMICRO,NSE:BAJAJHLDNG,NSE:COHANCE,NSE:CPPLUS,NSE:GLAXO,NSE:GROWW,NSE:HAL,NSE:IGIL,NSE:INOXINDIA,NSE:KOPRAN,NSE:LTTS,NSE:MARICO,NSE:MARINE,NSE:NELCAST,NSE:NEULANDLAB,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:PRESTIGE,NSE:QPOWER,NSE:SAMBHV,NSE:SHAILY,NSE:UNOMINDA,NSE:WOCKPHARMA
```

**1-2 MONTHS** (46)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AARTIPHARM,NSE:ABCAPITAL,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BEML,NSE:BOSCHLTD,NSE:COFORGE,NSE:CRAFTSMAN,NSE:DIVISLAB,NSE:DLF,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GLAND,NSE:GLENMARK,NSE:GREAVESCOT,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INDHOTEL,NSE:INDIGO,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:MANAKCOAT,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:PARAGMILK,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:RKFORGE,NSE:RPEL,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA,NSE:URBANCO
```

**2-3 MONTHS** (3)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ABDL,NSE:CUPID,NSE:PVRINOX
```

**3-6 MONTHS** (6)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:GCSL,NSE:RATNAVEER,NSE:RAYMOND,NSE:SBC,NSE:THELEELA,NSE:WELSPUNLIV
```

**6+ MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LAURUSLABS
```
---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
