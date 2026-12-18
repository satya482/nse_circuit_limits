> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# Minervini Trend Template Scan - 2026-12-18
*Generated 2026-12-18 15:48 IST*

### Additions / Deletions vs previous run
| Additions | Deletions |
|-----------|-----------|
| [AEROFLEX](https://in.tradingview.com/chart/?symbol=NSE:AEROFLEX) | [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN) |
| [ALIVUS](https://in.tradingview.com/chart/?symbol=NSE:ALIVUS) | [ARROWGREEN](https://in.tradingview.com/chart/?symbol=NSE:ARROWGREEN) |
| [APOLLOHOSP](https://in.tradingview.com/chart/?symbol=NSE:APOLLOHOSP) | [BECTORFOOD](https://in.tradingview.com/chart/?symbol=NSE:BECTORFOOD) |
| [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG) | [BLUESTONE](https://in.tradingview.com/chart/?symbol=NSE:BLUESTONE) |
| [BLISSGVS](https://in.tradingview.com/chart/?symbol=NSE:BLISSGVS) | [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN) |
| [CCAVENUE](https://in.tradingview.com/chart/?symbol=NSE:CCAVENUE) | [GALAPREC](https://in.tradingview.com/chart/?symbol=NSE:GALAPREC) |
| [CEMPRO](https://in.tradingview.com/chart/?symbol=NSE:CEMPRO) | [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL) |
| [GAIL](https://in.tradingview.com/chart/?symbol=NSE:GAIL) | [IPCALAB](https://in.tradingview.com/chart/?symbol=NSE:IPCALAB) |
| [JUBLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:JUBLPHARMA) | [LALPATHLAB](https://in.tradingview.com/chart/?symbol=NSE:LALPATHLAB) |
| [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS) | [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE) |
| [QUICKHEAL](https://in.tradingview.com/chart/?symbol=NSE:QUICKHEAL) | [SAMBHV](https://in.tradingview.com/chart/?symbol=NSE:SAMBHV) |
| [SBCL](https://in.tradingview.com/chart/?symbol=NSE:SBCL) | [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS) |
| [SUDARSCHEM](https://in.tradingview.com/chart/?symbol=NSE:SUDARSCHEM) | [SSWL](https://in.tradingview.com/chart/?symbol=NSE:SSWL) |
| [THOMASCOOK](https://in.tradingview.com/chart/?symbol=NSE:THOMASCOOK) | [SUDEEPPHRM](https://in.tradingview.com/chart/?symbol=NSE:SUDEEPPHRM) |
| [UNIONBANK](https://in.tradingview.com/chart/?symbol=NSE:UNIONBANK) |  |
| [YATHARTH](https://in.tradingview.com/chart/?symbol=NSE:YATHARTH) |  |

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

**Qualifying: 133**

### Trend Template Qualifiers

**TradingView watchlist** *(sectioned by trend age — paste into TV import)*
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###<2 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:360ONE,NSE:AEROFLEX,NSE:ALIVUS,NSE:APOLLOHOSP,NSE:AVALON,NSE:AZAD,NSE:BAJAJHCARE,NSE:BBOX,NSE:BHEL,NSE:BSE,NSE:CEMPRO,NSE:CENTUM,NSE:CGCL,NSE:DIACABS,NSE:EMCURE,NSE:GABRIEL,NSE:GMMPFAUDLR,NSE:GRAPHITE,NSE:HLEGLAS,NSE:ITCHOTELS,NSE:JUBLPHARMA,NSE:LENSKART,NSE:LGEINDIA,NSE:LODHA,NSE:MINDACORP,NSE:MOTHERSON,NSE:NAUKRI,NSE:NYKAA,NSE:PERSISTENT,NSE:PRIVISCL,NSE:PROTEAN,NSE:PTCIL,NSE:PWL,NSE:QUICKHEAL,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:SBCL,NSE:SETL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARA,NSE:STARHEALTH,NSE:SUDARSCHEM,NSE:SYRMA,NSE:TFCILTD,NSE:THOMASCOOK,NSE:TORNTPHARM,NSE:UNIONBANK,NSE:ZYDUSLIFE,###2-4 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AEGISLOG,NSE:AETHER,NSE:AKUMS,NSE:ANGELONE,NSE:ASTRAMICRO,NSE:BAJAJHLDNG,NSE:COHANCE,NSE:CPPLUS,NSE:CYIENT,NSE:GLAXO,NSE:GROWW,NSE:HAL,NSE:INOXINDIA,NSE:MARICO,NSE:NEULANDLAB,NSE:ONEPOINT,NSE:ORCHPHARMA,NSE:PARAS,NSE:PNB,NSE:QPOWER,NSE:SHAILY,NSE:UNIMECH,NSE:WOCKPHARMA,###1-2 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AARTIPHARM,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BEML,NSE:BOSCHLTD,NSE:COFORGE,NSE:DIVISLAB,NSE:DLF,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GAIL,NSE:GLAND,NSE:GLENMARK,NSE:GREAVESCOT,NSE:HONASA,NSE:IGIL,NSE:INDGN,NSE:INDHOTEL,NSE:INDIGO,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:LTTS,NSE:MANAKCOAT,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:PARAGMILK,NSE:PDSL,NSE:PETRONET,NSE:PHOENIXLTD,NSE:POONAWALLA,NSE:PPLPHARMA,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA,NSE:UNOMINDA,NSE:URBANCO,NSE:YATHARTH,###2-3 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:CCAVENUE,NSE:CUPID,NSE:PVRINOX,###3-6 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:BLISSGVS,NSE:GCSL,NSE:RATNAVEER,NSE:SBC,NSE:SHREEJISPG,NSE:THELEELA,NSE:WELSPUNLIV,###6+ MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:LAURUSLABS
```

| Symbol | Close | %off 52wk-high | %above 52wk-low | Age | SMA stack | RS gate | Day chg% |
|--------|------:|----------------:|------------------:|----:|:---------:|:-------:|--------:|
| [LENSKART](https://in.tradingview.com/chart/?symbol=NSE:LENSKART)<br><sub>✓ SAFE . ↘307Cr · 1000Cr . ↓CMF18d</sub> | 728.15 | -2.2% | +80.1% | 0d | SMA-OK | RS-OK | -0.39% |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL)<br><sub>✓ SAFE . ↗153Cr · 226Cr . ↑CMF6d</sub> | 26720.00 | -3.3% | +81.4% | 0d | SMA-OK | RS-OK | +4.95% |
| [PROTEAN](https://in.tradingview.com/chart/?symbol=NSE:PROTEAN)<br><sub>✓ SAFE . ↗54Cr · 190Cr . ↓CMF11d</sub> | 736.20 | -6.7% | +64.9% | 0d | SMA-OK | RS-OK | +9.88% |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE)<br><sub>✓ SAFE . ↘58Cr · 186Cr . ↓CMF12d</sub> | 2324.80 | -1.6% | +70.4% | 0d | SMA-OK | RS-OK | +4.49% |
| [LODHA](https://in.tradingview.com/chart/?symbol=NSE:LODHA)<br><sub>✓ SAFE . ↘177Cr · 171Cr . ↓CMF9d</sub> | 1235.00 | -6.2% | +82.4% | 0d | SMA-OK | RS-OK | +0.04% |
| [CEMPRO](https://in.tradingview.com/chart/?symbol=NSE:CEMPRO)<br><sub>⚠ CAUTION . →37Cr · 163Cr . ↑CMF10d</sub> | 1406.60 | -14.2% | +176.0% | 0d | SMA-OK | RS-OK | +7.29% |
| [AEROFLEX](https://in.tradingview.com/chart/?symbol=NSE:AEROFLEX)<br><sub>✓ SAFE . →56Cr · 135Cr . ↓CMF30d</sub> | 504.00 | -12.1% | +217.4% | 0d | SMA-OK | RS-OK | +5.00% |
| [SHRIPISTON](https://in.tradingview.com/chart/?symbol=NSE:SHRIPISTON)<br><sub>✓ SAFE . ↗84Cr · 121Cr . ↑CMF13d</sub> | 4589.60 | -3.4% | +72.7% | 0d | SMA-OK | RS-OK | +2.29% |
| [LGEINDIA](https://in.tradingview.com/chart/?symbol=NSE:LGEINDIA)<br><sub>✓ SAFE . ↘93Cr · 115Cr . ↓CMF26d</sub> | 1782.50 | -2.0% | +35.2% | 0d | SMA-OK | RS-OK | +0.47% |
| [GABRIEL](https://in.tradingview.com/chart/?symbol=NSE:GABRIEL)<br><sub>✓ SAFE . →41Cr · 85Cr . ↑CMF4d</sub> | 1537.00 | -6.3% | +86.7% | 0d | SMA-OK | RS-OK | +1.80% |
| [SHILPAMED](https://in.tradingview.com/chart/?symbol=NSE:SHILPAMED)<br><sub>✓ SAFE . →93Cr · 80Cr . ↑CMF1d</sub> | 994.95 | -7.3% | +272.6% | 0d | SMA-OK | RS-OK | -0.21% |
| [SUDARSCHEM](https://in.tradingview.com/chart/?symbol=NSE:SUDARSCHEM)<br><sub>✓ SAFE . →19Cr · 70Cr . ↑CMF0d</sub> | 1137.30 | -10.5% | +52.1% | 0d | SMA-OK | RS-OK | +3.39% |
| [TFCILTD](https://in.tradingview.com/chart/?symbol=NSE:TFCILTD)<br><sub>✓ SAFE . ↗142Cr · 48Cr . ↑CMF30d</sub> | 167.01 | -5.3% | +202.3% | 0d | SMA-OK | RS-OK | -1.06% |
| [ALIVUS](https://in.tradingview.com/chart/?symbol=NSE:ALIVUS)<br><sub>✓ SAFE . →28Cr · 34Cr . ↓CMF27d</sub> | 1456.00 | -6.6% | +69.0% | 0d | SMA-OK | RS-OK | +4.00% |
| [HLEGLAS](https://in.tradingview.com/chart/?symbol=NSE:HLEGLAS)<br><sub>✓ SAFE . ↗27Cr · 33Cr . ↑CMF3d</sub> | 528.45 | -1.9% | +110.5% | 0d | SMA-OK | RS-OK | -1.88% |
| [APOLLOHOSP](https://in.tradingview.com/chart/?symbol=NSE:APOLLOHOSP)<br><sub>✓ SAFE . ↘269Cr · 249Cr . ↓CMF6d</sub> | 9720.00 | 0.0% | +43.1% | 1d | SMA-OK | RS-OK | +1.35% |
| [QUICKHEAL](https://in.tradingview.com/chart/?symbol=NSE:QUICKHEAL)<br><sub>✓ SAFE . ↗835Cr · 145Cr . ↑CMF10d</sub> | 301.60 | -5.0% | +140.3% | 1d | SMA-OK | RS-OK | -5.00% |
| [JUBLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:JUBLPHARMA)<br><sub>✓ SAFE . ↗53Cr · 35Cr . ↑CMF6d</sub> | 1185.00 | 0.0% | +46.7% | 1d | SMA-OK | RS-OK | +1.46% |
| [GRAPHITE](https://in.tradingview.com/chart/?symbol=NSE:GRAPHITE)<br><sub>✓ SAFE . ↗106Cr · 574Cr . ↑CMF0d</sub> | 868.00 | 0.0% | +64.9% | 2d | SMA-OK | RS-OK | +8.94% |
| [BAJAJHCARE](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHCARE)<br><sub>✓ SAFE . ↗215Cr · 180Cr . ↑CMF17d</sub> | 473.05 | -2.8% | +72.0% | 2d | SMA-OK | RS-OK | +3.23% |
| [UNIONBANK](https://in.tradingview.com/chart/?symbol=NSE:UNIONBANK)<br><sub>✓ SAFE . →349Cr · 361Cr . ↓CMF5d</sub> | 206.20 | -5.8% | +38.3% | 3d | SMA-OK | RS-OK | +3.19% |
| [STARHEALTH](https://in.tradingview.com/chart/?symbol=NSE:STARHEALTH)<br><sub>⚠ CAUTION . ↗37Cr · 57Cr . ↑CMF16d</sub> | 626.00 | -0.5% | +47.2% | 3d | SMA-OK | RS-OK | +1.17% |
| [TORNTPHARM](https://in.tradingview.com/chart/?symbol=NSE:TORNTPHARM)<br><sub>⚠ CAUTION . ↘153Cr · 132Cr . ↑CMF30d</sub> | 5308.00 | 0.0% | +41.2% | 4d | SMA-OK | RS-OK | +2.48% |
| [BSE](https://in.tradingview.com/chart/?symbol=NSE:BSE)<br><sub>✓ SAFE . →1739Cr · 6555Cr . ↑CMF2d</sub> | 4319.00 | -1.9% | +67.5% | 5d | SMA-OK | RS-OK | +9.41% |
| [CGCL](https://in.tradingview.com/chart/?symbol=NSE:CGCL)<br><sub>✓ SAFE . →177Cr · 263Cr . ↑CMF4d</sub> | 256.51 | -8.4% | +68.8% | 5d | SMA-OK | RS-OK | +4.63% |
| [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON)<br><sub>✓ SAFE . ↗436Cr · 262Cr . ↓CMF6d</sub> | 167.14 | -3.3% | +59.1% | 5d | SMA-OK | RS-OK | -1.10% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>✓ SAFE . ↗194Cr · 257Cr . ↓CMF30d</sub> | 5280.00 | 0.0% | +152.3% | 5d | SMA-OK | RS-OK | +7.87% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>✓ SAFE . ↘170Cr · 220Cr . ↑CMF30d</sub> | 386.95 | 0.0% | +64.9% | 5d | SMA-OK | RS-OK | +1.60% |
| [NAUKRI](https://in.tradingview.com/chart/?symbol=NSE:NAUKRI)<br><sub>✓ SAFE . →136Cr · 194Cr . ↓CMF0d</sub> | 1243.80 | -9.8% | +34.3% | 5d | SMA-OK | RS-OK | -1.36% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>✓ SAFE . ↗227Cr · 183Cr . ↑CMF7d</sub> | 1334.10 | 0.0% | +55.0% | 5d | SMA-OK | RS-OK | +0.05% |
| [SOLARA](https://in.tradingview.com/chart/?symbol=NSE:SOLARA)<br><sub>✓ SAFE . ↗43Cr · 76Cr . ↑CMF3d</sub> | 797.00 | 0.0% | +87.3% | 5d | SMA-OK | RS-OK | +3.81% |
| [AVALON](https://in.tradingview.com/chart/?symbol=NSE:AVALON)<br><sub>✓ SAFE . ↘60Cr · 74Cr . ↑CMF9d</sub> | 2233.00 | -12.0% | +181.3% | 5d | SMA-OK | RS-OK | +3.80% |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP)<br><sub>✓ SAFE . ↗112Cr · 61Cr . ↑CMF4d</sub> | 828.00 | 0.0% | +72.2% | 5d | SMA-OK | RS-OK | +3.42% |
| [ROLEXRINGS](https://in.tradingview.com/chart/?symbol=NSE:ROLEXRINGS)<br><sub>✓ SAFE . ↗56Cr · 30Cr . ↓CMF10d</sub> | 204.00 | -6.5% | +83.8% | 5d | SMA-OK | RS-OK | -1.57% |
| [360ONE](https://in.tradingview.com/chart/?symbol=NSE:360ONE)<br><sub>⚠ CAUTION . →98Cr · 96Cr . ↑CMF23d</sub> | 1244.40 | -2.8% | +33.9% | 6d | SMA-OK | RS-OK | -1.01% |
| [AZAD](https://in.tradingview.com/chart/?symbol=NSE:AZAD)<br><sub>✓ SAFE . ↘116Cr · 99Cr . ↑CMF5d</sub> | 2714.80 | -11.4% | +98.7% | 9d | SMA-OK | RS-OK | -0.30% |
| [THOMASCOOK](https://in.tradingview.com/chart/?symbol=NSE:THOMASCOOK)<br><sub>✓ SAFE . ↘25Cr · 52Cr . ↑CMF25d</sub> | 128.90 | -13.8% | +50.7% | 9d | SMA-OK | RS-OK | -4.51% |
| [BBOX](https://in.tradingview.com/chart/?symbol=NSE:BBOX)<br><sub>✓ SAFE . ↗512Cr · 1309Cr . ↑CMF0d</sub> | 1100.00 | -2.1% | +146.0% | 10d | SMA-OK | RS-OK | +7.21% |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL)<br><sub>✓ SAFE . →362Cr · 246Cr . ↑CMF3d</sub> | 456.80 | -1.6% | +88.4% | 10d | SMA-OK | RS-OK | +0.32% |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA)<br><sub>✓ SAFE . →206Cr · 221Cr . ↑CMF13d</sub> | 1700.00 | -4.6% | +165.6% | 10d | SMA-OK | RS-OK | +1.06% |
| [PERSISTENT](https://in.tradingview.com/chart/?symbol=NSE:PERSISTENT)<br><sub>✓ SAFE . ↘243Cr · 159Cr . ↑CMF30d</sub> | 6299.00 | -4.0% | +46.5% | 10d | SMA-OK | RS-OK | +1.56% |
| [SETL](https://in.tradingview.com/chart/?symbol=NSE:SETL)<br><sub>✓ SAFE . ↗54Cr · 147Cr . ↑CMF10d</sub> | 551.95 | 0.0% | +422.4% | 10d | SMA-OK | RS-OK | +9.99% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>✓ SAFE . →210Cr · 139Cr . ↑CMF24d</sub> | 423.45 | -1.1% | +46.7% | 10d | SMA-OK | RS-OK | +1.97% |
| [ITCHOTELS](https://in.tradingview.com/chart/?symbol=NSE:ITCHOTELS)<br><sub>✓ SAFE . ↘103Cr · 96Cr . ↓CMF30d</sub> | 198.75 | -3.0% | +44.2% | 10d | SMA-OK | RS-OK | -2.97% |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL)<br><sub>✓ SAFE . →146Cr · 89Cr . ↑CMF7d</sub> | 144.01 | -6.5% | +81.0% | 10d | SMA-OK | RS-OK | +1.63% |
| [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR)<br><sub>✓ SAFE . ↘58Cr · 55Cr . ↑CMF13d</sub> | 1601.00 | -0.6% | +116.9% | 10d | SMA-OK | RS-OK | -0.62% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>✓ SAFE . ↘81Cr · 40Cr . ↓CMF0d</sub> | 416.05 | -0.9% | +252.8% | 10d | SMA-OK | RS-OK | -0.94% |
| [PRIVISCL](https://in.tradingview.com/chart/?symbol=NSE:PRIVISCL)<br><sub>✓ SAFE . ↗53Cr · 38Cr . ↑CMF15d</sub> | 3984.00 | 0.0% | +52.3% | 10d | SMA-OK | RS-OK | +2.07% |
| [SBCL](https://in.tradingview.com/chart/?symbol=NSE:SBCL)<br><sub>✓ SAFE . →33Cr · 36Cr . ↑CMF10d</sub> | 1259.80 | -0.3% | +235.7% | 10d | SMA-OK | RS-OK | +6.13% |
| [PNB](https://in.tradingview.com/chart/?symbol=NSE:PNB)<br><sub>✓ SAFE . ↘352Cr · 355Cr . ↑CMF30d</sub> | 148.29 | -4.5% | +53.4% | 11d | SMA-OK | RS-OK | +2.63% |
| [ANGELONE](https://in.tradingview.com/chart/?symbol=NSE:ANGELONE)<br><sub>✓ SAFE . ↘361Cr · 213Cr . ↑CMF2d</sub> | 401.20 | -1.2% | +88.3% | 12d | SMA-OK | RS-OK | +0.56% |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT)<br><sub>✓ SAFE . ↘100Cr · 39Cr . ↑CMF13d</sub> | 1473.80 | -0.2% | +95.8% | 12d | SMA-OK | RS-OK | +1.99% |
| [AEGISLOG](https://in.tradingview.com/chart/?symbol=NSE:AEGISLOG)<br><sub>✓ SAFE . ↘86Cr · 182Cr . ↑CMF30d</sub> | 1471.00 | -1.2% | +150.2% | 13d | SMA-OK | RS-OK | +5.63% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>✓ SAFE . ↘149Cr · 182Cr . ↑CMF30d</sub> | 962.00 | 0.0% | +33.5% | 14d | SMA-OK | RS-OK | +1.03% |
| [AKUMS](https://in.tradingview.com/chart/?symbol=NSE:AKUMS)<br><sub>✓ SAFE . ↗52Cr · 75Cr . ↑CMF10d</sub> | 936.15 | 0.0% | +123.1% | 14d | SMA-OK | RS-OK | +1.64% |
| [HAL](https://in.tradingview.com/chart/?symbol=NSE:HAL)<br><sub>✓ SAFE . ↘397Cr · 343Cr . ↑CMF30d</sub> | 5542.50 | 0.0% | +58.9% | 15d | SMA-OK | RS-OK | +2.25% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>✓ SAFE . ↘73Cr · 279Cr . ↑CMF16d</sub> | 3821.00 | 0.0% | +109.8% | 15d | SMA-OK | RS-OK | +7.36% |
| [ASTRAMICRO](https://in.tradingview.com/chart/?symbol=NSE:ASTRAMICRO)<br><sub>✓ SAFE . ↗90Cr · 128Cr . ↑CMF2d</sub> | 1798.00 | -3.4% | +110.1% | 15d | SMA-OK | RS-OK | +1.35% |
| [AETHER](https://in.tradingview.com/chart/?symbol=NSE:AETHER)<br><sub>✓ SAFE . ↘68Cr · 119Cr . ↑CMF21d</sub> | 2024.90 | 0.0% | +143.2% | 15d | SMA-OK | RS-OK | +1.50% |
| [CPPLUS](https://in.tradingview.com/chart/?symbol=NSE:CPPLUS)<br><sub>✓ SAFE . ↗89Cr · 106Cr . ↑CMF8d</sub> | 4450.00 | -1.9% | +224.6% | 15d | SMA-OK | RS-OK | +1.16% |
| [PARAS](https://in.tradingview.com/chart/?symbol=NSE:PARAS)<br><sub>✓ SAFE . ↘274Cr · 97Cr . ↓CMF10d</sub> | 1493.00 | -2.6% | +155.4% | 15d | SMA-OK | RS-OK | -1.39% |
| [NEULANDLAB](https://in.tradingview.com/chart/?symbol=NSE:NEULANDLAB)<br><sub>✓ SAFE . ↗113Cr · 51Cr . ↑CMF30d</sub> | 23080.00 | -3.8% | +99.7% | 15d | SMA-OK | RS-OK | +0.70% |
| [ONEPOINT](https://in.tradingview.com/chart/?symbol=NSE:ONEPOINT)<br><sub>✓ SAFE . →32Cr · 47Cr . ↑CMF7d</sub> | 94.46 | -0.0% | +128.2% | 15d | SMA-OK | RS-OK | +1.24% |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER)<br><sub>✓ SAFE . ↘39Cr · 38Cr . ↓CMF0d</sub> | 1742.00 | -0.3% | +192.7% | 16d | SMA-OK | RS-OK | +0.46% |
| [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH)<br><sub>✓ SAFE . ↗48Cr · 91Cr . ↑CMF1d</sub> | 2010.00 | 0.0% | +184.6% | 17d | SMA-OK | RS-OK | +1.94% |
| [GLAXO](https://in.tradingview.com/chart/?symbol=NSE:GLAXO)<br><sub>⚠ CAUTION . →25Cr · 54Cr . ↓CMF7d</sub> | 2800.00 | -9.9% | +33.1% | 17d | SMA-OK | RS-OK | -0.71% |
| [WOCKPHARMA](https://in.tradingview.com/chart/?symbol=NSE:WOCKPHARMA)<br><sub>✓ SAFE . ↗334Cr · 276Cr . ↑CMF29d</sub> | 2367.00 | -5.0% | +115.1% | 19d | SMA-OK | RS-OK | +5.43% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>✓ SAFE . ↗178Cr · 195Cr . ↑CMF21d</sub> | 2660.20 | 0.0% | +147.8% | 19d | SMA-OK | RS-OK | +0.57% |
| [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG)<br><sub>⚠ CAUTION . ↘72Cr · 67Cr . ↓CMF3d</sub> | 11850.00 | -6.3% | +35.5% | 19d | SMA-OK | RS-OK | +2.07% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>✓ SAFE . ↘118Cr · 42Cr . ↑CMF11d</sub> | 562.50 | -2.0% | +101.0% | 19d | SMA-OK | RS-OK | -0.60% |
| [ORCHPHARMA](https://in.tradingview.com/chart/?symbol=NSE:ORCHPHARMA)<br><sub>✓ SAFE . ↗24Cr · 34Cr . ↑CMF9d</sub> | 1134.00 | -2.2% | +135.1% | 19d | SMA-OK | RS-OK | +0.44% |
| [GROWW](https://in.tradingview.com/chart/?symbol=NSE:GROWW)<br><sub>✓ SAFE . ↘584Cr · 1655Cr . ↑CMF1d</sub> | 246.00 | 0.0% | +72.1% | 21d | SMA-OK | RS-OK | +3.91% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>✓ SAFE . ↘109Cr · 178Cr . ↓CMF0d</sub> | 1373.00 | -5.0% | +35.5% | 22d | SMA-OK | RS-OK | -2.93% |
| [POONAWALLA](https://in.tradingview.com/chart/?symbol=NSE:POONAWALLA)<br><sub>✓ SAFE . ↘85Cr · 77Cr . ↑CMF30d</sub> | 541.15 | 0.0% | +46.9% | 22d | SMA-OK | RS-OK | +0.96% |
| [PETRONET](https://in.tradingview.com/chart/?symbol=NSE:PETRONET)<br><sub>✓ SAFE . →90Cr · 48Cr . ↑CMF30d</sub> | 337.00 | -2.7% | +41.6% | 22d | SMA-OK | RS-OK | +1.20% |
| [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS)<br><sub>✓ SAFE . ↘45Cr · 46Cr . ↑CMF13d</sub> | 4500.00 | -4.2% | +47.7% | 22d | SMA-OK | RS-OK | +0.54% |
| [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL)<br><sub>✓ SAFE . ↘62Cr · 44Cr . ↑CMF7d</sub> | 458.50 | -8.3% | +57.6% | 23d | SMA-OK | RS-OK | -1.40% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>✓ SAFE . ↗161Cr · 583Cr . ↑CMF0d</sub> | 392.00 | 0.0% | +117.9% | 24d | SMA-OK | RS-OK | +9.19% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>✓ SAFE . ↘134Cr · 206Cr . ↑CMF30d</sub> | 378.30 | -0.7% | +213.7% | 24d | SMA-OK | RS-OK | -0.71% |
| [BEML](https://in.tradingview.com/chart/?symbol=NSE:BEML)<br><sub>✓ SAFE . ↘237Cr · 202Cr . ↑CMF15d</sub> | 2420.00 | -1.7% | +76.7% | 24d | SMA-OK | RS-OK | +4.49% |
| [INDIGO](https://in.tradingview.com/chart/?symbol=NSE:INDIGO)<br><sub>✓ SAFE . →435Cr · 1001Cr . ↑CMF2d</sub> | 5595.00 | -3.6% | +41.9% | 26d | SMA-OK | RS-OK | -2.28% |
| [PDSL](https://in.tradingview.com/chart/?symbol=NSE:PDSL)<br><sub>✓ SAFE . ↘31Cr · 47Cr . ↑CMF30d</sub> | 461.00 | -5.3% | +81.6% | 26d | SMA-OK | RS-OK | -0.60% |
| [URBANCO](https://in.tradingview.com/chart/?symbol=NSE:URBANCO)<br><sub>✓ SAFE . ↘178Cr · 646Cr . ↑CMF25d</sub> | 207.40 | 0.0% | +101.3% | 27d | SMA-OK | RS-OK | +8.02% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>✓ SAFE . ↗74Cr · 63Cr . ↑CMF1d</sub> | 1120.00 | -0.1% | +73.2% | 28d | SMA-OK | RS-OK | -0.13% |
| [MANAKCOAT](https://in.tradingview.com/chart/?symbol=NSE:MANAKCOAT)<br><sub>✓ SAFE . ↗88Cr · 33Cr . ↑CMF4d</sub> | 203.64 | -0.3% | +110.5% | 28d | SMA-OK | RS-OK | -0.32% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>✓ SAFE . ↘667Cr · 997Cr . ↑CMF29d</sub> | 726.65 | 0.0% | +119.7% | 29d | SMA-OK | RS-OK | +3.04% |
| [DLF](https://in.tradingview.com/chart/?symbol=NSE:DLF)<br><sub>✓ SAFE . ↘196Cr · 452Cr . ↑CMF30d</sub> | 790.00 | -2.6% | +56.7% | 29d | SMA-OK | RS-OK | -1.86% |
| [MEDANTA](https://in.tradingview.com/chart/?symbol=NSE:MEDANTA)<br><sub>✓ SAFE . →53Cr · 171Cr . ↑CMF1d</sub> | 1598.50 | 0.0% | +66.3% | 29d | SMA-OK | RS-OK | +4.39% |
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE)<br><sub>✓ SAFE . ↘43Cr · 170Cr . ↑CMF16d</sub> | 1382.80 | 0.0% | +84.6% | 29d | SMA-OK | RS-OK | +3.19% |
| [SHALPAINTS](https://in.tradingview.com/chart/?symbol=NSE:SHALPAINTS)<br><sub>✓ SAFE . ↗219Cr · 169Cr . ↓CMF18d</sub> | 150.55 | 0.0% | +317.3% | 29d | SMA-OK | RS-OK | +1.45% |
| [MOTILALOFS](https://in.tradingview.com/chart/?symbol=NSE:MOTILALOFS)<br><sub>✓ SAFE . ↗206Cr · 126Cr . ↑CMF30d</sub> | 1314.00 | 0.0% | +109.2% | 29d | SMA-OK | RS-OK | +2.26% |
| [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA)<br><sub>✓ SAFE . →165Cr · 109Cr . ↑CMF27d</sub> | 697.90 | -2.7% | +194.3% | 29d | SMA-OK | RS-OK | +1.73% |
| [ENGINERSIN](https://in.tradingview.com/chart/?symbol=NSE:ENGINERSIN)<br><sub>✓ SAFE . →92Cr · 103Cr . ↓CMF13d</sub> | 303.55 | -4.6% | +84.5% | 29d | SMA-OK | RS-OK | +1.59% |
| [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON)<br><sub>✓ SAFE . →59Cr · 79Cr . ↑CMF30d</sub> | 2196.00 | 0.0% | +248.4% | 29d | SMA-OK | RS-OK | +2.17% |
| [RKFORGE](https://in.tradingview.com/chart/?symbol=NSE:RKFORGE)<br><sub>✓ SAFE . ↗105Cr · 65Cr . ↑CMF4d</sub> | 921.00 | -0.6% | +99.0% | 29d | SMA-OK | RS-OK | -0.64% |
| [YATHARTH](https://in.tradingview.com/chart/?symbol=NSE:YATHARTH)<br><sub>✓ SAFE . →20Cr · 49Cr . ↓CMF11d</sub> | 1131.00 | -2.7% | +105.3% | 29d | SMA-OK | RS-OK | +3.57% |
| [JYOTICNC](https://in.tradingview.com/chart/?symbol=NSE:JYOTICNC)<br><sub>✓ SAFE . →71Cr · 45Cr . ↑CMF30d</sub> | 1177.00 | -1.2% | +101.0% | 29d | SMA-OK | RS-OK | +0.83% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>✓ SAFE . ↗188Cr · 310Cr . ↑CMF25d</sub> | 576.70 | 0.0% | +124.5% | 31d | SMA-OK | RS-OK | +3.18% |
| [MANKIND](https://in.tradingview.com/chart/?symbol=NSE:MANKIND)<br><sub>✓ SAFE . →113Cr · 138Cr . ↑CMF16d</sub> | 2844.50 | 0.0% | +47.6% | 32d | SMA-OK | RS-OK | +0.90% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>✓ SAFE . ↗122Cr · 90Cr . ↑CMF30d</sub> | 5590.00 | -1.3% | +88.2% | 32d | SMA-OK | RS-OK | -0.27% |
| [ANTHEM](https://in.tradingview.com/chart/?symbol=NSE:ANTHEM)<br><sub>✓ SAFE . ↗175Cr · 51Cr . ↓CMF8d</sub> | 1054.00 | -4.5% | +79.3% | 32d | SMA-OK | RS-OK | +1.54% |
| [MCX](https://in.tradingview.com/chart/?symbol=NSE:MCX)<br><sub>✓ SAFE . ↘854Cr · 1227Cr . ↑CMF30d</sub> | 4122.00 | -0.1% | +105.6% | 33d | SMA-OK | RS-OK | +1.70% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>✓ SAFE . ↗380Cr · 493Cr . ↑CMF30d</sub> | 3252.30 | -1.4% | +69.4% | 34d | SMA-OK | RS-OK | -1.45% |
| [GAIL](https://in.tradingview.com/chart/?symbol=NSE:GAIL)<br><sub>✓ SAFE . →267Cr · 182Cr . ↑CMF30d</sub> | 189.40 | -6.0% | +39.9% | 34d | SMA-OK | RS-OK | +1.28% |
| [SANSERA](https://in.tradingview.com/chart/?symbol=NSE:SANSERA)<br><sub>✓ SAFE . ↗144Cr · 137Cr . ↑CMF27d</sub> | 5258.30 | -3.0% | +219.4% | 34d | SMA-OK | RS-OK | +0.16% |
| [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN)<br><sub>✓ SAFE . ↘36Cr · 31Cr . ↑CMF1d</sub> | 704.00 | -0.6% | +66.2% | 34d | SMA-OK | RS-OK | +0.00% |
| [AUROPHARMA](https://in.tradingview.com/chart/?symbol=NSE:AUROPHARMA)<br><sub>✓ SAFE . ↘182Cr · 210Cr . ↑CMF30d</sub> | 1947.40 | 0.0% | +73.6% | 35d | SMA-OK | RS-OK | +1.69% |
| [SAILIFE](https://in.tradingview.com/chart/?symbol=NSE:SAILIFE)<br><sub>✓ SAFE . ↗217Cr · 184Cr . ↑CMF3d</sub> | 2118.10 | -1.8% | +166.4% | 35d | SMA-OK | RS-OK | -1.84% |
| [NAVINFLUOR](https://in.tradingview.com/chart/?symbol=NSE:NAVINFLUOR)<br><sub>✓ SAFE . →225Cr · 162Cr . ↑CMF30d</sub> | 12089.00 | 0.0% | +112.1% | 35d | SMA-OK | RS-OK | +1.29% |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL)<br><sub>✓ SAFE . →58Cr · 36Cr . ↑CMF0d</sub> | 1260.00 | 0.0% | +55.4% | 35d | SMA-OK | RS-OK | +0.49% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>✓ SAFE . ↘106Cr · 207Cr . ↓CMF0d</sub> | 2263.10 | -2.9% | +53.2% | 36d | SMA-OK | RS-OK | -2.24% |
| [BOSCHLTD](https://in.tradingview.com/chart/?symbol=NSE:BOSCHLTD)<br><sub>✓ SAFE . →347Cr · 436Cr . ↑CMF30d</sub> | 58870.00 | 0.0% | +104.8% | 37d | SMA-OK | RS-OK | +1.53% |
| [PPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:PPLPHARMA)<br><sub>✓ SAFE . ↘133Cr · 116Cr . ↑CMF30d</sub> | 275.25 | 0.0% | +106.5% | 37d | SMA-OK | RS-OK | +2.96% |
| [DIVISLAB](https://in.tradingview.com/chart/?symbol=NSE:DIVISLAB)<br><sub>✓ SAFE . ↘597Cr · 481Cr . ↑CMF30d</sub> | 12775.00 | -1.0% | +119.5% | 38d | SMA-OK | RS-OK | +0.26% |
| [SONACOMS](https://in.tradingview.com/chart/?symbol=NSE:SONACOMS)<br><sub>✓ SAFE . ↘170Cr · 116Cr . ↑CMF30d</sub> | 989.10 | -1.4% | +122.5% | 38d | SMA-OK | RS-OK | -1.39% |
| [GLAND](https://in.tradingview.com/chart/?symbol=NSE:GLAND)<br><sub>⚠ CAUTION . →84Cr · 72Cr . ↓CMF5d</sub> | 3346.70 | -4.6% | +109.6% | 38d | SMA-OK | RS-OK | -0.04% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>✓ SAFE . →78Cr · 61Cr . ↑CMF4d</sub> | 1242.00 | 0.0% | +109.8% | 38d | SMA-OK | RS-OK | +4.11% |
| [ETERNAL](https://in.tradingview.com/chart/?symbol=NSE:ETERNAL)<br><sub>⚠ CAUTION . ↗1016Cr · 1038Cr . ↑CMF30d</sub> | 412.00 | -0.1% | +91.0% | 39d | SMA-OK | RS-OK | -0.10% |
| [ATHERENERG](https://in.tradingview.com/chart/?symbol=NSE:ATHERENERG)<br><sub>✓ SAFE . →405Cr · 613Cr . ↑CMF3d</sub> | 2176.20 | 0.0% | +261.9% | 39d | SMA-OK | RS-OK | +0.98% |
| [ACUTAAS](https://in.tradingview.com/chart/?symbol=NSE:ACUTAAS)<br><sub>✓ SAFE . ↘149Cr · 192Cr . ↑CMF13d</sub> | 4283.70 | -1.4% | +167.3% | 39d | SMA-OK | RS-OK | +1.85% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>✓ SAFE . ↘448Cr · 271Cr . ↑CMF30d</sub> | 2293.50 | -0.1% | +113.6% | 41d | SMA-OK | RS-OK | +1.48% |
| [INDHOTEL](https://in.tradingview.com/chart/?symbol=NSE:INDHOTEL)<br><sub>✓ SAFE . ↘267Cr · 237Cr . ↑CMF30d</sub> | 903.95 | -1.9% | +58.3% | 41d | SMA-OK | RS-OK | +1.80% |
| [CCAVENUE](https://in.tradingview.com/chart/?symbol=NSE:CCAVENUE)<br><sub>✓ SAFE . ↘16Cr · 52Cr . ↑CMF15d</sub> | 120.80 | -12.7% | +818.6% | 43d | SMA-OK | RS-OK | +4.14% |
| [PVRINOX](https://in.tradingview.com/chart/?symbol=NSE:PVRINOX)<br><sub>✓ SAFE . →108Cr · 161Cr . ↑CMF0d</sub> | 1717.00 | -1.3% | +86.9% | 55d | SMA-OK | RS-OK | -1.32% |
| [CUPID](https://in.tradingview.com/chart/?symbol=NSE:CUPID)<br><sub>✓ SAFE . →731Cr · 371Cr . ↑CMF25d</sub> | 441.75 | -6.1% | +486.7% | 60d | SMA-OK | RS-OK | +2.13% |
| [BLISSGVS](https://in.tradingview.com/chart/?symbol=NSE:BLISSGVS)<br><sub>✓ SAFE . →52Cr · 21Cr . ↑CMF30d</sub> | 527.10 | -2.7% | +312.1% | 66d | SMA-OK | RS-OK | +0.68% |
| [GCSL](https://in.tradingview.com/chart/?symbol=NSE:GCSL)<br><sub>✓ SAFE . ↗35Cr · 37Cr . ↑CMF10d</sub> | 915.30 | 0.0% | +225.0% | 68d | SMA-OK | RS-OK | +2.71% |
| [SHREEJISPG](https://in.tradingview.com/chart/?symbol=NSE:SHREEJISPG)<br><sub>✓ SAFE . ↗130Cr · 229Cr . ↓CMF11d</sub> | 954.20 | 0.0% | +211.5% | 75d | SMA-OK | RS-OK | +4.30% |
| [SBC](https://in.tradingview.com/chart/?symbol=NSE:SBC)<br><sub>✓ SAFE . →117Cr · 90Cr . ↑CMF4d</sub> | 83.11 | -0.2% | +197.2% | 76d | SMA-OK | RS-OK | -0.23% |
| [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA)<br><sub>✓ SAFE . →50Cr · 61Cr . ↑CMF6d</sub> | 797.10 | 0.0% | +102.4% | 85d | SMA-OK | RS-OK | +2.26% |
| [WELSPUNLIV](https://in.tradingview.com/chart/?symbol=NSE:WELSPUNLIV)<br><sub>✓ SAFE . ↘115Cr · 50Cr . ↑CMF1d</sub> | 291.00 | -0.2% | +168.6% | 91d | SMA-OK | RS-OK | -0.22% |
| [RATNAVEER](https://in.tradingview.com/chart/?symbol=NSE:RATNAVEER)<br><sub>✓ SAFE . ↘114Cr · 181Cr . ↑CMF13d</sub> | 513.75 | -0.7% | +291.3% | 103d | SMA-OK | RS-OK | +0.23% |
| [LAURUSLABS](https://in.tradingview.com/chart/?symbol=NSE:LAURUSLABS)<br><sub>✓ SAFE . →607Cr · 472Cr . ↑CMF30d</sub> | 2735.60 | -3.3% | +194.1% | 149d | SMA-OK | RS-OK | -0.12% |

### By Trend Age

**<2 WEEKS** (49)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:360ONE,NSE:AEROFLEX,NSE:ALIVUS,NSE:APOLLOHOSP,NSE:AVALON,NSE:AZAD,NSE:BAJAJHCARE,NSE:BBOX,NSE:BHEL,NSE:BSE,NSE:CEMPRO,NSE:CENTUM,NSE:CGCL,NSE:DIACABS,NSE:EMCURE,NSE:GABRIEL,NSE:GMMPFAUDLR,NSE:GRAPHITE,NSE:HLEGLAS,NSE:ITCHOTELS,NSE:JUBLPHARMA,NSE:LENSKART,NSE:LGEINDIA,NSE:LODHA,NSE:MINDACORP,NSE:MOTHERSON,NSE:NAUKRI,NSE:NYKAA,NSE:PERSISTENT,NSE:PRIVISCL,NSE:PROTEAN,NSE:PTCIL,NSE:PWL,NSE:QUICKHEAL,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:SBCL,NSE:SETL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARA,NSE:STARHEALTH,NSE:SUDARSCHEM,NSE:SYRMA,NSE:TFCILTD,NSE:THOMASCOOK,NSE:TORNTPHARM,NSE:UNIONBANK,NSE:ZYDUSLIFE
```

**2-4 WEEKS** (23)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AEGISLOG,NSE:AETHER,NSE:AKUMS,NSE:ANGELONE,NSE:ASTRAMICRO,NSE:BAJAJHLDNG,NSE:COHANCE,NSE:CPPLUS,NSE:CYIENT,NSE:GLAXO,NSE:GROWW,NSE:HAL,NSE:INOXINDIA,NSE:MARICO,NSE:NEULANDLAB,NSE:ONEPOINT,NSE:ORCHPHARMA,NSE:PARAS,NSE:PNB,NSE:QPOWER,NSE:SHAILY,NSE:UNIMECH,NSE:WOCKPHARMA
```

**1-2 MONTHS** (50)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AARTIPHARM,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BEML,NSE:BOSCHLTD,NSE:COFORGE,NSE:DIVISLAB,NSE:DLF,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GAIL,NSE:GLAND,NSE:GLENMARK,NSE:GREAVESCOT,NSE:HONASA,NSE:IGIL,NSE:INDGN,NSE:INDHOTEL,NSE:INDIGO,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:LTTS,NSE:MANAKCOAT,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:PARAGMILK,NSE:PDSL,NSE:PETRONET,NSE:PHOENIXLTD,NSE:POONAWALLA,NSE:PPLPHARMA,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA,NSE:UNOMINDA,NSE:URBANCO,NSE:YATHARTH
```

**2-3 MONTHS** (3)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:CCAVENUE,NSE:CUPID,NSE:PVRINOX
```

**3-6 MONTHS** (7)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:BLISSGVS,NSE:GCSL,NSE:RATNAVEER,NSE:SBC,NSE:SHREEJISPG,NSE:THELEELA,NSE:WELSPUNLIV
```

**6+ MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LAURUSLABS
```
---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
