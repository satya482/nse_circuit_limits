> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# Minervini Trend Template Scan - 2026-12-17
*Generated 2026-12-17 15:47 IST*

### Additions / Deletions vs previous run
| Additions | Deletions |
|-----------|-----------|
| [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN) | [ABCAPITAL](https://in.tradingview.com/chart/?symbol=NSE:ABCAPITAL) |
| [AVALON](https://in.tradingview.com/chart/?symbol=NSE:AVALON) | [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL) |
| [BAJAJHCARE](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHCARE) | [AJAXENGG](https://in.tradingview.com/chart/?symbol=NSE:AJAXENGG) |
| [BECTORFOOD](https://in.tradingview.com/chart/?symbol=NSE:BECTORFOOD) | [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG) |
| [GABRIEL](https://in.tradingview.com/chart/?symbol=NSE:GABRIEL) | [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA) |
| [GRAPHITE](https://in.tradingview.com/chart/?symbol=NSE:GRAPHITE) | [FSL](https://in.tradingview.com/chart/?symbol=NSE:FSL) |
| [IPCALAB](https://in.tradingview.com/chart/?symbol=NSE:IPCALAB) | [JAYKAY](https://in.tradingview.com/chart/?symbol=NSE:JAYKAY) |
| [ONEPOINT](https://in.tradingview.com/chart/?symbol=NSE:ONEPOINT) | [KOLTEPATIL](https://in.tradingview.com/chart/?symbol=NSE:KOLTEPATIL) |
| [ORCHPHARMA](https://in.tradingview.com/chart/?symbol=NSE:ORCHPHARMA) | [KOPRAN](https://in.tradingview.com/chart/?symbol=NSE:KOPRAN) |
| [PDSL](https://in.tradingview.com/chart/?symbol=NSE:PDSL) | [LOTUSDEV](https://in.tradingview.com/chart/?symbol=NSE:LOTUSDEV) |
| [PROTEAN](https://in.tradingview.com/chart/?symbol=NSE:PROTEAN) | [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS) |
| [SHREEJISPG](https://in.tradingview.com/chart/?symbol=NSE:SHREEJISPG) | [MARINE](https://in.tradingview.com/chart/?symbol=NSE:MARINE) |
| [SSWL](https://in.tradingview.com/chart/?symbol=NSE:SSWL) | [MENONBE](https://in.tradingview.com/chart/?symbol=NSE:MENONBE) |
| [STARHEALTH](https://in.tradingview.com/chart/?symbol=NSE:STARHEALTH) | [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST) |
| [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH) | [NRBBEARING](https://in.tradingview.com/chart/?symbol=NSE:NRBBEARING) |
|  | [RAYMOND](https://in.tradingview.com/chart/?symbol=NSE:RAYMOND) |
|  | [RBA](https://in.tradingview.com/chart/?symbol=NSE:RBA) |
|  | [ROTO](https://in.tradingview.com/chart/?symbol=NSE:ROTO) |
|  | [RPEL](https://in.tradingview.com/chart/?symbol=NSE:RPEL) |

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

**Qualifying: 131**

### Trend Template Qualifiers

**TradingView watchlist** *(sectioned by trend age — paste into TV import)*
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###<2 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:360ONE,NSE:ARFIN,NSE:ARROWGREEN,NSE:AVALON,NSE:AZAD,NSE:BAJAJHCARE,NSE:BBOX,NSE:BECTORFOOD,NSE:BHEL,NSE:BLUESTONE,NSE:BSE,NSE:CENTUM,NSE:CGCL,NSE:DIACABS,NSE:EMCURE,NSE:GABRIEL,NSE:GALAPREC,NSE:GMMPFAUDLR,NSE:GRAPHITE,NSE:HLEGLAS,NSE:IPCALAB,NSE:ITCHOTELS,NSE:LALPATHLAB,NSE:LENSKART,NSE:LGEINDIA,NSE:LODHA,NSE:MINDACORP,NSE:MOTHERSON,NSE:NAUKRI,NSE:NYKAA,NSE:PERSISTENT,NSE:PNB,NSE:PRIVISCL,NSE:PROTEAN,NSE:PTCIL,NSE:PWL,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:SETL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARA,NSE:SOLARINDS,NSE:SSWL,NSE:STARHEALTH,NSE:SUDEEPPHRM,NSE:SYRMA,NSE:TFCILTD,NSE:TORNTPHARM,NSE:ZYDUSLIFE,###2-4 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AEGISLOG,NSE:AETHER,NSE:AKUMS,NSE:ANGELONE,NSE:ASTRAMICRO,NSE:COHANCE,NSE:CPPLUS,NSE:CYIENT,NSE:GLAXO,NSE:GROWW,NSE:HAL,NSE:INOXINDIA,NSE:MARICO,NSE:NEULANDLAB,NSE:ONEPOINT,NSE:ORCHPHARMA,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:PRESTIGE,NSE:QPOWER,NSE:SAMBHV,NSE:SHAILY,NSE:UNIMECH,NSE:UNOMINDA,NSE:WOCKPHARMA,###1-2 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AARTIPHARM,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BEML,NSE:BOSCHLTD,NSE:COFORGE,NSE:CRAFTSMAN,NSE:DIVISLAB,NSE:DLF,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GLAND,NSE:GLENMARK,NSE:GREAVESCOT,NSE:HONASA,NSE:ICIL,NSE:IGIL,NSE:INDGN,NSE:INDHOTEL,NSE:INDIGO,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:MANAKCOAT,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:PARAGMILK,NSE:PDSL,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA,NSE:URBANCO,###2-3 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:CUPID,NSE:PVRINOX,###3-6 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:GCSL,NSE:RATNAVEER,NSE:SBC,NSE:SHREEJISPG,NSE:THELEELA,NSE:WELSPUNLIV,###6+ MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:LAURUSLABS
```

| Symbol | Close | %off 52wk-high | %above 52wk-low | Age | SMA stack | RS gate | Day chg% |
|--------|------:|----------------:|------------------:|----:|:---------:|:-------:|--------:|
| [LENSKART](https://in.tradingview.com/chart/?symbol=NSE:LENSKART)<br><sub>✓ SAFE . ↘248Cr · 364Cr . ↓CMF17d</sub> | 731.00 | -1.8% | +80.8% | 0d | SMA-OK | RS-OK | +1.50% |
| [PROTEAN](https://in.tradingview.com/chart/?symbol=NSE:PROTEAN)<br><sub>✓ SAFE . ↗34Cr · 183Cr . ↓CMF10d</sub> | 670.00 | -15.1% | +50.1% | 0d | SMA-OK | RS-OK | -1.92% |
| [LODHA](https://in.tradingview.com/chart/?symbol=NSE:LODHA)<br><sub>✓ SAFE . ↘181Cr · 139Cr . ↓CMF8d</sub> | 1234.50 | -6.2% | +82.3% | 0d | SMA-OK | RS-OK | -0.61% |
| [SHILPAMED](https://in.tradingview.com/chart/?symbol=NSE:SHILPAMED)<br><sub>✓ SAFE . →92Cr · 87Cr . ↑CMF0d</sub> | 997.00 | -7.1% | +273.4% | 0d | SMA-OK | RS-OK | +3.53% |
| [IPCALAB](https://in.tradingview.com/chart/?symbol=NSE:IPCALAB)<br><sub>⚠ CAUTION . ↘53Cr · 86Cr . ↓CMF30d</sub> | 1894.00 | -5.8% | +36.6% | 0d | SMA-OK | RS-OK | +5.28% |
| [LALPATHLAB](https://in.tradingview.com/chart/?symbol=NSE:LALPATHLAB)<br><sub>✓ SAFE . →77Cr · 79Cr . ↓CMF17d</sub> | 2016.80 | -1.2% | +54.2% | 0d | SMA-OK | RS-OK | -1.13% |
| [HLEGLAS](https://in.tradingview.com/chart/?symbol=NSE:HLEGLAS)<br><sub>✓ SAFE . ↗24Cr · 67Cr . ↑CMF2d</sub> | 538.60 | 0.0% | +114.6% | 0d | SMA-OK | RS-OK | +8.09% |
| [TFCILTD](https://in.tradingview.com/chart/?symbol=NSE:TFCILTD)<br><sub>✓ SAFE . →141Cr · 64Cr . ↑CMF30d</sub> | 168.80 | -4.3% | +205.6% | 0d | SMA-OK | RS-OK | +1.41% |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL)<br><sub>✓ SAFE . ↗130Cr · 61Cr . ↑CMF5d</sub> | 25460.00 | -7.8% | +72.9% | 0d | SMA-OK | RS-OK | +0.63% |
| [LGEINDIA](https://in.tradingview.com/chart/?symbol=NSE:LGEINDIA)<br><sub>✓ SAFE . ↘87Cr · 53Cr . ↓CMF25d</sub> | 1774.20 | -2.4% | +34.5% | 0d | SMA-OK | RS-OK | -0.14% |
| [SSWL](https://in.tradingview.com/chart/?symbol=NSE:SSWL)<br><sub>✓ SAFE . ↘32Cr · 50Cr . ↓CMF12d</sub> | 487.00 | -15.0% | +185.7% | 0d | SMA-OK | RS-OK | +4.28% |
| [BLUESTONE](https://in.tradingview.com/chart/?symbol=NSE:BLUESTONE)<br><sub>✓ SAFE . ↘33Cr · 39Cr . ↑CMF3d</sub> | 752.25 | -19.1% | +86.5% | 0d | SMA-OK | RS-OK | +2.39% |
| [GABRIEL](https://in.tradingview.com/chart/?symbol=NSE:GABRIEL)<br><sub>✓ SAFE . ↘36Cr · 39Cr . ↑CMF3d</sub> | 1509.80 | -8.0% | +83.4% | 0d | SMA-OK | RS-OK | +2.36% |
| [BECTORFOOD](https://in.tradingview.com/chart/?symbol=NSE:BECTORFOOD)<br><sub>✓ SAFE . ↗26Cr · 33Cr . ↑CMF10d</sub> | 220.10 | -18.8% | +31.7% | 0d | SMA-OK | RS-OK | -0.41% |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE)<br><sub>✓ SAFE . ↘44Cr · 32Cr . ↓CMF11d</sub> | 2225.00 | -5.8% | +63.1% | 0d | SMA-OK | RS-OK | +2.12% |
| [ARROWGREEN](https://in.tradingview.com/chart/?symbol=NSE:ARROWGREEN)<br><sub>✓ SAFE . ↗39Cr · 30Cr . ↑CMF1d</sub> | 716.00 | -21.6% | +107.1% | 0d | SMA-OK | RS-OK | -6.28% |
| [SHRIPISTON](https://in.tradingview.com/chart/?symbol=NSE:SHRIPISTON)<br><sub>✓ SAFE . ↗72Cr · 26Cr . ↑CMF12d</sub> | 4486.90 | -5.5% | +68.9% | 0d | SMA-OK | RS-OK | -3.01% |
| [BAJAJHCARE](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHCARE)<br><sub>✓ SAFE . ↗191Cr · 143Cr . ↑CMF16d</sub> | 458.25 | -5.8% | +66.7% | 1d | SMA-OK | RS-OK | -5.82% |
| [GRAPHITE](https://in.tradingview.com/chart/?symbol=NSE:GRAPHITE)<br><sub>✓ SAFE . →49Cr · 94Cr . ↓CMF4d</sub> | 796.75 | -6.4% | +51.4% | 1d | SMA-OK | RS-OK | +2.81% |
| [STARHEALTH](https://in.tradingview.com/chart/?symbol=NSE:STARHEALTH)<br><sub>⚠ CAUTION . ↗36Cr · 27Cr . ↑CMF15d</sub> | 618.75 | -1.7% | +45.5% | 2d | SMA-OK | RS-OK | +0.94% |
| [TORNTPHARM](https://in.tradingview.com/chart/?symbol=NSE:TORNTPHARM)<br><sub>⚠ CAUTION . ↘154Cr · 82Cr . ↑CMF30d</sub> | 5179.50 | 0.0% | +37.8% | 3d | SMA-OK | RS-OK | +0.26% |
| [BSE](https://in.tradingview.com/chart/?symbol=NSE:BSE)<br><sub>✓ SAFE . ↘1107Cr · 1396Cr . ↑CMF1d</sub> | 3947.50 | -10.4% | +53.1% | 4d | SMA-OK | RS-OK | -2.05% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>✓ SAFE . ↗217Cr · 751Cr . ↑CMF6d</sub> | 1333.40 | 0.0% | +54.9% | 4d | SMA-OK | RS-OK | +6.39% |
| [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON)<br><sub>✓ SAFE . ↗456Cr · 316Cr . ↓CMF5d</sub> | 169.00 | -2.3% | +60.8% | 4d | SMA-OK | RS-OK | +0.63% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>✓ SAFE . ↘159Cr · 166Cr . ↑CMF30d</sub> | 380.85 | 0.0% | +62.3% | 4d | SMA-OK | RS-OK | +1.70% |
| [CGCL](https://in.tradingview.com/chart/?symbol=NSE:CGCL)<br><sub>✓ SAFE . →157Cr · 122Cr . ↑CMF3d</sub> | 245.17 | -12.4% | +61.3% | 4d | SMA-OK | RS-OK | -0.82% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>✓ SAFE . ↗158Cr · 110Cr . ↓CMF30d</sub> | 4895.00 | -0.5% | +133.9% | 4d | SMA-OK | RS-OK | +3.60% |
| [SOLARA](https://in.tradingview.com/chart/?symbol=NSE:SOLARA)<br><sub>✓ SAFE . ↗36Cr · 60Cr . ↑CMF2d</sub> | 767.75 | 0.0% | +80.4% | 4d | SMA-OK | RS-OK | +3.61% |
| [GALAPREC](https://in.tradingview.com/chart/?symbol=NSE:GALAPREC)<br><sub>✓ SAFE . ↗95Cr · 59Cr . ↑CMF2d</sub> | 1362.70 | -5.0% | +97.7% | 4d | SMA-OK | RS-OK | -2.66% |
| [NAUKRI](https://in.tradingview.com/chart/?symbol=NSE:NAUKRI)<br><sub>✓ SAFE . ↘130Cr · 49Cr . ↑CMF2d</sub> | 1261.00 | -8.5% | +36.2% | 4d | SMA-OK | RS-OK | +0.03% |
| [AVALON](https://in.tradingview.com/chart/?symbol=NSE:AVALON)<br><sub>✓ SAFE . ↘56Cr · 48Cr . ↑CMF8d</sub> | 2151.30 | -15.2% | +171.0% | 4d | SMA-OK | RS-OK | +2.33% |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP)<br><sub>✓ SAFE . ↗106Cr · 42Cr . ↑CMF3d</sub> | 800.60 | -0.4% | +66.5% | 4d | SMA-OK | RS-OK | -0.42% |
| [ROLEXRINGS](https://in.tradingview.com/chart/?symbol=NSE:ROLEXRINGS)<br><sub>✓ SAFE . ↗59Cr · 27Cr . ↓CMF9d</sub> | 207.25 | -5.0% | +86.7% | 4d | SMA-OK | RS-OK | +1.10% |
| [360ONE](https://in.tradingview.com/chart/?symbol=NSE:360ONE)<br><sub>⚠ CAUTION . →99Cr · 102Cr . ↑CMF22d</sub> | 1257.10 | -1.8% | +35.3% | 5d | SMA-OK | RS-OK | +1.09% |
| [AZAD](https://in.tradingview.com/chart/?symbol=NSE:AZAD)<br><sub>✓ SAFE . ↘131Cr · 113Cr . ↑CMF4d</sub> | 2723.00 | -11.1% | +99.3% | 8d | SMA-OK | RS-OK | +1.69% |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL)<br><sub>✓ SAFE . →371Cr · 527Cr . ↑CMF2d</sub> | 455.35 | -1.9% | +87.8% | 9d | SMA-OK | RS-OK | +1.58% |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA)<br><sub>✓ SAFE . →195Cr · 260Cr . ↑CMF12d</sub> | 1682.10 | -5.7% | +162.8% | 9d | SMA-OK | RS-OK | +5.46% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>✓ SAFE . ↗236Cr · 166Cr . ↑CMF23d</sub> | 415.25 | -3.0% | +43.9% | 9d | SMA-OK | RS-OK | +2.42% |
| [PERSISTENT](https://in.tradingview.com/chart/?symbol=NSE:PERSISTENT)<br><sub>✓ SAFE . ↘240Cr · 165Cr . ↑CMF30d</sub> | 6202.00 | -5.5% | +44.3% | 9d | SMA-OK | RS-OK | -1.43% |
| [ITCHOTELS](https://in.tradingview.com/chart/?symbol=NSE:ITCHOTELS)<br><sub>✓ SAFE . ↘107Cr · 154Cr . ↓CMF30d</sub> | 204.84 | 0.0% | +48.6% | 9d | SMA-OK | RS-OK | +1.78% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>✓ SAFE . ↘180Cr · 135Cr . ↑CMF0d</sub> | 19900.00 | -11.4% | +69.0% | 9d | SMA-OK | RS-OK | -0.45% |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL)<br><sub>✓ SAFE . ↘140Cr · 75Cr . ↑CMF6d</sub> | 141.70 | -8.0% | +78.1% | 9d | SMA-OK | RS-OK | +1.25% |
| [SETL](https://in.tradingview.com/chart/?symbol=NSE:SETL)<br><sub>✓ SAFE . ↗39Cr · 74Cr . ↑CMF9d</sub> | 501.80 | 0.0% | +375.0% | 9d | SMA-OK | RS-OK | +10.03% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>✓ SAFE . →94Cr · 69Cr . ↑CMF2d</sub> | 420.00 | 0.0% | +256.1% | 9d | SMA-OK | RS-OK | +1.61% |
| [BBOX](https://in.tradingview.com/chart/?symbol=NSE:BBOX)<br><sub>✓ SAFE . ↗363Cr · 49Cr . ↓CMF3d</sub> | 1026.00 | -8.7% | +129.5% | 9d | SMA-OK | RS-OK | -1.35% |
| [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR)<br><sub>✓ SAFE . ↘57Cr · 40Cr . ↑CMF12d</sub> | 1611.00 | 0.0% | +118.2% | 9d | SMA-OK | RS-OK | +4.27% |
| [PRIVISCL](https://in.tradingview.com/chart/?symbol=NSE:PRIVISCL)<br><sub>✓ SAFE . →52Cr · 35Cr . ↑CMF14d</sub> | 3903.30 | -1.4% | +49.2% | 9d | SMA-OK | RS-OK | -0.93% |
| [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN)<br><sub>✓ SAFE . ↗33Cr · 30Cr . ↑CMF19d</sub> | 121.00 | 0.0% | +89.1% | 9d | SMA-OK | RS-OK | +0.46% |
| [PNB](https://in.tradingview.com/chart/?symbol=NSE:PNB)<br><sub>✓ SAFE . ↘361Cr · 218Cr . ↑CMF30d</sub> | 144.49 | -7.0% | +49.5% | 10d | SMA-OK | RS-OK | +1.03% |
| [SUDEEPPHRM](https://in.tradingview.com/chart/?symbol=NSE:SUDEEPPHRM)<br><sub>✓ SAFE . →56Cr · 61Cr . ↑CMF30d</sub> | 1589.80 | -1.7% | +200.0% | 10d | SMA-OK | RS-OK | +0.94% |
| [ANGELONE](https://in.tradingview.com/chart/?symbol=NSE:ANGELONE)<br><sub>✓ SAFE . ↘368Cr · 244Cr . ↑CMF1d</sub> | 398.95 | -1.7% | +87.2% | 11d | SMA-OK | RS-OK | +1.40% |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT)<br><sub>✓ SAFE . ↘107Cr · 33Cr . ↑CMF12d</sub> | 1445.00 | -2.2% | +91.9% | 11d | SMA-OK | RS-OK | -0.37% |
| [AEGISLOG](https://in.tradingview.com/chart/?symbol=NSE:AEGISLOG)<br><sub>✓ SAFE . ↘77Cr · 89Cr . ↑CMF30d</sub> | 1392.60 | -6.5% | +136.9% | 12d | SMA-OK | RS-OK | +3.69% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>✓ SAFE . ↘152Cr · 71Cr . ↑CMF30d</sub> | 952.20 | -0.3% | +32.1% | 13d | SMA-OK | RS-OK | -0.03% |
| [AKUMS](https://in.tradingview.com/chart/?symbol=NSE:AKUMS)<br><sub>✓ SAFE . ↗49Cr · 64Cr . ↑CMF9d</sub> | 921.00 | 0.0% | +119.4% | 13d | SMA-OK | RS-OK | +3.72% |
| [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE)<br><sub>✓ SAFE . ↘106Cr · 225Cr . ↑CMF30d</sub> | 1706.00 | -9.8% | +51.4% | 14d | SMA-OK | RS-OK | -1.39% |
| [HAL](https://in.tradingview.com/chart/?symbol=NSE:HAL)<br><sub>✓ SAFE . ↘393Cr · 215Cr . ↑CMF30d</sub> | 5420.50 | -1.4% | +55.4% | 14d | SMA-OK | RS-OK | -1.18% |
| [PARAS](https://in.tradingview.com/chart/?symbol=NSE:PARAS)<br><sub>✓ SAFE . ↗598Cr · 147Cr . ↓CMF9d</sub> | 1514.00 | -1.3% | +159.0% | 14d | SMA-OK | RS-OK | -0.26% |
| [CPPLUS](https://in.tradingview.com/chart/?symbol=NSE:CPPLUS)<br><sub>✓ SAFE . →82Cr · 86Cr . ↑CMF7d</sub> | 4399.00 | -3.0% | +220.8% | 14d | SMA-OK | RS-OK | +1.36% |
| [AETHER](https://in.tradingview.com/chart/?symbol=NSE:AETHER)<br><sub>✓ SAFE . ↘59Cr · 57Cr . ↑CMF20d</sub> | 1995.00 | 0.0% | +139.6% | 14d | SMA-OK | RS-OK | +4.01% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>✓ SAFE . ↘44Cr · 53Cr . ↑CMF15d</sub> | 3559.00 | -0.3% | +95.4% | 14d | SMA-OK | RS-OK | +2.65% |
| [ASTRAMICRO](https://in.tradingview.com/chart/?symbol=NSE:ASTRAMICRO)<br><sub>✓ SAFE . ↗85Cr · 49Cr . ↑CMF1d</sub> | 1774.00 | -4.7% | +107.3% | 14d | SMA-OK | RS-OK | +0.57% |
| [NEULANDLAB](https://in.tradingview.com/chart/?symbol=NSE:NEULANDLAB)<br><sub>✓ SAFE . ↗120Cr · 45Cr . ↑CMF30d</sub> | 22920.00 | -4.5% | +98.4% | 14d | SMA-OK | RS-OK | +0.44% |
| [SAMBHV](https://in.tradingview.com/chart/?symbol=NSE:SAMBHV)<br><sub>✓ SAFE . ↘28Cr · 45Cr . ↑CMF17d</sub> | 184.20 | -1.2% | +123.8% | 14d | SMA-OK | RS-OK | +1.15% |
| [ONEPOINT](https://in.tradingview.com/chart/?symbol=NSE:ONEPOINT)<br><sub>✓ SAFE . →32Cr · 30Cr . ↑CMF6d</sub> | 93.30 | -1.3% | +125.4% | 14d | SMA-OK | RS-OK | -0.85% |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER)<br><sub>✓ SAFE . ↘41Cr · 49Cr . ↑CMF0d</sub> | 1734.00 | -0.8% | +191.4% | 15d | SMA-OK | RS-OK | +6.39% |
| [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH)<br><sub>✓ SAFE . ↗40Cr · 133Cr . ↑CMF0d</sub> | 1971.80 | -0.4% | +179.2% | 16d | SMA-OK | RS-OK | +9.67% |
| [GLAXO](https://in.tradingview.com/chart/?symbol=NSE:GLAXO)<br><sub>⚠ CAUTION . ↘23Cr · 32Cr . ↓CMF6d</sub> | 2819.90 | -9.2% | +34.1% | 16d | SMA-OK | RS-OK | +0.48% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>✓ SAFE . ↗178Cr · 1198Cr . ↑CMF20d</sub> | 2645.00 | 0.0% | +146.4% | 18d | SMA-OK | RS-OK | +10.67% |
| [WOCKPHARMA](https://in.tradingview.com/chart/?symbol=NSE:WOCKPHARMA)<br><sub>✓ SAFE . →303Cr · 188Cr . ↑CMF28d</sub> | 2245.00 | -9.9% | +104.0% | 18d | SMA-OK | RS-OK | -0.43% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>✓ SAFE . ↘126Cr · 106Cr . ↑CMF10d</sub> | 565.90 | -1.4% | +102.2% | 18d | SMA-OK | RS-OK | +4.37% |
| [ORCHPHARMA](https://in.tradingview.com/chart/?symbol=NSE:ORCHPHARMA)<br><sub>✓ SAFE . ↗21Cr · 34Cr . ↑CMF8d</sub> | 1129.00 | -2.7% | +134.0% | 18d | SMA-OK | RS-OK | +7.44% |
| [GROWW](https://in.tradingview.com/chart/?symbol=NSE:GROWW)<br><sub>✓ SAFE . ↘555Cr · 379Cr . ↑CMF0d</sub> | 236.75 | -1.8% | +65.7% | 20d | SMA-OK | RS-OK | +0.74% |
| [POONAWALLA](https://in.tradingview.com/chart/?symbol=NSE:POONAWALLA)<br><sub>✓ SAFE . ↘81Cr · 117Cr . ↑CMF30d</sub> | 536.00 | 0.0% | +45.5% | 21d | SMA-OK | RS-OK | +2.83% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>✓ SAFE . ↘106Cr · 99Cr . ↑CMF0d</sub> | 1414.50 | -2.2% | +39.6% | 21d | SMA-OK | RS-OK | -2.04% |
| [PETRONET](https://in.tradingview.com/chart/?symbol=NSE:PETRONET)<br><sub>✓ SAFE . →99Cr · 51Cr . ↑CMF30d</sub> | 333.00 | -3.9% | +39.9% | 21d | SMA-OK | RS-OK | +1.35% |
| [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL)<br><sub>✓ SAFE . ↘64Cr · 43Cr . ↑CMF6d</sub> | 465.00 | -7.0% | +59.8% | 22d | SMA-OK | RS-OK | +3.18% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>✓ SAFE . ↘132Cr · 231Cr . ↑CMF30d . DEL40%(T-1)</sub> | 381.00 | 0.0% | +215.9% | 23d | SMA-OK | RS-OK | +7.20% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>✓ SAFE . ↗119Cr · 70Cr . ↓CMF3d</sub> | 359.00 | -4.5% | +99.6% | 23d | SMA-OK | RS-OK | -2.56% |
| [BEML](https://in.tradingview.com/chart/?symbol=NSE:BEML)<br><sub>✓ SAFE . ↘221Cr · 47Cr . ↑CMF14d</sub> | 2316.00 | -5.9% | +69.1% | 23d | SMA-OK | RS-OK | -1.32% |
| [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN)<br><sub>✓ SAFE . →71Cr · 34Cr . ↑CMF30d</sub> | 13545.00 | -0.4% | +106.9% | 23d | SMA-OK | RS-OK | +1.42% |
| [INDIGO](https://in.tradingview.com/chart/?symbol=NSE:INDIGO)<br><sub>✓ SAFE . ↘390Cr · 476Cr . ↑CMF1d</sub> | 5725.50 | -1.3% | +45.2% | 25d | SMA-OK | RS-OK | -1.13% |
| [PDSL](https://in.tradingview.com/chart/?symbol=NSE:PDSL)<br><sub>✓ SAFE . ↘28Cr · 48Cr . ↑CMF30d</sub> | 463.80 | -4.7% | +82.7% | 25d | SMA-OK | RS-OK | +5.41% |
| [URBANCO](https://in.tradingview.com/chart/?symbol=NSE:URBANCO)<br><sub>✓ SAFE . ↘131Cr · 87Cr . ↑CMF24d</sub> | 192.00 | -2.7% | +86.4% | 26d | SMA-OK | RS-OK | -0.44% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>✓ SAFE . ↗72Cr · 82Cr . ↑CMF0d</sub> | 1121.50 | 0.0% | +73.5% | 27d | SMA-OK | RS-OK | +3.46% |
| [MANAKCOAT](https://in.tradingview.com/chart/?symbol=NSE:MANAKCOAT)<br><sub>✓ SAFE . ↗87Cr · 58Cr . ↑CMF3d</sub> | 204.30 | 0.0% | +111.2% | 27d | SMA-OK | RS-OK | +4.77% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>✓ SAFE . ↘597Cr · 381Cr . ↑CMF28d</sub> | 705.20 | -0.8% | +113.2% | 28d | SMA-OK | RS-OK | +0.34% |
| [MOTILALOFS](https://in.tradingview.com/chart/?symbol=NSE:MOTILALOFS)<br><sub>✓ SAFE . ↗208Cr · 359Cr . ↑CMF29d</sub> | 1285.00 | -1.7% | +104.6% | 28d | SMA-OK | RS-OK | +2.15% |
| [SHALPAINTS](https://in.tradingview.com/chart/?symbol=NSE:SHALPAINTS)<br><sub>✓ SAFE . ↗216Cr · 151Cr . ↓CMF17d</sub> | 148.40 | 0.0% | +311.3% | 28d | SMA-OK | RS-OK | +0.78% |
| [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA)<br><sub>✓ SAFE . →168Cr · 144Cr . ↑CMF26d</sub> | 686.05 | -4.3% | +189.3% | 28d | SMA-OK | RS-OK | -4.32% |
| [DLF](https://in.tradingview.com/chart/?symbol=NSE:DLF)<br><sub>✓ SAFE . ↘174Cr · 110Cr . ↑CMF30d</sub> | 805.00 | -0.7% | +59.7% | 28d | SMA-OK | RS-OK | +1.04% |
| [RKFORGE](https://in.tradingview.com/chart/?symbol=NSE:RKFORGE)<br><sub>✓ SAFE . ↗103Cr · 84Cr . ↑CMF3d</sub> | 926.95 | 0.0% | +100.3% | 28d | SMA-OK | RS-OK | +2.23% |
| [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON)<br><sub>✓ SAFE . →54Cr · 67Cr . ↑CMF30d</sub> | 2149.30 | 0.0% | +241.0% | 28d | SMA-OK | RS-OK | +0.06% |
| [JYOTICNC](https://in.tradingview.com/chart/?symbol=NSE:JYOTICNC)<br><sub>✓ SAFE . →71Cr · 36Cr . ↑CMF30d</sub> | 1167.30 | -2.0% | +99.4% | 28d | SMA-OK | RS-OK | +3.25% |
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE)<br><sub>✓ SAFE . ↘27Cr · 33Cr . ↑CMF15d</sub> | 1340.00 | -1.2% | +78.9% | 28d | SMA-OK | RS-OK | +1.52% |
| [ENGINERSIN](https://in.tradingview.com/chart/?symbol=NSE:ENGINERSIN)<br><sub>✓ SAFE . →92Cr · 33Cr . ↓CMF12d</sub> | 298.80 | -6.1% | +81.6% | 28d | SMA-OK | RS-OK | -0.73% |
| [MEDANTA](https://in.tradingview.com/chart/?symbol=NSE:MEDANTA)<br><sub>✓ SAFE . →45Cr · 27Cr . ↑CMF0d</sub> | 1531.30 | 0.0% | +59.3% | 28d | SMA-OK | RS-OK | +2.09% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>✓ SAFE . ↗162Cr · 1114Cr . ↑CMF24d</sub> | 558.95 | 0.0% | +118.1% | 30d | SMA-OK | RS-OK | +4.69% |
| [MANKIND](https://in.tradingview.com/chart/?symbol=NSE:MANKIND)<br><sub>✓ SAFE . →110Cr · 172Cr . ↑CMF15d</sub> | 2819.00 | -0.5% | +46.3% | 31d | SMA-OK | RS-OK | +0.11% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>✓ SAFE . ↗135Cr · 69Cr . ↑CMF30d</sub> | 5605.00 | -1.0% | +88.7% | 31d | SMA-OK | RS-OK | +1.89% |
| [ANTHEM](https://in.tradingview.com/chart/?symbol=NSE:ANTHEM)<br><sub>✓ SAFE . ↗173Cr · 33Cr . ↓CMF7d</sub> | 1038.00 | -6.0% | +76.6% | 31d | SMA-OK | RS-OK | +1.37% |
| [MCX](https://in.tradingview.com/chart/?symbol=NSE:MCX)<br><sub>✓ SAFE . ↘803Cr · 976Cr . ↑CMF30d</sub> | 4053.00 | -1.7% | +103.9% | 32d | SMA-OK | RS-OK | +2.35% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>✓ SAFE . ↗361Cr · 715Cr . ↑CMF30d</sub> | 3300.00 | 0.0% | +71.8% | 33d | SMA-OK | RS-OK | +5.43% |
| [SANSERA](https://in.tradingview.com/chart/?symbol=NSE:SANSERA)<br><sub>✓ SAFE . ↗136Cr · 123Cr . ↑CMF26d</sub> | 5250.00 | -3.1% | +218.9% | 33d | SMA-OK | RS-OK | -0.76% |
| [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN)<br><sub>✓ SAFE . ↘35Cr · 50Cr . ↑CMF0d</sub> | 704.00 | -0.6% | +66.2% | 33d | SMA-OK | RS-OK | +3.03% |
| [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL)<br><sub>✓ SAFE . ↘39Cr · 33Cr . ↑CMF30d</sub> | 704.70 | 0.0% | +213.9% | 33d | SMA-OK | RS-OK | +4.51% |
| [SAILIFE](https://in.tradingview.com/chart/?symbol=NSE:SAILIFE)<br><sub>✓ SAFE . ↗212Cr · 185Cr . ↑CMF2d</sub> | 2157.80 | 0.0% | +171.4% | 34d | SMA-OK | RS-OK | +4.29% |
| [NAVINFLUOR](https://in.tradingview.com/chart/?symbol=NSE:NAVINFLUOR)<br><sub>✓ SAFE . →223Cr · 171Cr . ↑CMF30d</sub> | 11935.00 | 0.0% | +109.4% | 34d | SMA-OK | RS-OK | +2.18% |
| [AUROPHARMA](https://in.tradingview.com/chart/?symbol=NSE:AUROPHARMA)<br><sub>✓ SAFE . ↘183Cr · 148Cr . ↑CMF30d</sub> | 1915.00 | -0.2% | +70.7% | 34d | SMA-OK | RS-OK | +2.13% |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL)<br><sub>✓ SAFE . →55Cr · 66Cr . ↓CMF15d</sub> | 1253.90 | 0.0% | +54.6% | 34d | SMA-OK | RS-OK | +0.89% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>✓ SAFE . ↘95Cr · 86Cr . ↑CMF0d</sub> | 2315.00 | -0.7% | +56.7% | 35d | SMA-OK | RS-OK | +1.27% |
| [BOSCHLTD](https://in.tradingview.com/chart/?symbol=NSE:BOSCHLTD)<br><sub>✓ SAFE . →314Cr · 270Cr . ↑CMF30d</sub> | 57985.00 | -0.5% | +101.7% | 36d | SMA-OK | RS-OK | +0.49% |
| [PPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:PPLPHARMA)<br><sub>✓ SAFE . ↘124Cr · 75Cr . ↑CMF30d</sub> | 267.33 | -2.3% | +100.6% | 36d | SMA-OK | RS-OK | -0.40% |
| [DIVISLAB](https://in.tradingview.com/chart/?symbol=NSE:DIVISLAB)<br><sub>✓ SAFE . ↘633Cr · 641Cr . ↑CMF30d</sub> | 12742.00 | -1.2% | +118.9% | 37d | SMA-OK | RS-OK | +1.30% |
| [SONACOMS](https://in.tradingview.com/chart/?symbol=NSE:SONACOMS)<br><sub>✓ SAFE . ↘168Cr · 133Cr . ↑CMF30d</sub> | 1003.00 | 0.0% | +125.7% | 37d | SMA-OK | RS-OK | +2.24% |
| [GLAND](https://in.tradingview.com/chart/?symbol=NSE:GLAND)<br><sub>⚠ CAUTION . →81Cr · 111Cr . ↓CMF4d</sub> | 3348.00 | -4.5% | +109.7% | 37d | SMA-OK | RS-OK | +0.75% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>✓ SAFE . →79Cr · 55Cr . ↑CMF3d</sub> | 1193.00 | -2.1% | +101.5% | 37d | SMA-OK | RS-OK | +4.65% |
| [ATHERENERG](https://in.tradingview.com/chart/?symbol=NSE:ATHERENERG)<br><sub>✓ SAFE . →363Cr · 800Cr . ↑CMF2d</sub> | 2155.10 | 0.0% | +258.4% | 38d | SMA-OK | RS-OK | +5.28% |
| [ETERNAL](https://in.tradingview.com/chart/?symbol=NSE:ETERNAL)<br><sub>⚠ CAUTION . →950Cr · 791Cr . ↑CMF30d</sub> | 412.40 | 0.0% | +91.2% | 38d | SMA-OK | RS-OK | +1.15% |
| [ACUTAAS](https://in.tradingview.com/chart/?symbol=NSE:ACUTAAS)<br><sub>✓ SAFE . ↘145Cr · 83Cr . ↑CMF12d</sub> | 4205.90 | -3.2% | +162.5% | 38d | SMA-OK | RS-OK | +0.28% |
| [INDHOTEL](https://in.tradingview.com/chart/?symbol=NSE:INDHOTEL)<br><sub>✓ SAFE . ↘260Cr · 485Cr . ↑CMF30d</sub> | 888.00 | -3.6% | +55.5% | 40d | SMA-OK | RS-OK | -2.09% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>✓ SAFE . ↘485Cr · 338Cr . ↑CMF30d</sub> | 2260.00 | -1.5% | +110.4% | 40d | SMA-OK | RS-OK | +0.18% |
| [PVRINOX](https://in.tradingview.com/chart/?symbol=NSE:PVRINOX)<br><sub>✓ SAFE . →109Cr · 173Cr . ↓CMF12d</sub> | 1740.00 | 0.0% | +89.4% | 54d | SMA-OK | RS-OK | +1.16% |
| [CUPID](https://in.tradingview.com/chart/?symbol=NSE:CUPID)<br><sub>✓ SAFE . ↗730Cr · 311Cr . ↑CMF24d</sub> | 432.55 | -8.0% | +474.4% | 59d | SMA-OK | RS-OK | -2.38% |
| [GCSL](https://in.tradingview.com/chart/?symbol=NSE:GCSL)<br><sub>✓ SAFE . ↗33Cr · 31Cr . ↑CMF9d . DEL49%(T-1)</sub> | 891.15 | -1.5% | +216.4% | 67d | SMA-OK | RS-OK | -0.31% |
| [SHREEJISPG](https://in.tradingview.com/chart/?symbol=NSE:SHREEJISPG)<br><sub>✓ SAFE . ↗106Cr · 243Cr . ↓CMF10d</sub> | 914.90 | -1.6% | +198.6% | 74d | SMA-OK | RS-OK | +3.60% |
| [SBC](https://in.tradingview.com/chart/?symbol=NSE:SBC)<br><sub>✓ SAFE . →117Cr · 110Cr . ↑CMF3d</sub> | 83.30 | 0.0% | +202.4% | 75d | SMA-OK | RS-OK | +0.36% |
| [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA)<br><sub>✓ SAFE . →45Cr · 102Cr . ↑CMF5d</sub> | 779.50 | 0.0% | +99.1% | 84d | SMA-OK | RS-OK | +1.12% |
| [WELSPUNLIV](https://in.tradingview.com/chart/?symbol=NSE:WELSPUNLIV)<br><sub>✓ SAFE . ↘115Cr · 87Cr . ↑CMF0d</sub> | 291.65 | 0.0% | +169.2% | 90d | SMA-OK | RS-OK | +1.83% |
| [RATNAVEER](https://in.tradingview.com/chart/?symbol=NSE:RATNAVEER)<br><sub>✓ SAFE . ↘123Cr · 145Cr . ↑CMF12d</sub> | 512.55 | -0.9% | +290.4% | 102d | SMA-OK | RS-OK | -0.38% |
| [LAURUSLABS](https://in.tradingview.com/chart/?symbol=NSE:LAURUSLABS)<br><sub>✓ SAFE . →608Cr · 562Cr . ↑CMF30d</sub> | 2739.00 | -3.2% | +194.5% | 149d | SMA-OK | RS-OK | +2.66% |

### By Trend Age

**<2 WEEKS** (50)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:360ONE,NSE:ARFIN,NSE:ARROWGREEN,NSE:AVALON,NSE:AZAD,NSE:BAJAJHCARE,NSE:BBOX,NSE:BECTORFOOD,NSE:BHEL,NSE:BLUESTONE,NSE:BSE,NSE:CENTUM,NSE:CGCL,NSE:DIACABS,NSE:EMCURE,NSE:GABRIEL,NSE:GALAPREC,NSE:GMMPFAUDLR,NSE:GRAPHITE,NSE:HLEGLAS,NSE:IPCALAB,NSE:ITCHOTELS,NSE:LALPATHLAB,NSE:LENSKART,NSE:LGEINDIA,NSE:LODHA,NSE:MINDACORP,NSE:MOTHERSON,NSE:NAUKRI,NSE:NYKAA,NSE:PERSISTENT,NSE:PNB,NSE:PRIVISCL,NSE:PROTEAN,NSE:PTCIL,NSE:PWL,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:SETL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARA,NSE:SOLARINDS,NSE:SSWL,NSE:STARHEALTH,NSE:SUDEEPPHRM,NSE:SYRMA,NSE:TFCILTD,NSE:TORNTPHARM,NSE:ZYDUSLIFE
```

**2-4 WEEKS** (26)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AEGISLOG,NSE:AETHER,NSE:AKUMS,NSE:ANGELONE,NSE:ASTRAMICRO,NSE:COHANCE,NSE:CPPLUS,NSE:CYIENT,NSE:GLAXO,NSE:GROWW,NSE:HAL,NSE:INOXINDIA,NSE:MARICO,NSE:NEULANDLAB,NSE:ONEPOINT,NSE:ORCHPHARMA,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:PRESTIGE,NSE:QPOWER,NSE:SAMBHV,NSE:SHAILY,NSE:UNIMECH,NSE:UNOMINDA,NSE:WOCKPHARMA
```

**1-2 MONTHS** (46)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AARTIPHARM,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BEML,NSE:BOSCHLTD,NSE:COFORGE,NSE:CRAFTSMAN,NSE:DIVISLAB,NSE:DLF,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GLAND,NSE:GLENMARK,NSE:GREAVESCOT,NSE:HONASA,NSE:ICIL,NSE:IGIL,NSE:INDGN,NSE:INDHOTEL,NSE:INDIGO,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:MANAKCOAT,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:PARAGMILK,NSE:PDSL,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA,NSE:URBANCO
```

**2-3 MONTHS** (2)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:CUPID,NSE:PVRINOX
```

**3-6 MONTHS** (6)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:GCSL,NSE:RATNAVEER,NSE:SBC,NSE:SHREEJISPG,NSE:THELEELA,NSE:WELSPUNLIV
```

**6+ MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LAURUSLABS
```
---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
