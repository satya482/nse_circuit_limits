> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# Minervini Trend Template Scan - 2026-12-11
*Generated 2026-12-11 15:47 IST*

### Additions / Deletions vs previous run
| Additions | Deletions |
|-----------|-----------|
| [360ONE](https://in.tradingview.com/chart/?symbol=NSE:360ONE) | [AEGISVOPAK](https://in.tradingview.com/chart/?symbol=NSE:AEGISVOPAK) |
| [AARTIDRUGS](https://in.tradingview.com/chart/?symbol=NSE:AARTIDRUGS) | [AKUMS](https://in.tradingview.com/chart/?symbol=NSE:AKUMS) |
| [ABCAPITAL](https://in.tradingview.com/chart/?symbol=NSE:ABCAPITAL) | [APOLLO](https://in.tradingview.com/chart/?symbol=NSE:APOLLO) |
| [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL) | [BALRAMCHIN](https://in.tradingview.com/chart/?symbol=NSE:BALRAMCHIN) |
| [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN) | [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE) |
| [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA) | [JASH](https://in.tradingview.com/chart/?symbol=NSE:JASH) |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL) | [KOLTEPATIL](https://in.tradingview.com/chart/?symbol=NSE:KOLTEPATIL) |
| [CGCL](https://in.tradingview.com/chart/?symbol=NSE:CGCL) | [LALPATHLAB](https://in.tradingview.com/chart/?symbol=NSE:LALPATHLAB) |
| [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN) | [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST) |
| [FILATEX](https://in.tradingview.com/chart/?symbol=NSE:FILATEX) | [ROTO](https://in.tradingview.com/chart/?symbol=NSE:ROTO) |
| [GHCLTEXTIL](https://in.tradingview.com/chart/?symbol=NSE:GHCLTEXTIL) | [SHANTIGEAR](https://in.tradingview.com/chart/?symbol=NSE:SHANTIGEAR) |
| [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR) | [SIGMAADV](https://in.tradingview.com/chart/?symbol=NSE:SIGMAADV) |
| [HIKAL](https://in.tradingview.com/chart/?symbol=NSE:HIKAL) | [TANLA](https://in.tradingview.com/chart/?symbol=NSE:TANLA) |
| [LOTUSDEV](https://in.tradingview.com/chart/?symbol=NSE:LOTUSDEV) | [TFCILTD](https://in.tradingview.com/chart/?symbol=NSE:TFCILTD) |
| [LUMAXTECH](https://in.tradingview.com/chart/?symbol=NSE:LUMAXTECH) | [VSSL](https://in.tradingview.com/chart/?symbol=NSE:VSSL) |
| [MANAKCOAT](https://in.tradingview.com/chart/?symbol=NSE:MANAKCOAT) |  |
| [MOBIKWIK](https://in.tradingview.com/chart/?symbol=NSE:MOBIKWIK) |  |
| [NAUKRI](https://in.tradingview.com/chart/?symbol=NSE:NAUKRI) |  |
| [ONEPOINT](https://in.tradingview.com/chart/?symbol=NSE:ONEPOINT) |  |
| [PRIVISCL](https://in.tradingview.com/chart/?symbol=NSE:PRIVISCL) |  |
| [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON) |  |
| [SHYAMMETL](https://in.tradingview.com/chart/?symbol=NSE:SHYAMMETL) |  |
| [SOLARA](https://in.tradingview.com/chart/?symbol=NSE:SOLARA) |  |
| [TVSMOTOR](https://in.tradingview.com/chart/?symbol=NSE:TVSMOTOR) |  |
| [VIJAYA](https://in.tradingview.com/chart/?symbol=NSE:VIJAYA) |  |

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

**Qualifying: 128**

### Trend Template Qualifiers

**TradingView watchlist** *(sectioned by trend age — paste into TV import)*
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###<2 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:360ONE,NSE:63MOONS,NSE:AEGISLOG,NSE:AETHER,NSE:ANGELONE,NSE:ARFIN,NSE:ASTRAMICRO,NSE:AVALON,NSE:AZAD,NSE:BANCOINDIA,NSE:BBOX,NSE:BHEL,NSE:CENTUM,NSE:CGCL,NSE:CPPLUS,NSE:CYIENT,NSE:DELTACORP,NSE:DIACABS,NSE:GESHIP,NSE:GMMPFAUDLR,NSE:GRAPHITE,NSE:HAL,NSE:HIKAL,NSE:ITCHOTELS,NSE:LOTUSDEV,NSE:MARICO,NSE:MARINE,NSE:MOBIKWIK,NSE:MOTHERSON,NSE:NAUKRI,NSE:NEULANDLAB,NSE:NYKAA,NSE:ONEPOINT,NSE:PARAS,NSE:PERSISTENT,NSE:PNB,NSE:PRESTIGE,NSE:PRIVISCL,NSE:PWL,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:ROSSTECH,NSE:SHAILY,NSE:SOLARA,NSE:SOLARINDS,NSE:SOUTHBANK,NSE:SYRMA,NSE:TVSMOTOR,NSE:ZYDUSLIFE,###2-4 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:BAJAJHLDNG,NSE:BEML,NSE:COHANCE,NSE:CRAFTSMAN,NSE:FILATEX,NSE:GREAVESCOT,NSE:GROWW,NSE:HINDOILEXP,NSE:IGIL,NSE:INDIGO,NSE:INOXINDIA,NSE:LTTS,NSE:PARAGMILK,NSE:PETRONET,NSE:POONAWALLA,NSE:QPOWER,NSE:UNIMECH,NSE:UNOMINDA,NSE:VIJAYA,NSE:WOCKPHARMA,###1-2 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AARTIDRUGS,NSE:AARTIPHARM,NSE:ABCAPITAL,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:ARIS,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BOSCHLTD,NSE:COFORGE,NSE:DIVISLAB,NSE:DLF,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GAIL,NSE:GHCLTEXTIL,NSE:GLAND,NSE:GLENMARK,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INDHOTEL,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:LUMAXTECH,NSE:MAHABANK,NSE:MANAKCOAT,NSE:MANKIND,NSE:MCX,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:NEOGEN,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:RADICO,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA,NSE:URBANCO,###2-3 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ABDL,NSE:CUPID,NSE:GCSL,NSE:PVRINOX,NSE:SHYAMMETL,###3-6 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:RATNAVEER,NSE:RAYMOND,NSE:SBC,NSE:SHREEJISPG,NSE:THELEELA,NSE:WELSPUNLIV,###6+ MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:LAURUSLABS
```

| Symbol | Close | %off 52wk-high | %above 52wk-low | Age | SMA stack | RS gate | Day chg% |
|--------|------:|----------------:|------------------:|----:|:---------:|:-------:|--------:|
| [TVSMOTOR](https://in.tradingview.com/chart/?symbol=NSE:TVSMOTOR)<br><sub>✓ SAFE . →380Cr · 431Cr . ↑CMF30d</sub> | 4483.00 | -2.8% | +36.5% | 0d | SMA-OK | RS-OK | +3.65% |
| [MOBIKWIK](https://in.tradingview.com/chart/?symbol=NSE:MOBIKWIK)<br><sub>✓ SAFE . ↗47Cr · 302Cr . ↓CMF26d</sub> | 226.20 | -11.7% | +45.9% | 0d | SMA-OK | RS-OK | +5.85% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>✓ SAFE . →166Cr · 190Cr . ↑CMF2d</sub> | 1254.90 | 0.0% | +45.8% | 0d | SMA-OK | RS-OK | +0.07% |
| [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON)<br><sub>✓ SAFE . ↗345Cr · 175Cr . ↓CMF1d</sub> | 169.25 | -2.1% | +61.1% | 0d | SMA-OK | RS-OK | +2.58% |
| [CGCL](https://in.tradingview.com/chart/?symbol=NSE:CGCL)<br><sub>✓ SAFE . →150Cr · 148Cr . ↓CMF30d</sub> | 245.69 | -12.2% | +61.7% | 0d | SMA-OK | RS-OK | +2.80% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>✓ SAFE . ↗228Cr · 147Cr . ↑CMF30d</sub> | 375.00 | -1.5% | +59.8% | 0d | SMA-OK | RS-OK | +1.08% |
| [NAUKRI](https://in.tradingview.com/chart/?symbol=NSE:NAUKRI)<br><sub>✓ SAFE . ↗174Cr · 69Cr . ↓CMF0d</sub> | 1274.80 | -8.2% | +37.7% | 0d | SMA-OK | RS-OK | -0.13% |
| [SOUTHBANK](https://in.tradingview.com/chart/?symbol=NSE:SOUTHBANK)<br><sub>✓ SAFE . →86Cr · 41Cr . ↓CMF10d</sub> | 56.70 | -8.3% | +68.8% | 0d | SMA-OK | RS-OK | -0.16% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>✓ SAFE . ↗111Cr · 33Cr . ↓CMF30d</sub> | 4334.90 | -11.9% | +107.2% | 0d | SMA-OK | RS-OK | -0.46% |
| [63MOONS](https://in.tradingview.com/chart/?symbol=NSE:63MOONS)<br><sub>✓ SAFE . ↗95Cr · 29Cr . ↑CMF2d</sub> | 967.55 | -4.0% | +105.7% | 0d | SMA-OK | RS-OK | -1.77% |
| [AVALON](https://in.tradingview.com/chart/?symbol=NSE:AVALON)<br><sub>✓ SAFE . ↘68Cr · 27Cr . ↑CMF4d</sub> | 2129.50 | -16.1% | +168.2% | 0d | SMA-OK | RS-OK | -1.05% |
| [SOLARA](https://in.tradingview.com/chart/?symbol=NSE:SOLARA)<br><sub>✓ SAFE . →12Cr · 23Cr . ↓CMF1d</sub> | 674.70 | -10.4% | +58.5% | 0d | SMA-OK | RS-OK | +3.94% |
| [ROLEXRINGS](https://in.tradingview.com/chart/?symbol=NSE:ROLEXRINGS)<br><sub>✓ SAFE . ↗48Cr · 22Cr . ↓CMF5d</sub> | 199.87 | -8.4% | +83.1% | 0d | SMA-OK | RS-OK | +0.69% |
| [360ONE](https://in.tradingview.com/chart/?symbol=NSE:360ONE)<br><sub>⚠ CAUTION . →97Cr · 95Cr . ↑CMF18d</sub> | 1264.20 | -1.2% | +36.0% | 1d | SMA-OK | RS-OK | -0.26% |
| [LOTUSDEV](https://in.tradingview.com/chart/?symbol=NSE:LOTUSDEV)<br><sub>✓ SAFE . ↗35Cr · 32Cr . ↑CMF1d</sub> | 234.37 | -5.5% | +127.9% | 1d | SMA-OK | RS-OK | +1.15% |
| [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA)<br><sub>✓ SAFE . ↗186Cr · 1738Cr . ↑CMF0d</sub> | 784.00 | 0.0% | +55.4% | 2d | SMA-OK | RS-OK | +12.97% |
| [AZAD](https://in.tradingview.com/chart/?symbol=NSE:AZAD)<br><sub>✓ SAFE . ↘161Cr · 84Cr . ↑CMF0d</sub> | 2705.00 | -11.7% | +98.0% | 4d | SMA-OK | RS-OK | -0.42% |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL)<br><sub>✓ SAFE . →329Cr · 401Cr . ↑CMF19d</sub> | 433.75 | -6.5% | +78.9% | 5d | SMA-OK | RS-OK | +1.02% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>✓ SAFE . ↗222Cr · 298Cr . ↑CMF19d</sub> | 416.30 | -2.7% | +44.2% | 5d | SMA-OK | RS-OK | +1.13% |
| [PERSISTENT](https://in.tradingview.com/chart/?symbol=NSE:PERSISTENT)<br><sub>✓ SAFE . ↘285Cr · 219Cr . ↑CMF30d</sub> | 6369.00 | -3.0% | +48.2% | 5d | SMA-OK | RS-OK | +1.10% |
| [BBOX](https://in.tradingview.com/chart/?symbol=NSE:BBOX)<br><sub>✓ SAFE . ↗351Cr · 206Cr . ↑CMF4d</sub> | 1078.75 | -4.0% | +141.3% | 5d | SMA-OK | RS-OK | -4.03% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>✓ SAFE . ↗127Cr · 140Cr . ↓CMF9d</sub> | 418.00 | 0.0% | +254.4% | 5d | SMA-OK | RS-OK | +3.70% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>✓ SAFE . →233Cr · 131Cr . ↓CMF0d</sub> | 19960.00 | -11.1% | +69.6% | 5d | SMA-OK | RS-OK | -0.60% |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA)<br><sub>✓ SAFE . →212Cr · 120Cr . ↑CMF8d</sub> | 1639.90 | -8.0% | +156.2% | 5d | SMA-OK | RS-OK | -0.02% |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL)<br><sub>✓ SAFE . ↘155Cr · 70Cr . ↑CMF2d</sub> | 145.97 | -5.2% | +83.5% | 5d | SMA-OK | RS-OK | -0.63% |
| [ITCHOTELS](https://in.tradingview.com/chart/?symbol=NSE:ITCHOTELS)<br><sub>✓ SAFE . ↗357Cr · 65Cr . ↓CMF30d</sub> | 202.92 | -1.5% | +47.2% | 5d | SMA-OK | RS-OK | +0.01% |
| [DELTACORP](https://in.tradingview.com/chart/?symbol=NSE:DELTACORP)<br><sub>✓ SAFE . ↗156Cr · 32Cr . ↑CMF9d</sub> | 79.30 | -7.4% | +60.7% | 5d | SMA-OK | RS-OK | -0.38% |
| [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR)<br><sub>✓ SAFE . ↗90Cr · 31Cr . ↑CMF8d</sub> | 1520.00 | -0.7% | +105.9% | 5d | SMA-OK | RS-OK | +3.11% |
| [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN)<br><sub>✓ SAFE . ↗31Cr · 28Cr . ↑CMF15d . DEL32%(T-1)</sub> | 119.90 | 0.0% | +97.3% | 5d | SMA-OK | RS-OK | +2.00% |
| [PRIVISCL](https://in.tradingview.com/chart/?symbol=NSE:PRIVISCL)<br><sub>✓ SAFE . →48Cr · 23Cr . ↑CMF10d</sub> | 3883.30 | -0.1% | +48.4% | 5d | SMA-OK | RS-OK | +0.21% |
| [PNB](https://in.tradingview.com/chart/?symbol=NSE:PNB)<br><sub>✓ SAFE . ↘442Cr · 354Cr . ↑CMF30d</sub> | 150.95 | -2.8% | +56.1% | 6d | SMA-OK | RS-OK | -0.13% |
| [ANGELONE](https://in.tradingview.com/chart/?symbol=NSE:ANGELONE)<br><sub>✓ SAFE . ↘371Cr · 281Cr . ↓CMF17d</sub> | 387.25 | -1.6% | +81.7% | 7d | SMA-OK | RS-OK | +0.32% |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT)<br><sub>✓ SAFE . ↗182Cr · 50Cr . ↑CMF8d</sub> | 1436.20 | -1.5% | +90.8% | 7d | SMA-OK | RS-OK | +1.96% |
| [AEGISLOG](https://in.tradingview.com/chart/?symbol=NSE:AEGISLOG)<br><sub>✓ SAFE . ↗120Cr · 48Cr . ↑CMF30d</sub> | 1400.60 | -5.9% | +138.2% | 8d | SMA-OK | RS-OK | +0.40% |
| [MARINE](https://in.tradingview.com/chart/?symbol=NSE:MARINE)<br><sub>↗53Cr · 40Cr . ↑CMF5d</sub> | 463.00 | -3.3% | +205.2% | 8d | SMA-OK | RS-OK | +0.24% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>✓ SAFE . ↗217Cr · 181Cr . ↑CMF30d</sub> | 951.25 | 0.0% | +32.0% | 9d | SMA-OK | RS-OK | +2.10% |
| [HIKAL](https://in.tradingview.com/chart/?symbol=NSE:HIKAL)<br><sub>✓ SAFE . ↗102Cr · 942Cr . ↑CMF0d</sub> | 254.15 | 0.0% | +72.8% | 10d | SMA-OK | RS-OK | +10.02% |
| [HAL](https://in.tradingview.com/chart/?symbol=NSE:HAL)<br><sub>✓ SAFE . ↗723Cr · 307Cr . ↑CMF30d</sub> | 5485.00 | -0.1% | +57.3% | 10d | SMA-OK | RS-OK | +0.13% |
| [PARAS](https://in.tradingview.com/chart/?symbol=NSE:PARAS)<br><sub>✓ SAFE . ↗628Cr · 199Cr . ↓CMF5d</sub> | 1532.20 | -0.1% | +162.1% | 10d | SMA-OK | RS-OK | +0.87% |
| [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE)<br><sub>✓ SAFE . ↘116Cr · 90Cr . ↑CMF30d</sub> | 1754.00 | -7.3% | +55.7% | 10d | SMA-OK | RS-OK | +0.61% |
| [NEULANDLAB](https://in.tradingview.com/chart/?symbol=NSE:NEULANDLAB)<br><sub>✓ SAFE . →93Cr · 85Cr . ↑CMF30d</sub> | 21870.00 | -8.9% | +89.3% | 10d | SMA-OK | RS-OK | +2.20% |
| [GESHIP](https://in.tradingview.com/chart/?symbol=NSE:GESHIP)<br><sub>✓ SAFE . ↗115Cr · 74Cr . ↑CMF5d</sub> | 1586.00 | -8.0% | +48.0% | 10d | SMA-OK | RS-OK | -2.39% |
| [ONEPOINT](https://in.tradingview.com/chart/?symbol=NSE:ONEPOINT)<br><sub>✓ SAFE . →29Cr · 54Cr . ↑CMF2d</sub> | 91.50 | 0.0% | +121.1% | 10d | SMA-OK | RS-OK | +5.17% |
| [GRAPHITE](https://in.tradingview.com/chart/?symbol=NSE:GRAPHITE)<br><sub>✓ SAFE . ↗64Cr · 52Cr . ↓CMF0d</sub> | 811.55 | -4.7% | +54.2% | 10d | SMA-OK | RS-OK | -0.91% |
| [CPPLUS](https://in.tradingview.com/chart/?symbol=NSE:CPPLUS)<br><sub>✓ SAFE . ↗83Cr · 51Cr . ↑CMF3d</sub> | 4280.00 | -5.6% | +212.2% | 10d | SMA-OK | RS-OK | -2.86% |
| [ASTRAMICRO](https://in.tradingview.com/chart/?symbol=NSE:ASTRAMICRO)<br><sub>✓ SAFE . ↗83Cr · 47Cr . ↓CMF1d</sub> | 1794.00 | -3.6% | +109.7% | 10d | SMA-OK | RS-OK | +0.28% |
| [AETHER](https://in.tradingview.com/chart/?symbol=NSE:AETHER)<br><sub>✓ SAFE . ↗86Cr · 46Cr . ↑CMF16d</sub> | 1918.00 | -2.8% | +135.1% | 10d | SMA-OK | RS-OK | -0.62% |
| [ROSSTECH](https://in.tradingview.com/chart/?symbol=NSE:ROSSTECH)<br><sub>✓ SAFE . ↗32Cr · 39Cr . ↑CMF16d</sub> | 1635.20 | -4.9% | +185.0% | 10d | SMA-OK | RS-OK | -2.08% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>✓ SAFE . ↘37Cr · 27Cr . ↑CMF11d</sub> | 3530.00 | -1.1% | +93.8% | 10d | SMA-OK | RS-OK | -1.12% |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER)<br><sub>✓ SAFE . →54Cr · 31Cr . ↑CMF6d</sub> | 1711.00 | -2.1% | +187.5% | 11d | SMA-OK | RS-OK | +2.21% |
| [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH)<br><sub>✓ SAFE . →29Cr · 23Cr . ↓CMF1d</sub> | 1898.10 | -4.2% | +168.7% | 12d | SMA-OK | RS-OK | +1.23% |
| [WOCKPHARMA](https://in.tradingview.com/chart/?symbol=NSE:WOCKPHARMA)<br><sub>✓ SAFE . ↗354Cr · 136Cr . ↑CMF24d</sub> | 2331.80 | -6.4% | +111.9% | 14d | SMA-OK | RS-OK | -1.61% |
| [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG)<br><sub>⚠ CAUTION . ↗118Cr · 64Cr . ↑CMF0d</sub> | 12227.00 | -3.3% | +39.8% | 14d | SMA-OK | RS-OK | +3.40% |
| [VIJAYA](https://in.tradingview.com/chart/?symbol=NSE:VIJAYA)<br><sub>✓ SAFE . ↘18Cr · 59Cr . ↑CMF30d . DEL55%(T-1)</sub> | 1615.00 | -1.6% | +87.5% | 14d | SMA-OK | RS-OK | +2.16% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>✓ SAFE . ↗200Cr · 40Cr . ↑CMF6d</sub> | 574.00 | 0.0% | +105.1% | 14d | SMA-OK | RS-OK | +1.02% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>✓ SAFE . ↘60Cr · 25Cr . ↑CMF16d</sub> | 2336.80 | -1.7% | +117.7% | 14d | SMA-OK | RS-OK | +1.16% |
| [GROWW](https://in.tradingview.com/chart/?symbol=NSE:GROWW)<br><sub>✓ SAFE . →784Cr · 451Cr . ↓CMF4d</sub> | 236.00 | -2.1% | +65.1% | 16d | SMA-OK | RS-OK | +0.73% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>✓ SAFE . →131Cr · 99Cr . ↑CMF28d</sub> | 1436.10 | -0.3% | +41.7% | 17d | SMA-OK | RS-OK | +1.37% |
| [PETRONET](https://in.tradingview.com/chart/?symbol=NSE:PETRONET)<br><sub>✓ SAFE . →120Cr · 87Cr . ↑CMF30d</sub> | 344.60 | -0.5% | +44.8% | 17d | SMA-OK | RS-OK | -0.12% |
| [POONAWALLA](https://in.tradingview.com/chart/?symbol=NSE:POONAWALLA)<br><sub>✓ SAFE . ↘76Cr · 35Cr . ↑CMF29d</sub> | 507.00 | -2.6% | +37.6% | 17d | SMA-OK | RS-OK | +0.89% |
| [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS)<br><sub>✓ SAFE . ↗63Cr · 34Cr . ↑CMF8d</sub> | 4450.10 | -5.2% | +46.0% | 17d | SMA-OK | RS-OK | -1.60% |
| [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL)<br><sub>✓ SAFE . ↗117Cr · 83Cr . ↑CMF2d</sub> | 474.00 | -5.2% | +62.9% | 18d | SMA-OK | RS-OK | +2.31% |
| [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN)<br><sub>✓ SAFE . →68Cr · 283Cr . ↑CMF30d</sub> | 13599.00 | 0.0% | +107.7% | 19d | SMA-OK | RS-OK | +6.90% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>✓ SAFE . ↘163Cr · 140Cr . ↑CMF29d . DEL39%(T-1)</sub> | 341.45 | -4.0% | +183.1% | 19d | SMA-OK | RS-OK | -1.11% |
| [BEML](https://in.tradingview.com/chart/?symbol=NSE:BEML)<br><sub>✓ SAFE . →291Cr · 94Cr . ↑CMF10d</sub> | 2350.00 | -4.5% | +71.6% | 19d | SMA-OK | RS-OK | -2.16% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>✓ SAFE . ↗132Cr · 52Cr . ↑CMF1d</sub> | 376.00 | 0.0% | +109.1% | 19d | SMA-OK | RS-OK | +0.27% |
| [FILATEX](https://in.tradingview.com/chart/?symbol=NSE:FILATEX)<br><sub>✓ SAFE . ↘39Cr · 45Cr . ↓CMF17d</sub> | 116.50 | -2.1% | +215.7% | 19d | SMA-OK | RS-OK | +0.66% |
| [HINDOILEXP](https://in.tradingview.com/chart/?symbol=NSE:HINDOILEXP)<br><sub>✓ SAFE . ↘18Cr · 26Cr . ↑CMF21d</sub> | 221.80 | -7.6% | +87.4% | 19d | SMA-OK | RS-OK | -7.58% |
| [INDIGO](https://in.tradingview.com/chart/?symbol=NSE:INDIGO)<br><sub>✓ SAFE . →415Cr · 714Cr . ↓CMF1d</sub> | 5802.00 | 0.0% | +47.1% | 21d | SMA-OK | RS-OK | +2.69% |
| [URBANCO](https://in.tradingview.com/chart/?symbol=NSE:URBANCO)<br><sub>✓ SAFE . →282Cr · 161Cr . ↑CMF20d</sub> | 189.50 | -4.0% | +83.9% | 22d | SMA-OK | RS-OK | +1.27% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>✓ SAFE . →33Cr · 31Cr . ↓CMF10d</sub> | 1030.00 | -2.6% | +59.3% | 23d | SMA-OK | RS-OK | +1.60% |
| [MANAKCOAT](https://in.tradingview.com/chart/?symbol=NSE:MANAKCOAT)<br><sub>✓ SAFE . →34Cr · 23Cr . ↓CMF14d</sub> | 172.30 | -2.4% | +78.1% | 23d | SMA-OK | RS-OK | +1.05% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>✓ SAFE . ↘792Cr · 1109Cr . ↑CMF24d</sub> | 690.20 | -2.9% | +108.6% | 24d | SMA-OK | RS-OK | -2.90% |
| [SHALPAINTS](https://in.tradingview.com/chart/?symbol=NSE:SHALPAINTS)<br><sub>✓ SAFE . ↗203Cr · 247Cr . ↓CMF13d</sub> | 134.81 | 0.0% | +273.6% | 24d | SMA-OK | RS-OK | +1.14% |
| [DLF](https://in.tradingview.com/chart/?symbol=NSE:DLF)<br><sub>✓ SAFE . ↘186Cr · 202Cr . ↑CMF27d</sub> | 799.00 | -1.4% | +58.5% | 24d | SMA-OK | RS-OK | +1.65% |
| [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA)<br><sub>✓ SAFE . ↘121Cr · 161Cr . ↑CMF22d</sub> | 616.20 | 0.0% | +159.8% | 24d | SMA-OK | RS-OK | +5.80% |
| [MOTILALOFS](https://in.tradingview.com/chart/?symbol=NSE:MOTILALOFS)<br><sub>✓ SAFE . →170Cr · 156Cr . ↑CMF25d</sub> | 1288.40 | 0.0% | +105.1% | 24d | SMA-OK | RS-OK | +0.65% |
| [RADICO](https://in.tradingview.com/chart/?symbol=NSE:RADICO)<br><sub>✓ SAFE . ↗185Cr · 113Cr . ↑CMF28d</sub> | 4640.00 | -3.5% | +82.6% | 24d | SMA-OK | RS-OK | -0.64% |
| [NEOGEN](https://in.tradingview.com/chart/?symbol=NSE:NEOGEN)<br><sub>✓ SAFE . ↘34Cr · 69Cr . ↑CMF20d</sub> | 2875.00 | -5.4% | +193.4% | 24d | SMA-OK | RS-OK | -5.43% |
| [JYOTICNC](https://in.tradingview.com/chart/?symbol=NSE:JYOTICNC)<br><sub>✓ SAFE . ↗92Cr · 64Cr . ↑CMF27d</sub> | 1191.00 | 0.0% | +103.4% | 24d | SMA-OK | RS-OK | +2.28% |
| [RKFORGE](https://in.tradingview.com/chart/?symbol=NSE:RKFORGE)<br><sub>✓ SAFE . →60Cr · 61Cr . ↓CMF1d</sub> | 837.95 | 0.0% | +81.1% | 24d | SMA-OK | RS-OK | +1.57% |
| [ENGINERSIN](https://in.tradingview.com/chart/?symbol=NSE:ENGINERSIN)<br><sub>✓ SAFE . ↗124Cr · 52Cr . ↓CMF8d</sub> | 307.80 | -3.2% | +87.0% | 24d | SMA-OK | RS-OK | -0.84% |
| [GHCLTEXTIL](https://in.tradingview.com/chart/?symbol=NSE:GHCLTEXTIL)<br><sub>✓ SAFE . ↘14Cr · 26Cr . ↑CMF1d</sub> | 160.00 | 0.0% | +144.1% | 24d | SMA-OK | RS-OK | +1.75% |
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE)<br><sub>✓ SAFE . ↘36Cr · 24Cr . ↑CMF11d</sub> | 1328.00 | -2.1% | +77.3% | 24d | SMA-OK | RS-OK | -0.60% |
| [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON)<br><sub>✓ SAFE . →35Cr · 23Cr . ↑CMF30d</sub> | 1981.90 | -0.5% | +222.2% | 24d | SMA-OK | RS-OK | -0.51% |
| [MAHABANK](https://in.tradingview.com/chart/?symbol=NSE:MAHABANK)<br><sub>✓ SAFE . →283Cr · 197Cr . ↑CMF30d</sub> | 107.14 | 0.0% | +90.6% | 26d | SMA-OK | RS-OK | +1.80% |
| [ABCAPITAL](https://in.tradingview.com/chart/?symbol=NSE:ABCAPITAL)<br><sub>✓ SAFE . →135Cr · 96Cr . ↑CMF25d</sub> | 414.00 | -3.1% | +41.7% | 26d | SMA-OK | RS-OK | +1.23% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>✓ SAFE . ↘63Cr · 32Cr . ↑CMF20d</sub> | 525.95 | -5.2% | +105.2% | 26d | SMA-OK | RS-OK | -2.28% |
| [MANKIND](https://in.tradingview.com/chart/?symbol=NSE:MANKIND)<br><sub>✓ SAFE . ↗126Cr · 153Cr . ↑CMF11d</sub> | 2750.00 | -0.7% | +42.7% | 27d | SMA-OK | RS-OK | +0.59% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>✓ SAFE . ↗127Cr · 110Cr . ↑CMF30d</sub> | 5662.00 | 0.0% | +90.6% | 27d | SMA-OK | RS-OK | +2.24% |
| [ANTHEM](https://in.tradingview.com/chart/?symbol=NSE:ANTHEM)<br><sub>✓ SAFE . ↗180Cr · 52Cr . ↓CMF3d</sub> | 1024.80 | -7.1% | +74.3% | 27d | SMA-OK | RS-OK | -0.29% |
| [MCX](https://in.tradingview.com/chart/?symbol=NSE:MCX)<br><sub>✓ SAFE . ↘849Cr · 658Cr . ↑CMF30d</sub> | 4103.50 | -0.5% | +108.0% | 28d | SMA-OK | RS-OK | +0.39% |
| [GAIL](https://in.tradingview.com/chart/?symbol=NSE:GAIL)<br><sub>✓ SAFE . ↗299Cr · 280Cr . ↑CMF27d</sub> | 200.90 | -0.2% | +48.4% | 29d | SMA-OK | RS-OK | -0.24% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>✓ SAFE . ↗233Cr · 244Cr . ↑CMF29d</sub> | 3024.90 | -1.0% | +57.5% | 29d | SMA-OK | RS-OK | +1.51% |
| [SANSERA](https://in.tradingview.com/chart/?symbol=NSE:SANSERA)<br><sub>✓ SAFE . ↗112Cr · 97Cr . ↑CMF22d</sub> | 5415.30 | -0.1% | +232.3% | 29d | SMA-OK | RS-OK | +0.56% |
| [AARTIDRUGS](https://in.tradingview.com/chart/?symbol=NSE:AARTIDRUGS)<br><sub>✓ SAFE . ↗42Cr · 76Cr . ↓CMF2d</sub> | 547.00 | 0.0% | +71.1% | 29d | SMA-OK | RS-OK | +2.24% |
| [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL)<br><sub>✓ SAFE . ↗115Cr · 36Cr . ↑CMF30d</sub> | 686.00 | -1.6% | +205.6% | 29d | SMA-OK | RS-OK | +1.33% |
| [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN)<br><sub>✓ SAFE . →46Cr · 31Cr . ↓CMF0d</sub> | 695.00 | -1.8% | +64.1% | 29d | SMA-OK | RS-OK | +0.72% |
| [SAILIFE](https://in.tradingview.com/chart/?symbol=NSE:SAILIFE)<br><sub>✓ SAFE . →180Cr · 274Cr . ↑CMF27d</sub> | 2022.20 | -0.5% | +154.4% | 30d | SMA-OK | RS-OK | -0.48% |
| [NAVINFLUOR](https://in.tradingview.com/chart/?symbol=NSE:NAVINFLUOR)<br><sub>✓ SAFE . →228Cr · 260Cr . ↑CMF30d</sub> | 11440.00 | -1.3% | +105.6% | 30d | SMA-OK | RS-OK | -0.09% |
| [AUROPHARMA](https://in.tradingview.com/chart/?symbol=NSE:AUROPHARMA)<br><sub>✓ SAFE . →246Cr · 182Cr . ↑CMF30d</sub> | 1910.00 | 0.0% | +70.3% | 30d | SMA-OK | RS-OK | +2.37% |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL)<br><sub>✓ SAFE . ↘46Cr · 46Cr . ↓CMF11d</sub> | 1244.80 | -0.5% | +53.5% | 30d | SMA-OK | RS-OK | -0.50% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>✓ SAFE . →175Cr · 66Cr . ↓CMF2d</sub> | 2295.80 | -1.5% | +55.4% | 31d | SMA-OK | RS-OK | +1.58% |
| [BOSCHLTD](https://in.tradingview.com/chart/?symbol=NSE:BOSCHLTD)<br><sub>✓ SAFE . ↗401Cr · 266Cr . ↑CMF30d</sub> | 56855.00 | 0.0% | +97.8% | 32d | SMA-OK | RS-OK | +0.27% |
| [PPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:PPLPHARMA)<br><sub>✓ SAFE . →144Cr · 84Cr . ↑CMF30d</sub> | 261.10 | 0.0% | +95.9% | 32d | SMA-OK | RS-OK | +1.86% |
| [LUMAXTECH](https://in.tradingview.com/chart/?symbol=NSE:LUMAXTECH)<br><sub>✓ SAFE . →29Cr · 34Cr . ↓CMF1d</sub> | 2403.00 | -3.9% | +86.7% | 32d | SMA-OK | RS-OK | +2.48% |
| [DIVISLAB](https://in.tradingview.com/chart/?symbol=NSE:DIVISLAB)<br><sub>✓ SAFE . →791Cr · 483Cr . ↑CMF30d</sub> | 12709.00 | -1.0% | +118.3% | 33d | SMA-OK | RS-OK | +0.05% |
| [SONACOMS](https://in.tradingview.com/chart/?symbol=NSE:SONACOMS)<br><sub>✓ SAFE . →183Cr · 138Cr . ↑CMF30d</sub> | 984.00 | 0.0% | +121.4% | 33d | SMA-OK | RS-OK | +1.23% |
| [GLAND](https://in.tradingview.com/chart/?symbol=NSE:GLAND)<br><sub>⚠ CAUTION . →84Cr · 116Cr . ↓CMF0d</sub> | 3328.00 | -5.1% | +108.4% | 33d | SMA-OK | RS-OK | -1.19% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>✓ SAFE . ↗86Cr · 79Cr . ↓CMF0d</sub> | 1185.30 | 0.0% | +100.2% | 33d | SMA-OK | RS-OK | +1.74% |
| [ARIS](https://in.tradingview.com/chart/?symbol=NSE:ARIS)<br><sub>✓ SAFE . ↘38Cr · 28Cr . ↑CMF30d</sub> | 204.20 | -1.3% | +142.6% | 33d | SMA-OK | RS-OK | -1.26% |
| [ETERNAL](https://in.tradingview.com/chart/?symbol=NSE:ETERNAL)<br><sub>⚠ CAUTION . →999Cr · 790Cr . ↑CMF30d</sub> | 407.20 | 0.0% | +88.8% | 34d | SMA-OK | RS-OK | +0.23% |
| [ATHERENERG](https://in.tradingview.com/chart/?symbol=NSE:ATHERENERG)<br><sub>✓ SAFE . ↘297Cr · 228Cr . ↓CMF0d</sub> | 2019.00 | -0.5% | +235.7% | 34d | SMA-OK | RS-OK | -0.45% |
| [ACUTAAS](https://in.tradingview.com/chart/?symbol=NSE:ACUTAAS)<br><sub>✓ SAFE . →183Cr · 136Cr . ↑CMF8d</sub> | 4260.00 | -1.9% | +165.8% | 34d | SMA-OK | RS-OK | -0.35% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>✓ SAFE . ↗1292Cr · 462Cr . ↑CMF30d</sub> | 2255.60 | -0.0% | +110.0% | 36d | SMA-OK | RS-OK | +1.10% |
| [INDHOTEL](https://in.tradingview.com/chart/?symbol=NSE:INDHOTEL)<br><sub>✓ SAFE . →295Cr · 240Cr . ↑CMF30d</sub> | 921.00 | 0.0% | +61.3% | 36d | SMA-OK | RS-OK | +1.85% |
| [SHYAMMETL](https://in.tradingview.com/chart/?symbol=NSE:SHYAMMETL)<br><sub>✓ SAFE . →38Cr · 31Cr . ↓CMF4d</sub> | 1357.00 | -2.4% | +78.2% | 47d | SMA-OK | RS-OK | -0.58% |
| [PVRINOX](https://in.tradingview.com/chart/?symbol=NSE:PVRINOX)<br><sub>✓ SAFE . →105Cr · 57Cr . ↓CMF8d</sub> | 1640.20 | -4.3% | +78.6% | 50d | SMA-OK | RS-OK | -1.84% |
| [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL)<br><sub>✓ SAFE . ↘56Cr · 26Cr . ↑CMF16d</sub> | 820.10 | -8.7% | +113.5% | 51d | SMA-OK | RS-OK | -1.11% |
| [CUPID](https://in.tradingview.com/chart/?symbol=NSE:CUPID)<br><sub>✓ SAFE . ↗788Cr · 321Cr . ↑CMF20d</sub> | 465.65 | -1.0% | +537.9% | 55d | SMA-OK | RS-OK | -1.01% |
| [GCSL](https://in.tradingview.com/chart/?symbol=NSE:GCSL)<br><sub>✓ SAFE . →29Cr · 32Cr . ↑CMF5d</sub> | 893.10 | 0.0% | +217.1% | 63d | SMA-OK | RS-OK | +1.22% |
| [SHREEJISPG](https://in.tradingview.com/chart/?symbol=NSE:SHREEJISPG)<br><sub>✓ SAFE . →64Cr · 71Cr . ↓CMF6d</sub> | 922.00 | -0.8% | +201.0% | 70d | SMA-OK | RS-OK | +0.75% |
| [SBC](https://in.tradingview.com/chart/?symbol=NSE:SBC)<br><sub>✓ SAFE . →96Cr · 93Cr . ↓CMF29d</sub> | 75.65 | 0.0% | +179.2% | 71d | SMA-OK | RS-OK | +1.43% |
| [RAYMOND](https://in.tradingview.com/chart/?symbol=NSE:RAYMOND)<br><sub>✓ SAFE . ↗115Cr · 160Cr . ↑CMF18d</sub> | 1322.00 | -5.0% | +310.8% | 79d | SMA-OK | RS-OK | -1.92% |
| [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA)<br><sub>✓ SAFE . ↗45Cr · 35Cr . ↑CMF1d</sub> | 750.00 | 0.0% | +92.5% | 80d | SMA-OK | RS-OK | +2.74% |
| [WELSPUNLIV](https://in.tradingview.com/chart/?symbol=NSE:WELSPUNLIV)<br><sub>✓ SAFE . ↘87Cr · 49Cr . ↑CMF29d</sub> | 284.90 | -2.1% | +163.0% | 86d | SMA-OK | RS-OK | -1.93% |
| [RATNAVEER](https://in.tradingview.com/chart/?symbol=NSE:RATNAVEER)<br><sub>✓ SAFE . ↗218Cr · 34Cr . ↑CMF8d</sub> | 475.00 | -1.1% | +261.8% | 98d | SMA-OK | RS-OK | +0.00% |
| [LAURUSLABS](https://in.tradingview.com/chart/?symbol=NSE:LAURUSLABS)<br><sub>✓ SAFE . ↘607Cr · 355Cr . ↑CMF30d</sub> | 2723.50 | -0.7% | +192.8% | 149d | SMA-OK | RS-OK | -0.42% |

### By Trend Age

**<2 WEEKS** (49)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:360ONE,NSE:63MOONS,NSE:AEGISLOG,NSE:AETHER,NSE:ANGELONE,NSE:ARFIN,NSE:ASTRAMICRO,NSE:AVALON,NSE:AZAD,NSE:BANCOINDIA,NSE:BBOX,NSE:BHEL,NSE:CENTUM,NSE:CGCL,NSE:CPPLUS,NSE:CYIENT,NSE:DELTACORP,NSE:DIACABS,NSE:GESHIP,NSE:GMMPFAUDLR,NSE:GRAPHITE,NSE:HAL,NSE:HIKAL,NSE:ITCHOTELS,NSE:LOTUSDEV,NSE:MARICO,NSE:MARINE,NSE:MOBIKWIK,NSE:MOTHERSON,NSE:NAUKRI,NSE:NEULANDLAB,NSE:NYKAA,NSE:ONEPOINT,NSE:PARAS,NSE:PERSISTENT,NSE:PNB,NSE:PRESTIGE,NSE:PRIVISCL,NSE:PWL,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:ROSSTECH,NSE:SHAILY,NSE:SOLARA,NSE:SOLARINDS,NSE:SOUTHBANK,NSE:SYRMA,NSE:TVSMOTOR,NSE:ZYDUSLIFE
```

**2-4 WEEKS** (20)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:BAJAJHLDNG,NSE:BEML,NSE:COHANCE,NSE:CRAFTSMAN,NSE:FILATEX,NSE:GREAVESCOT,NSE:GROWW,NSE:HINDOILEXP,NSE:IGIL,NSE:INDIGO,NSE:INOXINDIA,NSE:LTTS,NSE:PARAGMILK,NSE:PETRONET,NSE:POONAWALLA,NSE:QPOWER,NSE:UNIMECH,NSE:UNOMINDA,NSE:VIJAYA,NSE:WOCKPHARMA
```

**1-2 MONTHS** (47)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AARTIDRUGS,NSE:AARTIPHARM,NSE:ABCAPITAL,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:ARIS,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BOSCHLTD,NSE:COFORGE,NSE:DIVISLAB,NSE:DLF,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GAIL,NSE:GHCLTEXTIL,NSE:GLAND,NSE:GLENMARK,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INDHOTEL,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:LUMAXTECH,NSE:MAHABANK,NSE:MANAKCOAT,NSE:MANKIND,NSE:MCX,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:NEOGEN,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:RADICO,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA,NSE:URBANCO
```

**2-3 MONTHS** (5)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ABDL,NSE:CUPID,NSE:GCSL,NSE:PVRINOX,NSE:SHYAMMETL
```

**3-6 MONTHS** (6)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:RATNAVEER,NSE:RAYMOND,NSE:SBC,NSE:SHREEJISPG,NSE:THELEELA,NSE:WELSPUNLIV
```

**6+ MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LAURUSLABS
```
---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
