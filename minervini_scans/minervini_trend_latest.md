> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# Minervini Trend Template Scan - 2026-12-29
*Generated 2026-12-29 15:50 IST*

### Additions / Deletions vs previous run
| Additions | Deletions |
|-----------|-----------|
| [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL) | [AEGISVOPAK](https://in.tradingview.com/chart/?symbol=NSE:AEGISVOPAK) |
| [AGARWALEYE](https://in.tradingview.com/chart/?symbol=NSE:AGARWALEYE) | [ARIS](https://in.tradingview.com/chart/?symbol=NSE:ARIS) |
| [ALIVUS](https://in.tradingview.com/chart/?symbol=NSE:ALIVUS) | [AZAD](https://in.tradingview.com/chart/?symbol=NSE:AZAD) |
| [BECTORFOOD](https://in.tradingview.com/chart/?symbol=NSE:BECTORFOOD) | [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE) |
| [BELRISE](https://in.tradingview.com/chart/?symbol=NSE:BELRISE) | [FILATEX](https://in.tradingview.com/chart/?symbol=NSE:FILATEX) |
| [FOSECOIND](https://in.tradingview.com/chart/?symbol=NSE:FOSECOIND) | [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL) |
| [GABRIEL](https://in.tradingview.com/chart/?symbol=NSE:GABRIEL) | [JAYNECOIND](https://in.tradingview.com/chart/?symbol=NSE:JAYNECOIND) |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL) | [KRISHNADEF](https://in.tradingview.com/chart/?symbol=NSE:KRISHNADEF) |
| [MEESHO](https://in.tradingview.com/chart/?symbol=NSE:MEESHO) | [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST) |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP) | [NRBBEARING](https://in.tradingview.com/chart/?symbol=NSE:NRBBEARING) |
| [NRAIL](https://in.tradingview.com/chart/?symbol=NSE:NRAIL) | [PERSISTENT](https://in.tradingview.com/chart/?symbol=NSE:PERSISTENT) |
| [SAMBHV](https://in.tradingview.com/chart/?symbol=NSE:SAMBHV) | [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE) |
| [SHALPAINTS](https://in.tradingview.com/chart/?symbol=NSE:SHALPAINTS) | [PROTEAN](https://in.tradingview.com/chart/?symbol=NSE:PROTEAN) |
| [SHARDAMOTR](https://in.tradingview.com/chart/?symbol=NSE:SHARDAMOTR) | [QUADFUTURE](https://in.tradingview.com/chart/?symbol=NSE:QUADFUTURE) |
| [VADILALIND](https://in.tradingview.com/chart/?symbol=NSE:VADILALIND) | [REGAAL](https://in.tradingview.com/chart/?symbol=NSE:REGAAL) |
| [VENUSPIPES](https://in.tradingview.com/chart/?symbol=NSE:VENUSPIPES) | [ROSSTECH](https://in.tradingview.com/chart/?symbol=NSE:ROSSTECH) |
| [WELCORP](https://in.tradingview.com/chart/?symbol=NSE:WELCORP) | [SOLARA](https://in.tradingview.com/chart/?symbol=NSE:SOLARA) |
|  | [SSWL](https://in.tradingview.com/chart/?symbol=NSE:SSWL) |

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

**Qualifying: 124**

### Trend Template Qualifiers

**TradingView watchlist** *(sectioned by trend age — paste into TV import)*
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###<2 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ABCAPITAL,NSE:AEROFLEX,NSE:ALIVUS,NSE:APOLLOHOSP,NSE:BAJAJHCARE,NSE:BAJAJHLDNG,NSE:BECTORFOOD,NSE:BELRISE,NSE:BLUESTONE,NSE:CEMPRO,NSE:FOSECOIND,NSE:GABRIEL,NSE:GLAXO,NSE:GOKEX,NSE:HARSHA,NSE:LENSKART,NSE:LODHA,NSE:MEESHO,NSE:NRAIL,NSE:ROLEXRINGS,NSE:SHALPAINTS,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARINDS,NSE:STARHEALTH,NSE:TIMETECHNO,NSE:TORNTPHARM,NSE:VADILALIND,NSE:VENUSPIPES,NSE:WELCORP,NSE:ZENTEC,###2-4 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:360ONE,NSE:AEGISLOG,NSE:AETHER,NSE:AKUMS,NSE:ANGELONE,NSE:ARFIN,NSE:ASTRAMICRO,NSE:AVALON,NSE:BBOX,NSE:BHEL,NSE:BSE,NSE:CENTUM,NSE:CPPLUS,NSE:CYIENT,NSE:DIACABS,NSE:GALAPREC,NSE:GMMPFAUDLR,NSE:HAL,NSE:ITCHOTELS,NSE:MARICO,NSE:METROPOLIS,NSE:MINDACORP,NSE:MOTHERSON,NSE:NEULANDLAB,NSE:NYKAA,NSE:PARAS,NSE:PNB,NSE:PRIVISCL,NSE:PWL,NSE:RBLBANK,NSE:SAMBHV,NSE:SHAILY,NSE:SUDEEPPHRM,NSE:SYRMA,NSE:ZYDUSLIFE,###1-2 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ACE,NSE:AGARWALEYE,NSE:ANTHEM,NSE:APLLTD,NSE:AUROPHARMA,NSE:BEML,NSE:COHANCE,NSE:CRAFTSMAN,NSE:DLF,NSE:ENGINERSIN,NSE:FINEORG,NSE:FLUOROCHEM,NSE:GLENMARK,NSE:GREAVESCOT,NSE:GROWW,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INOXINDIA,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:LTTS,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:PARAGMILK,NSE:PETRONET,NSE:PHOENIXLTD,NSE:POONAWALLA,NSE:QPOWER,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHARDAMOTR,NSE:STYLEBAAZA,NSE:UNOMINDA,NSE:URBANCO,NSE:WOCKPHARMA,###2-3 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AARTIPHARM,NSE:ABDL,NSE:ACUTAAS,NSE:ATHERENERG,NSE:COFORGE,NSE:DIVISLAB,NSE:ETERNAL,NSE:GLAND,NSE:INDHOTEL,NSE:LUMAXTECH,NSE:PPLPHARMA,NSE:SONACOMS,###3-6 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:SBC,NSE:THELEELA,NSE:WELSPUNLIV,###6+ MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:LAURUSLABS
```

| Symbol | Close | %off 52wk-high | %above 52wk-low | Age | SMA stack | RS gate | Day chg% |
|--------|------:|----------------:|------------------:|----:|:---------:|:-------:|--------:|
| [GLAXO](https://in.tradingview.com/chart/?symbol=NSE:GLAXO)<br><sub>⚠ CAUTION . ↗48Cr · 228Cr . ↓CMF13d</sub> | 2893.50 | -6.9% | +37.6% | 0d | SMA-OK | RS-OK | +2.75% |
| [SHALPAINTS](https://in.tradingview.com/chart/?symbol=NSE:SHALPAINTS)<br><sub>✓ SAFE . ↗245Cr · 155Cr . ↓CMF24d . DEL37%(T-1)</sub> | 127.06 | -18.2% | +252.2% | 0d | SMA-OK | RS-OK | +9.98% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>✓ SAFE . →183Cr · 130Cr . ↓CMF6d</sub> | 19780.00 | -11.9% | +64.4% | 0d | SMA-OK | RS-OK | +0.89% |
| [WELCORP](https://in.tradingview.com/chart/?symbol=NSE:WELCORP)<br><sub>✓ SAFE . ↘99Cr · 89Cr . ↓CMF2d</sub> | 2351.00 | -17.3% | +225.7% | 0d | SMA-OK | RS-OK | +2.40% |
| [GABRIEL](https://in.tradingview.com/chart/?symbol=NSE:GABRIEL)<br><sub>✓ SAFE . ↗55Cr · 35Cr . ↓CMF2d</sub> | 1482.00 | -9.7% | +80.1% | 0d | SMA-OK | RS-OK | +3.06% |
| [ROLEXRINGS](https://in.tradingview.com/chart/?symbol=NSE:ROLEXRINGS)<br><sub>✓ SAFE . ↘37Cr · 28Cr . ↓CMF16d</sub> | 194.00 | -11.1% | +74.8% | 0d | SMA-OK | RS-OK | +1.55% |
| [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG)<br><sub>⚠ CAUTION . ↘36Cr · 24Cr . ↓CMF9d</sub> | 11600.00 | -8.3% | +32.6% | 0d | SMA-OK | RS-OK | -0.43% |
| [BELRISE](https://in.tradingview.com/chart/?symbol=NSE:BELRISE)<br><sub>✓ SAFE . ↗843Cr · 355Cr . ↑CMF5d</sub> | 287.96 | -1.6% | +82.1% | 1d | SMA-OK | RS-OK | -0.74% |
| [ABCAPITAL](https://in.tradingview.com/chart/?symbol=NSE:ABCAPITAL)<br><sub>⚠ CAUTION . ↘61Cr · 52Cr . ↓CMF0d</sub> | 404.65 | -5.3% | +38.5% | 2d | SMA-OK | RS-OK | +0.10% |
| [VENUSPIPES](https://in.tradingview.com/chart/?symbol=NSE:VENUSPIPES)<br><sub>✓ SAFE . ↗22Cr · 24Cr . ↑CMF0d</sub> | 1837.00 | -19.5% | +105.5% | 2d | SMA-OK | RS-OK | +1.55% |
| [FOSECOIND](https://in.tradingview.com/chart/?symbol=NSE:FOSECOIND)<br><sub>✓ SAFE . ↘5Cr · 20Cr . ↓CMF19d</sub> | 6008.00 | -12.2% | +38.2% | 2d | SMA-OK | RS-OK | -0.69% |
| [TIMETECHNO](https://in.tradingview.com/chart/?symbol=NSE:TIMETECHNO)<br><sub>✓ SAFE . ↗76Cr · 135Cr . ↑CMF11d</sub> | 208.47 | -3.6% | +34.3% | 3d | SMA-OK | RS-OK | +1.37% |
| [GOKEX](https://in.tradingview.com/chart/?symbol=NSE:GOKEX)<br><sub>✓ SAFE . ↘115Cr · 43Cr . ↓CMF9d</sub> | 921.70 | -3.1% | +70.1% | 3d | SMA-OK | RS-OK | +0.15% |
| [ZENTEC](https://in.tradingview.com/chart/?symbol=NSE:ZENTEC)<br><sub>✓ SAFE . ↘82Cr · 38Cr . ↓CMF2d</sub> | 1822.80 | -10.4% | +48.4% | 5d | SMA-OK | RS-OK | -2.26% |
| [LENSKART](https://in.tradingview.com/chart/?symbol=NSE:LENSKART)<br><sub>✓ SAFE . ↗303Cr · 202Cr . ↓CMF0d</sub> | 715.45 | -3.9% | +68.8% | 6d | SMA-OK | RS-OK | -0.54% |
| [LODHA](https://in.tradingview.com/chart/?symbol=NSE:LODHA)<br><sub>✓ SAFE . ↘145Cr · 73Cr . ↓CMF15d</sub> | 1193.00 | -9.4% | +76.2% | 6d | SMA-OK | RS-OK | -0.83% |
| [SHILPAMED](https://in.tradingview.com/chart/?symbol=NSE:SHILPAMED)<br><sub>✓ SAFE . ↘62Cr · 73Cr . ↓CMF0d</sub> | 980.00 | -8.7% | +267.0% | 6d | SMA-OK | RS-OK | -0.91% |
| [BLUESTONE](https://in.tradingview.com/chart/?symbol=NSE:BLUESTONE)<br><sub>✓ SAFE . →40Cr · 66Cr . ↑CMF10d</sub> | 790.00 | -15.1% | +95.8% | 6d | SMA-OK | RS-OK | +0.00% |
| [NRAIL](https://in.tradingview.com/chart/?symbol=NSE:NRAIL)<br><sub>✓ SAFE . ↗12Cr · 48Cr . ↓CMF2d</sub> | 753.00 | -2.7% | +93.6% | 6d | SMA-OK | RS-OK | +6.81% |
| [AEROFLEX](https://in.tradingview.com/chart/?symbol=NSE:AEROFLEX)<br><sub>✓ SAFE . ↗140Cr · 44Cr . ↓CMF30d</sub> | 507.80 | -11.5% | +219.8% | 6d | SMA-OK | RS-OK | -0.91% |
| [HARSHA](https://in.tradingview.com/chart/?symbol=NSE:HARSHA)<br><sub>✓ SAFE . ↗170Cr · 41Cr . ↑CMF4d</sub> | 540.90 | 0.0% | +72.1% | 6d | SMA-OK | RS-OK | +1.29% |
| [SHRIPISTON](https://in.tradingview.com/chart/?symbol=NSE:SHRIPISTON)<br><sub>✓ SAFE . ↗75Cr · 41Cr . ↑CMF19d</sub> | 4687.00 | -1.3% | +76.4% | 6d | SMA-OK | RS-OK | +1.45% |
| [VADILALIND](https://in.tradingview.com/chart/?symbol=NSE:VADILALIND)<br><sub>✓ SAFE . →14Cr · 40Cr . ↑CMF13d</sub> | 8170.00 | 0.0% | +102.3% | 6d | SMA-OK | RS-OK | +3.76% |
| [ALIVUS](https://in.tradingview.com/chart/?symbol=NSE:ALIVUS)<br><sub>✓ SAFE . ↘28Cr · 38Cr . ↑CMF1d</sub> | 1550.10 | -0.6% | +80.0% | 6d | SMA-OK | RS-OK | +2.19% |
| [BECTORFOOD](https://in.tradingview.com/chart/?symbol=NSE:BECTORFOOD)<br><sub>✓ SAFE . ↘18Cr · 27Cr . ↓CMF0d</sub> | 221.52 | -15.9% | +32.5% | 6d | SMA-OK | RS-OK | -1.87% |
| [CEMPRO](https://in.tradingview.com/chart/?symbol=NSE:CEMPRO)<br><sub>⚠ CAUTION . ↗34Cr · 25Cr . ↑CMF16d</sub> | 1327.90 | -19.0% | +160.5% | 6d | SMA-OK | RS-OK | -3.36% |
| [APOLLOHOSP](https://in.tradingview.com/chart/?symbol=NSE:APOLLOHOSP)<br><sub>✓ SAFE . →299Cr · 229Cr . ↓CMF12d</sub> | 9460.00 | -2.7% | +39.3% | 7d | SMA-OK | RS-OK | -0.21% |
| [BAJAJHCARE](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHCARE)<br><sub>✓ SAFE . ↗341Cr · 1217Cr . ↑CMF23d</sub> | 523.00 | 0.0% | +90.2% | 8d | SMA-OK | RS-OK | +7.37% |
| [MEESHO](https://in.tradingview.com/chart/?symbol=NSE:MEESHO)<br><sub>✓ SAFE . ↘231Cr · 97Cr . ↑CMF0d</sub> | 264.30 | -3.6% | +96.1% | 9d | SMA-OK | RS-OK | -1.45% |
| [STARHEALTH](https://in.tradingview.com/chart/?symbol=NSE:STARHEALTH)<br><sub>✓ SAFE . →40Cr · 42Cr . ↑CMF22d</sub> | 648.70 | 0.0% | +52.6% | 9d | SMA-OK | RS-OK | +0.11% |
| [TORNTPHARM](https://in.tradingview.com/chart/?symbol=NSE:TORNTPHARM)<br><sub>⚠ CAUTION . →147Cr · 242Cr . ↑CMF30d</sub> | 5100.00 | -3.9% | +34.4% | 10d | SMA-OK | RS-OK | -1.33% |
| [BSE](https://in.tradingview.com/chart/?symbol=NSE:BSE)<br><sub>✓ SAFE . →1547Cr · 773Cr . ↑CMF8d</sub> | 4202.90 | -4.6% | +63.0% | 11d | SMA-OK | RS-OK | -0.29% |
| [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON)<br><sub>✓ SAFE . →359Cr · 297Cr . ↓CMF12d</sub> | 166.90 | -3.5% | +58.8% | 11d | SMA-OK | RS-OK | +0.69% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>✓ SAFE . →147Cr · 201Cr . ↑CMF30d</sub> | 370.65 | -4.2% | +57.9% | 11d | SMA-OK | RS-OK | -1.57% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>✓ SAFE . →157Cr · 143Cr . ↑CMF13d</sub> | 1305.00 | -2.2% | +51.6% | 11d | SMA-OK | RS-OK | +0.73% |
| [AVALON](https://in.tradingview.com/chart/?symbol=NSE:AVALON)<br><sub>✓ SAFE . →62Cr · 49Cr . ↑CMF15d</sub> | 2203.00 | -13.2% | +177.5% | 11d | SMA-OK | RS-OK | -0.32% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>✓ SAFE . ↘98Cr · 33Cr . ↑CMF4d</sub> | 5155.00 | -5.3% | +146.3% | 11d | SMA-OK | RS-OK | -0.40% |
| [GALAPREC](https://in.tradingview.com/chart/?symbol=NSE:GALAPREC)<br><sub>✓ SAFE . ↗133Cr · 28Cr . ↑CMF9d</sub> | 1485.00 | -2.9% | +115.4% | 11d | SMA-OK | RS-OK | -2.94% |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP)<br><sub>✓ SAFE . ↘59Cr · 23Cr . ↑CMF10d</sub> | 817.00 | -1.3% | +69.9% | 11d | SMA-OK | RS-OK | -0.73% |
| [360ONE](https://in.tradingview.com/chart/?symbol=NSE:360ONE)<br><sub>⚠ CAUTION . →92Cr · 123Cr . ↑CMF29d</sub> | 1289.70 | 0.0% | +38.8% | 12d | SMA-OK | RS-OK | +1.59% |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL)<br><sub>✓ SAFE . →349Cr · 351Cr . ↑CMF9d</sub> | 451.80 | -2.6% | +86.3% | 16d | SMA-OK | RS-OK | +0.40% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>✓ SAFE . ↘157Cr · 188Cr . ↑CMF30d</sub> | 412.45 | -3.6% | +42.9% | 16d | SMA-OK | RS-OK | +0.30% |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA)<br><sub>✓ SAFE . →206Cr · 134Cr . ↑CMF19d</sub> | 1620.50 | -9.1% | +153.1% | 16d | SMA-OK | RS-OK | +0.03% |
| [BBOX](https://in.tradingview.com/chart/?symbol=NSE:BBOX)<br><sub>✓ SAFE . ↘220Cr · 55Cr . ↓CMF0d</sub> | 984.80 | -12.4% | +120.2% | 16d | SMA-OK | RS-OK | -0.32% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>✓ SAFE . ↘62Cr · 50Cr . ↑CMF3d</sub> | 396.05 | -5.7% | +235.8% | 16d | SMA-OK | RS-OK | -0.84% |
| [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR)<br><sub>✓ SAFE . ↘47Cr · 48Cr . ↑CMF19d</sub> | 1506.00 | -7.5% | +104.0% | 16d | SMA-OK | RS-OK | +4.44% |
| [PRIVISCL](https://in.tradingview.com/chart/?symbol=NSE:PRIVISCL)<br><sub>✓ SAFE . ↗66Cr · 35Cr . ↑CMF21d</sub> | 4166.50 | -0.4% | +59.3% | 16d | SMA-OK | RS-OK | -0.06% |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL)<br><sub>✓ SAFE . ↘61Cr · 30Cr . ↑CMF13d</sub> | 141.02 | -8.4% | +77.2% | 16d | SMA-OK | RS-OK | +0.26% |
| [ITCHOTELS](https://in.tradingview.com/chart/?symbol=NSE:ITCHOTELS)<br><sub>✓ SAFE . ↘67Cr · 25Cr . ↓CMF30d</sub> | 197.10 | -3.8% | +43.0% | 16d | SMA-OK | RS-OK | +0.31% |
| [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN)<br><sub>✓ SAFE . →31Cr · 22Cr . ↑CMF26d</sub> | 113.25 | -8.3% | +74.1% | 16d | SMA-OK | RS-OK | -2.63% |
| [PNB](https://in.tradingview.com/chart/?symbol=NSE:PNB)<br><sub>✓ SAFE . ↘249Cr · 236Cr . ↑CMF4d</sub> | 140.95 | -9.3% | +45.8% | 17d | SMA-OK | RS-OK | -1.75% |
| [SUDEEPPHRM](https://in.tradingview.com/chart/?symbol=NSE:SUDEEPPHRM)<br><sub>✓ SAFE . →48Cr · 42Cr . ↑CMF30d</sub> | 1521.00 | -6.0% | +187.0% | 17d | SMA-OK | RS-OK | -4.97% |
| [ANGELONE](https://in.tradingview.com/chart/?symbol=NSE:ANGELONE)<br><sub>✓ SAFE . ↘236Cr · 208Cr . ↑CMF0d</sub> | 388.10 | -4.4% | +82.1% | 18d | SMA-OK | RS-OK | +2.13% |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT)<br><sub>✓ SAFE . ↘118Cr · 195Cr . ↑CMF19d</sub> | 1390.00 | -8.7% | +84.6% | 18d | SMA-OK | RS-OK | +0.77% |
| [AEGISLOG](https://in.tradingview.com/chart/?symbol=NSE:AEGISLOG)<br><sub>✓ SAFE . →141Cr · 126Cr . ↑CMF30d</sub> | 1553.00 | -1.3% | +164.1% | 19d | SMA-OK | RS-OK | +0.82% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>⚠ CAUTION . ↘97Cr · 101Cr . ↑CMF1d</sub> | 946.00 | -1.7% | +31.3% | 20d | SMA-OK | RS-OK | -1.06% |
| [AKUMS](https://in.tradingview.com/chart/?symbol=NSE:AKUMS)<br><sub>✓ SAFE . →45Cr · 37Cr . ↑CMF16d</sub> | 957.00 | -0.7% | +128.0% | 20d | SMA-OK | RS-OK | +2.16% |
| [HAL](https://in.tradingview.com/chart/?symbol=NSE:HAL)<br><sub>✓ SAFE . →566Cr · 839Cr . ↓CMF0d</sub> | 5452.00 | -5.4% | +56.3% | 21d | SMA-OK | RS-OK | -2.89% |
| [PARAS](https://in.tradingview.com/chart/?symbol=NSE:PARAS)<br><sub>✓ SAFE . ↘256Cr · 107Cr . ↓CMF16d</sub> | 1512.00 | -7.9% | +158.6% | 21d | SMA-OK | RS-OK | -0.07% |
| [ASTRAMICRO](https://in.tradingview.com/chart/?symbol=NSE:ASTRAMICRO)<br><sub>✓ SAFE . ↗133Cr · 94Cr . ↑CMF8d</sub> | 1814.00 | -4.4% | +112.0% | 21d | SMA-OK | RS-OK | -3.97% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>✓ SAFE . ↗88Cr · 89Cr . ↑CMF22d</sub> | 3918.00 | 0.0% | +115.1% | 21d | SMA-OK | RS-OK | +3.49% |
| [NEULANDLAB](https://in.tradingview.com/chart/?symbol=NSE:NEULANDLAB)<br><sub>✓ SAFE . ↘80Cr · 79Cr . ↑CMF30d</sub> | 23290.00 | -2.9% | +101.6% | 21d | SMA-OK | RS-OK | -0.47% |
| [AETHER](https://in.tradingview.com/chart/?symbol=NSE:AETHER)<br><sub>✓ SAFE . →75Cr · 57Cr . ↑CMF27d</sub> | 2102.00 | 0.0% | +152.4% | 21d | SMA-OK | RS-OK | +2.79% |
| [SAMBHV](https://in.tradingview.com/chart/?symbol=NSE:SAMBHV)<br><sub>✓ SAFE . →25Cr · 43Cr . ↑CMF24d</sub> | 181.55 | -3.5% | +120.6% | 21d | SMA-OK | RS-OK | -0.47% |
| [CPPLUS](https://in.tradingview.com/chart/?symbol=NSE:CPPLUS)<br><sub>✓ SAFE . →73Cr · 32Cr . ↑CMF14d</sub> | 4400.00 | -3.0% | +220.9% | 21d | SMA-OK | RS-OK | -0.08% |
| [METROPOLIS](https://in.tradingview.com/chart/?symbol=NSE:METROPOLIS)<br><sub>✓ SAFE . →27Cr · 29Cr . ↑CMF5d</sub> | 666.05 | 0.0% | +57.9% | 21d | SMA-OK | RS-OK | +0.85% |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER)<br><sub>✓ SAFE . ↘31Cr · 21Cr . ↑CMF4d</sub> | 1699.00 | -2.9% | +185.5% | 22d | SMA-OK | RS-OK | -2.91% |
| [WOCKPHARMA](https://in.tradingview.com/chart/?symbol=NSE:WOCKPHARMA)<br><sub>✓ SAFE . ↘161Cr · 108Cr . ↓CMF2d</sub> | 2255.00 | -9.5% | +104.9% | 25d | SMA-OK | RS-OK | -0.69% |
| [FINEORG](https://in.tradingview.com/chart/?symbol=NSE:FINEORG)<br><sub>✓ SAFE . ↗46Cr · 54Cr . ↑CMF18d</sub> | 7148.50 | -6.2% | +83.9% | 25d | SMA-OK | RS-OK | -6.19% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>✓ SAFE . ↘85Cr · 28Cr . ↑CMF17d . DEL50%(T-1)</sub> | 586.00 | -2.4% | +109.4% | 25d | SMA-OK | RS-OK | -2.33% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>✓ SAFE . ↗198Cr · 28Cr . ↑CMF27d</sub> | 2670.00 | -2.1% | +148.7% | 25d | SMA-OK | RS-OK | -0.30% |
| [SHARDAMOTR](https://in.tradingview.com/chart/?symbol=NSE:SHARDAMOTR)<br><sub>✓ SAFE . ↘14Cr · 69Cr . ↑CMF9d</sub> | 1165.80 | -0.9% | +64.7% | 26d | SMA-OK | RS-OK | -0.90% |
| [GROWW](https://in.tradingview.com/chart/?symbol=NSE:GROWW)<br><sub>✓ SAFE . →547Cr · 539Cr . ↑CMF7d</sub> | 246.50 | 0.0% | +65.2% | 27d | SMA-OK | RS-OK | +2.49% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>✓ SAFE . →119Cr · 190Cr . ↑CMF1d</sub> | 1410.00 | -2.5% | +39.2% | 28d | SMA-OK | RS-OK | +1.44% |
| [PETRONET](https://in.tradingview.com/chart/?symbol=NSE:PETRONET)<br><sub>✓ SAFE . ↘69Cr · 56Cr . ↑CMF30d</sub> | 341.25 | -1.5% | +43.4% | 28d | SMA-OK | RS-OK | -0.64% |
| [POONAWALLA](https://in.tradingview.com/chart/?symbol=NSE:POONAWALLA)<br><sub>✓ SAFE . →79Cr · 31Cr . ↑CMF30d</sub> | 517.50 | -4.4% | +40.5% | 28d | SMA-OK | RS-OK | -1.24% |
| [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS)<br><sub>✓ SAFE . →48Cr · 24Cr . ↑CMF19d</sub> | 4499.00 | -4.5% | +47.6% | 28d | SMA-OK | RS-OK | +0.13% |
| [BEML](https://in.tradingview.com/chart/?symbol=NSE:BEML)<br><sub>✓ SAFE . ↘129Cr · 77Cr . ↓CMF1d</sub> | 2420.00 | -1.7% | +76.7% | 30d | SMA-OK | RS-OK | +0.41% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>✓ SAFE . →106Cr · 50Cr . ↑CMF6d</sub> | 351.25 | -10.4% | +95.3% | 30d | SMA-OK | RS-OK | +1.37% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>✓ SAFE . ↘109Cr · 44Cr . ↑CMF30d</sub> | 351.50 | -7.7% | +191.4% | 30d | SMA-OK | RS-OK | -3.92% |
| [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN)<br><sub>✓ SAFE . ↘48Cr · 31Cr . ↑CMF30d</sub> | 13577.00 | -0.2% | +107.4% | 30d | SMA-OK | RS-OK | +1.32% |
| [AGARWALEYE](https://in.tradingview.com/chart/?symbol=NSE:AGARWALEYE)<br><sub>✓ SAFE . ↘16Cr · 42Cr . ↓CMF19d</sub> | 592.50 | -3.1% | +45.7% | 32d | SMA-OK | RS-OK | +2.00% |
| [URBANCO](https://in.tradingview.com/chart/?symbol=NSE:URBANCO)<br><sub>✓ SAFE . ↘172Cr · 99Cr . ↑CMF30d</sub> | 200.45 | -3.4% | +94.6% | 33d | SMA-OK | RS-OK | -0.69% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>✓ SAFE . →65Cr · 23Cr . ↑CMF7d</sub> | 1176.00 | -1.9% | +81.9% | 34d | SMA-OK | RS-OK | +0.85% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>✓ SAFE . ↘600Cr · 464Cr . ↑CMF30d</sub> | 725.25 | -0.2% | +119.2% | 35d | SMA-OK | RS-OK | +2.01% |
| [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA)<br><sub>✓ SAFE . ↗173Cr · 209Cr . ↑CMF30d</sub> | 567.40 | -20.9% | +139.3% | 35d | SMA-OK | RS-OK | -9.72% |
| [MOTILALOFS](https://in.tradingview.com/chart/?symbol=NSE:MOTILALOFS)<br><sub>✓ SAFE . →150Cr · 183Cr . ↑CMF30d</sub> | 1324.40 | 0.0% | +110.8% | 35d | SMA-OK | RS-OK | +2.51% |
| [ENGINERSIN](https://in.tradingview.com/chart/?symbol=NSE:ENGINERSIN)<br><sub>✓ SAFE . ↗205Cr · 136Cr . ↓CMF19d</sub> | 339.40 | -0.0% | +106.2% | 35d | SMA-OK | RS-OK | -0.01% |
| [RKFORGE](https://in.tradingview.com/chart/?symbol=NSE:RKFORGE)<br><sub>✓ SAFE . ↗102Cr · 69Cr . ↑CMF10d</sub> | 914.55 | -1.3% | +97.7% | 35d | SMA-OK | RS-OK | -0.16% |
| [DLF](https://in.tradingview.com/chart/?symbol=NSE:DLF)<br><sub>✓ SAFE . ↘136Cr · 66Cr . ↑CMF30d</sub> | 779.85 | -3.8% | +54.7% | 35d | SMA-OK | RS-OK | -0.55% |
| [MEDANTA](https://in.tradingview.com/chart/?symbol=NSE:MEDANTA)<br><sub>✓ SAFE . →63Cr · 50Cr . ↑CMF7d</sub> | 1606.00 | 0.0% | +67.1% | 35d | SMA-OK | RS-OK | +1.10% |
| [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON)<br><sub>✓ SAFE . ↗56Cr · 42Cr . ↑CMF30d</sub> | 2100.00 | -4.4% | +223.1% | 35d | SMA-OK | RS-OK | +2.89% |
| [JYOTICNC](https://in.tradingview.com/chart/?symbol=NSE:JYOTICNC)<br><sub>✓ SAFE . ↘47Cr · 37Cr . ↑CMF30d</sub> | 1183.40 | -0.6% | +102.1% | 35d | SMA-OK | RS-OK | -0.14% |
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE)<br><sub>✓ SAFE . ↗55Cr · 30Cr . ↑CMF22d</sub> | 1333.00 | -3.6% | +78.0% | 35d | SMA-OK | RS-OK | +0.81% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>✓ SAFE . ↗210Cr · 34Cr . ↑CMF30d</sub> | 565.00 | -2.0% | +114.0% | 37d | SMA-OK | RS-OK | -1.74% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>✓ SAFE . ↘62Cr · 78Cr . ↑CMF30d</sub> | 5259.00 | -7.1% | +77.1% | 38d | SMA-OK | RS-OK | -4.54% |
| [ANTHEM](https://in.tradingview.com/chart/?symbol=NSE:ANTHEM)<br><sub>✓ SAFE . ↘51Cr · 67Cr . ↓CMF14d</sub> | 1070.00 | -3.1% | +82.0% | 38d | SMA-OK | RS-OK | +0.66% |
| [MANKIND](https://in.tradingview.com/chart/?symbol=NSE:MANKIND)<br><sub>⚠ CAUTION . →89Cr · 40Cr . ↑CMF22d</sub> | 2820.00 | -0.9% | +46.3% | 38d | SMA-OK | RS-OK | -0.25% |
| [MCX](https://in.tradingview.com/chart/?symbol=NSE:MCX)<br><sub>✓ SAFE . →741Cr · 575Cr . ↑CMF30d</sub> | 3863.00 | -6.3% | +78.5% | 39d | SMA-OK | RS-OK | +1.05% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>✓ SAFE . ↗416Cr · 182Cr . ↑CMF30d</sub> | 3310.00 | -0.6% | +72.4% | 40d | SMA-OK | RS-OK | +1.51% |
| [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN)<br><sub>✓ SAFE . ↘34Cr · 45Cr . ↑CMF7d</sub> | 726.00 | 0.0% | +71.4% | 40d | SMA-OK | RS-OK | +1.60% |
| [SANSERA](https://in.tradingview.com/chart/?symbol=NSE:SANSERA)<br><sub>✓ SAFE . ↗128Cr · 39Cr . ↑CMF30d</sub> | 5287.20 | -2.5% | +221.1% | 40d | SMA-OK | RS-OK | -1.08% |
| [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL)<br><sub>✓ SAFE . ↘26Cr · 21Cr . ↑CMF30d</sub> | 679.50 | -4.0% | +202.7% | 40d | SMA-OK | RS-OK | -0.53% |
| [AUROPHARMA](https://in.tradingview.com/chart/?symbol=NSE:AUROPHARMA)<br><sub>✓ SAFE . →200Cr · 179Cr . ↑CMF30d</sub> | 1941.20 | -1.1% | +73.1% | 41d | SMA-OK | RS-OK | +0.47% |
| [SAILIFE](https://in.tradingview.com/chart/?symbol=NSE:SAILIFE)<br><sub>✓ SAFE . →177Cr · 124Cr . ↑CMF9d</sub> | 2225.00 | -1.1% | +179.9% | 41d | SMA-OK | RS-OK | +0.23% |
| [NAVINFLUOR](https://in.tradingview.com/chart/?symbol=NSE:NAVINFLUOR)<br><sub>✓ SAFE . ↘149Cr · 122Cr . ↑CMF30d</sub> | 11721.00 | -3.0% | +105.7% | 41d | SMA-OK | RS-OK | -1.30% |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL)<br><sub>✓ SAFE . ↘34Cr · 28Cr . ↑CMF3d</sub> | 1223.90 | -2.9% | +50.9% | 41d | SMA-OK | RS-OK | -0.44% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>✓ SAFE . →169Cr · 197Cr . ↑CMF3d</sub> | 2360.00 | 0.0% | +59.7% | 42d | SMA-OK | RS-OK | +0.64% |
| [LUMAXTECH](https://in.tradingview.com/chart/?symbol=NSE:LUMAXTECH)<br><sub>✓ SAFE . ↗74Cr · 246Cr . ↓CMF0d</sub> | 2743.00 | 0.0% | +113.1% | 43d | SMA-OK | RS-OK | +1.22% |
| [PPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:PPLPHARMA)<br><sub>✓ SAFE . ↘98Cr · 35Cr . ↑CMF30d</sub> | 269.91 | -1.9% | +102.5% | 43d | SMA-OK | RS-OK | -0.03% |
| [DIVISLAB](https://in.tradingview.com/chart/?symbol=NSE:DIVISLAB)<br><sub>✓ SAFE . →614Cr · 1065Cr . ↑CMF30d</sub> | 13220.00 | 0.0% | +127.1% | 44d | SMA-OK | RS-OK | +2.11% |
| [SONACOMS](https://in.tradingview.com/chart/?symbol=NSE:SONACOMS)<br><sub>✓ SAFE . →192Cr · 204Cr . ↑CMF30d</sub> | 1010.00 | 0.0% | +127.2% | 44d | SMA-OK | RS-OK | +0.80% |
| [GLAND](https://in.tradingview.com/chart/?symbol=NSE:GLAND)<br><sub>⚠ CAUTION . →88Cr · 51Cr . ↓CMF11d</sub> | 3326.00 | -5.2% | +108.3% | 44d | SMA-OK | RS-OK | -0.42% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>✓ SAFE . ↘46Cr · 25Cr . ↑CMF10d</sub> | 1183.00 | -4.8% | +99.8% | 44d | SMA-OK | RS-OK | -0.59% |
| [ETERNAL](https://in.tradingview.com/chart/?symbol=NSE:ETERNAL)<br><sub>⚠ CAUTION . →836Cr · 724Cr . ↑CMF30d</sub> | 410.90 | -0.4% | +90.5% | 45d | SMA-OK | RS-OK | -0.02% |
| [ATHERENERG](https://in.tradingview.com/chart/?symbol=NSE:ATHERENERG)<br><sub>✓ SAFE . →364Cr · 269Cr . ↑CMF9d</sub> | 2169.00 | -1.6% | +260.7% | 45d | SMA-OK | RS-OK | +0.42% |
| [ACUTAAS](https://in.tradingview.com/chart/?symbol=NSE:ACUTAAS)<br><sub>✓ SAFE . →209Cr · 181Cr . ↑CMF19d</sub> | 4486.00 | -1.2% | +179.9% | 45d | SMA-OK | RS-OK | +0.13% |
| [INDHOTEL](https://in.tradingview.com/chart/?symbol=NSE:INDHOTEL)<br><sub>✓ SAFE . →252Cr · 275Cr . ↑CMF4d</sub> | 908.00 | -1.4% | +59.0% | 47d | SMA-OK | RS-OK | +0.79% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>✓ SAFE . ↘334Cr · 223Cr . ↑CMF30d</sub> | 2235.00 | -3.2% | +108.1% | 47d | SMA-OK | RS-OK | +0.87% |
| [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL)<br><sub>✓ SAFE . ↘32Cr · 24Cr . ↓CMF0d</sub> | 854.95 | -4.8% | +122.6% | 62d | SMA-OK | RS-OK | +2.02% |
| [SBC](https://in.tradingview.com/chart/?symbol=NSE:SBC)<br><sub>✓ SAFE . →112Cr · 110Cr . ↓CMF0d</sub> | 77.70 | -6.7% | +175.6% | 82d | SMA-OK | RS-OK | +0.41% |
| [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA)<br><sub>✓ SAFE . ↗52Cr · 28Cr . ↑CMF12d</sub> | 778.00 | -2.4% | +97.6% | 91d | SMA-OK | RS-OK | +0.69% |
| [WELSPUNLIV](https://in.tradingview.com/chart/?symbol=NSE:WELSPUNLIV)<br><sub>✓ SAFE . ↗116Cr · 30Cr . ↓CMF5d</sub> | 267.40 | -8.3% | +146.9% | 97d | SMA-OK | RS-OK | +0.81% |
| [LAURUSLABS](https://in.tradingview.com/chart/?symbol=NSE:LAURUSLABS)<br><sub>✓ SAFE . →678Cr · 345Cr . ↑CMF30d</sub> | 2866.00 | -2.0% | +208.1% | 149d | SMA-OK | RS-OK | +1.29% |

### By Trend Age

**<2 WEEKS** (31)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ABCAPITAL,NSE:AEROFLEX,NSE:ALIVUS,NSE:APOLLOHOSP,NSE:BAJAJHCARE,NSE:BAJAJHLDNG,NSE:BECTORFOOD,NSE:BELRISE,NSE:BLUESTONE,NSE:CEMPRO,NSE:FOSECOIND,NSE:GABRIEL,NSE:GLAXO,NSE:GOKEX,NSE:HARSHA,NSE:LENSKART,NSE:LODHA,NSE:MEESHO,NSE:NRAIL,NSE:ROLEXRINGS,NSE:SHALPAINTS,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARINDS,NSE:STARHEALTH,NSE:TIMETECHNO,NSE:TORNTPHARM,NSE:VADILALIND,NSE:VENUSPIPES,NSE:WELCORP,NSE:ZENTEC
```

**2-4 WEEKS** (35)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:360ONE,NSE:AEGISLOG,NSE:AETHER,NSE:AKUMS,NSE:ANGELONE,NSE:ARFIN,NSE:ASTRAMICRO,NSE:AVALON,NSE:BBOX,NSE:BHEL,NSE:BSE,NSE:CENTUM,NSE:CPPLUS,NSE:CYIENT,NSE:DIACABS,NSE:GALAPREC,NSE:GMMPFAUDLR,NSE:HAL,NSE:ITCHOTELS,NSE:MARICO,NSE:METROPOLIS,NSE:MINDACORP,NSE:MOTHERSON,NSE:NEULANDLAB,NSE:NYKAA,NSE:PARAS,NSE:PNB,NSE:PRIVISCL,NSE:PWL,NSE:RBLBANK,NSE:SAMBHV,NSE:SHAILY,NSE:SUDEEPPHRM,NSE:SYRMA,NSE:ZYDUSLIFE
```

**1-2 MONTHS** (42)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ACE,NSE:AGARWALEYE,NSE:ANTHEM,NSE:APLLTD,NSE:AUROPHARMA,NSE:BEML,NSE:COHANCE,NSE:CRAFTSMAN,NSE:DLF,NSE:ENGINERSIN,NSE:FINEORG,NSE:FLUOROCHEM,NSE:GLENMARK,NSE:GREAVESCOT,NSE:GROWW,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INOXINDIA,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:LTTS,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:PARAGMILK,NSE:PETRONET,NSE:PHOENIXLTD,NSE:POONAWALLA,NSE:QPOWER,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHARDAMOTR,NSE:STYLEBAAZA,NSE:UNOMINDA,NSE:URBANCO,NSE:WOCKPHARMA
```

**2-3 MONTHS** (12)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AARTIPHARM,NSE:ABDL,NSE:ACUTAAS,NSE:ATHERENERG,NSE:COFORGE,NSE:DIVISLAB,NSE:ETERNAL,NSE:GLAND,NSE:INDHOTEL,NSE:LUMAXTECH,NSE:PPLPHARMA,NSE:SONACOMS
```

**3-6 MONTHS** (3)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:SBC,NSE:THELEELA,NSE:WELSPUNLIV
```

**6+ MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LAURUSLABS
```
---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
