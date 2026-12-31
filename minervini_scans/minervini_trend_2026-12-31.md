> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# Minervini Trend Template Scan - 2026-12-31
*Generated 2026-12-31 15:48 IST*

### Additions / Deletions vs previous run
| Additions | Deletions |
|-----------|-----------|
| [AEROFLEX](https://in.tradingview.com/chart/?symbol=NSE:AEROFLEX) | [ACMESOLAR](https://in.tradingview.com/chart/?symbol=NSE:ACMESOLAR) |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD) | [ALIVUS](https://in.tradingview.com/chart/?symbol=NSE:ALIVUS) |
| [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG) | [ARIS](https://in.tradingview.com/chart/?symbol=NSE:ARIS) |
| [BALRAMCHIN](https://in.tradingview.com/chart/?symbol=NSE:BALRAMCHIN) | [AXISCADES](https://in.tradingview.com/chart/?symbol=NSE:AXISCADES) |
| [CEMPRO](https://in.tradingview.com/chart/?symbol=NSE:CEMPRO) | [DYNAMATECH](https://in.tradingview.com/chart/?symbol=NSE:DYNAMATECH) |
| [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR) | [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE) |
| [HARSHA](https://in.tradingview.com/chart/?symbol=NSE:HARSHA) | [FINEORG](https://in.tradingview.com/chart/?symbol=NSE:FINEORG) |
| [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST) | [LALPATHLAB](https://in.tradingview.com/chart/?symbol=NSE:LALPATHLAB) |
| [NPST](https://in.tradingview.com/chart/?symbol=NSE:NPST) | [PROTEAN](https://in.tradingview.com/chart/?symbol=NSE:PROTEAN) |
| [SETL](https://in.tradingview.com/chart/?symbol=NSE:SETL) | [SUDEEPPHRM](https://in.tradingview.com/chart/?symbol=NSE:SUDEEPPHRM) |
| [STARHEALTH](https://in.tradingview.com/chart/?symbol=NSE:STARHEALTH) | [TEXRAIL](https://in.tradingview.com/chart/?symbol=NSE:TEXRAIL) |
| [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA) | [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH) |
| [TIMETECHNO](https://in.tradingview.com/chart/?symbol=NSE:TIMETECHNO) |  |
| [UDS](https://in.tradingview.com/chart/?symbol=NSE:UDS) |  |
| [VIJAYA](https://in.tradingview.com/chart/?symbol=NSE:VIJAYA) |  |
| [ZENTEC](https://in.tradingview.com/chart/?symbol=NSE:ZENTEC) |  |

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

**Qualifying: 117**

### Trend Template Qualifiers

**TradingView watchlist** *(sectioned by trend age — paste into TV import)*
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###<2 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ABCAPITAL,NSE:AEROFLEX,NSE:APOLLOHOSP,NSE:BAJAJHCARE,NSE:BAJAJHLDNG,NSE:BALRAMCHIN,NSE:BELRISE,NSE:CEMPRO,NSE:GABRIEL,NSE:GLAXO,NSE:GOKEX,NSE:HARSHA,NSE:INDIGO,NSE:LENSKART,NSE:LODHA,NSE:NPST,NSE:PERSISTENT,NSE:PRESTIGE,NSE:PTCIL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARINDS,NSE:TIMETECHNO,NSE:WELCORP,NSE:ZENTEC,###2-4 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:360ONE,NSE:AEGISLOG,NSE:ANGELONE,NSE:ARFIN,NSE:AVALON,NSE:BBOX,NSE:BHEL,NSE:BSE,NSE:CENTUM,NSE:CYIENT,NSE:DIACABS,NSE:GALAPREC,NSE:GMMPFAUDLR,NSE:ITCHOTELS,NSE:MEESHO,NSE:MINDACORP,NSE:MOTHERSON,NSE:NYKAA,NSE:PNB,NSE:PRIVISCL,NSE:PWL,NSE:RBLBANK,NSE:SETL,NSE:STARHEALTH,NSE:SYRMA,NSE:TORNTPHARM,NSE:UDS,NSE:ZYDUSLIFE,###1-2 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ACE,NSE:AETHER,NSE:AKUMS,NSE:ANTHEM,NSE:APLLTD,NSE:ASTRAMICRO,NSE:BEML,NSE:COHANCE,NSE:CPPLUS,NSE:CRAFTSMAN,NSE:DLF,NSE:ENGINERSIN,NSE:FLUOROCHEM,NSE:GLENMARK,NSE:GREAVESCOT,NSE:GROWW,NSE:HAL,NSE:HONASA,NSE:IGIL,NSE:INDGN,NSE:INOXINDIA,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:LTTS,NSE:MANKIND,NSE:MARICO,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NELCAST,NSE:NEULANDLAB,NSE:PARAGMILK,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:QPOWER,NSE:RKFORGE,NSE:RUBICON,NSE:SANSERA,NSE:SHAILY,NSE:UNOMINDA,NSE:URBANCO,NSE:VIJAYA,NSE:WOCKPHARMA,###2-3 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AARTIPHARM,NSE:ACUTAAS,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:COFORGE,NSE:DIVISLAB,NSE:ETERNAL,NSE:GLAND,NSE:INDHOTEL,NSE:KPRMILL,NSE:LUMAXTECH,NSE:NAVINFLUOR,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:SAILIFE,NSE:SONACOMS,###3-6 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ABDL,NSE:THELEELA,NSE:WELSPUNLIV,###6+ MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:LAURUSLABS
```

| Symbol | Close | %off 52wk-high | %above 52wk-low | Age | SMA stack | RS gate | Day chg% |
|--------|------:|----------------:|------------------:|----:|:---------:|:-------:|--------:|
| [INDIGO](https://in.tradingview.com/chart/?symbol=NSE:INDIGO)<br><sub>✓ SAFE . ↗582Cr · 222Cr . ↑CMF10d</sub> | 5390.00 | -7.1% | +36.7% | 0d | SMA-OK | RS-OK | +0.19% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>✓ SAFE . →192Cr · 200Cr . ↓CMF8d</sub> | 20220.00 | -10.0% | +68.1% | 0d | SMA-OK | RS-OK | +1.86% |
| [PERSISTENT](https://in.tradingview.com/chart/?symbol=NSE:PERSISTENT)<br><sub>⚠ CAUTION . ↘175Cr · 114Cr . ↑CMF30d</sub> | 6148.00 | -5.6% | +43.0% | 0d | SMA-OK | RS-OK | -1.05% |
| [BALRAMCHIN](https://in.tradingview.com/chart/?symbol=NSE:BALRAMCHIN)<br><sub>✓ SAFE . ↘36Cr · 94Cr . ↓CMF8d</sub> | 688.95 | -10.2% | +73.2% | 0d | SMA-OK | RS-OK | +6.21% |
| [WELCORP](https://in.tradingview.com/chart/?symbol=NSE:WELCORP)<br><sub>✓ SAFE . →107Cr · 72Cr . ↑CMF0d</sub> | 2348.00 | -17.4% | +225.3% | 0d | SMA-OK | RS-OK | -0.98% |
| [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG)<br><sub>⚠ CAUTION . ↘31Cr · 51Cr . ↓CMF11d</sub> | 11821.00 | -6.5% | +35.2% | 0d | SMA-OK | RS-OK | +3.02% |
| [GABRIEL](https://in.tradingview.com/chart/?symbol=NSE:GABRIEL)<br><sub>✓ SAFE . ↗68Cr · 45Cr . ↑CMF1d</sub> | 1538.00 | -6.3% | +86.9% | 0d | SMA-OK | RS-OK | +0.07% |
| [GLAXO](https://in.tradingview.com/chart/?symbol=NSE:GLAXO)<br><sub>✓ SAFE . ↗53Cr · 21Cr . ↓CMF15d</sub> | 2892.80 | -6.9% | +37.5% | 0d | SMA-OK | RS-OK | +0.44% |
| [CEMPRO](https://in.tradingview.com/chart/?symbol=NSE:CEMPRO)<br><sub>⚠ CAUTION . ↗49Cr · 59Cr . ↑CMF18d</sub> | 1369.90 | -16.4% | +168.8% | 1d | SMA-OK | RS-OK | +6.19% |
| [NPST](https://in.tradingview.com/chart/?symbol=NSE:NPST)<br><sub>✓ SAFE . ↗9Cr · 59Cr . ↑CMF0d</sub> | 1740.10 | -7.9% | +98.1% | 1d | SMA-OK | RS-OK | +4.17% |
| [ZENTEC](https://in.tradingview.com/chart/?symbol=NSE:ZENTEC)<br><sub>✓ SAFE . ↘78Cr · 55Cr . ↓CMF4d</sub> | 1825.00 | -10.3% | +48.6% | 1d | SMA-OK | RS-OK | +2.82% |
| [TIMETECHNO](https://in.tradingview.com/chart/?symbol=NSE:TIMETECHNO)<br><sub>✓ SAFE . ↗74Cr · 42Cr . ↓CMF1d</sub> | 205.00 | -5.3% | +32.0% | 1d | SMA-OK | RS-OK | +1.91% |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL)<br><sub>✓ SAFE . ↘79Cr · 38Cr . ↑CMF14d</sub> | 25715.00 | -6.9% | +74.6% | 2d | SMA-OK | RS-OK | +0.25% |
| [BELRISE](https://in.tradingview.com/chart/?symbol=NSE:BELRISE)<br><sub>✓ SAFE . ↗828Cr · 197Cr . ↑CMF7d . DEL51%(T-1)</sub> | 280.70 | -4.0% | +77.5% | 3d | SMA-OK | RS-OK | +1.34% |
| [ABCAPITAL](https://in.tradingview.com/chart/?symbol=NSE:ABCAPITAL)<br><sub>⚠ CAUTION . →80Cr · 90Cr . ↓CMF2d</sub> | 407.70 | -4.6% | +39.5% | 4d | SMA-OK | RS-OK | +0.92% |
| [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE)<br><sub>✓ SAFE . ↗125Cr · 58Cr . ↑CMF0d</sub> | 1666.80 | -11.9% | +48.0% | 4d | SMA-OK | RS-OK | -0.19% |
| [GOKEX](https://in.tradingview.com/chart/?symbol=NSE:GOKEX)<br><sub>✓ SAFE . ↘60Cr · 42Cr . ↓CMF11d</sub> | 940.10 | -1.1% | +73.5% | 5d | SMA-OK | RS-OK | +2.42% |
| [LENSKART](https://in.tradingview.com/chart/?symbol=NSE:LENSKART)<br><sub>✓ SAFE . ↗385Cr · 287Cr . ↓CMF2d</sub> | 722.90 | -2.9% | +70.5% | 8d | SMA-OK | RS-OK | -0.50% |
| [LODHA](https://in.tradingview.com/chart/?symbol=NSE:LODHA)<br><sub>✓ SAFE . →176Cr · 227Cr . ↑CMF0d</sub> | 1255.00 | -4.7% | +85.4% | 8d | SMA-OK | RS-OK | +0.80% |
| [AEROFLEX](https://in.tradingview.com/chart/?symbol=NSE:AEROFLEX)<br><sub>✓ SAFE . ↗143Cr · 45Cr . ↓CMF30d</sub> | 501.00 | -12.6% | +215.5% | 8d | SMA-OK | RS-OK | +1.21% |
| [SHILPAMED](https://in.tradingview.com/chart/?symbol=NSE:SHILPAMED)<br><sub>✓ SAFE . ↘54Cr · 35Cr . ↓CMF2d</sub> | 943.00 | -12.2% | +253.2% | 8d | SMA-OK | RS-OK | +0.32% |
| [SHRIPISTON](https://in.tradingview.com/chart/?symbol=NSE:SHRIPISTON)<br><sub>✓ SAFE . ↘40Cr · 26Cr . ↑CMF21d</sub> | 4777.10 | 0.0% | +79.8% | 8d | SMA-OK | RS-OK | +1.00% |
| [HARSHA](https://in.tradingview.com/chart/?symbol=NSE:HARSHA)<br><sub>✓ SAFE . ↗171Cr · 24Cr . ↑CMF6d</sub> | 530.00 | -2.0% | +68.7% | 8d | SMA-OK | RS-OK | +3.67% |
| [APOLLOHOSP](https://in.tradingview.com/chart/?symbol=NSE:APOLLOHOSP)<br><sub>⚠ CAUTION . →256Cr · 170Cr . ↑CMF0d</sub> | 9600.00 | -1.2% | +41.3% | 9d | SMA-OK | RS-OK | +1.06% |
| [BAJAJHCARE](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHCARE)<br><sub>✓ SAFE . →197Cr · 40Cr . ↑CMF25d</sub> | 487.75 | -6.7% | +77.4% | 10d | SMA-OK | RS-OK | -0.26% |
| [MEESHO](https://in.tradingview.com/chart/?symbol=NSE:MEESHO)<br><sub>✓ SAFE . ↘252Cr · 293Cr . ↑CMF2d</sub> | 281.75 | 0.0% | +109.1% | 11d | SMA-OK | RS-OK | +2.87% |
| [STARHEALTH](https://in.tradingview.com/chart/?symbol=NSE:STARHEALTH)<br><sub>✓ SAFE . →40Cr · 31Cr . ↑CMF24d</sub> | 635.25 | -2.1% | +49.4% | 11d | SMA-OK | RS-OK | +3.12% |
| [TORNTPHARM](https://in.tradingview.com/chart/?symbol=NSE:TORNTPHARM)<br><sub>⚠ CAUTION . →129Cr · 123Cr . ↑CMF30d</sub> | 5136.50 | -3.2% | +35.4% | 12d | SMA-OK | RS-OK | -0.17% |
| [BSE](https://in.tradingview.com/chart/?symbol=NSE:BSE)<br><sub>✓ SAFE . ↗1673Cr · 1151Cr . ↑CMF10d . DEL57%(T-1)</sub> | 4135.00 | -6.1% | +60.4% | 13d | SMA-OK | RS-OK | +2.70% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>✓ SAFE . →171Cr · 150Cr . ↑CMF15d</sub> | 1296.00 | -2.9% | +50.6% | 13d | SMA-OK | RS-OK | +0.10% |
| [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON)<br><sub>✓ SAFE . ↘199Cr · 103Cr . ↓CMF14d</sub> | 164.88 | -4.7% | +56.9% | 13d | SMA-OK | RS-OK | -0.15% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>✓ SAFE . ↗195Cr · 100Cr . ↑CMF30d</sub> | 384.00 | -0.8% | +63.6% | 13d | SMA-OK | RS-OK | +0.26% |
| [AVALON](https://in.tradingview.com/chart/?symbol=NSE:AVALON)<br><sub>✓ SAFE . →60Cr · 50Cr . ↑CMF17d</sub> | 2095.00 | -17.4% | +163.9% | 13d | SMA-OK | RS-OK | -2.33% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>✓ SAFE . ↘79Cr · 31Cr . ↑CMF6d</sub> | 5079.90 | -6.7% | +142.8% | 13d | SMA-OK | RS-OK | -0.18% |
| [GALAPREC](https://in.tradingview.com/chart/?symbol=NSE:GALAPREC)<br><sub>✓ SAFE . ↘41Cr · 21Cr . ↑CMF11d</sub> | 1346.00 | -12.0% | +95.2% | 13d | SMA-OK | RS-OK | -0.52% |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP)<br><sub>✓ SAFE . ↘31Cr · 21Cr . ↑CMF12d</sub> | 816.45 | -1.4% | +69.8% | 13d | SMA-OK | RS-OK | +0.18% |
| [360ONE](https://in.tradingview.com/chart/?symbol=NSE:360ONE)<br><sub>⚠ CAUTION . →95Cr · 71Cr . ↑CMF30d</sub> | 1292.30 | 0.0% | +39.1% | 14d | SMA-OK | RS-OK | +0.75% |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL)<br><sub>✓ SAFE . →361Cr · 418Cr . ↑CMF11d . DEL66%(T-1)</sub> | 442.40 | -4.7% | +82.4% | 18d | SMA-OK | RS-OK | +1.77% |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA)<br><sub>✓ SAFE . ↗251Cr · 329Cr . ↓CMF1d</sub> | 1631.50 | -8.5% | +154.9% | 18d | SMA-OK | RS-OK | -0.39% |
| [BBOX](https://in.tradingview.com/chart/?symbol=NSE:BBOX)<br><sub>✓ SAFE . ↘223Cr · 152Cr . ↑CMF0d</sub> | 1022.00 | -9.1% | +128.6% | 18d | SMA-OK | RS-OK | +6.22% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>✓ SAFE . ↘147Cr · 78Cr . ↑CMF30d</sub> | 408.00 | -4.7% | +41.4% | 18d | SMA-OK | RS-OK | +0.44% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>✓ SAFE . ↘64Cr · 61Cr . ↑CMF5d</sub> | 383.45 | -8.7% | +225.1% | 18d | SMA-OK | RS-OK | +0.31% |
| [PRIVISCL](https://in.tradingview.com/chart/?symbol=NSE:PRIVISCL)<br><sub>✓ SAFE . →64Cr · 52Cr . ↑CMF23d</sub> | 4123.00 | -1.4% | +57.6% | 18d | SMA-OK | RS-OK | +1.80% |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL)<br><sub>✓ SAFE . ↘85Cr · 52Cr . ↑CMF15d</sub> | 141.10 | -8.4% | +77.4% | 18d | SMA-OK | RS-OK | +0.15% |
| [ITCHOTELS](https://in.tradingview.com/chart/?symbol=NSE:ITCHOTELS)<br><sub>✓ SAFE . ↘86Cr · 46Cr . ↑CMF1d</sub> | 201.20 | -1.8% | +45.9% | 18d | SMA-OK | RS-OK | +0.10% |
| [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR)<br><sub>✓ SAFE . ↘37Cr · 25Cr . ↑CMF21d</sub> | 1462.00 | -10.2% | +98.0% | 18d | SMA-OK | RS-OK | +0.34% |
| [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN)<br><sub>✓ SAFE . →32Cr · 25Cr . ↑CMF28d</sub> | 118.80 | -3.9% | +73.2% | 18d | SMA-OK | RS-OK | +3.76% |
| [SETL](https://in.tradingview.com/chart/?symbol=NSE:SETL)<br><sub>✓ SAFE . ↗46Cr · 24Cr . ↑CMF18d</sub> | 502.95 | -10.9% | +376.1% | 18d | SMA-OK | RS-OK | -5.00% |
| [UDS](https://in.tradingview.com/chart/?symbol=NSE:UDS)<br><sub>✓ SAFE . ↗6Cr · 23Cr . ↓CMF1d</sub> | 226.01 | -5.4% | +77.3% | 18d | SMA-OK | RS-OK | +2.73% |
| [PNB](https://in.tradingview.com/chart/?symbol=NSE:PNB)<br><sub>✓ SAFE . ↘236Cr · 169Cr . ↑CMF6d . DEL63%(T-1)</sub> | 142.74 | -8.1% | +47.6% | 19d | SMA-OK | RS-OK | -0.17% |
| [ANGELONE](https://in.tradingview.com/chart/?symbol=NSE:ANGELONE)<br><sub>✓ SAFE . ↘227Cr · 193Cr . ↑CMF2d</sub> | 387.40 | -4.6% | +81.8% | 20d | SMA-OK | RS-OK | +2.49% |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT)<br><sub>✓ SAFE . ↘115Cr · 48Cr . ↑CMF21d</sub> | 1432.40 | -6.0% | +90.3% | 20d | SMA-OK | RS-OK | +1.17% |
| [AEGISLOG](https://in.tradingview.com/chart/?symbol=NSE:AEGISLOG)<br><sub>✓ SAFE . ↗178Cr · 136Cr . ↑CMF30d</sub> | 1660.00 | 0.0% | +182.3% | 21d | SMA-OK | RS-OK | +2.85% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>⚠ CAUTION . ↘103Cr · 109Cr . ↑CMF3d</sub> | 939.15 | -2.4% | +30.3% | 22d | SMA-OK | RS-OK | -0.09% |
| [AKUMS](https://in.tradingview.com/chart/?symbol=NSE:AKUMS)<br><sub>✓ SAFE . →39Cr · 25Cr . ↑CMF18d</sub> | 901.05 | -6.5% | +114.7% | 22d | SMA-OK | RS-OK | +0.12% |
| [HAL](https://in.tradingview.com/chart/?symbol=NSE:HAL)<br><sub>✓ SAFE . ↗601Cr · 513Cr . ↓CMF2d . DEL66%(T-1)</sub> | 5420.00 | -5.9% | +55.4% | 23d | SMA-OK | RS-OK | -0.04% |
| [CPPLUS](https://in.tradingview.com/chart/?symbol=NSE:CPPLUS)<br><sub>✓ SAFE . ↗153Cr · 190Cr . ↑CMF16d</sub> | 4595.90 | -4.0% | +235.2% | 23d | SMA-OK | RS-OK | -3.95% |
| [PARAS](https://in.tradingview.com/chart/?symbol=NSE:PARAS)<br><sub>✓ SAFE . ↘224Cr · 101Cr . ↓CMF18d</sub> | 1483.00 | -9.7% | +153.7% | 23d | SMA-OK | RS-OK | +0.34% |
| [AETHER](https://in.tradingview.com/chart/?symbol=NSE:AETHER)<br><sub>✓ SAFE . ↗101Cr · 54Cr . ↑CMF29d</sub> | 2108.00 | -0.5% | +153.2% | 23d | SMA-OK | RS-OK | -0.48% |
| [ASTRAMICRO](https://in.tradingview.com/chart/?symbol=NSE:ASTRAMICRO)<br><sub>✓ SAFE . ↗136Cr · 49Cr . ↑CMF10d</sub> | 1870.80 | -1.4% | +118.6% | 23d | SMA-OK | RS-OK | +0.82% |
| [NEULANDLAB](https://in.tradingview.com/chart/?symbol=NSE:NEULANDLAB)<br><sub>✓ SAFE . ↘72Cr · 37Cr . ↑CMF30d</sub> | 23095.00 | -3.8% | +99.9% | 23d | SMA-OK | RS-OK | -1.22% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>✓ SAFE . ↗78Cr · 26Cr . ↑CMF24d</sub> | 3772.50 | -3.7% | +107.1% | 23d | SMA-OK | RS-OK | -1.11% |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER)<br><sub>✓ SAFE . ↘33Cr · 39Cr . ↑CMF6d</sub> | 1700.00 | -2.9% | +185.7% | 24d | SMA-OK | RS-OK | +2.84% |
| [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST)<br><sub>✓ SAFE . ↘46Cr · 294Cr . ↑CMF15d . DEL41%(T-1)</sub> | 213.90 | -0.3% | +142.5% | 27d | SMA-OK | RS-OK | +16.89% |
| [WOCKPHARMA](https://in.tradingview.com/chart/?symbol=NSE:WOCKPHARMA)<br><sub>✓ SAFE . ↘212Cr · 293Cr . ↓CMF4d</sub> | 2228.70 | -10.5% | +102.6% | 27d | SMA-OK | RS-OK | -0.52% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>✓ SAFE . ↘92Cr · 46Cr . ↑CMF19d</sub> | 598.00 | -0.4% | +113.6% | 27d | SMA-OK | RS-OK | +2.57% |
| [VIJAYA](https://in.tradingview.com/chart/?symbol=NSE:VIJAYA)<br><sub>⚠ CAUTION . →18Cr · 41Cr . ↑CMF4d</sub> | 1597.50 | -2.7% | +85.5% | 27d | SMA-OK | RS-OK | +3.60% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>✓ SAFE . ↗201Cr · 39Cr . ↑CMF29d</sub> | 2650.00 | -2.8% | +146.9% | 27d | SMA-OK | RS-OK | +1.34% |
| [GROWW](https://in.tradingview.com/chart/?symbol=NSE:GROWW)<br><sub>✓ SAFE . →585Cr · 410Cr . ↑CMF9d</sub> | 247.50 | 0.0% | +65.9% | 29d | SMA-OK | RS-OK | +1.33% |
| [PETRONET](https://in.tradingview.com/chart/?symbol=NSE:PETRONET)<br><sub>✓ SAFE . ↘76Cr · 96Cr . ↑CMF30d</sub> | 335.50 | -3.2% | +40.9% | 30d | SMA-OK | RS-OK | -2.24% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>✓ SAFE . →126Cr · 90Cr . ↑CMF3d</sub> | 1420.00 | -1.8% | +40.2% | 30d | SMA-OK | RS-OK | -0.70% |
| [POONAWALLA](https://in.tradingview.com/chart/?symbol=NSE:POONAWALLA)<br><sub>✓ SAFE . →76Cr · 47Cr . ↑CMF0d</sub> | 523.00 | -3.4% | +42.0% | 30d | SMA-OK | RS-OK | -0.38% |
| [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS)<br><sub>✓ SAFE . →53Cr · 40Cr . ↑CMF21d</sub> | 4370.00 | -7.2% | +43.4% | 30d | SMA-OK | RS-OK | -1.89% |
| [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL)<br><sub>✓ SAFE . ↘38Cr · 20Cr . ↓CMF0d</sub> | 457.70 | -8.5% | +57.3% | 31d | SMA-OK | RS-OK | +2.74% |
| [BEML](https://in.tradingview.com/chart/?symbol=NSE:BEML)<br><sub>✓ SAFE . ↘119Cr · 85Cr . ↓CMF3d</sub> | 2377.50 | -3.4% | +73.6% | 32d | SMA-OK | RS-OK | -0.56% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>✓ SAFE . →114Cr · 80Cr . ↑CMF8d</sub> | 360.20 | -8.1% | +100.3% | 32d | SMA-OK | RS-OK | +5.79% |
| [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN)<br><sub>✓ SAFE . ↘54Cr · 57Cr . ↑CMF30d</sub> | 14070.00 | 0.0% | +114.9% | 32d | SMA-OK | RS-OK | +0.36% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>✓ SAFE . →107Cr · 41Cr . ↑CMF0d</sub> | 364.80 | -4.3% | +202.5% | 32d | SMA-OK | RS-OK | +2.47% |
| [URBANCO](https://in.tradingview.com/chart/?symbol=NSE:URBANCO)<br><sub>✓ SAFE . ↘174Cr · 116Cr . ↑CMF30d</sub> | 203.70 | -1.8% | +97.7% | 35d | SMA-OK | RS-OK | +1.85% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>✓ SAFE . →60Cr · 34Cr . ↑CMF9d</sub> | 1148.00 | -4.2% | +77.6% | 36d | SMA-OK | RS-OK | +0.20% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>✓ SAFE . →656Cr · 974Cr . ↑CMF30d . DEL44%(T-1)</sub> | 689.50 | -5.1% | +108.4% | 37d | SMA-OK | RS-OK | -4.50% |
| [MOTILALOFS](https://in.tradingview.com/chart/?symbol=NSE:MOTILALOFS)<br><sub>✓ SAFE . →165Cr · 146Cr . ↑CMF30d</sub> | 1347.80 | 0.0% | +114.5% | 37d | SMA-OK | RS-OK | +1.10% |
| [ENGINERSIN](https://in.tradingview.com/chart/?symbol=NSE:ENGINERSIN)<br><sub>✓ SAFE . ↗217Cr · 124Cr . ↑CMF0d</sub> | 340.40 | 0.0% | +106.9% | 37d | SMA-OK | RS-OK | +0.41% |
| [JYOTICNC](https://in.tradingview.com/chart/?symbol=NSE:JYOTICNC)<br><sub>✓ SAFE . →70Cr · 118Cr . ↑CMF30d</sub> | 1226.30 | 0.0% | +109.4% | 37d | SMA-OK | RS-OK | +2.05% |
| [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON)<br><sub>✓ SAFE . →54Cr · 73Cr . ↑CMF30d</sub> | 2110.00 | -4.0% | +224.6% | 37d | SMA-OK | RS-OK | -4.05% |
| [RKFORGE](https://in.tradingview.com/chart/?symbol=NSE:RKFORGE)<br><sub>✓ SAFE . ↘62Cr · 61Cr . ↑CMF12d</sub> | 914.90 | -1.3% | +97.7% | 37d | SMA-OK | RS-OK | +2.91% |
| [DLF](https://in.tradingview.com/chart/?symbol=NSE:DLF)<br><sub>✓ SAFE . →146Cr · 60Cr . ↑CMF0d</sub> | 786.00 | -3.1% | +55.9% | 37d | SMA-OK | RS-OK | +0.90% |
| [MEDANTA](https://in.tradingview.com/chart/?symbol=NSE:MEDANTA)<br><sub>✓ SAFE . →68Cr · 50Cr . ↑CMF9d</sub> | 1598.00 | -0.5% | +66.3% | 37d | SMA-OK | RS-OK | -0.45% |
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE)<br><sub>✓ SAFE . ↗64Cr · 39Cr . ↑CMF0d</sub> | 1361.00 | -1.6% | +81.7% | 37d | SMA-OK | RS-OK | +3.63% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>✓ SAFE . ↗214Cr · 76Cr . ↑CMF30d</sub> | 581.00 | 0.0% | +120.0% | 39d | SMA-OK | RS-OK | +1.37% |
| [MANKIND](https://in.tradingview.com/chart/?symbol=NSE:MANKIND)<br><sub>✓ SAFE . →96Cr · 108Cr . ↑CMF24d</sub> | 2849.80 | -0.0% | +47.9% | 40d | SMA-OK | RS-OK | -0.01% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>✓ SAFE . →153Cr · 98Cr . ↑CMF30d</sub> | 5505.90 | -2.8% | +85.4% | 40d | SMA-OK | RS-OK | -1.66% |
| [ANTHEM](https://in.tradingview.com/chart/?symbol=NSE:ANTHEM)<br><sub>✓ SAFE . ↘66Cr · 58Cr . ↓CMF16d</sub> | 1070.90 | -3.0% | +82.2% | 40d | SMA-OK | RS-OK | -0.57% |
| [MCX](https://in.tradingview.com/chart/?symbol=NSE:MCX)<br><sub>✓ SAFE . →705Cr · 401Cr . ↑CMF30d</sub> | 3890.20 | -5.7% | +79.7% | 41d | SMA-OK | RS-OK | +1.57% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>✓ SAFE . ↗397Cr · 185Cr . ↑CMF30d</sub> | 3355.00 | 0.0% | +74.7% | 42d | SMA-OK | RS-OK | +0.30% |
| [SANSERA](https://in.tradingview.com/chart/?symbol=NSE:SANSERA)<br><sub>✓ SAFE . →166Cr · 164Cr . ↑CMF30d</sub> | 5490.40 | -0.9% | +233.5% | 42d | SMA-OK | RS-OK | -0.95% |
| [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN)<br><sub>✓ SAFE . →33Cr · 21Cr . ↑CMF9d</sub> | 717.00 | -1.2% | +69.3% | 42d | SMA-OK | RS-OK | +0.69% |
| [NAVINFLUOR](https://in.tradingview.com/chart/?symbol=NSE:NAVINFLUOR)<br><sub>✓ SAFE . ↘177Cr · 422Cr . ↑CMF30d</sub> | 11100.00 | -8.2% | +94.8% | 43d | SMA-OK | RS-OK | -5.01% |
| [AUROPHARMA](https://in.tradingview.com/chart/?symbol=NSE:AUROPHARMA)<br><sub>✓ SAFE . →237Cr · 193Cr . ↑CMF30d</sub> | 1928.90 | -1.7% | +72.0% | 43d | SMA-OK | RS-OK | -0.88% |
| [SAILIFE](https://in.tradingview.com/chart/?symbol=NSE:SAILIFE)<br><sub>✓ SAFE . →191Cr · 134Cr . ↑CMF11d</sub> | 2183.90 | -2.9% | +174.7% | 43d | SMA-OK | RS-OK | -2.08% |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL)<br><sub>✓ SAFE . ↘37Cr · 29Cr . ↑CMF5d</sub> | 1238.00 | -1.7% | +52.7% | 43d | SMA-OK | RS-OK | +1.48% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>✓ SAFE . ↗240Cr · 103Cr . ↑CMF5d</sub> | 2401.00 | -2.4% | +62.5% | 44d | SMA-OK | RS-OK | -2.40% |
| [PPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:PPLPHARMA)<br><sub>✓ SAFE . ↘76Cr · 103Cr . ↑CMF30d</sub> | 271.00 | -1.5% | +103.3% | 45d | SMA-OK | RS-OK | +3.08% |
| [LUMAXTECH](https://in.tradingview.com/chart/?symbol=NSE:LUMAXTECH)<br><sub>✓ SAFE . ↗89Cr · 87Cr . ↑CMF0d</sub> | 2877.50 | 0.0% | +123.5% | 45d | SMA-OK | RS-OK | +4.52% |
| [DIVISLAB](https://in.tradingview.com/chart/?symbol=NSE:DIVISLAB)<br><sub>✓ SAFE . →811Cr · 780Cr . ↑CMF30d</sub> | 13058.00 | -1.7% | +124.3% | 46d | SMA-OK | RS-OK | -1.71% |
| [SONACOMS](https://in.tradingview.com/chart/?symbol=NSE:SONACOMS)<br><sub>✓ SAFE . →205Cr · 169Cr . ↑CMF30d</sub> | 1026.50 | 0.0% | +131.0% | 46d | SMA-OK | RS-OK | +0.24% |
| [GLAND](https://in.tradingview.com/chart/?symbol=NSE:GLAND)<br><sub>✓ SAFE . ↗133Cr · 99Cr . ↓CMF13d</sub> | 3362.90 | -4.1% | +110.6% | 46d | SMA-OK | RS-OK | +0.09% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>✓ SAFE . ↘41Cr · 29Cr . ↑CMF12d</sub> | 1171.80 | -5.7% | +98.0% | 46d | SMA-OK | RS-OK | -0.30% |
| [ETERNAL](https://in.tradingview.com/chart/?symbol=NSE:ETERNAL)<br><sub>⚠ CAUTION . →851Cr · 500Cr . ↑CMF30d</sub> | 416.15 | 0.0% | +92.9% | 47d | SMA-OK | RS-OK | +0.81% |
| [ATHERENERG](https://in.tradingview.com/chart/?symbol=NSE:ATHERENERG)<br><sub>✓ SAFE . →361Cr · 318Cr . ↑CMF11d</sub> | 2089.90 | -5.2% | +247.5% | 47d | SMA-OK | RS-OK | -1.70% |
| [ACUTAAS](https://in.tradingview.com/chart/?symbol=NSE:ACUTAAS)<br><sub>✓ SAFE . ↗227Cr · 135Cr . ↑CMF21d</sub> | 4255.00 | -6.3% | +165.5% | 47d | SMA-OK | RS-OK | -0.59% |
| [INDHOTEL](https://in.tradingview.com/chart/?symbol=NSE:INDHOTEL)<br><sub>✓ SAFE . ↗351Cr · 334Cr . ↑CMF6d</sub> | 922.00 | -0.4% | +61.5% | 49d | SMA-OK | RS-OK | -0.43% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>✓ SAFE . ↘379Cr · 276Cr . ↑CMF30d</sub> | 2262.00 | -2.1% | +110.6% | 49d | SMA-OK | RS-OK | -1.18% |
| [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL)<br><sub>✓ SAFE . ↘32Cr · 30Cr . ↓CMF2d</sub> | 839.00 | -6.6% | +118.4% | 64d | SMA-OK | RS-OK | -1.64% |
| [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA)<br><sub>✓ SAFE . →44Cr · 30Cr . ↑CMF14d</sub> | 781.10 | -2.0% | +98.4% | 93d | SMA-OK | RS-OK | +2.37% |
| [WELSPUNLIV](https://in.tradingview.com/chart/?symbol=NSE:WELSPUNLIV)<br><sub>✓ SAFE . →87Cr · 45Cr . ↓CMF7d</sub> | 271.00 | -7.1% | +150.2% | 99d | SMA-OK | RS-OK | +0.43% |
| [LAURUSLABS](https://in.tradingview.com/chart/?symbol=NSE:LAURUSLABS)<br><sub>✓ SAFE . ↗745Cr · 464Cr . ↑CMF30d</sub> | 2672.00 | -8.6% | +187.3% | 149d | SMA-OK | RS-OK | -0.86% |

### By Trend Age

**<2 WEEKS** (25)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ABCAPITAL,NSE:AEROFLEX,NSE:APOLLOHOSP,NSE:BAJAJHCARE,NSE:BAJAJHLDNG,NSE:BALRAMCHIN,NSE:BELRISE,NSE:CEMPRO,NSE:GABRIEL,NSE:GLAXO,NSE:GOKEX,NSE:HARSHA,NSE:INDIGO,NSE:LENSKART,NSE:LODHA,NSE:NPST,NSE:PERSISTENT,NSE:PRESTIGE,NSE:PTCIL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARINDS,NSE:TIMETECHNO,NSE:WELCORP,NSE:ZENTEC
```

**2-4 WEEKS** (28)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:360ONE,NSE:AEGISLOG,NSE:ANGELONE,NSE:ARFIN,NSE:AVALON,NSE:BBOX,NSE:BHEL,NSE:BSE,NSE:CENTUM,NSE:CYIENT,NSE:DIACABS,NSE:GALAPREC,NSE:GMMPFAUDLR,NSE:ITCHOTELS,NSE:MEESHO,NSE:MINDACORP,NSE:MOTHERSON,NSE:NYKAA,NSE:PNB,NSE:PRIVISCL,NSE:PWL,NSE:RBLBANK,NSE:SETL,NSE:STARHEALTH,NSE:SYRMA,NSE:TORNTPHARM,NSE:UDS,NSE:ZYDUSLIFE
```

**1-2 MONTHS** (44)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ACE,NSE:AETHER,NSE:AKUMS,NSE:ANTHEM,NSE:APLLTD,NSE:ASTRAMICRO,NSE:BEML,NSE:COHANCE,NSE:CPPLUS,NSE:CRAFTSMAN,NSE:DLF,NSE:ENGINERSIN,NSE:FLUOROCHEM,NSE:GLENMARK,NSE:GREAVESCOT,NSE:GROWW,NSE:HAL,NSE:HONASA,NSE:IGIL,NSE:INDGN,NSE:INOXINDIA,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:LTTS,NSE:MANKIND,NSE:MARICO,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NELCAST,NSE:NEULANDLAB,NSE:PARAGMILK,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:QPOWER,NSE:RKFORGE,NSE:RUBICON,NSE:SANSERA,NSE:SHAILY,NSE:UNOMINDA,NSE:URBANCO,NSE:VIJAYA,NSE:WOCKPHARMA
```

**2-3 MONTHS** (16)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AARTIPHARM,NSE:ACUTAAS,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:COFORGE,NSE:DIVISLAB,NSE:ETERNAL,NSE:GLAND,NSE:INDHOTEL,NSE:KPRMILL,NSE:LUMAXTECH,NSE:NAVINFLUOR,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:SAILIFE,NSE:SONACOMS
```

**3-6 MONTHS** (3)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ABDL,NSE:THELEELA,NSE:WELSPUNLIV
```

**6+ MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LAURUSLABS
```
---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
