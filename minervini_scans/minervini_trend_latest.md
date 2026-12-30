> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# Minervini Trend Template Scan - 2026-12-30
*Generated 2026-12-30 15:50 IST*

### Additions / Deletions vs previous run
| Additions | Deletions |
|-----------|-----------|
| [ACMESOLAR](https://in.tradingview.com/chart/?symbol=NSE:ACMESOLAR) | [AEROFLEX](https://in.tradingview.com/chart/?symbol=NSE:AEROFLEX) |
| [ARIS](https://in.tradingview.com/chart/?symbol=NSE:ARIS) | [AGARWALEYE](https://in.tradingview.com/chart/?symbol=NSE:AGARWALEYE) |
| [AXISCADES](https://in.tradingview.com/chart/?symbol=NSE:AXISCADES) | [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD) |
| [DYNAMATECH](https://in.tradingview.com/chart/?symbol=NSE:DYNAMATECH) | [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG) |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE) | [BECTORFOOD](https://in.tradingview.com/chart/?symbol=NSE:BECTORFOOD) |
| [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL) | [BLUESTONE](https://in.tradingview.com/chart/?symbol=NSE:BLUESTONE) |
| [INDIGO](https://in.tradingview.com/chart/?symbol=NSE:INDIGO) | [CEMPRO](https://in.tradingview.com/chart/?symbol=NSE:CEMPRO) |
| [LALPATHLAB](https://in.tradingview.com/chart/?symbol=NSE:LALPATHLAB) | [FOSECOIND](https://in.tradingview.com/chart/?symbol=NSE:FOSECOIND) |
| [PERSISTENT](https://in.tradingview.com/chart/?symbol=NSE:PERSISTENT) | [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR) |
| [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE) | [HARSHA](https://in.tradingview.com/chart/?symbol=NSE:HARSHA) |
| [PROTEAN](https://in.tradingview.com/chart/?symbol=NSE:PROTEAN) | [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL) |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL) | [METROPOLIS](https://in.tradingview.com/chart/?symbol=NSE:METROPOLIS) |
| [TEXRAIL](https://in.tradingview.com/chart/?symbol=NSE:TEXRAIL) | [NRAIL](https://in.tradingview.com/chart/?symbol=NSE:NRAIL) |
| [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH) | [ROLEXRINGS](https://in.tradingview.com/chart/?symbol=NSE:ROLEXRINGS) |
|  | [SAMBHV](https://in.tradingview.com/chart/?symbol=NSE:SAMBHV) |
|  | [SBC](https://in.tradingview.com/chart/?symbol=NSE:SBC) |
|  | [SHALPAINTS](https://in.tradingview.com/chart/?symbol=NSE:SHALPAINTS) |
|  | [SHARDAMOTR](https://in.tradingview.com/chart/?symbol=NSE:SHARDAMOTR) |
|  | [STARHEALTH](https://in.tradingview.com/chart/?symbol=NSE:STARHEALTH) |
|  | [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA) |
|  | [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA) |
|  | [TIMETECHNO](https://in.tradingview.com/chart/?symbol=NSE:TIMETECHNO) |
|  | [VADILALIND](https://in.tradingview.com/chart/?symbol=NSE:VADILALIND) |
|  | [VENUSPIPES](https://in.tradingview.com/chart/?symbol=NSE:VENUSPIPES) |
|  | [ZENTEC](https://in.tradingview.com/chart/?symbol=NSE:ZENTEC) |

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

**Qualifying: 113**

### Trend Template Qualifiers

**TradingView watchlist** *(sectioned by trend age — paste into TV import)*
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###<2 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ABCAPITAL,NSE:ACMESOLAR,NSE:ALIVUS,NSE:APOLLOHOSP,NSE:AXISCADES,NSE:BAJAJHCARE,NSE:BELRISE,NSE:EMCURE,NSE:GABRIEL,NSE:GLAXO,NSE:GOKEX,NSE:INDIGO,NSE:LALPATHLAB,NSE:LENSKART,NSE:LODHA,NSE:MEESHO,NSE:PERSISTENT,NSE:PRESTIGE,NSE:PROTEAN,NSE:PTCIL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARINDS,NSE:TEXRAIL,NSE:WELCORP,###2-4 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:360ONE,NSE:AEGISLOG,NSE:AKUMS,NSE:ANGELONE,NSE:ARFIN,NSE:AVALON,NSE:BBOX,NSE:BHEL,NSE:BSE,NSE:CENTUM,NSE:CYIENT,NSE:DIACABS,NSE:GALAPREC,NSE:ITCHOTELS,NSE:MARICO,NSE:MINDACORP,NSE:MOTHERSON,NSE:NYKAA,NSE:PNB,NSE:PRIVISCL,NSE:PWL,NSE:RBLBANK,NSE:SUDEEPPHRM,NSE:SYRMA,NSE:TORNTPHARM,NSE:ZYDUSLIFE,###1-2 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ACE,NSE:AETHER,NSE:ANTHEM,NSE:ASTRAMICRO,NSE:AUROPHARMA,NSE:BEML,NSE:COHANCE,NSE:CPPLUS,NSE:CRAFTSMAN,NSE:DLF,NSE:DYNAMATECH,NSE:ENGINERSIN,NSE:FINEORG,NSE:FLUOROCHEM,NSE:GLENMARK,NSE:GREAVESCOT,NSE:GROWW,NSE:HAL,NSE:HONASA,NSE:IGIL,NSE:INDGN,NSE:INOXINDIA,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:LTTS,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:NEULANDLAB,NSE:PARAGMILK,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:QPOWER,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHAILY,NSE:UNIMECH,NSE:UNOMINDA,NSE:URBANCO,NSE:WOCKPHARMA,###2-3 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AARTIPHARM,NSE:ABDL,NSE:ACUTAAS,NSE:ARIS,NSE:ATHERENERG,NSE:COFORGE,NSE:DIVISLAB,NSE:ETERNAL,NSE:GLAND,NSE:INDHOTEL,NSE:LUMAXTECH,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:SONACOMS,###3-6 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:WELSPUNLIV,###6+ MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:LAURUSLABS
```

| Symbol | Close | %off 52wk-high | %above 52wk-low | Age | SMA stack | RS gate | Day chg% |
|--------|------:|----------------:|------------------:|----:|:---------:|:-------:|--------:|
| [INDIGO](https://in.tradingview.com/chart/?symbol=NSE:INDIGO)<br><sub>✓ SAFE . ↗584Cr · 517Cr . ↑CMF9d</sub> | 5380.00 | -7.3% | +36.4% | 0d | SMA-OK | RS-OK | +1.28% |
| [PERSISTENT](https://in.tradingview.com/chart/?symbol=NSE:PERSISTENT)<br><sub>⚠ CAUTION . ↘183Cr · 511Cr . ↑CMF30d</sub> | 6213.00 | -4.6% | +44.5% | 0d | SMA-OK | RS-OK | +2.39% |
| [AXISCADES](https://in.tradingview.com/chart/?symbol=NSE:AXISCADES)<br><sub>✓ SAFE . ↗64Cr · 454Cr . ↑CMF0d</sub> | 1875.00 | -18.7% | +70.3% | 0d | SMA-OK | RS-OK | +10.62% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>✓ SAFE . →193Cr · 262Cr . ↓CMF7d</sub> | 19850.00 | -11.6% | +65.0% | 0d | SMA-OK | RS-OK | +0.35% |
| [WELCORP](https://in.tradingview.com/chart/?symbol=NSE:WELCORP)<br><sub>✓ SAFE . ↘107Cr · 250Cr . ↓CMF3d</sub> | 2371.20 | -16.6% | +228.5% | 0d | SMA-OK | RS-OK | +0.86% |
| [GABRIEL](https://in.tradingview.com/chart/?symbol=NSE:GABRIEL)<br><sub>✓ SAFE . ↗66Cr · 119Cr . ↑CMF0d</sub> | 1537.00 | -6.3% | +86.7% | 0d | SMA-OK | RS-OK | +3.71% |
| [GLAXO](https://in.tradingview.com/chart/?symbol=NSE:GLAXO)<br><sub>✓ SAFE . ↗54Cr · 92Cr . ↓CMF14d</sub> | 2880.00 | -7.3% | +36.9% | 0d | SMA-OK | RS-OK | -0.47% |
| [LALPATHLAB](https://in.tradingview.com/chart/?symbol=NSE:LALPATHLAB)<br><sub>✓ SAFE . ↘48Cr · 49Cr . ↓CMF25d</sub> | 1972.00 | -3.4% | +50.8% | 0d | SMA-OK | RS-OK | +1.59% |
| [TEXRAIL](https://in.tradingview.com/chart/?symbol=NSE:TEXRAIL)<br><sub>✓ SAFE . ↘14Cr · 32Cr . ↓CMF3d</sub> | 113.00 | -19.3% | +43.4% | 0d | SMA-OK | RS-OK | +1.79% |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL)<br><sub>✓ SAFE . ↘85Cr · 155Cr . ↑CMF13d</sub> | 25650.00 | -7.1% | +74.2% | 1d | SMA-OK | RS-OK | +3.99% |
| [ACMESOLAR](https://in.tradingview.com/chart/?symbol=NSE:ACMESOLAR)<br><sub>✓ SAFE . ↗40Cr · 97Cr . ↑CMF21d</sub> | 411.65 | -10.2% | +106.9% | 1d | SMA-OK | RS-OK | +2.12% |
| [BELRISE](https://in.tradingview.com/chart/?symbol=NSE:BELRISE)<br><sub>✓ SAFE . ↗826Cr · 237Cr . ↑CMF6d</sub> | 277.00 | -5.3% | +75.2% | 2d | SMA-OK | RS-OK | -3.81% |
| [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE)<br><sub>✓ SAFE . ↗125Cr · 298Cr . ↓CMF1d</sub> | 1670.00 | -11.7% | +48.2% | 3d | SMA-OK | RS-OK | +1.21% |
| [ABCAPITAL](https://in.tradingview.com/chart/?symbol=NSE:ABCAPITAL)<br><sub>⚠ CAUTION . ↘76Cr · 204Cr . ↓CMF1d</sub> | 404.00 | -5.4% | +38.2% | 3d | SMA-OK | RS-OK | -0.16% |
| [GOKEX](https://in.tradingview.com/chart/?symbol=NSE:GOKEX)<br><sub>✓ SAFE . ↘66Cr · 32Cr . ↓CMF10d</sub> | 917.85 | -3.5% | +69.4% | 4d | SMA-OK | RS-OK | -0.42% |
| [LENSKART](https://in.tradingview.com/chart/?symbol=NSE:LENSKART)<br><sub>✓ SAFE . ↗388Cr · 1016Cr . ↓CMF1d</sub> | 726.50 | -2.4% | +71.4% | 7d | SMA-OK | RS-OK | +1.54% |
| [LODHA](https://in.tradingview.com/chart/?symbol=NSE:LODHA)<br><sub>✓ SAFE . ↘164Cr · 403Cr . ↓CMF16d</sub> | 1245.00 | -5.4% | +83.9% | 7d | SMA-OK | RS-OK | +4.36% |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE)<br><sub>✓ SAFE . ↘47Cr · 70Cr . ↓CMF19d</sub> | 2229.00 | -5.6% | +63.4% | 7d | SMA-OK | RS-OK | -0.40% |
| [SHILPAMED](https://in.tradingview.com/chart/?symbol=NSE:SHILPAMED)<br><sub>✓ SAFE . ↘55Cr · 67Cr . ↓CMF1d</sub> | 940.00 | -12.5% | +252.1% | 7d | SMA-OK | RS-OK | -4.08% |
| [SHRIPISTON](https://in.tradingview.com/chart/?symbol=NSE:SHRIPISTON)<br><sub>✓ SAFE . ↘47Cr · 65Cr . ↑CMF20d</sub> | 4730.00 | -0.4% | +78.0% | 7d | SMA-OK | RS-OK | +0.92% |
| [ALIVUS](https://in.tradingview.com/chart/?symbol=NSE:ALIVUS)<br><sub>✓ SAFE . →29Cr · 34Cr . ↑CMF2d</sub> | 1541.00 | -1.1% | +78.9% | 7d | SMA-OK | RS-OK | -0.59% |
| [PROTEAN](https://in.tradingview.com/chart/?symbol=NSE:PROTEAN)<br><sub>✓ SAFE . ↗61Cr · 31Cr . ↓CMF18d</sub> | 686.00 | -12.2% | +53.7% | 7d | SMA-OK | RS-OK | -3.90% |
| [APOLLOHOSP](https://in.tradingview.com/chart/?symbol=NSE:APOLLOHOSP)<br><sub>⚠ CAUTION . →268Cr · 146Cr . ↓CMF13d</sub> | 9499.50 | -2.3% | +39.8% | 8d | SMA-OK | RS-OK | +0.42% |
| [BAJAJHCARE](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHCARE)<br><sub>✓ SAFE . ↗306Cr · 263Cr . ↑CMF24d</sub> | 489.00 | -6.5% | +77.9% | 9d | SMA-OK | RS-OK | -6.50% |
| [MEESHO](https://in.tradingview.com/chart/?symbol=NSE:MEESHO)<br><sub>✓ SAFE . ↘242Cr · 317Cr . ↑CMF1d</sub> | 273.90 | -0.1% | +103.2% | 10d | SMA-OK | RS-OK | +3.63% |
| [TORNTPHARM](https://in.tradingview.com/chart/?symbol=NSE:TORNTPHARM)<br><sub>⚠ CAUTION . →145Cr · 151Cr . ↑CMF30d</sub> | 5145.00 | -3.1% | +35.6% | 11d | SMA-OK | RS-OK | +0.88% |
| [BSE](https://in.tradingview.com/chart/?symbol=NSE:BSE)<br><sub>✓ SAFE . ↗1579Cr · 1919Cr . ↑CMF9d</sub> | 4026.40 | -8.6% | +56.2% | 12d | SMA-OK | RS-OK | -4.20% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>✓ SAFE . →195Cr · 512Cr . ↑CMF30d</sub> | 383.00 | -1.0% | +63.2% | 12d | SMA-OK | RS-OK | +3.33% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>✓ SAFE . →163Cr · 152Cr . ↑CMF14d</sub> | 1294.70 | -3.0% | +50.4% | 12d | SMA-OK | RS-OK | -0.79% |
| [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON)<br><sub>✓ SAFE . ↘283Cr · 128Cr . ↓CMF13d</sub> | 165.12 | -4.5% | +57.1% | 12d | SMA-OK | RS-OK | -1.07% |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP)<br><sub>✓ SAFE . ↘43Cr · 48Cr . ↑CMF11d</sub> | 815.00 | -1.6% | +69.5% | 12d | SMA-OK | RS-OK | -0.24% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>✓ SAFE . ↘94Cr · 46Cr . ↑CMF5d</sub> | 5089.00 | -6.6% | +143.2% | 12d | SMA-OK | RS-OK | -1.28% |
| [GALAPREC](https://in.tradingview.com/chart/?symbol=NSE:GALAPREC)<br><sub>✓ SAFE . ↘53Cr · 32Cr . ↑CMF10d</sub> | 1353.00 | -11.6% | +96.3% | 12d | SMA-OK | RS-OK | -8.89% |
| [AVALON](https://in.tradingview.com/chart/?symbol=NSE:AVALON)<br><sub>✓ SAFE . →58Cr · 29Cr . ↑CMF16d</sub> | 2144.90 | -15.5% | +170.2% | 12d | SMA-OK | RS-OK | -2.64% |
| [360ONE](https://in.tradingview.com/chart/?symbol=NSE:360ONE)<br><sub>⚠ CAUTION . →94Cr · 158Cr . ↑CMF30d</sub> | 1282.70 | -0.5% | +38.0% | 13d | SMA-OK | RS-OK | -0.54% |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL)<br><sub>✓ SAFE . →374Cr · 713Cr . ↑CMF10d</sub> | 434.70 | -6.3% | +79.3% | 17d | SMA-OK | RS-OK | -3.78% |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA)<br><sub>✓ SAFE . ↗234Cr · 405Cr . ↓CMF0d</sub> | 1637.90 | -8.1% | +155.9% | 17d | SMA-OK | RS-OK | +1.07% |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL)<br><sub>✓ SAFE . ↘88Cr · 309Cr . ↑CMF14d</sub> | 140.89 | -8.5% | +77.1% | 17d | SMA-OK | RS-OK | -0.09% |
| [ITCHOTELS](https://in.tradingview.com/chart/?symbol=NSE:ITCHOTELS)<br><sub>✓ SAFE . ↘87Cr · 270Cr . ↑CMF0d</sub> | 201.00 | -1.9% | +45.8% | 17d | SMA-OK | RS-OK | +1.98% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>✓ SAFE . ↘158Cr · 149Cr . ↑CMF30d</sub> | 406.20 | -5.1% | +40.7% | 17d | SMA-OK | RS-OK | -1.52% |
| [BBOX](https://in.tradingview.com/chart/?symbol=NSE:BBOX)<br><sub>✓ SAFE . ↘207Cr · 98Cr . ↓CMF1d</sub> | 962.15 | -14.4% | +115.2% | 17d | SMA-OK | RS-OK | -2.30% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>✓ SAFE . ↘64Cr · 85Cr . ↑CMF4d</sub> | 382.25 | -9.0% | +224.1% | 17d | SMA-OK | RS-OK | -3.48% |
| [PRIVISCL](https://in.tradingview.com/chart/?symbol=NSE:PRIVISCL)<br><sub>✓ SAFE . →62Cr · 50Cr . ↑CMF22d</sub> | 4050.10 | -3.1% | +54.8% | 17d | SMA-OK | RS-OK | -2.79% |
| [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN)<br><sub>✓ SAFE . →31Cr · 28Cr . ↑CMF27d . DEL36%(T-1)</sub> | 114.50 | -7.3% | +68.7% | 17d | SMA-OK | RS-OK | +1.10% |
| [PNB](https://in.tradingview.com/chart/?symbol=NSE:PNB)<br><sub>✓ SAFE . ↘258Cr · 294Cr . ↑CMF5d</sub> | 142.99 | -7.9% | +47.9% | 18d | SMA-OK | RS-OK | +1.45% |
| [SUDEEPPHRM](https://in.tradingview.com/chart/?symbol=NSE:SUDEEPPHRM)<br><sub>✓ SAFE . →49Cr · 41Cr . ↑CMF30d</sub> | 1545.00 | -4.5% | +191.5% | 18d | SMA-OK | RS-OK | +1.58% |
| [ANGELONE](https://in.tradingview.com/chart/?symbol=NSE:ANGELONE)<br><sub>✓ SAFE . ↘219Cr · 213Cr . ↑CMF1d</sub> | 378.00 | -6.9% | +77.4% | 19d | SMA-OK | RS-OK | -2.60% |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT)<br><sub>✓ SAFE . ↘121Cr · 89Cr . ↑CMF20d</sub> | 1415.90 | -7.0% | +88.1% | 19d | SMA-OK | RS-OK | +1.86% |
| [AEGISLOG](https://in.tradingview.com/chart/?symbol=NSE:AEGISLOG)<br><sub>✓ SAFE . ↗169Cr · 283Cr . ↑CMF30d</sub> | 1614.00 | 0.0% | +174.5% | 20d | SMA-OK | RS-OK | +3.93% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>⚠ CAUTION . ↘99Cr · 193Cr . ↑CMF2d</sub> | 940.00 | -2.3% | +30.4% | 21d | SMA-OK | RS-OK | -0.63% |
| [AKUMS](https://in.tradingview.com/chart/?symbol=NSE:AKUMS)<br><sub>✓ SAFE . →40Cr · 38Cr . ↑CMF17d</sub> | 900.00 | -6.6% | +114.4% | 21d | SMA-OK | RS-OK | -5.96% |
| [CPPLUS](https://in.tradingview.com/chart/?symbol=NSE:CPPLUS)<br><sub>✓ SAFE . ↗144Cr · 715Cr . ↑CMF15d</sub> | 4785.00 | 0.0% | +249.0% | 22d | SMA-OK | RS-OK | +8.75% |
| [HAL](https://in.tradingview.com/chart/?symbol=NSE:HAL)<br><sub>✓ SAFE . →574Cr · 514Cr . ↓CMF1d</sub> | 5422.00 | -5.9% | +55.5% | 22d | SMA-OK | RS-OK | -0.55% |
| [AETHER](https://in.tradingview.com/chart/?symbol=NSE:AETHER)<br><sub>✓ SAFE . →101Cr · 282Cr . ↑CMF28d</sub> | 2118.20 | 0.0% | +154.4% | 22d | SMA-OK | RS-OK | +0.77% |
| [NEULANDLAB](https://in.tradingview.com/chart/?symbol=NSE:NEULANDLAB)<br><sub>✓ SAFE . ↘78Cr · 143Cr . ↑CMF30d</sub> | 23380.00 | -2.6% | +102.3% | 22d | SMA-OK | RS-OK | +0.39% |
| [PARAS](https://in.tradingview.com/chart/?symbol=NSE:PARAS)<br><sub>✓ SAFE . ↘251Cr · 132Cr . ↓CMF17d</sub> | 1478.00 | -10.0% | +152.8% | 22d | SMA-OK | RS-OK | -2.25% |
| [ASTRAMICRO](https://in.tradingview.com/chart/?symbol=NSE:ASTRAMICRO)<br><sub>✓ SAFE . ↗140Cr · 129Cr . ↑CMF9d</sub> | 1855.60 | -2.2% | +116.9% | 22d | SMA-OK | RS-OK | +2.29% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>✓ SAFE . ↗89Cr · 59Cr . ↑CMF23d</sub> | 3815.00 | -2.6% | +109.4% | 22d | SMA-OK | RS-OK | -2.63% |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER)<br><sub>✓ SAFE . ↘31Cr · 30Cr . ↑CMF5d</sub> | 1653.00 | -5.5% | +177.8% | 23d | SMA-OK | RS-OK | -2.71% |
| [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH)<br><sub>✓ SAFE . ↗44Cr · 38Cr . ↑CMF8d</sub> | 1937.50 | -5.7% | +174.3% | 24d | SMA-OK | RS-OK | +0.96% |
| [WOCKPHARMA](https://in.tradingview.com/chart/?symbol=NSE:WOCKPHARMA)<br><sub>✓ SAFE . ↘208Cr · 644Cr . ↓CMF3d</sub> | 2240.40 | -10.1% | +103.6% | 26d | SMA-OK | RS-OK | -0.65% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>✓ SAFE . ↘91Cr · 107Cr . ↑CMF18d . DEL55%(T-1)</sub> | 583.00 | -2.9% | +108.3% | 26d | SMA-OK | RS-OK | -0.51% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>✓ SAFE . ↗198Cr · 76Cr . ↑CMF28d</sub> | 2615.00 | -4.1% | +143.6% | 26d | SMA-OK | RS-OK | -2.06% |
| [FINEORG](https://in.tradingview.com/chart/?symbol=NSE:FINEORG)<br><sub>✓ SAFE . ↗45Cr · 29Cr . ↑CMF19d</sub> | 6916.00 | -9.2% | +77.9% | 26d | SMA-OK | RS-OK | -3.25% |
| [GROWW](https://in.tradingview.com/chart/?symbol=NSE:GROWW)<br><sub>✓ SAFE . →589Cr · 792Cr . ↑CMF8d</sub> | 244.25 | -0.9% | +63.7% | 28d | SMA-OK | RS-OK | -0.91% |
| [PETRONET](https://in.tradingview.com/chart/?symbol=NSE:PETRONET)<br><sub>✓ SAFE . ↘75Cr · 215Cr . ↑CMF30d</sub> | 343.20 | -1.0% | +44.2% | 29d | SMA-OK | RS-OK | +0.57% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>✓ SAFE . →127Cr · 191Cr . ↑CMF2d</sub> | 1430.00 | -1.1% | +41.1% | 29d | SMA-OK | RS-OK | +1.42% |
| [POONAWALLA](https://in.tradingview.com/chart/?symbol=NSE:POONAWALLA)<br><sub>✓ SAFE . →78Cr · 114Cr . ↓CMF0d</sub> | 525.00 | -3.0% | +42.5% | 29d | SMA-OK | RS-OK | +1.45% |
| [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS)<br><sub>✓ SAFE . →54Cr · 110Cr . ↑CMF20d</sub> | 4454.00 | -5.4% | +46.1% | 29d | SMA-OK | RS-OK | -1.00% |
| [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL)<br><sub>✓ SAFE . ↘43Cr · 60Cr . ↑CMF0d</sub> | 445.50 | -10.9% | +53.1% | 30d | SMA-OK | RS-OK | -2.85% |
| [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN)<br><sub>✓ SAFE . →64Cr · 193Cr . ↑CMF30d</sub> | 14020.00 | 0.0% | +114.2% | 31d | SMA-OK | RS-OK | +3.26% |
| [BEML](https://in.tradingview.com/chart/?symbol=NSE:BEML)<br><sub>✓ SAFE . ↘122Cr · 113Cr . ↓CMF2d</sub> | 2391.00 | -2.8% | +74.6% | 31d | SMA-OK | RS-OK | -1.20% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>✓ SAFE . →108Cr · 54Cr . ↓CMF0d</sub> | 356.00 | -6.6% | +195.2% | 31d | SMA-OK | RS-OK | +1.28% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>✓ SAFE . →103Cr · 51Cr . ↑CMF7d</sub> | 340.50 | -13.1% | +89.3% | 31d | SMA-OK | RS-OK | -3.06% |
| [URBANCO](https://in.tradingview.com/chart/?symbol=NSE:URBANCO)<br><sub>✓ SAFE . ↘169Cr · 100Cr . ↑CMF30d</sub> | 200.00 | -3.6% | +94.1% | 34d | SMA-OK | RS-OK | -0.22% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>✓ SAFE . →625Cr · 755Cr . ↑CMF30d</sub> | 722.00 | -0.6% | +118.3% | 36d | SMA-OK | RS-OK | -0.45% |
| [MOTILALOFS](https://in.tradingview.com/chart/?symbol=NSE:MOTILALOFS)<br><sub>✓ SAFE . →161Cr · 289Cr . ↑CMF30d</sub> | 1333.10 | 0.0% | +112.2% | 36d | SMA-OK | RS-OK | +0.66% |
| [DLF](https://in.tradingview.com/chart/?symbol=NSE:DLF)<br><sub>✓ SAFE . →153Cr · 282Cr . ↓CMF0d</sub> | 779.00 | -3.9% | +54.5% | 36d | SMA-OK | RS-OK | -0.11% |
| [JYOTICNC](https://in.tradingview.com/chart/?symbol=NSE:JYOTICNC)<br><sub>✓ SAFE . →63Cr · 193Cr . ↑CMF30d</sub> | 1201.70 | 0.0% | +105.2% | 36d | SMA-OK | RS-OK | +1.55% |
| [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON)<br><sub>✓ SAFE . ↗68Cr · 146Cr . ↑CMF30d</sub> | 2199.00 | 0.0% | +238.3% | 36d | SMA-OK | RS-OK | +4.71% |
| [MEDANTA](https://in.tradingview.com/chart/?symbol=NSE:MEDANTA)<br><sub>✓ SAFE . →68Cr · 141Cr . ↑CMF8d</sub> | 1605.30 | -0.0% | +67.0% | 36d | SMA-OK | RS-OK | -0.04% |
| [ENGINERSIN](https://in.tradingview.com/chart/?symbol=NSE:ENGINERSIN)<br><sub>✓ SAFE . ↗210Cr · 127Cr . ↓CMF20d</sub> | 339.00 | -0.1% | +106.0% | 36d | SMA-OK | RS-OK | -0.12% |
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE)<br><sub>✓ SAFE . ↗62Cr · 98Cr . ↓CMF0d</sub> | 1313.30 | -5.0% | +75.4% | 36d | SMA-OK | RS-OK | -1.48% |
| [RKFORGE](https://in.tradingview.com/chart/?symbol=NSE:RKFORGE)<br><sub>✓ SAFE . ↘64Cr · 59Cr . ↑CMF11d</sub> | 889.00 | -4.1% | +92.1% | 36d | SMA-OK | RS-OK | -2.79% |
| [DYNAMATECH](https://in.tradingview.com/chart/?symbol=NSE:DYNAMATECH)<br><sub>⚠ CAUTION . →19Cr · 37Cr . ↑CMF0d</sub> | 14922.00 | -1.2% | +88.9% | 36d | SMA-OK | RS-OK | +3.71% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>✓ SAFE . ↗214Cr · 70Cr . ↑CMF30d</sub> | 573.15 | -0.6% | +117.1% | 38d | SMA-OK | RS-OK | +1.44% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>✓ SAFE . →150Cr · 916Cr . ↑CMF30d</sub> | 5599.00 | -1.1% | +88.5% | 39d | SMA-OK | RS-OK | +6.47% |
| [ANTHEM](https://in.tradingview.com/chart/?symbol=NSE:ANTHEM)<br><sub>✓ SAFE . ↘67Cr · 210Cr . ↓CMF15d</sub> | 1077.00 | -2.4% | +83.2% | 39d | SMA-OK | RS-OK | +0.65% |
| [MANKIND](https://in.tradingview.com/chart/?symbol=NSE:MANKIND)<br><sub>✓ SAFE . →97Cr · 183Cr . ↑CMF23d</sub> | 2850.00 | 0.0% | +47.9% | 39d | SMA-OK | RS-OK | +1.06% |
| [MCX](https://in.tradingview.com/chart/?symbol=NSE:MCX)<br><sub>✓ SAFE . →723Cr · 959Cr . ↑CMF30d</sub> | 3830.00 | -7.1% | +76.9% | 40d | SMA-OK | RS-OK | -0.85% |
| [SANSERA](https://in.tradingview.com/chart/?symbol=NSE:SANSERA)<br><sub>✓ SAFE . ↗193Cr · 768Cr . ↑CMF30d</sub> | 5543.00 | 0.0% | +236.7% | 41d | SMA-OK | RS-OK | +4.84% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>✓ SAFE . ↗436Cr · 569Cr . ↑CMF30d</sub> | 3345.00 | 0.0% | +74.2% | 41d | SMA-OK | RS-OK | +1.06% |
| [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN)<br><sub>✓ SAFE . →35Cr · 29Cr . ↑CMF8d</sub> | 712.10 | -1.9% | +68.1% | 41d | SMA-OK | RS-OK | -1.91% |
| [AUROPHARMA](https://in.tradingview.com/chart/?symbol=NSE:AUROPHARMA)<br><sub>✓ SAFE . →234Cr · 471Cr . ↑CMF30d</sub> | 1946.00 | -0.8% | +73.5% | 42d | SMA-OK | RS-OK | +0.25% |
| [SAILIFE](https://in.tradingview.com/chart/?symbol=NSE:SAILIFE)<br><sub>✓ SAFE . →198Cr · 467Cr . ↑CMF10d</sub> | 2230.40 | -0.8% | +180.6% | 42d | SMA-OK | RS-OK | +0.24% |
| [NAVINFLUOR](https://in.tradingview.com/chart/?symbol=NSE:NAVINFLUOR)<br><sub>✓ SAFE . ↘162Cr · 332Cr . ↑CMF30d</sub> | 11685.00 | -3.3% | +105.1% | 42d | SMA-OK | RS-OK | -0.31% |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL)<br><sub>✓ SAFE . ↘38Cr · 84Cr . ↑CMF4d</sub> | 1220.00 | -3.2% | +50.5% | 42d | SMA-OK | RS-OK | -0.32% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>✓ SAFE . ↗243Cr · 763Cr . ↑CMF4d</sub> | 2460.00 | 0.0% | +66.5% | 43d | SMA-OK | RS-OK | +4.24% |
| [LUMAXTECH](https://in.tradingview.com/chart/?symbol=NSE:LUMAXTECH)<br><sub>✓ SAFE . ↗79Cr · 83Cr . ↓CMF1d</sub> | 2753.00 | 0.0% | +113.8% | 44d | SMA-OK | RS-OK | +0.36% |
| [PPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:PPLPHARMA)<br><sub>✓ SAFE . ↘75Cr · 72Cr . ↑CMF30d</sub> | 262.90 | -4.5% | +97.3% | 44d | SMA-OK | RS-OK | -2.60% |
| [DIVISLAB](https://in.tradingview.com/chart/?symbol=NSE:DIVISLAB)<br><sub>✓ SAFE . →812Cr · 2535Cr . ↑CMF30d</sub> | 13285.00 | 0.0% | +128.2% | 45d | SMA-OK | RS-OK | +0.49% |
| [GLAND](https://in.tradingview.com/chart/?symbol=NSE:GLAND)<br><sub>✓ SAFE . ↗130Cr · 548Cr . ↓CMF12d</sub> | 3360.00 | -4.2% | +110.4% | 45d | SMA-OK | RS-OK | +1.02% |
| [SONACOMS](https://in.tradingview.com/chart/?symbol=NSE:SONACOMS)<br><sub>✓ SAFE . →205Cr · 479Cr . ↑CMF30d</sub> | 1024.00 | 0.0% | +130.4% | 45d | SMA-OK | RS-OK | +1.39% |
| [ARIS](https://in.tradingview.com/chart/?symbol=NSE:ARIS)<br><sub>✓ SAFE . ↘29Cr · 79Cr . ↑CMF3d</sub> | 184.10 | -15.8% | +118.7% | 45d | SMA-OK | RS-OK | -0.49% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>✓ SAFE . ↘43Cr · 39Cr . ↑CMF11d</sub> | 1175.30 | -5.4% | +98.5% | 45d | SMA-OK | RS-OK | -0.65% |
| [ETERNAL](https://in.tradingview.com/chart/?symbol=NSE:ETERNAL)<br><sub>⚠ CAUTION . →879Cr · 970Cr . ↑CMF30d</sub> | 412.80 | 0.0% | +91.4% | 46d | SMA-OK | RS-OK | +0.46% |
| [ACUTAAS](https://in.tradingview.com/chart/?symbol=NSE:ACUTAAS)<br><sub>✓ SAFE . ↗224Cr · 376Cr . ↑CMF20d</sub> | 4280.10 | -5.7% | +167.1% | 46d | SMA-OK | RS-OK | -4.59% |
| [ATHERENERG](https://in.tradingview.com/chart/?symbol=NSE:ATHERENERG)<br><sub>✓ SAFE . ↗371Cr · 347Cr . ↑CMF10d</sub> | 2126.10 | -3.6% | +253.6% | 46d | SMA-OK | RS-OK | -1.98% |
| [INDHOTEL](https://in.tradingview.com/chart/?symbol=NSE:INDHOTEL)<br><sub>✓ SAFE . ↗342Cr · 1129Cr . ↑CMF5d</sub> | 926.00 | 0.0% | +62.2% | 48d | SMA-OK | RS-OK | +1.98% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>✓ SAFE . ↘387Cr · 695Cr . ↑CMF30d</sub> | 2289.00 | -0.9% | +113.1% | 48d | SMA-OK | RS-OK | +2.42% |
| [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL)<br><sub>✓ SAFE . ↘33Cr · 59Cr . ↓CMF1d</sub> | 853.00 | -5.0% | +122.0% | 63d | SMA-OK | RS-OK | -0.23% |
| [WELSPUNLIV](https://in.tradingview.com/chart/?symbol=NSE:WELSPUNLIV)<br><sub>✓ SAFE . ↘89Cr · 261Cr . ↓CMF6d</sub> | 269.85 | -7.5% | +149.1% | 98d | SMA-OK | RS-OK | +0.92% |
| [LAURUSLABS](https://in.tradingview.com/chart/?symbol=NSE:LAURUSLABS)<br><sub>✓ SAFE . ↗783Cr · 1953Cr . ↑CMF30d</sub> | 2695.10 | -7.8% | +189.7% | 149d | SMA-OK | RS-OK | -5.96% |

### By Trend Age

**<2 WEEKS** (25)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ABCAPITAL,NSE:ACMESOLAR,NSE:ALIVUS,NSE:APOLLOHOSP,NSE:AXISCADES,NSE:BAJAJHCARE,NSE:BELRISE,NSE:EMCURE,NSE:GABRIEL,NSE:GLAXO,NSE:GOKEX,NSE:INDIGO,NSE:LALPATHLAB,NSE:LENSKART,NSE:LODHA,NSE:MEESHO,NSE:PERSISTENT,NSE:PRESTIGE,NSE:PROTEAN,NSE:PTCIL,NSE:SHILPAMED,NSE:SHRIPISTON,NSE:SOLARINDS,NSE:TEXRAIL,NSE:WELCORP
```

**2-4 WEEKS** (26)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:360ONE,NSE:AEGISLOG,NSE:AKUMS,NSE:ANGELONE,NSE:ARFIN,NSE:AVALON,NSE:BBOX,NSE:BHEL,NSE:BSE,NSE:CENTUM,NSE:CYIENT,NSE:DIACABS,NSE:GALAPREC,NSE:ITCHOTELS,NSE:MARICO,NSE:MINDACORP,NSE:MOTHERSON,NSE:NYKAA,NSE:PNB,NSE:PRIVISCL,NSE:PWL,NSE:RBLBANK,NSE:SUDEEPPHRM,NSE:SYRMA,NSE:TORNTPHARM,NSE:ZYDUSLIFE
```

**1-2 MONTHS** (46)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ACE,NSE:AETHER,NSE:ANTHEM,NSE:ASTRAMICRO,NSE:AUROPHARMA,NSE:BEML,NSE:COHANCE,NSE:CPPLUS,NSE:CRAFTSMAN,NSE:DLF,NSE:DYNAMATECH,NSE:ENGINERSIN,NSE:FINEORG,NSE:FLUOROCHEM,NSE:GLENMARK,NSE:GREAVESCOT,NSE:GROWW,NSE:HAL,NSE:HONASA,NSE:IGIL,NSE:INDGN,NSE:INOXINDIA,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KPRMILL,NSE:LTTS,NSE:MANKIND,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NAVINFLUOR,NSE:NEULANDLAB,NSE:PARAGMILK,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:QPOWER,NSE:RKFORGE,NSE:RUBICON,NSE:SAILIFE,NSE:SANSERA,NSE:SHAILY,NSE:UNIMECH,NSE:UNOMINDA,NSE:URBANCO,NSE:WOCKPHARMA
```

**2-3 MONTHS** (14)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AARTIPHARM,NSE:ABDL,NSE:ACUTAAS,NSE:ARIS,NSE:ATHERENERG,NSE:COFORGE,NSE:DIVISLAB,NSE:ETERNAL,NSE:GLAND,NSE:INDHOTEL,NSE:LUMAXTECH,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:SONACOMS
```

**3-6 MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:WELSPUNLIV
```

**6+ MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LAURUSLABS
```
---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
