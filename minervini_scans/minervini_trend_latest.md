> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# Minervini Trend Template Scan - 2027-01-01
*Generated 2027-01-01 15:47 IST*

### Additions / Deletions vs previous run
| Additions | Deletions |
|-----------|-----------|
| [AEGISVOPAK](https://in.tradingview.com/chart/?symbol=NSE:AEGISVOPAK) | [AKUMS](https://in.tradingview.com/chart/?symbol=NSE:AKUMS) |
| [AFFLE](https://in.tradingview.com/chart/?symbol=NSE:AFFLE) | [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG) |
| [ARIS](https://in.tradingview.com/chart/?symbol=NSE:ARIS) | [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL) |
| [ASKAUTOLTD](https://in.tradingview.com/chart/?symbol=NSE:ASKAUTOLTD) | [CEMPRO](https://in.tradingview.com/chart/?symbol=NSE:CEMPRO) |
| [BLUESTONE](https://in.tradingview.com/chart/?symbol=NSE:BLUESTONE) | [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS) |
| [EICHERMOT](https://in.tradingview.com/chart/?symbol=NSE:EICHERMOT) | [GALAPREC](https://in.tradingview.com/chart/?symbol=NSE:GALAPREC) |
| [FINEORG](https://in.tradingview.com/chart/?symbol=NSE:FINEORG) | [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN) |
| [GNA](https://in.tradingview.com/chart/?symbol=NSE:GNA) | [INDIGO](https://in.tradingview.com/chart/?symbol=NSE:INDIGO) |
| [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL) | [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON) |
| [NITINSPIN](https://in.tradingview.com/chart/?symbol=NSE:NITINSPIN) | [NPST](https://in.tradingview.com/chart/?symbol=NSE:NPST) |
| [NRBBEARING](https://in.tradingview.com/chart/?symbol=NSE:NRBBEARING) | [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY) |
| [POLYMED](https://in.tradingview.com/chart/?symbol=NSE:POLYMED) | [SHRIPISTON](https://in.tradingview.com/chart/?symbol=NSE:SHRIPISTON) |
| [SAMBHV](https://in.tradingview.com/chart/?symbol=NSE:SAMBHV) | [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA) |
| [SCPL](https://in.tradingview.com/chart/?symbol=NSE:SCPL) | [UDS](https://in.tradingview.com/chart/?symbol=NSE:UDS) |
| [SOLARA](https://in.tradingview.com/chart/?symbol=NSE:SOLARA) | [VIJAYA](https://in.tradingview.com/chart/?symbol=NSE:VIJAYA) |
| [SSWL](https://in.tradingview.com/chart/?symbol=NSE:SSWL) |  |
| [SUDEEPPHRM](https://in.tradingview.com/chart/?symbol=NSE:SUDEEPPHRM) |  |
| [TVSMOTOR](https://in.tradingview.com/chart/?symbol=NSE:TVSMOTOR) |  |
| [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH) |  |
| [ZOTA](https://in.tradingview.com/chart/?symbol=NSE:ZOTA) |  |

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

**Qualifying: 122**

### Trend Template Qualifiers

**TradingView watchlist** *(sectioned by trend age — paste into TV import)*
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###<2 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ABCAPITAL,NSE:AEROFLEX,NSE:AFFLE,NSE:APOLLOHOSP,NSE:ASKAUTOLTD,NSE:BALRAMCHIN,NSE:BELRISE,NSE:BLUESTONE,NSE:EICHERMOT,NSE:GABRIEL,NSE:GLAXO,NSE:GNA,NSE:GOKEX,NSE:HARSHA,NSE:LENSKART,NSE:LODHA,NSE:PERSISTENT,NSE:POLYMED,NSE:PRESTIGE,NSE:PTCIL,NSE:SHILPAMED,NSE:SOLARINDS,NSE:SSWL,NSE:TIMETECHNO,NSE:TVSMOTOR,NSE:WELCORP,NSE:ZENTEC,NSE:ZOTA,###2-4 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:360ONE,NSE:ANGELONE,NSE:ARFIN,NSE:AVALON,NSE:BAJAJHCARE,NSE:BBOX,NSE:BSE,NSE:CENTUM,NSE:CYIENT,NSE:GMMPFAUDLR,NSE:ITCHOTELS,NSE:MEESHO,NSE:MINDACORP,NSE:NRBBEARING,NSE:NYKAA,NSE:PNB,NSE:PRIVISCL,NSE:PWL,NSE:RBLBANK,NSE:SETL,NSE:SOLARA,NSE:STARHEALTH,NSE:SUDEEPPHRM,NSE:SYRMA,NSE:TORNTPHARM,NSE:ZYDUSLIFE,###1-2 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ACE,NSE:AEGISLOG,NSE:AEGISVOPAK,NSE:AETHER,NSE:ANTHEM,NSE:APLLTD,NSE:ASTRAMICRO,NSE:BEML,NSE:COHANCE,NSE:CPPLUS,NSE:CRAFTSMAN,NSE:DLF,NSE:ENGINERSIN,NSE:FINEORG,NSE:FLUOROCHEM,NSE:GREAVESCOT,NSE:GROWW,NSE:HAL,NSE:HONASA,NSE:IGIL,NSE:INOXINDIA,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:LTTS,NSE:MANKIND,NSE:MARICO,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NELCAST,NSE:NEULANDLAB,NSE:PARAGMILK,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:QPOWER,NSE:RKFORGE,NSE:RUBICON,NSE:SAMBHV,NSE:SCPL,NSE:UNIMECH,NSE:UNOMINDA,NSE:URBANCO,NSE:WOCKPHARMA,###2-3 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AARTIPHARM,NSE:ACUTAAS,NSE:ARIS,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:COFORGE,NSE:DIVISLAB,NSE:ETERNAL,NSE:GLAND,NSE:GLENMARK,NSE:ICIL,NSE:INDHOTEL,NSE:KPRMILL,NSE:LUMAXTECH,NSE:NAVINFLUOR,NSE:NITINSPIN,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:SAILIFE,NSE:SANSERA,NSE:SONACOMS,###3-6 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ABDL,NSE:WELSPUNLIV,###6+ MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:LAURUSLABS
```

| Symbol | Close | %off 52wk-high | %above 52wk-low | Age | SMA stack | RS gate | Day chg% |
|--------|------:|----------------:|------------------:|----:|:---------:|:-------:|--------:|
| [AFFLE](https://in.tradingview.com/chart/?symbol=NSE:AFFLE)<br><sub>✓ SAFE . ↗149Cr · 527Cr . ↑CMF10d</sub> | 1679.00 | -7.8% | +32.3% | 0d | SMA-OK | RS-OK | +8.71% |
| [TVSMOTOR](https://in.tradingview.com/chart/?symbol=NSE:TVSMOTOR)<br><sub>✓ SAFE . ↘272Cr · 261Cr . ↑CMF30d</sub> | 4401.30 | -4.6% | +34.0% | 0d | SMA-OK | RS-OK | +1.46% |
| [GNA](https://in.tradingview.com/chart/?symbol=NSE:GNA)<br><sub>✓ SAFE . ↗23Cr · 168Cr . ↑CMF0d</sub> | 540.00 | -13.0% | +61.6% | 0d | SMA-OK | RS-OK | +11.73% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>✓ SAFE . →195Cr · 160Cr . ↓CMF9d</sub> | 20350.00 | -9.4% | +69.2% | 0d | SMA-OK | RS-OK | +0.64% |
| [PERSISTENT](https://in.tradingview.com/chart/?symbol=NSE:PERSISTENT)<br><sub>⚠ CAUTION . ↘174Cr · 130Cr . ↑CMF30d</sub> | 6232.00 | -4.3% | +45.0% | 0d | SMA-OK | RS-OK | +1.37% |
| [WELCORP](https://in.tradingview.com/chart/?symbol=NSE:WELCORP)<br><sub>✓ SAFE . →99Cr · 61Cr . ↑CMF1d</sub> | 2327.40 | -18.1% | +222.4% | 0d | SMA-OK | RS-OK | -0.88% |
| [BALRAMCHIN](https://in.tradingview.com/chart/?symbol=NSE:BALRAMCHIN)<br><sub>✓ SAFE . ↘33Cr · 23Cr . ↓CMF9d</sub> | 680.90 | -11.2% | +71.2% | 0d | SMA-OK | RS-OK | -1.17% |
| [GLAXO](https://in.tradingview.com/chart/?symbol=NSE:GLAXO)<br><sub>✓ SAFE . ↗52Cr · 22Cr . ↓CMF16d</sub> | 2884.90 | -7.1% | +37.2% | 0d | SMA-OK | RS-OK | -0.27% |
| [GABRIEL](https://in.tradingview.com/chart/?symbol=NSE:GABRIEL)<br><sub>✓ SAFE . ↗67Cr · 20Cr . ↑CMF2d</sub> | 1545.00 | -5.9% | +87.7% | 0d | SMA-OK | RS-OK | +0.46% |
| [EICHERMOT](https://in.tradingview.com/chart/?symbol=NSE:EICHERMOT)<br><sub>⚠ CAUTION . →331Cr · 1063Cr . ↑CMF30d</sub> | 8885.00 | 0.0% | +34.9% | 1d | SMA-OK | RS-OK | +4.47% |
| [SSWL](https://in.tradingview.com/chart/?symbol=NSE:SSWL)<br><sub>✓ SAFE . ↗48Cr · 167Cr . ↑CMF1d</sub> | 514.00 | -10.3% | +201.6% | 1d | SMA-OK | RS-OK | +9.13% |
| [POLYMED](https://in.tradingview.com/chart/?symbol=NSE:POLYMED)<br><sub>✓ SAFE . ↗71Cr · 28Cr . ↑CMF9d</sub> | 2006.00 | 0.0% | +68.4% | 1d | SMA-OK | RS-OK | +3.83% |
| [TIMETECHNO](https://in.tradingview.com/chart/?symbol=NSE:TIMETECHNO)<br><sub>✓ SAFE . ↗85Cr · 106Cr . ↑CMF0d</sub> | 213.50 | -1.3% | +37.5% | 2d | SMA-OK | RS-OK | +4.15% |
| [ZENTEC](https://in.tradingview.com/chart/?symbol=NSE:ZENTEC)<br><sub>✓ SAFE . ↘76Cr · 29Cr . ↓CMF5d</sub> | 1828.60 | -10.1% | +48.9% | 2d | SMA-OK | RS-OK | +0.20% |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL)<br><sub>✓ SAFE . ↘73Cr · 17Cr . ↑CMF15d</sub> | 25210.00 | -8.7% | +71.2% | 3d | SMA-OK | RS-OK | -1.96% |
| [BELRISE](https://in.tradingview.com/chart/?symbol=NSE:BELRISE)<br><sub>✓ SAFE . ↗824Cr · 83Cr . ↑CMF8d</sub> | 277.90 | -5.0% | +75.7% | 4d | SMA-OK | RS-OK | -1.00% |
| [ABCAPITAL](https://in.tradingview.com/chart/?symbol=NSE:ABCAPITAL)<br><sub>⚠ CAUTION . →85Cr · 76Cr . ↑CMF0d</sub> | 412.20 | -3.5% | +41.0% | 5d | SMA-OK | RS-OK | +1.10% |
| [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE)<br><sub>✓ SAFE . →107Cr · 38Cr . ↑CMF1d</sub> | 1680.00 | -11.2% | +49.1% | 5d | SMA-OK | RS-OK | +0.79% |
| [ASKAUTOLTD](https://in.tradingview.com/chart/?symbol=NSE:ASKAUTOLTD)<br><sub>✓ SAFE . →14Cr · 22Cr . ↑CMF1d</sub> | 653.00 | -3.8% | +71.8% | 5d | SMA-OK | RS-OK | +4.81% |
| [GOKEX](https://in.tradingview.com/chart/?symbol=NSE:GOKEX)<br><sub>✓ SAFE . ↘48Cr · 26Cr . ↓CMF12d</sub> | 938.45 | -1.3% | +73.2% | 6d | SMA-OK | RS-OK | -0.18% |
| [ZOTA](https://in.tradingview.com/chart/?symbol=NSE:ZOTA)<br><sub>✓ SAFE . ↗10Cr · 19Cr . ↑CMF9d</sub> | 1452.70 | -5.3% | +41.3% | 7d | SMA-OK | RS-OK | +3.03% |
| [LODHA](https://in.tradingview.com/chart/?symbol=NSE:LODHA)<br><sub>✓ SAFE . →176Cr · 145Cr . ↑CMF1d</sub> | 1250.20 | -5.0% | +84.7% | 9d | SMA-OK | RS-OK | -0.38% |
| [LENSKART](https://in.tradingview.com/chart/?symbol=NSE:LENSKART)<br><sub>✓ SAFE . ↗361Cr · 92Cr . ↑CMF0d</sub> | 728.00 | -2.2% | +71.7% | 9d | SMA-OK | RS-OK | +0.71% |
| [AEROFLEX](https://in.tradingview.com/chart/?symbol=NSE:AEROFLEX)<br><sub>✓ SAFE . ↗146Cr · 60Cr . ↓CMF30d</sub> | 508.45 | -11.3% | +220.2% | 9d | SMA-OK | RS-OK | +1.49% |
| [BLUESTONE](https://in.tradingview.com/chart/?symbol=NSE:BLUESTONE)<br><sub>✓ SAFE . →29Cr · 31Cr . ↑CMF13d</sub> | 790.55 | -15.0% | +95.9% | 9d | SMA-OK | RS-OK | +1.34% |
| [HARSHA](https://in.tradingview.com/chart/?symbol=NSE:HARSHA)<br><sub>✓ SAFE . ↗176Cr · 29Cr . ↑CMF7d</sub> | 539.80 | -0.2% | +71.8% | 9d | SMA-OK | RS-OK | +1.85% |
| [SHILPAMED](https://in.tradingview.com/chart/?symbol=NSE:SHILPAMED)<br><sub>✓ SAFE . ↘47Cr · 17Cr . ↑CMF0d</sub> | 937.00 | -12.7% | +250.9% | 9d | SMA-OK | RS-OK | -0.64% |
| [APOLLOHOSP](https://in.tradingview.com/chart/?symbol=NSE:APOLLOHOSP)<br><sub>⚠ CAUTION . →237Cr · 60Cr . ↓CMF0d</sub> | 9619.50 | -1.0% | +41.6% | 10d | SMA-OK | RS-OK | +0.20% |
| [BAJAJHCARE](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHCARE)<br><sub>✓ SAFE . →200Cr · 94Cr . ↑CMF26d</sub> | 512.00 | -2.1% | +86.2% | 11d | SMA-OK | RS-OK | +4.97% |
| [MEESHO](https://in.tradingview.com/chart/?symbol=NSE:MEESHO)<br><sub>✓ SAFE . →334Cr · 904Cr . ↑CMF3d</sub> | 288.40 | 0.0% | +114.0% | 12d | SMA-OK | RS-OK | +2.36% |
| [STARHEALTH](https://in.tradingview.com/chart/?symbol=NSE:STARHEALTH)<br><sub>✓ SAFE . →41Cr · 34Cr . ↑CMF25d</sub> | 647.00 | -0.3% | +52.2% | 12d | SMA-OK | RS-OK | +1.85% |
| [TORNTPHARM](https://in.tradingview.com/chart/?symbol=NSE:TORNTPHARM)<br><sub>⚠ CAUTION . →130Cr · 104Cr . ↑CMF30d</sub> | 5108.00 | -3.8% | +34.6% | 13d | SMA-OK | RS-OK | -0.55% |
| [BSE](https://in.tradingview.com/chart/?symbol=NSE:BSE)<br><sub>✓ SAFE . ↗1635Cr · 946Cr . ↑CMF11d</sub> | 4173.90 | -5.2% | +61.9% | 14d | SMA-OK | RS-OK | +0.94% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>✓ SAFE . ↘108Cr · 101Cr . ↑CMF16d</sub> | 1303.90 | -2.3% | +51.5% | 14d | SMA-OK | RS-OK | +0.61% |
| [AVALON](https://in.tradingview.com/chart/?symbol=NSE:AVALON)<br><sub>✓ SAFE . →64Cr · 85Cr . ↑CMF18d</sub> | 2100.00 | -17.2% | +164.5% | 14d | SMA-OK | RS-OK | +0.24% |
| [SOLARA](https://in.tradingview.com/chart/?symbol=NSE:SOLARA)<br><sub>✓ SAFE . ↘29Cr · 61Cr . ↑CMF12d</sub> | 796.00 | -0.1% | +87.1% | 14d | SMA-OK | RS-OK | +8.17% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>✓ SAFE . →186Cr · 58Cr . ↑CMF30d</sub> | 387.40 | 0.0% | +65.1% | 14d | SMA-OK | RS-OK | +0.89% |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP)<br><sub>✓ SAFE . ↘29Cr · 31Cr . ↑CMF13d</sub> | 793.30 | -4.2% | +65.0% | 14d | SMA-OK | RS-OK | -2.84% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>✓ SAFE . ↘71Cr · 25Cr . ↑CMF7d</sub> | 5155.00 | -5.3% | +146.3% | 14d | SMA-OK | RS-OK | +1.48% |
| [360ONE](https://in.tradingview.com/chart/?symbol=NSE:360ONE)<br><sub>⚠ CAUTION . →89Cr · 43Cr . ↑CMF30d</sub> | 1291.00 | -0.1% | +38.9% | 15d | SMA-OK | RS-OK | -0.10% |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA)<br><sub>✓ SAFE . ↗234Cr · 105Cr . ↓CMF2d</sub> | 1617.00 | -9.3% | +152.6% | 19d | SMA-OK | RS-OK | -0.89% |
| [BBOX](https://in.tradingview.com/chart/?symbol=NSE:BBOX)<br><sub>✓ SAFE . ↘235Cr · 101Cr . ↑CMF1d</sub> | 1052.20 | -6.4% | +135.3% | 19d | SMA-OK | RS-OK | +2.95% |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL)<br><sub>✓ SAFE . ↘85Cr · 67Cr . ↑CMF16d</sub> | 143.50 | -6.8% | +80.4% | 19d | SMA-OK | RS-OK | +1.70% |
| [ITCHOTELS](https://in.tradingview.com/chart/?symbol=NSE:ITCHOTELS)<br><sub>✓ SAFE . ↘78Cr · 62Cr . ↑CMF2d</sub> | 203.35 | -0.7% | +47.5% | 19d | SMA-OK | RS-OK | +1.07% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>✓ SAFE . ↘136Cr · 41Cr . ↑CMF30d</sub> | 411.50 | -3.9% | +42.6% | 19d | SMA-OK | RS-OK | +0.86% |
| [NRBBEARING](https://in.tradingview.com/chart/?symbol=NSE:NRBBEARING)<br><sub>✓ SAFE . ↘15Cr · 21Cr . ↑CMF19d</sub> | 533.20 | -1.7% | +146.6% | 19d | SMA-OK | RS-OK | +1.18% |
| [ARFIN](https://in.tradingview.com/chart/?symbol=NSE:ARFIN)<br><sub>✓ SAFE . →32Cr · 21Cr . ↑CMF29d</sub> | 119.50 | -3.3% | +74.2% | 19d | SMA-OK | RS-OK | +0.59% |
| [SETL](https://in.tradingview.com/chart/?symbol=NSE:SETL)<br><sub>✓ SAFE . →43Cr · 19Cr . ↑CMF19d</sub> | 528.05 | -6.4% | +399.8% | 19d | SMA-OK | RS-OK | +4.99% |
| [PRIVISCL](https://in.tradingview.com/chart/?symbol=NSE:PRIVISCL)<br><sub>✓ SAFE . →62Cr · 18Cr . ↑CMF24d</sub> | 4050.00 | -3.1% | +54.8% | 19d | SMA-OK | RS-OK | -1.77% |
| [GMMPFAUDLR](https://in.tradingview.com/chart/?symbol=NSE:GMMPFAUDLR)<br><sub>✓ SAFE . ↘36Cr · 15Cr . ↑CMF22d</sub> | 1485.00 | -8.8% | +101.2% | 19d | SMA-OK | RS-OK | +1.57% |
| [PNB](https://in.tradingview.com/chart/?symbol=NSE:PNB)<br><sub>✓ SAFE . ↘226Cr · 138Cr . ↑CMF7d</sub> | 141.31 | -9.0% | +46.2% | 20d | SMA-OK | RS-OK | -1.00% |
| [SUDEEPPHRM](https://in.tradingview.com/chart/?symbol=NSE:SUDEEPPHRM)<br><sub>✓ SAFE . ↘45Cr · 31Cr . ↑CMF30d</sub> | 1599.90 | -1.1% | +201.9% | 20d | SMA-OK | RS-OK | +3.22% |
| [ANGELONE](https://in.tradingview.com/chart/?symbol=NSE:ANGELONE)<br><sub>✓ SAFE . ↘222Cr · 153Cr . ↑CMF3d</sub> | 394.60 | -2.8% | +85.2% | 21d | SMA-OK | RS-OK | +1.86% |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT)<br><sub>✓ SAFE . →115Cr · 37Cr . ↑CMF22d</sub> | 1426.00 | -6.4% | +89.4% | 21d | SMA-OK | RS-OK | -0.45% |
| [AEGISLOG](https://in.tradingview.com/chart/?symbol=NSE:AEGISLOG)<br><sub>✓ SAFE . ↗177Cr · 88Cr . ↑CMF30d</sub> | 1666.00 | 0.0% | +183.4% | 22d | SMA-OK | RS-OK | +0.36% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>⚠ CAUTION . ↘101Cr · 39Cr . ↑CMF4d</sub> | 948.00 | -1.5% | +31.5% | 23d | SMA-OK | RS-OK | +0.94% |
| [HAL](https://in.tradingview.com/chart/?symbol=NSE:HAL)<br><sub>✓ SAFE . ↗596Cr · 207Cr . ↓CMF3d</sub> | 5378.00 | -6.7% | +54.2% | 24d | SMA-OK | RS-OK | -0.77% |
| [CPPLUS](https://in.tradingview.com/chart/?symbol=NSE:CPPLUS)<br><sub>✓ SAFE . ↗150Cr · 98Cr . ↑CMF17d</sub> | 4481.00 | -6.4% | +226.8% | 24d | SMA-OK | RS-OK | -2.50% |
| [PARAS](https://in.tradingview.com/chart/?symbol=NSE:PARAS)<br><sub>✓ SAFE . ↘213Cr · 69Cr . ↓CMF19d</sub> | 1455.60 | -11.4% | +149.0% | 24d | SMA-OK | RS-OK | -1.85% |
| [AETHER](https://in.tradingview.com/chart/?symbol=NSE:AETHER)<br><sub>✓ SAFE . ↗103Cr · 58Cr . ↑CMF30d</sub> | 2139.90 | 0.0% | +157.0% | 24d | SMA-OK | RS-OK | +1.51% |
| [ASTRAMICRO](https://in.tradingview.com/chart/?symbol=NSE:ASTRAMICRO)<br><sub>✓ SAFE . ↗134Cr · 44Cr . ↑CMF11d</sub> | 1864.00 | -1.8% | +117.8% | 24d | SMA-OK | RS-OK | -0.36% |
| [NEULANDLAB](https://in.tradingview.com/chart/?symbol=NSE:NEULANDLAB)<br><sub>✓ SAFE . ↘71Cr · 32Cr . ↑CMF30d</sub> | 23350.00 | -2.7% | +102.1% | 24d | SMA-OK | RS-OK | +1.10% |
| [SAMBHV](https://in.tradingview.com/chart/?symbol=NSE:SAMBHV)<br><sub>✓ SAFE . ↘22Cr · 22Cr . ↑CMF27d</sub> | 186.50 | -0.8% | +126.6% | 24d | SMA-OK | RS-OK | +1.91% |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER)<br><sub>✓ SAFE . ↘32Cr · 36Cr . ↓CMF0d</sub> | 1743.00 | -0.4% | +192.9% | 25d | SMA-OK | RS-OK | +2.53% |
| [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH)<br><sub>✓ SAFE . ↘32Cr · 15Cr . ↑CMF10d</sub> | 1950.00 | -5.0% | +176.1% | 26d | SMA-OK | RS-OK | +0.67% |
| [WOCKPHARMA](https://in.tradingview.com/chart/?symbol=NSE:WOCKPHARMA)<br><sub>✓ SAFE . ↘202Cr · 87Cr . ↓CMF5d</sub> | 2220.00 | -10.9% | +101.8% | 28d | SMA-OK | RS-OK | -0.39% |
| [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST)<br><sub>✓ SAFE . ↘49Cr · 42Cr . ↑CMF16d</sub> | 216.51 | 0.0% | +145.5% | 28d | SMA-OK | RS-OK | +1.22% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>✓ SAFE . ↘82Cr · 33Cr . ↑CMF30d</sub> | 2572.40 | -5.7% | +139.6% | 28d | SMA-OK | RS-OK | -2.93% |
| [FINEORG](https://in.tradingview.com/chart/?symbol=NSE:FINEORG)<br><sub>✓ SAFE . ↗50Cr · 32Cr . ↑CMF21d</sub> | 7250.00 | -4.9% | +86.5% | 28d | SMA-OK | RS-OK | +3.68% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>✓ SAFE . ↘81Cr · 17Cr . ↑CMF20d</sub> | 590.05 | -1.7% | +110.8% | 28d | SMA-OK | RS-OK | -1.33% |
| [GROWW](https://in.tradingview.com/chart/?symbol=NSE:GROWW)<br><sub>✓ SAFE . →579Cr · 324Cr . ↑CMF10d</sub> | 248.40 | 0.0% | +66.5% | 30d | SMA-OK | RS-OK | +0.36% |
| [PETRONET](https://in.tradingview.com/chart/?symbol=NSE:PETRONET)<br><sub>✓ SAFE . ↘76Cr · 72Cr . ↑CMF30d</sub> | 326.00 | -5.9% | +36.9% | 31d | SMA-OK | RS-OK | -2.83% |
| [POONAWALLA](https://in.tradingview.com/chart/?symbol=NSE:POONAWALLA)<br><sub>✓ SAFE . →71Cr · 53Cr . ↑CMF1d</sub> | 528.00 | -2.4% | +43.3% | 31d | SMA-OK | RS-OK | +0.96% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>✓ SAFE . →117Cr · 25Cr . ↑CMF4d</sub> | 1410.30 | -2.4% | +39.2% | 31d | SMA-OK | RS-OK | -0.68% |
| [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS)<br><sub>✓ SAFE . ↗55Cr · 24Cr . ↑CMF22d</sub> | 4419.00 | -6.2% | +45.0% | 31d | SMA-OK | RS-OK | +1.12% |
| [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL)<br><sub>✓ SAFE . ↘37Cr · 27Cr . ↓CMF1d</sub> | 470.05 | -6.0% | +61.5% | 32d | SMA-OK | RS-OK | +2.70% |
| [BEML](https://in.tradingview.com/chart/?symbol=NSE:BEML)<br><sub>✓ SAFE . ↘157Cr · 359Cr . ↓CMF4d</sub> | 2520.00 | 0.0% | +84.0% | 33d | SMA-OK | RS-OK | +5.99% |
| [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN)<br><sub>✓ SAFE . ↘55Cr · 57Cr . ↑CMF30d</sub> | 13790.00 | -2.0% | +110.6% | 33d | SMA-OK | RS-OK | -1.99% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>✓ SAFE . →112Cr · 37Cr . ↑CMF9d</sub> | 363.60 | -7.2% | +102.2% | 33d | SMA-OK | RS-OK | +0.94% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>✓ SAFE . ↘87Cr · 30Cr . ↑CMF1d</sub> | 362.25 | -4.9% | +200.3% | 33d | SMA-OK | RS-OK | -0.70% |
| [AEGISVOPAK](https://in.tradingview.com/chart/?symbol=NSE:AEGISVOPAK)<br><sub>✓ SAFE . ↗39Cr · 18Cr . ↑CMF0d</sub> | 315.00 | -3.1% | +94.9% | 33d | SMA-OK | RS-OK | +0.98% |
| [URBANCO](https://in.tradingview.com/chart/?symbol=NSE:URBANCO)<br><sub>✓ SAFE . ↗205Cr · 329Cr . ↑CMF30d</sub> | 212.19 | 0.0% | +105.9% | 36d | SMA-OK | RS-OK | +4.17% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>✓ SAFE . ↘58Cr · 46Cr . ↑CMF10d</sub> | 1182.30 | -1.4% | +82.9% | 37d | SMA-OK | RS-OK | +2.99% |
| [SCPL](https://in.tradingview.com/chart/?symbol=NSE:SCPL)<br><sub>✓ SAFE . ↗34Cr · 26Cr . ↓CMF2d</sub> | 1018.00 | -0.2% | +255.4% | 37d | SMA-OK | RS-OK | -0.21% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>✓ SAFE . →650Cr · 249Cr . ↑CMF30d</sub> | 697.00 | -4.1% | +110.7% | 38d | SMA-OK | RS-OK | +1.09% |
| [MOTILALOFS](https://in.tradingview.com/chart/?symbol=NSE:MOTILALOFS)<br><sub>✓ SAFE . ↘150Cr · 184Cr . ↑CMF30d</sub> | 1389.00 | 0.0% | +121.1% | 38d | SMA-OK | RS-OK | +3.06% |
| [RKFORGE](https://in.tradingview.com/chart/?symbol=NSE:RKFORGE)<br><sub>✓ SAFE . ↘68Cr · 124Cr . ↑CMF13d</sub> | 939.20 | 0.0% | +103.0% | 38d | SMA-OK | RS-OK | +2.66% |
| [ENGINERSIN](https://in.tradingview.com/chart/?symbol=NSE:ENGINERSIN)<br><sub>✓ SAFE . ↗222Cr · 88Cr . ↑CMF1d</sub> | 341.00 | 0.0% | +107.2% | 38d | SMA-OK | RS-OK | +0.18% |
| [JYOTICNC](https://in.tradingview.com/chart/?symbol=NSE:JYOTICNC)<br><sub>✓ SAFE . →70Cr · 45Cr . ↑CMF30d</sub> | 1210.30 | -1.3% | +106.7% | 38d | SMA-OK | RS-OK | -1.30% |
| [DLF](https://in.tradingview.com/chart/?symbol=NSE:DLF)<br><sub>✓ SAFE . →139Cr · 42Cr . ↓CMF0d</sub> | 782.45 | -3.5% | +55.2% | 38d | SMA-OK | RS-OK | -0.45% |
| [MEDANTA](https://in.tradingview.com/chart/?symbol=NSE:MEDANTA)<br><sub>✓ SAFE . ↗68Cr · 25Cr . ↑CMF10d</sub> | 1585.00 | -1.3% | +64.9% | 38d | SMA-OK | RS-OK | -0.81% |
| [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON)<br><sub>✓ SAFE . →51Cr · 22Cr . ↑CMF30d</sub> | 2146.00 | -2.4% | +230.1% | 38d | SMA-OK | RS-OK | +1.71% |
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE)<br><sub>✓ SAFE . ↗62Cr · 21Cr . ↑CMF1d</sub> | 1339.00 | -3.2% | +78.8% | 38d | SMA-OK | RS-OK | -1.62% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>✓ SAFE . ↘114Cr · 114Cr . ↑CMF30d</sub> | 607.50 | 0.0% | +130.1% | 40d | SMA-OK | RS-OK | +4.56% |
| [ANTHEM](https://in.tradingview.com/chart/?symbol=NSE:ANTHEM)<br><sub>✓ SAFE . ↘67Cr · 55Cr . ↓CMF17d</sub> | 1038.40 | -5.9% | +76.6% | 41d | SMA-OK | RS-OK | -3.03% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>✓ SAFE . →154Cr · 52Cr . ↑CMF30d</sub> | 5606.00 | -1.0% | +88.8% | 41d | SMA-OK | RS-OK | +1.82% |
| [MANKIND](https://in.tradingview.com/chart/?symbol=NSE:MANKIND)<br><sub>⚠ CAUTION . ↘82Cr · 42Cr . ↑CMF25d</sub> | 2839.40 | -0.4% | +47.3% | 41d | SMA-OK | RS-OK | -0.36% |
| [MCX](https://in.tradingview.com/chart/?symbol=NSE:MCX)<br><sub>✓ SAFE . →729Cr · 956Cr . ↑CMF30d</sub> | 4025.00 | -2.4% | +84.8% | 42d | SMA-OK | RS-OK | +3.47% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>✓ SAFE . →339Cr · 135Cr . ↑CMF30d</sub> | 3368.90 | 0.0% | +75.4% | 43d | SMA-OK | RS-OK | +0.41% |
| [SANSERA](https://in.tradingview.com/chart/?symbol=NSE:SANSERA)<br><sub>✓ SAFE . →157Cr · 57Cr . ↑CMF30d</sub> | 5410.00 | -2.4% | +228.6% | 43d | SMA-OK | RS-OK | -1.46% |
| [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL)<br><sub>✓ SAFE . ↘23Cr · 55Cr . ↓CMF2d</sub> | 725.00 | 0.0% | +222.9% | 43d | SMA-OK | RS-OK | +5.54% |
| [AUROPHARMA](https://in.tradingview.com/chart/?symbol=NSE:AUROPHARMA)<br><sub>✓ SAFE . ↗233Cr · 140Cr . ↑CMF30d</sub> | 1905.90 | -2.9% | +69.9% | 44d | SMA-OK | RS-OK | -1.19% |
| [NAVINFLUOR](https://in.tradingview.com/chart/?symbol=NSE:NAVINFLUOR)<br><sub>✓ SAFE . →175Cr · 120Cr . ↑CMF30d</sub> | 11200.00 | -7.4% | +96.5% | 44d | SMA-OK | RS-OK | +0.90% |
| [SAILIFE](https://in.tradingview.com/chart/?symbol=NSE:SAILIFE)<br><sub>✓ SAFE . →178Cr · 106Cr . ↑CMF12d</sub> | 2120.00 | -5.7% | +166.7% | 44d | SMA-OK | RS-OK | -2.93% |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL)<br><sub>✓ SAFE . ↘33Cr · 20Cr . ↑CMF6d</sub> | 1249.00 | -0.9% | +54.0% | 44d | SMA-OK | RS-OK | +0.89% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>✓ SAFE . ↗233Cr · 24Cr . ↑CMF6d</sub> | 2396.90 | -2.6% | +62.2% | 45d | SMA-OK | RS-OK | -0.17% |
| [PPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:PPLPHARMA)<br><sub>✓ SAFE . ↘83Cr · 135Cr . ↑CMF30d</sub> | 275.55 | 0.0% | +106.8% | 46d | SMA-OK | RS-OK | +1.68% |
| [LUMAXTECH](https://in.tradingview.com/chart/?symbol=NSE:LUMAXTECH)<br><sub>✓ SAFE . ↗89Cr · 25Cr . ↑CMF1d</sub> | 2875.00 | -0.1% | +123.3% | 46d | SMA-OK | RS-OK | -0.09% |
| [NITINSPIN](https://in.tradingview.com/chart/?symbol=NSE:NITINSPIN)<br><sub>✓ SAFE . ↗11Cr · 16Cr . ↑CMF0d</sub> | 768.00 | -1.2% | +149.8% | 46d | SMA-OK | RS-OK | +6.14% |
| [DIVISLAB](https://in.tradingview.com/chart/?symbol=NSE:DIVISLAB)<br><sub>✓ SAFE . →776Cr · 293Cr . ↑CMF30d</sub> | 13085.00 | -1.5% | +124.8% | 47d | SMA-OK | RS-OK | +0.21% |
| [SONACOMS](https://in.tradingview.com/chart/?symbol=NSE:SONACOMS)<br><sub>✓ SAFE . →199Cr · 74Cr . ↑CMF30d</sub> | 1024.50 | -0.2% | +130.5% | 47d | SMA-OK | RS-OK | -0.19% |
| [GLAND](https://in.tradingview.com/chart/?symbol=NSE:GLAND)<br><sub>✓ SAFE . ↗128Cr · 61Cr . ↓CMF14d</sub> | 3369.20 | -3.9% | +111.0% | 47d | SMA-OK | RS-OK | +0.19% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>✓ SAFE . ↘39Cr · 33Cr . ↑CMF13d</sub> | 1176.90 | -5.2% | +98.8% | 47d | SMA-OK | RS-OK | +0.44% |
| [ARIS](https://in.tradingview.com/chart/?symbol=NSE:ARIS)<br><sub>✓ SAFE . ↘30Cr · 18Cr . ↑CMF5d</sub> | 189.00 | -13.5% | +124.5% | 47d | SMA-OK | RS-OK | +4.42% |
| [ETERNAL](https://in.tradingview.com/chart/?symbol=NSE:ETERNAL)<br><sub>⚠ CAUTION . →830Cr · 573Cr . ↑CMF30d</sub> | 417.00 | 0.0% | +93.3% | 48d | SMA-OK | RS-OK | +0.20% |
| [ATHERENERG](https://in.tradingview.com/chart/?symbol=NSE:ATHERENERG)<br><sub>✓ SAFE . →306Cr · 202Cr . ↑CMF12d</sub> | 2108.00 | -4.4% | +250.5% | 48d | SMA-OK | RS-OK | +0.87% |
| [ACUTAAS](https://in.tradingview.com/chart/?symbol=NSE:ACUTAAS)<br><sub>✓ SAFE . ↗229Cr · 82Cr . ↑CMF22d</sub> | 4312.00 | -5.0% | +169.1% | 48d | SMA-OK | RS-OK | +1.34% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>✓ SAFE . ↘359Cr · 114Cr . ↑CMF30d</sub> | 2277.00 | -1.4% | +112.0% | 50d | SMA-OK | RS-OK | +0.66% |
| [INDHOTEL](https://in.tradingview.com/chart/?symbol=NSE:INDHOTEL)<br><sub>✓ SAFE . →307Cr · 100Cr . ↑CMF7d</sub> | 909.25 | -1.8% | +59.3% | 50d | SMA-OK | RS-OK | -1.38% |
| [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL)<br><sub>✓ SAFE . →32Cr · 14Cr . ↓CMF3d</sub> | 840.00 | -6.5% | +118.7% | 65d | SMA-OK | RS-OK | +0.12% |
| [WELSPUNLIV](https://in.tradingview.com/chart/?symbol=NSE:WELSPUNLIV)<br><sub>✓ SAFE . ↘80Cr · 26Cr . ↓CMF8d</sub> | 266.10 | -8.8% | +145.7% | 100d | SMA-OK | RS-OK | -1.81% |
| [LAURUSLABS](https://in.tradingview.com/chart/?symbol=NSE:LAURUSLABS)<br><sub>✓ SAFE . →729Cr · 301Cr . ↑CMF30d</sub> | 2708.00 | -7.4% | +191.1% | 149d | SMA-OK | RS-OK | +1.35% |

### By Trend Age

**<2 WEEKS** (28)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ABCAPITAL,NSE:AEROFLEX,NSE:AFFLE,NSE:APOLLOHOSP,NSE:ASKAUTOLTD,NSE:BALRAMCHIN,NSE:BELRISE,NSE:BLUESTONE,NSE:EICHERMOT,NSE:GABRIEL,NSE:GLAXO,NSE:GNA,NSE:GOKEX,NSE:HARSHA,NSE:LENSKART,NSE:LODHA,NSE:PERSISTENT,NSE:POLYMED,NSE:PRESTIGE,NSE:PTCIL,NSE:SHILPAMED,NSE:SOLARINDS,NSE:SSWL,NSE:TIMETECHNO,NSE:TVSMOTOR,NSE:WELCORP,NSE:ZENTEC,NSE:ZOTA
```

**2-4 WEEKS** (26)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:360ONE,NSE:ANGELONE,NSE:ARFIN,NSE:AVALON,NSE:BAJAJHCARE,NSE:BBOX,NSE:BSE,NSE:CENTUM,NSE:CYIENT,NSE:GMMPFAUDLR,NSE:ITCHOTELS,NSE:MEESHO,NSE:MINDACORP,NSE:NRBBEARING,NSE:NYKAA,NSE:PNB,NSE:PRIVISCL,NSE:PWL,NSE:RBLBANK,NSE:SETL,NSE:SOLARA,NSE:STARHEALTH,NSE:SUDEEPPHRM,NSE:SYRMA,NSE:TORNTPHARM,NSE:ZYDUSLIFE
```

**1-2 MONTHS** (44)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ACE,NSE:AEGISLOG,NSE:AEGISVOPAK,NSE:AETHER,NSE:ANTHEM,NSE:APLLTD,NSE:ASTRAMICRO,NSE:BEML,NSE:COHANCE,NSE:CPPLUS,NSE:CRAFTSMAN,NSE:DLF,NSE:ENGINERSIN,NSE:FINEORG,NSE:FLUOROCHEM,NSE:GREAVESCOT,NSE:GROWW,NSE:HAL,NSE:HONASA,NSE:IGIL,NSE:INOXINDIA,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:LTTS,NSE:MANKIND,NSE:MARICO,NSE:MCX,NSE:MEDANTA,NSE:MOTILALOFS,NSE:NELCAST,NSE:NEULANDLAB,NSE:PARAGMILK,NSE:PARAS,NSE:PETRONET,NSE:POONAWALLA,NSE:QPOWER,NSE:RKFORGE,NSE:RUBICON,NSE:SAMBHV,NSE:SCPL,NSE:UNIMECH,NSE:UNOMINDA,NSE:URBANCO,NSE:WOCKPHARMA
```

**2-3 MONTHS** (21)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AARTIPHARM,NSE:ACUTAAS,NSE:ARIS,NSE:ATHERENERG,NSE:AUROPHARMA,NSE:COFORGE,NSE:DIVISLAB,NSE:ETERNAL,NSE:GLAND,NSE:GLENMARK,NSE:ICIL,NSE:INDHOTEL,NSE:KPRMILL,NSE:LUMAXTECH,NSE:NAVINFLUOR,NSE:NITINSPIN,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:SAILIFE,NSE:SANSERA,NSE:SONACOMS
```

**3-6 MONTHS** (2)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ABDL,NSE:WELSPUNLIV
```

**6+ MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LAURUSLABS
```
---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
