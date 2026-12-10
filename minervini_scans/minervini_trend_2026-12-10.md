> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# Minervini Trend Template Scan - 2026-12-10
*Generated 2026-12-10 15:48 IST*

### Additions / Deletions vs previous run
| Additions | Deletions |
|-----------|-----------|
| [AEGISVOPAK](https://in.tradingview.com/chart/?symbol=NSE:AEGISVOPAK) | [AARTIDRUGS](https://in.tradingview.com/chart/?symbol=NSE:AARTIDRUGS) |
| [ARIS](https://in.tradingview.com/chart/?symbol=NSE:ARIS) | [ABCAPITAL](https://in.tradingview.com/chart/?symbol=NSE:ABCAPITAL) |
| [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG) | [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL) |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE) | [APARINDS](https://in.tradingview.com/chart/?symbol=NSE:APARINDS) |
| [HINDOILEXP](https://in.tradingview.com/chart/?symbol=NSE:HINDOILEXP) | [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN) |
| [JASH](https://in.tradingview.com/chart/?symbol=NSE:JASH) | [BALUFORGE](https://in.tradingview.com/chart/?symbol=NSE:BALUFORGE) |
| [KOLTEPATIL](https://in.tradingview.com/chart/?symbol=NSE:KOLTEPATIL) | [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN) |
| [NEOGEN](https://in.tradingview.com/chart/?symbol=NSE:NEOGEN) | [FILATEX](https://in.tradingview.com/chart/?symbol=NSE:FILATEX) |
| [ROTO](https://in.tradingview.com/chart/?symbol=NSE:ROTO) | [FINEORG](https://in.tradingview.com/chart/?symbol=NSE:FINEORG) |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY) | [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR) |
| [SHANTIGEAR](https://in.tradingview.com/chart/?symbol=NSE:SHANTIGEAR) | [INDSWFTLAB](https://in.tradingview.com/chart/?symbol=NSE:INDSWFTLAB) |
| [SIGMAADV](https://in.tradingview.com/chart/?symbol=NSE:SIGMAADV) | [LUMAXTECH](https://in.tradingview.com/chart/?symbol=NSE:LUMAXTECH) |
| [VSSL](https://in.tradingview.com/chart/?symbol=NSE:VSSL) | [MEDANTA](https://in.tradingview.com/chart/?symbol=NSE:MEDANTA) |
|  | [MMFL](https://in.tradingview.com/chart/?symbol=NSE:MMFL) |
|  | [NPST](https://in.tradingview.com/chart/?symbol=NSE:NPST) |
|  | [ONEPOINT](https://in.tradingview.com/chart/?symbol=NSE:ONEPOINT) |
|  | [PRIVISCL](https://in.tradingview.com/chart/?symbol=NSE:PRIVISCL) |
|  | [QUADFUTURE](https://in.tradingview.com/chart/?symbol=NSE:QUADFUTURE) |
|  | [RBA](https://in.tradingview.com/chart/?symbol=NSE:RBA) |
|  | [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON) |
|  | [SBCL](https://in.tradingview.com/chart/?symbol=NSE:SBCL) |
|  | [SHYAMMETL](https://in.tradingview.com/chart/?symbol=NSE:SHYAMMETL) |
|  | [TI](https://in.tradingview.com/chart/?symbol=NSE:TI) |
|  | [TORNTPHARM](https://in.tradingview.com/chart/?symbol=NSE:TORNTPHARM) |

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

**Qualifying: 118**

### Trend Template Qualifiers

**TradingView watchlist** *(sectioned by trend age — paste into TV import)*
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###<2 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:63MOONS,NSE:AEGISLOG,NSE:AETHER,NSE:AKUMS,NSE:ANGELONE,NSE:ASTRAMICRO,NSE:AVALON,NSE:AZAD,NSE:BALRAMCHIN,NSE:BBOX,NSE:CENTUM,NSE:CPPLUS,NSE:CYIENT,NSE:DELTACORP,NSE:DIACABS,NSE:GESHIP,NSE:GRAPHITE,NSE:HAL,NSE:ITCHOTELS,NSE:JASH,NSE:KOLTEPATIL,NSE:LALPATHLAB,NSE:MARICO,NSE:MARINE,NSE:MOTHERSON,NSE:NEULANDLAB,NSE:NYKAA,NSE:PARAS,NSE:PERSISTENT,NSE:PNB,NSE:PRESTIGE,NSE:PWL,NSE:QPOWER,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:ROSSTECH,NSE:ROTO,NSE:SHAILY,NSE:SHANTIGEAR,NSE:SIGMAADV,NSE:SOLARINDS,NSE:SOUTHBANK,NSE:SYRMA,NSE:TANLA,NSE:VSSL,NSE:ZYDUSLIFE,###2-4 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AEGISVOPAK,NSE:BAJAJHLDNG,NSE:BEML,NSE:COHANCE,NSE:GREAVESCOT,NSE:GROWW,NSE:HINDOILEXP,NSE:IGIL,NSE:INDIGO,NSE:INOXINDIA,NSE:LTTS,NSE:NELCAST,NSE:PARAGMILK,NSE:PETRONET,NSE:POONAWALLA,NSE:UNIMECH,NSE:UNOMINDA,NSE:URBANCO,NSE:WOCKPHARMA,###1-2 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AARTIPHARM,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:APOLLO,NSE:ARIS,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BOSCHLTD,NSE:COFORGE,NSE:DIVISLAB,NSE:DLF,NSE:EMCURE,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GAIL,NSE:GLAND,NSE:GLENMARK,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INDHOTEL,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:MAHABANK,NSE:MANKIND,NSE:MCX,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:NEOGEN,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:RADICO,NSE:RKFORGE,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA,###2-3 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:CUPID,NSE:GCSL,NSE:PVRINOX,###3-6 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:RATNAVEER,NSE:RAYMOND,NSE:SBC,NSE:SHREEJISPG,NSE:TFCILTD,NSE:THELEELA,NSE:WELSPUNLIV,###6+ MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:LAURUSLABS
```

| Symbol | Close | %off 52wk-high | %above 52wk-low | Age | SMA stack | RS gate | Day chg% |
|--------|------:|----------------:|------------------:|----:|:---------:|:-------:|--------:|
| [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON)<br><sub>✓ SAFE . ↗343Cr · 696Cr . ↓CMF0d</sub> | 165.00 | -4.6% | +57.0% | 0d | SMA-OK | RS-OK | -2.54% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>✓ SAFE . ↗179Cr · 229Cr . ↑CMF1d</sub> | 1254.00 | 0.0% | +45.7% | 0d | SMA-OK | RS-OK | +2.24% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>✓ SAFE . ↗225Cr · 157Cr . ↑CMF30d</sub> | 371.00 | -2.6% | +58.1% | 0d | SMA-OK | RS-OK | -2.57% |
| [63MOONS](https://in.tradingview.com/chart/?symbol=NSE:63MOONS)<br><sub>✓ SAFE . ↗96Cr · 60Cr . ↑CMF1d</sub> | 985.00 | -2.3% | +109.4% | 0d | SMA-OK | RS-OK | -2.26% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>✓ SAFE . ↗111Cr · 55Cr . ↓CMF29d</sub> | 4355.00 | -11.5% | +108.1% | 0d | SMA-OK | RS-OK | -1.50% |
| [ROLEXRINGS](https://in.tradingview.com/chart/?symbol=NSE:ROLEXRINGS)<br><sub>✓ SAFE . ↗48Cr · 46Cr . ↓CMF4d</sub> | 198.50 | -9.0% | +87.3% | 0d | SMA-OK | RS-OK | +0.00% |
| [SOUTHBANK](https://in.tradingview.com/chart/?symbol=NSE:SOUTHBANK)<br><sub>✓ SAFE . →87Cr · 44Cr . ↓CMF9d</sub> | 56.79 | -8.2% | +69.0% | 0d | SMA-OK | RS-OK | -1.63% |
| [LALPATHLAB](https://in.tradingview.com/chart/?symbol=NSE:LALPATHLAB)<br><sub>✓ SAFE . ↗87Cr · 43Cr . ↓CMF12d</sub> | 2013.00 | -1.3% | +53.9% | 0d | SMA-OK | RS-OK | -0.89% |
| [AVALON](https://in.tradingview.com/chart/?symbol=NSE:AVALON)<br><sub>✓ SAFE . ↘75Cr · 40Cr . ↑CMF3d</sub> | 2152.00 | -15.2% | +171.1% | 0d | SMA-OK | RS-OK | -0.38% |
| [JASH](https://in.tradingview.com/chart/?symbol=NSE:JASH)<br><sub>✓ SAFE . ↗9Cr · 34Cr . ↑CMF0d</sub> | 557.00 | -6.9% | +64.0% | 0d | SMA-OK | RS-OK | +4.71% |
| [SHANTIGEAR](https://in.tradingview.com/chart/?symbol=NSE:SHANTIGEAR)<br><sub>⚠ CAUTION . ↗5Cr · 25Cr . ↓CMF0d</sub> | 558.50 | -23.0% | +44.4% | 0d | SMA-OK | RS-OK | +1.99% |
| [AZAD](https://in.tradingview.com/chart/?symbol=NSE:AZAD)<br><sub>✓ SAFE . ↘166Cr · 126Cr . ↓CMF0d</sub> | 2716.50 | -11.3% | +98.8% | 3d | SMA-OK | RS-OK | +0.43% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>✓ SAFE . ↗208Cr · 390Cr . ↑CMF18d</sub> | 411.65 | -3.8% | +42.6% | 4d | SMA-OK | RS-OK | -0.93% |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA)<br><sub>✓ SAFE . ↗217Cr · 335Cr . ↑CMF7d</sub> | 1640.20 | -8.0% | +156.2% | 4d | SMA-OK | RS-OK | -1.73% |
| [VSSL](https://in.tradingview.com/chart/?symbol=NSE:VSSL)<br><sub>✓ SAFE . ↗31Cr · 290Cr . ↓CMF0d</sub> | 398.95 | -3.5% | +91.4% | 4d | SMA-OK | RS-OK | +1.88% |
| [KOLTEPATIL](https://in.tradingview.com/chart/?symbol=NSE:KOLTEPATIL)<br><sub>✓ SAFE . ↗33Cr · 285Cr . ↓CMF6d</sub> | 495.05 | -4.2% | +67.3% | 4d | SMA-OK | RS-OK | +4.55% |
| [BBOX](https://in.tradingview.com/chart/?symbol=NSE:BBOX)<br><sub>✓ SAFE . ↗347Cr · 264Cr . ↑CMF3d</sub> | 1124.00 | 0.0% | +151.4% | 4d | SMA-OK | RS-OK | +0.46% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>✓ SAFE . ↗294Cr · 256Cr . ↑CMF6d</sub> | 20080.00 | -10.6% | +70.6% | 4d | SMA-OK | RS-OK | +0.02% |
| [ITCHOTELS](https://in.tradingview.com/chart/?symbol=NSE:ITCHOTELS)<br><sub>✓ SAFE . ↗357Cr · 243Cr . ↓CMF30d</sub> | 202.90 | -2.3% | +47.2% | 4d | SMA-OK | RS-OK | +1.55% |
| [PERSISTENT](https://in.tradingview.com/chart/?symbol=NSE:PERSISTENT)<br><sub>✓ SAFE . ↘294Cr · 179Cr . ↑CMF30d</sub> | 6300.00 | -4.0% | +46.6% | 4d | SMA-OK | RS-OK | -2.06% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>✓ SAFE . ↗116Cr · 104Cr . ↓CMF8d</sub> | 403.10 | 0.0% | +241.8% | 4d | SMA-OK | RS-OK | +2.05% |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL)<br><sub>✓ SAFE . ↘164Cr · 100Cr . ↑CMF1d</sub> | 146.90 | -4.6% | +84.6% | 4d | SMA-OK | RS-OK | -0.27% |
| [DELTACORP](https://in.tradingview.com/chart/?symbol=NSE:DELTACORP)<br><sub>✓ SAFE . ↗155Cr · 56Cr . ↑CMF8d</sub> | 79.60 | -7.0% | +61.3% | 4d | SMA-OK | RS-OK | -0.31% |
| [TANLA](https://in.tradingview.com/chart/?symbol=NSE:TANLA)<br><sub>✓ SAFE . ↘39Cr · 39Cr . ↑CMF30d</sub> | 637.65 | -13.0% | +68.9% | 4d | SMA-OK | RS-OK | -4.64% |
| [ROTO](https://in.tradingview.com/chart/?symbol=NSE:ROTO)<br><sub>✓ SAFE . →7Cr · 25Cr . ↓CMF20d</sub> | 75.80 | -1.5% | +57.7% | 4d | SMA-OK | RS-OK | +3.34% |
| [PNB](https://in.tradingview.com/chart/?symbol=NSE:PNB)<br><sub>✓ SAFE . ↘443Cr · 395Cr . ↑CMF30d</sub> | 151.15 | -2.7% | +56.3% | 5d | SMA-OK | RS-OK | -1.27% |
| [ANGELONE](https://in.tradingview.com/chart/?symbol=NSE:ANGELONE)<br><sub>✓ SAFE . ↘478Cr · 182Cr . ↓CMF16d</sub> | 386.00 | -1.9% | +81.2% | 6d | SMA-OK | RS-OK | -0.87% |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT)<br><sub>✓ SAFE . ↗176Cr · 75Cr . ↑CMF7d</sub> | 1408.60 | -3.4% | +87.1% | 6d | SMA-OK | RS-OK | -3.39% |
| [AEGISLOG](https://in.tradingview.com/chart/?symbol=NSE:AEGISLOG)<br><sub>✓ SAFE . ↗138Cr · 37Cr . ↑CMF30d</sub> | 1395.00 | -6.3% | +137.3% | 7d | SMA-OK | RS-OK | -0.36% |
| [MARINE](https://in.tradingview.com/chart/?symbol=NSE:MARINE)<br><sub>↗54Cr · 34Cr . ↑CMF4d</sub> | 461.90 | -3.5% | +204.5% | 7d | SMA-OK | RS-OK | +0.48% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>✓ SAFE . →202Cr · 256Cr . ↑CMF30d</sub> | 931.65 | -1.2% | +30.4% | 8d | SMA-OK | RS-OK | +0.50% |
| [AKUMS](https://in.tradingview.com/chart/?symbol=NSE:AKUMS)<br><sub>✓ SAFE . ↗41Cr · 30Cr . ↑CMF4d</sub> | 911.00 | 0.0% | +117.8% | 8d | SMA-OK | RS-OK | +0.70% |
| [HAL](https://in.tradingview.com/chart/?symbol=NSE:HAL)<br><sub>✓ SAFE . ↗824Cr · 1000Cr . ↑CMF30d</sub> | 5478.00 | -0.2% | +57.1% | 9d | SMA-OK | RS-OK | +0.74% |
| [PARAS](https://in.tradingview.com/chart/?symbol=NSE:PARAS)<br><sub>✓ SAFE . ↗623Cr · 330Cr . ↓CMF4d</sub> | 1519.00 | -0.9% | +159.8% | 9d | SMA-OK | RS-OK | -0.52% |
| [GRAPHITE](https://in.tradingview.com/chart/?symbol=NSE:GRAPHITE)<br><sub>✓ SAFE . →61Cr · 136Cr . ↑CMF30d</sub> | 819.00 | -3.8% | +55.7% | 9d | SMA-OK | RS-OK | -0.97% |
| [CPPLUS](https://in.tradingview.com/chart/?symbol=NSE:CPPLUS)<br><sub>✓ SAFE . →86Cr · 135Cr . ↑CMF2d</sub> | 4406.00 | -2.8% | +221.3% | 9d | SMA-OK | RS-OK | -2.61% |
| [ASTRAMICRO](https://in.tradingview.com/chart/?symbol=NSE:ASTRAMICRO)<br><sub>✓ SAFE . →83Cr · 132Cr . ↓CMF0d</sub> | 1789.00 | -3.9% | +109.1% | 9d | SMA-OK | RS-OK | +0.39% |
| [GESHIP](https://in.tradingview.com/chart/?symbol=NSE:GESHIP)<br><sub>✓ SAFE . ↗114Cr · 113Cr . ↑CMF4d</sub> | 1624.90 | -5.7% | +51.7% | 9d | SMA-OK | RS-OK | -5.67% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>✓ SAFE . ↘49Cr · 90Cr . ↑CMF10d</sub> | 3570.00 | 0.0% | +96.0% | 9d | SMA-OK | RS-OK | +3.58% |
| [AETHER](https://in.tradingview.com/chart/?symbol=NSE:AETHER)<br><sub>✓ SAFE . ↗90Cr · 47Cr . ↑CMF15d</sub> | 1930.00 | -2.2% | +136.5% | 9d | SMA-OK | RS-OK | -1.78% |
| [SIGMAADV](https://in.tradingview.com/chart/?symbol=NSE:SIGMAADV)<br><sub>✓ SAFE . ↗31Cr · 38Cr . ↓CMF0d</sub> | 1007.30 | -10.9% | +598.2% | 9d | SMA-OK | RS-OK | -5.06% |
| [ROSSTECH](https://in.tradingview.com/chart/?symbol=NSE:ROSSTECH)<br><sub>✓ SAFE . ↗29Cr · 36Cr . ↑CMF15d</sub> | 1670.00 | -2.9% | +191.0% | 9d | SMA-OK | RS-OK | -0.95% |
| [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE)<br><sub>✓ SAFE . ↘131Cr · 34Cr . ↑CMF29d</sub> | 1743.40 | -7.8% | +54.8% | 9d | SMA-OK | RS-OK | -0.91% |
| [NEULANDLAB](https://in.tradingview.com/chart/?symbol=NSE:NEULANDLAB)<br><sub>✓ SAFE . →89Cr · 33Cr . ↑CMF30d</sub> | 21400.00 | -10.8% | +85.2% | 9d | SMA-OK | RS-OK | -0.74% |
| [BALRAMCHIN](https://in.tradingview.com/chart/?symbol=NSE:BALRAMCHIN)<br><sub>✓ SAFE . ↗125Cr · 28Cr . ↑CMF1d</sub> | 699.05 | -8.9% | +75.7% | 9d | SMA-OK | RS-OK | -0.14% |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER)<br><sub>✓ SAFE . →55Cr · 43Cr . ↑CMF5d</sub> | 1674.00 | -4.2% | +181.3% | 10d | SMA-OK | RS-OK | -3.40% |
| [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH)<br><sub>✓ SAFE . →29Cr · 47Cr . ↓CMF0d</sub> | 1875.00 | -5.3% | +165.5% | 11d | SMA-OK | RS-OK | -3.90% |
| [WOCKPHARMA](https://in.tradingview.com/chart/?symbol=NSE:WOCKPHARMA)<br><sub>✓ SAFE . ↗366Cr · 217Cr . ↑CMF23d</sub> | 2370.00 | -4.9% | +115.4% | 13d | SMA-OK | RS-OK | -2.15% |
| [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG)<br><sub>⚠ CAUTION . ↗111Cr · 111Cr . ↓CMF3d</sub> | 11825.00 | -6.5% | +35.2% | 13d | SMA-OK | RS-OK | +3.18% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>✓ SAFE . ↗204Cr · 62Cr . ↑CMF5d</sub> | 568.20 | -0.4% | +103.0% | 13d | SMA-OK | RS-OK | -0.40% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>✓ SAFE . ↘60Cr · 34Cr . ↑CMF15d</sub> | 2309.90 | -2.8% | +115.2% | 13d | SMA-OK | RS-OK | -2.82% |
| [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST)<br><sub>✓ SAFE . ↗65Cr · 27Cr . ↑CMF1d</sub> | 192.50 | -0.1% | +118.3% | 13d | SMA-OK | RS-OK | -0.05% |
| [GROWW](https://in.tradingview.com/chart/?symbol=NSE:GROWW)<br><sub>✓ SAFE . →780Cr · 449Cr . ↓CMF3d</sub> | 234.28 | -2.8% | +63.9% | 15d | SMA-OK | RS-OK | -1.15% |
| [PETRONET](https://in.tradingview.com/chart/?symbol=NSE:PETRONET)<br><sub>✓ SAFE . →117Cr · 83Cr . ↑CMF30d</sub> | 345.00 | -0.4% | +44.9% | 16d | SMA-OK | RS-OK | -0.43% |
| [POONAWALLA](https://in.tradingview.com/chart/?symbol=NSE:POONAWALLA)<br><sub>✓ SAFE . ↘79Cr · 66Cr . ↑CMF28d</sub> | 502.55 | -3.5% | +36.4% | 16d | SMA-OK | RS-OK | +1.22% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>✓ SAFE . →129Cr · 59Cr . ↑CMF27d</sub> | 1416.70 | -1.6% | +39.8% | 16d | SMA-OK | RS-OK | -0.72% |
| [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS)<br><sub>✓ SAFE . ↗62Cr · 35Cr . ↑CMF7d</sub> | 4522.30 | -3.7% | +48.4% | 16d | SMA-OK | RS-OK | -0.50% |
| [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL)<br><sub>✓ SAFE . ↗118Cr · 86Cr . ↑CMF1d</sub> | 463.30 | -7.4% | +59.2% | 17d | SMA-OK | RS-OK | -5.26% |
| [BEML](https://in.tradingview.com/chart/?symbol=NSE:BEML)<br><sub>✓ SAFE . ↗529Cr · 133Cr . ↑CMF9d</sub> | 2402.00 | -2.4% | +75.4% | 18d | SMA-OK | RS-OK | -1.98% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>✓ SAFE . ↗131Cr · 72Cr . ↑CMF0d</sub> | 375.00 | -0.3% | +108.5% | 18d | SMA-OK | RS-OK | +2.19% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>✓ SAFE . ↘196Cr · 57Cr . ↑CMF28d</sub> | 345.30 | -2.9% | +186.3% | 18d | SMA-OK | RS-OK | -2.07% |
| [HINDOILEXP](https://in.tradingview.com/chart/?symbol=NSE:HINDOILEXP)<br><sub>✓ SAFE . ↘17Cr · 50Cr . ↑CMF21d</sub> | 240.00 | 0.0% | +102.8% | 18d | SMA-OK | RS-OK | +8.11% |
| [AEGISVOPAK](https://in.tradingview.com/chart/?symbol=NSE:AEGISVOPAK)<br><sub>✓ SAFE . →27Cr · 32Cr . ↑CMF18d</sub> | 313.45 | -1.5% | +93.9% | 18d | SMA-OK | RS-OK | +0.92% |
| [INDIGO](https://in.tradingview.com/chart/?symbol=NSE:INDIGO)<br><sub>✓ SAFE . ↘383Cr · 218Cr . ↓CMF0d</sub> | 5650.00 | -1.2% | +43.3% | 20d | SMA-OK | RS-OK | +0.61% |
| [URBANCO](https://in.tradingview.com/chart/?symbol=NSE:URBANCO)<br><sub>✓ SAFE . →287Cr · 66Cr . ↑CMF19d</sub> | 187.12 | -5.2% | +81.6% | 21d | SMA-OK | RS-OK | +0.22% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>✓ SAFE . →32Cr · 34Cr . ↓CMF9d</sub> | 1013.80 | -4.1% | +56.8% | 22d | SMA-OK | RS-OK | -0.51% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>✓ SAFE . ↘776Cr · 586Cr . ↑CMF23d</sub> | 710.85 | -0.0% | +114.9% | 23d | SMA-OK | RS-OK | +0.20% |
| [SHALPAINTS](https://in.tradingview.com/chart/?symbol=NSE:SHALPAINTS)<br><sub>✓ SAFE . ↗186Cr · 206Cr . ↓CMF12d</sub> | 133.29 | 0.0% | +269.4% | 23d | SMA-OK | RS-OK | +1.98% |
| [ENGINERSIN](https://in.tradingview.com/chart/?symbol=NSE:ENGINERSIN)<br><sub>✓ SAFE . ↗125Cr · 180Cr . ↓CMF7d</sub> | 310.40 | -2.4% | +88.6% | 23d | SMA-OK | RS-OK | -2.41% |
| [RADICO](https://in.tradingview.com/chart/?symbol=NSE:RADICO)<br><sub>✓ SAFE . →185Cr · 179Cr . ↑CMF27d</sub> | 4670.00 | -2.9% | +83.8% | 23d | SMA-OK | RS-OK | +0.21% |
| [MOTILALOFS](https://in.tradingview.com/chart/?symbol=NSE:MOTILALOFS)<br><sub>✓ SAFE . ↘177Cr · 150Cr . ↑CMF24d</sub> | 1280.10 | 0.0% | +103.8% | 23d | SMA-OK | RS-OK | +0.16% |
| [DLF](https://in.tradingview.com/chart/?symbol=NSE:DLF)<br><sub>✓ SAFE . ↘187Cr · 121Cr . ↑CMF26d</sub> | 786.00 | -3.0% | +55.9% | 23d | SMA-OK | RS-OK | +0.09% |
| [RKFORGE](https://in.tradingview.com/chart/?symbol=NSE:RKFORGE)<br><sub>✓ SAFE . ↘57Cr · 70Cr . ↓CMF0d</sub> | 825.00 | 0.0% | +78.3% | 23d | SMA-OK | RS-OK | +1.41% |
| [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA)<br><sub>✓ SAFE . ↘106Cr · 69Cr . ↑CMF21d</sub> | 582.40 | -2.2% | +145.6% | 23d | SMA-OK | RS-OK | -2.22% |
| [JYOTICNC](https://in.tradingview.com/chart/?symbol=NSE:JYOTICNC)<br><sub>✓ SAFE . ↗87Cr · 38Cr . ↑CMF26d</sub> | 1164.50 | -2.2% | +98.9% | 23d | SMA-OK | RS-OK | -2.23% |
| [NEOGEN](https://in.tradingview.com/chart/?symbol=NSE:NEOGEN)<br><sub>✓ SAFE . ↘30Cr · 27Cr . ↑CMF19d</sub> | 3040.00 | 0.0% | +210.3% | 23d | SMA-OK | RS-OK | +0.49% |
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE)<br><sub>✓ SAFE . ↘46Cr · 24Cr . ↑CMF10d</sub> | 1336.00 | -1.5% | +78.4% | 23d | SMA-OK | RS-OK | +0.83% |
| [MAHABANK](https://in.tradingview.com/chart/?symbol=NSE:MAHABANK)<br><sub>✓ SAFE . →278Cr · 238Cr . ↑CMF30d</sub> | 105.25 | -0.6% | +87.2% | 25d | SMA-OK | RS-OK | -0.57% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>✓ SAFE . ↘67Cr · 31Cr . ↑CMF19d</sub> | 538.20 | -3.0% | +110.0% | 25d | SMA-OK | RS-OK | -2.85% |
| [MANKIND](https://in.tradingview.com/chart/?symbol=NSE:MANKIND)<br><sub>✓ SAFE . ↗121Cr · 88Cr . ↑CMF10d</sub> | 2734.00 | -1.3% | +41.8% | 26d | SMA-OK | RS-OK | -0.69% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>✓ SAFE . ↗116Cr · 81Cr . ↑CMF30d</sub> | 5538.00 | -0.7% | +86.5% | 26d | SMA-OK | RS-OK | -0.68% |
| [ANTHEM](https://in.tradingview.com/chart/?symbol=NSE:ANTHEM)<br><sub>✓ SAFE . ↗179Cr · 61Cr . ↓CMF2d</sub> | 1027.80 | -6.9% | +74.8% | 26d | SMA-OK | RS-OK | -1.32% |
| [MCX](https://in.tradingview.com/chart/?symbol=NSE:MCX)<br><sub>✓ SAFE . →904Cr · 674Cr . ↑CMF29d</sub> | 4087.40 | -0.9% | +107.2% | 27d | SMA-OK | RS-OK | -0.90% |
| [APOLLO](https://in.tradingview.com/chart/?symbol=NSE:APOLLO)<br><sub>✓ SAFE . ↘398Cr · 221Cr . ↓CMF5d</sub> | 442.60 | -6.9% | +143.0% | 27d | SMA-OK | RS-OK | -2.30% |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE)<br><sub>✓ SAFE . ↗244Cr · 31Cr . ↓CMF6d</sub> | 2207.90 | -6.5% | +61.8% | 27d | SMA-OK | RS-OK | +0.54% |
| [GAIL](https://in.tradingview.com/chart/?symbol=NSE:GAIL)<br><sub>✓ SAFE . ↗289Cr · 352Cr . ↑CMF26d</sub> | 201.39 | 0.0% | +48.7% | 28d | SMA-OK | RS-OK | +1.25% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>✓ SAFE . ↗233Cr · 208Cr . ↑CMF28d</sub> | 2980.00 | -2.5% | +55.2% | 28d | SMA-OK | RS-OK | -2.50% |
| [SANSERA](https://in.tradingview.com/chart/?symbol=NSE:SANSERA)<br><sub>✓ SAFE . ↗107Cr · 83Cr . ↑CMF21d</sub> | 5385.00 | -0.6% | +230.5% | 28d | SMA-OK | RS-OK | -0.64% |
| [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL)<br><sub>✓ SAFE . ↗112Cr · 52Cr . ↑CMF30d</sub> | 677.00 | -2.9% | +201.6% | 28d | SMA-OK | RS-OK | -2.88% |
| [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN)<br><sub>✓ SAFE . ↘47Cr · 26Cr . ↑CMF6d</sub> | 690.00 | -2.5% | +62.9% | 28d | SMA-OK | RS-OK | +0.00% |
| [SAILIFE](https://in.tradingview.com/chart/?symbol=NSE:SAILIFE)<br><sub>✓ SAFE . →159Cr · 248Cr . ↑CMF26d</sub> | 2031.90 | 0.0% | +155.6% | 29d | SMA-OK | RS-OK | +1.70% |
| [AUROPHARMA](https://in.tradingview.com/chart/?symbol=NSE:AUROPHARMA)<br><sub>✓ SAFE . →245Cr · 173Cr . ↑CMF30d</sub> | 1865.80 | -1.9% | +66.3% | 29d | SMA-OK | RS-OK | -1.80% |
| [NAVINFLUOR](https://in.tradingview.com/chart/?symbol=NSE:NAVINFLUOR)<br><sub>✓ SAFE . ↘230Cr · 141Cr . ↑CMF30d</sub> | 11450.00 | -1.2% | +105.8% | 29d | SMA-OK | RS-OK | -1.17% |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL)<br><sub>✓ SAFE . ↘47Cr · 92Cr . ↓CMF10d</sub> | 1251.00 | 0.0% | +54.3% | 29d | SMA-OK | RS-OK | +0.97% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>✓ SAFE . →179Cr · 104Cr . ↓CMF1d</sub> | 2260.10 | -3.1% | +53.0% | 30d | SMA-OK | RS-OK | +0.91% |
| [BOSCHLTD](https://in.tradingview.com/chart/?symbol=NSE:BOSCHLTD)<br><sub>✓ SAFE . ↗386Cr · 202Cr . ↑CMF30d</sub> | 56700.00 | 0.0% | +97.3% | 31d | SMA-OK | RS-OK | +0.00% |
| [PPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:PPLPHARMA)<br><sub>✓ SAFE . →146Cr · 61Cr . ↑CMF30d</sub> | 256.32 | -0.6% | +92.3% | 31d | SMA-OK | RS-OK | -0.55% |
| [DIVISLAB](https://in.tradingview.com/chart/?symbol=NSE:DIVISLAB)<br><sub>✓ SAFE . →790Cr · 539Cr . ↑CMF30d</sub> | 12703.00 | -1.1% | +118.2% | 32d | SMA-OK | RS-OK | +0.29% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>✓ SAFE . →81Cr · 171Cr . ↑CMF1d</sub> | 1165.00 | 0.0% | +96.8% | 32d | SMA-OK | RS-OK | +5.51% |
| [ARIS](https://in.tradingview.com/chart/?symbol=NSE:ARIS)<br><sub>✓ SAFE . ↘38Cr · 89Cr . ↑CMF30d</sub> | 206.80 | 0.0% | +145.7% | 32d | SMA-OK | RS-OK | +5.24% |
| [SONACOMS](https://in.tradingview.com/chart/?symbol=NSE:SONACOMS)<br><sub>✓ SAFE . →184Cr · 75Cr . ↑CMF30d</sub> | 972.05 | -1.1% | +118.7% | 32d | SMA-OK | RS-OK | -1.08% |
| [GLAND](https://in.tradingview.com/chart/?symbol=NSE:GLAND)<br><sub>⚠ CAUTION . →83Cr · 71Cr . ↑CMF30d</sub> | 3368.00 | -4.0% | +110.9% | 32d | SMA-OK | RS-OK | -3.95% |
| [ETERNAL](https://in.tradingview.com/chart/?symbol=NSE:ETERNAL)<br><sub>⚠ CAUTION . →995Cr · 1342Cr . ↑CMF29d</sub> | 406.25 | 0.0% | +88.4% | 33d | SMA-OK | RS-OK | +0.86% |
| [ATHERENERG](https://in.tradingview.com/chart/?symbol=NSE:ATHERENERG)<br><sub>✓ SAFE . ↘297Cr · 245Cr . ↑CMF2d</sub> | 2028.10 | -0.0% | +237.3% | 33d | SMA-OK | RS-OK | +1.02% |
| [ACUTAAS](https://in.tradingview.com/chart/?symbol=NSE:ACUTAAS)<br><sub>✓ SAFE . →190Cr · 130Cr . ↑CMF7d</sub> | 4275.00 | -1.6% | +166.8% | 33d | SMA-OK | RS-OK | -1.58% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>✓ SAFE . ↗1338Cr · 561Cr . ↑CMF30d</sub> | 2231.00 | -1.1% | +107.7% | 35d | SMA-OK | RS-OK | -1.10% |
| [INDHOTEL](https://in.tradingview.com/chart/?symbol=NSE:INDHOTEL)<br><sub>✓ SAFE . →293Cr · 209Cr . ↑CMF30d</sub> | 904.25 | -1.8% | +58.4% | 35d | SMA-OK | RS-OK | -1.50% |
| [PVRINOX](https://in.tradingview.com/chart/?symbol=NSE:PVRINOX)<br><sub>✓ SAFE . →110Cr · 70Cr . ↓CMF7d</sub> | 1671.00 | -2.5% | +81.9% | 49d | SMA-OK | RS-OK | -1.76% |
| [CUPID](https://in.tradingview.com/chart/?symbol=NSE:CUPID)<br><sub>✓ SAFE . ↗857Cr · 625Cr . ↑CMF19d</sub> | 470.40 | 0.0% | +544.4% | 54d | SMA-OK | RS-OK | +0.10% |
| [GCSL](https://in.tradingview.com/chart/?symbol=NSE:GCSL)<br><sub>✓ SAFE . →28Cr · 29Cr . ↑CMF4d</sub> | 882.30 | -0.8% | +213.3% | 62d | SMA-OK | RS-OK | -0.25% |
| [SHREEJISPG](https://in.tradingview.com/chart/?symbol=NSE:SHREEJISPG)<br><sub>✓ SAFE . →64Cr · 83Cr . ↓CMF5d</sub> | 915.10 | -1.6% | +198.7% | 69d | SMA-OK | RS-OK | -1.46% |
| [SBC](https://in.tradingview.com/chart/?symbol=NSE:SBC)<br><sub>✓ SAFE . →93Cr · 90Cr . ↓CMF28d</sub> | 74.58 | 0.0% | +176.9% | 70d | SMA-OK | RS-OK | +0.61% |
| [RAYMOND](https://in.tradingview.com/chart/?symbol=NSE:RAYMOND)<br><sub>✓ SAFE . ↗115Cr · 160Cr . ↑CMF18d . DEL49%(T-1)</sub> | 1322.00 | -5.0% | +310.8% | 79d | SMA-OK | RS-OK | -1.92% |
| [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA)<br><sub>✓ SAFE . ↗43Cr · 56Cr . ↑CMF0d</sub> | 730.00 | 0.0% | +87.3% | 79d | SMA-OK | RS-OK | +3.11% |
| [WELSPUNLIV](https://in.tradingview.com/chart/?symbol=NSE:WELSPUNLIV)<br><sub>✓ SAFE . ↘98Cr · 50Cr . ↑CMF28d</sub> | 290.50 | -0.2% | +168.2% | 85d | SMA-OK | RS-OK | -0.21% |
| [RATNAVEER](https://in.tradingview.com/chart/?symbol=NSE:RATNAVEER)<br><sub>✓ SAFE . ↗265Cr · 48Cr . ↑CMF7d</sub> | 475.00 | -1.1% | +261.8% | 97d | SMA-OK | RS-OK | -0.08% |
| [TFCILTD](https://in.tradingview.com/chart/?symbol=NSE:TFCILTD)<br><sub>✓ SAFE . →106Cr · 105Cr . ↑CMF29d</sub> | 172.10 | -2.4% | +211.5% | 100d | SMA-OK | RS-OK | -2.08% |
| [LAURUSLABS](https://in.tradingview.com/chart/?symbol=NSE:LAURUSLABS)<br><sub>✓ SAFE . →633Cr · 426Cr . ↑CMF30d</sub> | 2735.00 | -0.3% | +194.0% | 148d | SMA-OK | RS-OK | +0.92% |

### By Trend Age

**<2 WEEKS** (46)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:63MOONS,NSE:AEGISLOG,NSE:AETHER,NSE:AKUMS,NSE:ANGELONE,NSE:ASTRAMICRO,NSE:AVALON,NSE:AZAD,NSE:BALRAMCHIN,NSE:BBOX,NSE:CENTUM,NSE:CPPLUS,NSE:CYIENT,NSE:DELTACORP,NSE:DIACABS,NSE:GESHIP,NSE:GRAPHITE,NSE:HAL,NSE:ITCHOTELS,NSE:JASH,NSE:KOLTEPATIL,NSE:LALPATHLAB,NSE:MARICO,NSE:MARINE,NSE:MOTHERSON,NSE:NEULANDLAB,NSE:NYKAA,NSE:PARAS,NSE:PERSISTENT,NSE:PNB,NSE:PRESTIGE,NSE:PWL,NSE:QPOWER,NSE:RBLBANK,NSE:ROLEXRINGS,NSE:ROSSTECH,NSE:ROTO,NSE:SHAILY,NSE:SHANTIGEAR,NSE:SIGMAADV,NSE:SOLARINDS,NSE:SOUTHBANK,NSE:SYRMA,NSE:TANLA,NSE:VSSL,NSE:ZYDUSLIFE
```

**2-4 WEEKS** (19)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AEGISVOPAK,NSE:BAJAJHLDNG,NSE:BEML,NSE:COHANCE,NSE:GREAVESCOT,NSE:GROWW,NSE:HINDOILEXP,NSE:IGIL,NSE:INDIGO,NSE:INOXINDIA,NSE:LTTS,NSE:NELCAST,NSE:PARAGMILK,NSE:PETRONET,NSE:POONAWALLA,NSE:UNIMECH,NSE:UNOMINDA,NSE:URBANCO,NSE:WOCKPHARMA
```

**1-2 MONTHS** (42)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AARTIPHARM,NSE:ACE,NSE:ACUTAAS,NSE:ANTHEM,NSE:APLLTD,NSE:APOLLO,NSE:ARIS,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:BOSCHLTD,NSE:COFORGE,NSE:DIVISLAB,NSE:DLF,NSE:EMCURE,NSE:ENGINERSIN,NSE:ETERNAL,NSE:FLUOROCHEM,NSE:GAIL,NSE:GLAND,NSE:GLENMARK,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INDHOTEL,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:MAHABANK,NSE:MANKIND,NSE:MCX,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:NEOGEN,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:RADICO,NSE:RKFORGE,NSE:SAILIFE,NSE:SANSERA,NSE:SHALPAINTS,NSE:SONACOMS,NSE:STYLEBAAZA
```

**2-3 MONTHS** (3)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:CUPID,NSE:GCSL,NSE:PVRINOX
```

**3-6 MONTHS** (7)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:RATNAVEER,NSE:RAYMOND,NSE:SBC,NSE:SHREEJISPG,NSE:TFCILTD,NSE:THELEELA,NSE:WELSPUNLIV
```

**6+ MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LAURUSLABS
```
---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
