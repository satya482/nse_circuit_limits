> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# Minervini Trend Template Scan - 2026-11-30
*Generated 2026-11-30 15:49 IST*

### Additions / Deletions vs previous run
| Additions | Deletions |
|-----------|-----------|
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL) | [ADANIPORTS](https://in.tradingview.com/chart/?symbol=NSE:ADANIPORTS) |
| [CDSL](https://in.tradingview.com/chart/?symbol=NSE:CDSL) | [AEGISLOG](https://in.tradingview.com/chart/?symbol=NSE:AEGISLOG) |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT) | [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD) |
| [DELTACORP](https://in.tradingview.com/chart/?symbol=NSE:DELTACORP) | [BALRAMCHIN](https://in.tradingview.com/chart/?symbol=NSE:BALRAMCHIN) |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE) | [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE) |
| [FINEORG](https://in.tradingview.com/chart/?symbol=NSE:FINEORG) | [DALMIASUG](https://in.tradingview.com/chart/?symbol=NSE:DALMIASUG) |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM) | [ENTERO](https://in.tradingview.com/chart/?symbol=NSE:ENTERO) |
| [HINDOILEXP](https://in.tradingview.com/chart/?symbol=NSE:HINDOILEXP) | [GCSL](https://in.tradingview.com/chart/?symbol=NSE:GCSL) |
| [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL) | [IIFLCAPS](https://in.tradingview.com/chart/?symbol=NSE:IIFLCAPS) |
| [KDDL](https://in.tradingview.com/chart/?symbol=NSE:KDDL) | [KARURVYSYA](https://in.tradingview.com/chart/?symbol=NSE:KARURVYSYA) |
| [KOTAKBANK](https://in.tradingview.com/chart/?symbol=NSE:KOTAKBANK) | [KTKBANK](https://in.tradingview.com/chart/?symbol=NSE:KTKBANK) |
| [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS) | [LALPATHLAB](https://in.tradingview.com/chart/?symbol=NSE:LALPATHLAB) |
| [LUMAXTECH](https://in.tradingview.com/chart/?symbol=NSE:LUMAXTECH) | [LGEINDIA](https://in.tradingview.com/chart/?symbol=NSE:LGEINDIA) |
| [MENONBE](https://in.tradingview.com/chart/?symbol=NSE:MENONBE) | [MANAKCOAT](https://in.tradingview.com/chart/?symbol=NSE:MANAKCOAT) |
| [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON) | [MARINE](https://in.tradingview.com/chart/?symbol=NSE:MARINE) |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA) | [MEDANTA](https://in.tradingview.com/chart/?symbol=NSE:MEDANTA) |
| [PAYTM](https://in.tradingview.com/chart/?symbol=NSE:PAYTM) | [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB) |
| [PDSL](https://in.tradingview.com/chart/?symbol=NSE:PDSL) | [NEULANDLAB](https://in.tradingview.com/chart/?symbol=NSE:NEULANDLAB) |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL) | [NUVAMA](https://in.tradingview.com/chart/?symbol=NSE:NUVAMA) |
| [ROLEXRINGS](https://in.tradingview.com/chart/?symbol=NSE:ROLEXRINGS) | [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK) |
| [RPEL](https://in.tradingview.com/chart/?symbol=NSE:RPEL) | [PNBHOUSING](https://in.tradingview.com/chart/?symbol=NSE:PNBHOUSING) |
| [SHALPAINTS](https://in.tradingview.com/chart/?symbol=NSE:SHALPAINTS) | [SGMART](https://in.tradingview.com/chart/?symbol=NSE:SGMART) |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS) | [SHYAMMETL](https://in.tradingview.com/chart/?symbol=NSE:SHYAMMETL) |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA) | [TECHM](https://in.tradingview.com/chart/?symbol=NSE:TECHM) |
| [TI](https://in.tradingview.com/chart/?symbol=NSE:TI) | [UNIMECH](https://in.tradingview.com/chart/?symbol=NSE:UNIMECH) |
|  | [UTTAMSUGAR](https://in.tradingview.com/chart/?symbol=NSE:UTTAMSUGAR) |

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
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###<2 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ACMESOLAR,NSE:AETHER,NSE:ASTRAMICRO,NSE:BAJAJHLDNG,NSE:BHEL,NSE:CDSL,NSE:CPPLUS,NSE:CYIENT,NSE:DELTACORP,NSE:DHAMPURSUG,NSE:ENGINERSIN,NSE:FINEORG,NSE:GESHIP,NSE:GLAXO,NSE:GRAPHITE,NSE:HAL,NSE:IGIL,NSE:INOXINDIA,NSE:JSWINFRA,NSE:LENSKART,NSE:MANKIND,NSE:MENONBE,NSE:MOTHERSON,NSE:NYKAA,NSE:ONEPOINT,NSE:PARAS,NSE:PAYTM,NSE:PRESTIGE,NSE:PTCIL,NSE:PWL,NSE:QPOWER,NSE:RAYMONDREL,NSE:ROLEXRINGS,NSE:SAMBHV,NSE:SHAILY,NSE:SOLARINDS,NSE:SPORTKING,NSE:SYRMA,NSE:TI,NSE:TORNTPHARM,NSE:UNOMINDA,NSE:WOCKPHARMA,###2-4 WEEKS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ABCAPITAL,NSE:ACE,NSE:AGARWALEYE,NSE:ANTHEM,NSE:APOLLO,NSE:AUROPHARMA,NSE:BALUFORGE,NSE:BEML,NSE:CRAFTSMAN,NSE:DLF,NSE:DYNAMATECH,NSE:EMCURE,NSE:FEDERALBNK,NSE:FILATEX,NSE:FLUOROCHEM,NSE:GABRIEL,NSE:GAIL,NSE:GLENMARK,NSE:GREAVESCOT,NSE:HFCL,NSE:HINDOILEXP,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INDIGO,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KDDL,NSE:KOTAKBANK,NSE:LODHA,NSE:LTTS,NSE:MAHABANK,NSE:MCX,NSE:MOTILALOFS,NSE:PDSL,NSE:PETRONET,NSE:POONAWALLA,NSE:RADICO,NSE:RKFORGE,NSE:RPEL,NSE:RUBICON,NSE:SANSERA,NSE:SHALPAINTS,NSE:STYLEBAAZA,NSE:TVSMOTOR,NSE:URBANCO,###1-2 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:AARTIPHARM,NSE:ACUTAAS,NSE:ATHERENERG,NSE:BOSCHLTD,NSE:CCAVENUE,NSE:COFORGE,NSE:DIVISLAB,NSE:ETERNAL,NSE:GLAND,NSE:INDHOTEL,NSE:KPRMILL,NSE:LUMAXTECH,NSE:NAVINFLUOR,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:SAILIFE,NSE:SONACOMS,NSE:SOUTHBANK,NSE:STLTECH,NSE:WELSPUNLIV,###2-3 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:ABDL,NSE:CUPID,NSE:PVRINOX,###3-6 MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:RATNAVEER,NSE:RAYMOND,NSE:SBC,NSE:SHREEJISPG,NSE:TFCILTD,NSE:THELEELA,###6+ MONTHS,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,NSE:LAURUSLABS
```

| Symbol | Close | %off 52wk-high | %above 52wk-low | Age | SMA stack | RS gate | Day chg% |
|--------|------:|----------------:|------------------:|----:|:---------:|:-------:|--------:|
| [PAYTM](https://in.tradingview.com/chart/?symbol=NSE:PAYTM)<br><sub>✓ SAFE . ↗1048Cr · 1040Cr . ↑CMF30d</sub> | 1838.70 | -5.2% | +91.7% | 0d | SMA-OK | RS-OK | +5.56% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>✓ SAFE . ↘180Cr · 699Cr . ↑CMF30d</sub> | 361.95 | -0.9% | +54.2% | 0d | SMA-OK | RS-OK | +3.22% |
| [DELTACORP](https://in.tradingview.com/chart/?symbol=NSE:DELTACORP)<br><sub>✓ SAFE . ↗80Cr · 595Cr . ↑CMF0d . DEL47%(T-1)</sub> | 85.60 | 0.0% | +73.5% | 0d | SMA-OK | RS-OK | +19.99% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>✓ SAFE . ↘264Cr · 507Cr . ↓CMF17d</sub> | 20100.00 | -10.5% | +70.7% | 0d | SMA-OK | RS-OK | +3.34% |
| [MOTHERSON](https://in.tradingview.com/chart/?symbol=NSE:MOTHERSON)<br><sub>✓ SAFE . ↘272Cr · 487Cr . ↑CMF18d</sub> | 172.93 | 0.0% | +64.6% | 0d | SMA-OK | RS-OK | +7.08% |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL)<br><sub>✓ SAFE . ↘322Cr · 411Cr . ↑CMF9d</sub> | 434.50 | -6.4% | +79.2% | 0d | SMA-OK | RS-OK | +2.97% |
| [SYRMA](https://in.tradingview.com/chart/?symbol=NSE:SYRMA)<br><sub>✓ SAFE . →187Cr · 392Cr . ↑CMF0d</sub> | 1610.90 | -9.6% | +151.6% | 0d | SMA-OK | RS-OK | +7.25% |
| [PWL](https://in.tradingview.com/chart/?symbol=NSE:PWL)<br><sub>✓ SAFE . ↗205Cr · 150Cr . ↓CMF17d</sub> | 137.95 | -10.4% | +73.4% | 0d | SMA-OK | RS-OK | +4.96% |
| [ROLEXRINGS](https://in.tradingview.com/chart/?symbol=NSE:ROLEXRINGS)<br><sub>✓ SAFE . ↘25Cr · 55Cr . ↑CMF18d</sub> | 196.46 | -10.0% | +92.6% | 0d | SMA-OK | RS-OK | +4.00% |
| [MENONBE](https://in.tradingview.com/chart/?symbol=NSE:MENONBE)<br><sub>✓ SAFE . →11Cr · 37Cr . ↑CMF21d</sub> | 334.70 | -8.6% | +226.1% | 0d | SMA-OK | RS-OK | +10.54% |
| [HAL](https://in.tradingview.com/chart/?symbol=NSE:HAL)<br><sub>✓ SAFE . →527Cr · 1626Cr . ↑CMF26d</sub> | 5274.20 | 0.0% | +51.2% | 1d | SMA-OK | RS-OK | +3.95% |
| [CDSL](https://in.tradingview.com/chart/?symbol=NSE:CDSL)<br><sub>✓ SAFE . →281Cr · 600Cr . ↑CMF23d</sub> | 1478.00 | -7.2% | +32.0% | 1d | SMA-OK | RS-OK | +1.72% |
| [TORNTPHARM](https://in.tradingview.com/chart/?symbol=NSE:TORNTPHARM)<br><sub>⚠ CAUTION . ↗275Cr · 495Cr . ↑CMF21d</sub> | 5176.60 | 0.0% | +40.4% | 1d | SMA-OK | RS-OK | +2.83% |
| [PARAS](https://in.tradingview.com/chart/?symbol=NSE:PARAS)<br><sub>✓ SAFE . ↗85Cr · 374Cr . ↑CMF0d</sub> | 1399.90 | -8.3% | +139.5% | 1d | SMA-OK | RS-OK | +7.47% |
| [CPPLUS](https://in.tradingview.com/chart/?symbol=NSE:CPPLUS)<br><sub>✓ SAFE . ↘65Cr · 148Cr . ↓CMF16d</sub> | 4312.00 | -2.9% | +214.5% | 1d | SMA-OK | RS-OK | +0.11% |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL)<br><sub>✓ SAFE . →50Cr · 130Cr . ↑CMF5d</sub> | 25410.00 | -1.2% | +72.6% | 1d | SMA-OK | RS-OK | -0.20% |
| [ASTRAMICRO](https://in.tradingview.com/chart/?symbol=NSE:ASTRAMICRO)<br><sub>✓ SAFE . ↘42Cr · 106Cr . ↑CMF1d</sub> | 1742.30 | -6.4% | +103.6% | 1d | SMA-OK | RS-OK | +4.52% |
| [DHAMPURSUG](https://in.tradingview.com/chart/?symbol=NSE:DHAMPURSUG)<br><sub>✓ SAFE . ↗124Cr · 93Cr . ↑CMF2d</sub> | 192.45 | -7.3% | +74.2% | 1d | SMA-OK | RS-OK | -1.54% |
| [GESHIP](https://in.tradingview.com/chart/?symbol=NSE:GESHIP)<br><sub>✓ SAFE . ↘58Cr · 89Cr . ↓CMF7d</sub> | 1559.90 | -9.3% | +45.6% | 1d | SMA-OK | RS-OK | +0.60% |
| [GRAPHITE](https://in.tradingview.com/chart/?symbol=NSE:GRAPHITE)<br><sub>✓ SAFE . ↘38Cr · 76Cr . ↑CMF18d</sub> | 807.60 | -5.1% | +53.5% | 1d | SMA-OK | RS-OK | +1.97% |
| [JSWINFRA](https://in.tradingview.com/chart/?symbol=NSE:JSWINFRA)<br><sub>⚠ CAUTION . ↗79Cr · 70Cr . ↑CMF18d</sub> | 356.50 | -3.0% | +52.1% | 1d | SMA-OK | RS-OK | +0.28% |
| [ACMESOLAR](https://in.tradingview.com/chart/?symbol=NSE:ACMESOLAR)<br><sub>✓ SAFE . ↗44Cr · 69Cr . ↑CMF1d</sub> | 433.80 | -5.4% | +118.0% | 1d | SMA-OK | RS-OK | +1.75% |
| [AETHER](https://in.tradingview.com/chart/?symbol=NSE:AETHER)<br><sub>✓ SAFE . ↗47Cr · 45Cr . ↑CMF8d</sub> | 1789.00 | -0.6% | +119.3% | 1d | SMA-OK | RS-OK | +1.57% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>✓ SAFE . ↗116Cr · 44Cr . ↑CMF2d</sub> | 3425.80 | -0.9% | +88.1% | 1d | SMA-OK | RS-OK | +2.25% |
| [ONEPOINT](https://in.tradingview.com/chart/?symbol=NSE:ONEPOINT)<br><sub>✓ SAFE . ↗22Cr · 40Cr . ↑CMF13d</sub> | 75.04 | -11.9% | +81.3% | 1d | SMA-OK | RS-OK | +0.59% |
| [SAMBHV](https://in.tradingview.com/chart/?symbol=NSE:SAMBHV)<br><sub>✓ SAFE . ↗61Cr · 36Cr . ↑CMF5d</sub> | 177.00 | -0.2% | +115.1% | 1d | SMA-OK | RS-OK | -0.17% |
| [PRESTIGE](https://in.tradingview.com/chart/?symbol=NSE:PRESTIGE)<br><sub>✓ SAFE . ↗264Cr · 214Cr . ↑CMF20d</sub> | 1891.90 | 0.0% | +67.9% | 2d | SMA-OK | RS-OK | +5.30% |
| [QPOWER](https://in.tradingview.com/chart/?symbol=NSE:QPOWER)<br><sub>✓ SAFE . →54Cr · 79Cr . ↓CMF30d</sub> | 1581.60 | -4.1% | +165.8% | 2d | SMA-OK | RS-OK | +5.67% |
| [CYIENT](https://in.tradingview.com/chart/?symbol=NSE:CYIENT)<br><sub>✓ SAFE . →51Cr · 71Cr . ↓CMF22d</sub> | 1208.80 | -2.7% | +60.6% | 2d | SMA-OK | RS-OK | +4.49% |
| [ENGINERSIN](https://in.tradingview.com/chart/?symbol=NSE:ENGINERSIN)<br><sub>✓ SAFE . ↘70Cr · 150Cr . ↓CMF0d</sub> | 300.15 | -4.9% | +82.4% | 3d | SMA-OK | RS-OK | -0.20% |
| [GLAXO](https://in.tradingview.com/chart/?symbol=NSE:GLAXO)<br><sub>✓ SAFE . ↘29Cr · 83Cr . ↑CMF14d</sub> | 2831.80 | -8.8% | +34.6% | 3d | SMA-OK | RS-OK | +2.22% |
| [RAYMONDREL](https://in.tradingview.com/chart/?symbol=NSE:RAYMONDREL)<br><sub>✓ SAFE . ↗40Cr · 38Cr . ↑CMF7d</sub> | 656.40 | -9.2% | +83.7% | 3d | SMA-OK | RS-OK | +0.74% |
| [BAJAJHLDNG](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHLDNG)<br><sub>⚠ CAUTION . ↗64Cr · 270Cr . ↑CMF4d</sub> | 12558.00 | 0.0% | +43.6% | 4d | SMA-OK | RS-OK | +7.31% |
| [WOCKPHARMA](https://in.tradingview.com/chart/?symbol=NSE:WOCKPHARMA)<br><sub>✓ SAFE . ↗213Cr · 199Cr . ↑CMF17d</sub> | 2304.10 | -1.1% | +109.4% | 6d | SMA-OK | RS-OK | +2.66% |
| [SPORTKING](https://in.tradingview.com/chart/?symbol=NSE:SPORTKING)<br><sub>✓ SAFE . ↗34Cr · 107Cr . ↑CMF1d</sub> | 264.07 | 0.0% | +231.4% | 6d | SMA-OK | RS-OK | +6.04% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>✓ SAFE . ↗137Cr · 56Cr . ↑CMF8d</sub> | 2217.60 | -3.4% | +106.6% | 6d | SMA-OK | RS-OK | +3.66% |
| [FINEORG](https://in.tradingview.com/chart/?symbol=NSE:FINEORG)<br><sub>⚠ CAUTION . ↗18Cr · 45Cr . ↑CMF12d</sub> | 5803.00 | 0.0% | +49.3% | 6d | SMA-OK | RS-OK | +1.67% |
| [TI](https://in.tradingview.com/chart/?symbol=NSE:TI)<br><sub>✓ SAFE . ↗48Cr · 43Cr . ↑CMF19d</sub> | 555.60 | -7.6% | +42.9% | 6d | SMA-OK | RS-OK | +3.49% |
| [MANKIND](https://in.tradingview.com/chart/?symbol=NSE:MANKIND)<br><sub>✓ SAFE . ↘126Cr · 407Cr . ↑CMF0d</sub> | 2730.00 | 0.0% | +41.6% | 9d | SMA-OK | RS-OK | +1.51% |
| [LENSKART](https://in.tradingview.com/chart/?symbol=NSE:LENSKART)<br><sub>✓ SAFE . →573Cr · 2976Cr . ↓CMF3d</sub> | 734.15 | -1.4% | +81.6% | 10d | SMA-OK | RS-OK | +2.20% |
| [IGIL](https://in.tradingview.com/chart/?symbol=NSE:IGIL)<br><sub>✓ SAFE . →62Cr · 244Cr . ↓CMF6d</sub> | 470.90 | 0.0% | +61.8% | 10d | SMA-OK | RS-OK | +9.60% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>✓ SAFE . ↘120Cr · 97Cr . ↑CMF22d</sub> | 1392.20 | 0.0% | +37.4% | 10d | SMA-OK | RS-OK | +2.82% |
| [INDIGO](https://in.tradingview.com/chart/?symbol=NSE:INDIGO)<br><sub>✓ SAFE . ↘471Cr · 725Cr . ↑CMF14d</sub> | 5644.10 | -4.6% | +43.1% | 11d | SMA-OK | RS-OK | -0.27% |
| [BEML](https://in.tradingview.com/chart/?symbol=NSE:BEML)<br><sub>✓ SAFE . ↗336Cr · 686Cr . ↑CMF1d</sub> | 2370.80 | 0.0% | +73.1% | 11d | SMA-OK | RS-OK | +1.05% |
| [FEDERALBNK](https://in.tradingview.com/chart/?symbol=NSE:FEDERALBNK)<br><sub>✓ SAFE . →286Cr · 630Cr . ↑CMF30d</sub> | 377.60 | 0.0% | +53.0% | 11d | SMA-OK | RS-OK | +4.89% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>✓ SAFE . ↗573Cr · 269Cr . ↑CMF20d</sub> | 334.38 | 0.0% | +177.2% | 11d | SMA-OK | RS-OK | +3.62% |
| [FILATEX](https://in.tradingview.com/chart/?symbol=NSE:FILATEX)<br><sub>✓ SAFE . ↗57Cr · 113Cr . ↓CMF9d</sub> | 112.76 | 0.0% | +205.6% | 11d | SMA-OK | RS-OK | +0.17% |
| [GABRIEL](https://in.tradingview.com/chart/?symbol=NSE:GABRIEL)<br><sub>✓ SAFE . ↘52Cr · 47Cr . ↑CMF12d</sub> | 1518.20 | -7.5% | +84.4% | 11d | SMA-OK | RS-OK | -1.85% |
| [HINDOILEXP](https://in.tradingview.com/chart/?symbol=NSE:HINDOILEXP)<br><sub>✓ SAFE . ↘59Cr · 46Cr . ↑CMF13d</sub> | 233.92 | 0.0% | +97.7% | 11d | SMA-OK | RS-OK | +7.23% |
| [CRAFTSMAN](https://in.tradingview.com/chart/?symbol=NSE:CRAFTSMAN)<br><sub>⚠ CAUTION . ↗52Cr · 45Cr . ↑CMF30d</sub> | 12150.00 | 0.0% | +85.6% | 11d | SMA-OK | RS-OK | +1.21% |
| [LODHA](https://in.tradingview.com/chart/?symbol=NSE:LODHA)<br><sub>✓ SAFE . →216Cr · 446Cr . ↑CMF16d</sub> | 1291.80 | -1.9% | +90.8% | 12d | SMA-OK | RS-OK | +3.20% |
| [PETRONET](https://in.tradingview.com/chart/?symbol=NSE:PETRONET)<br><sub>✓ SAFE . ↘86Cr · 232Cr . ↑CMF25d</sub> | 335.00 | 0.0% | +40.7% | 12d | SMA-OK | RS-OK | +3.92% |
| [LTTS](https://in.tradingview.com/chart/?symbol=NSE:LTTS)<br><sub>✓ SAFE . →51Cr · 148Cr . ↓CMF2d</sub> | 4418.80 | -5.9% | +45.0% | 12d | SMA-OK | RS-OK | +4.53% |
| [POONAWALLA](https://in.tradingview.com/chart/?symbol=NSE:POONAWALLA)<br><sub>✓ SAFE . ↗105Cr · 89Cr . ↑CMF21d</sub> | 503.90 | -2.8% | +36.8% | 12d | SMA-OK | RS-OK | +1.82% |
| [BALUFORGE](https://in.tradingview.com/chart/?symbol=NSE:BALUFORGE)<br><sub>✓ SAFE . ↘39Cr · 36Cr . ↑CMF17d</sub> | 532.30 | -18.5% | +49.4% | 13d | SMA-OK | RS-OK | +0.44% |
| [KOTAKBANK](https://in.tradingview.com/chart/?symbol=NSE:KOTAKBANK)<br><sub>⚠ CAUTION . →838Cr · 891Cr . ↑CMF19d</sub> | 513.15 | -0.5% | +45.2% | 14d | SMA-OK | RS-OK | +2.63% |
| [URBANCO](https://in.tradingview.com/chart/?symbol=NSE:URBANCO)<br><sub>✓ SAFE . ↗374Cr · 716Cr . ↑CMF13d</sub> | 187.86 | 0.0% | +82.3% | 14d | SMA-OK | RS-OK | +7.40% |
| [DLF](https://in.tradingview.com/chart/?symbol=NSE:DLF)<br><sub>✓ SAFE . →244Cr · 336Cr . ↑CMF17d</sub> | 810.00 | 0.0% | +60.7% | 14d | SMA-OK | RS-OK | +0.56% |
| [AGARWALEYE](https://in.tradingview.com/chart/?symbol=NSE:AGARWALEYE)<br><sub>⚠ CAUTION . →17Cr · 56Cr . ↑CMF30d</sub> | 611.45 | 0.0% | +50.4% | 14d | SMA-OK | RS-OK | +5.18% |
| [PDSL](https://in.tradingview.com/chart/?symbol=NSE:PDSL)<br><sub>✓ SAFE . ↘64Cr · 517Cr . ↑CMF20d</sub> | 478.00 | 0.0% | +88.3% | 15d | SMA-OK | RS-OK | +13.82% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>✓ SAFE . ↘761Cr · 369Cr . ↑CMF16d</sub> | 660.65 | -7.1% | +99.7% | 16d | SMA-OK | RS-OK | +0.17% |
| [ABCAPITAL](https://in.tradingview.com/chart/?symbol=NSE:ABCAPITAL)<br><sub>✓ SAFE . ↘132Cr · 285Cr . ↑CMF15d</sub> | 427.15 | 0.0% | +46.2% | 16d | SMA-OK | RS-OK | +4.11% |
| [RADICO](https://in.tradingview.com/chart/?symbol=NSE:RADICO)<br><sub>✓ SAFE . ↘144Cr · 229Cr . ↑CMF22d</sub> | 4808.60 | 0.0% | +89.2% | 16d | SMA-OK | RS-OK | +3.49% |
| [MOTILALOFS](https://in.tradingview.com/chart/?symbol=NSE:MOTILALOFS)<br><sub>✓ SAFE . ↘171Cr · 171Cr . ↑CMF17d</sub> | 1219.20 | -1.7% | +94.1% | 16d | SMA-OK | RS-OK | -0.24% |
| [SHALPAINTS](https://in.tradingview.com/chart/?symbol=NSE:SHALPAINTS)<br><sub>✓ SAFE . ↗48Cr · 126Cr . ↓CMF5d</sub> | 113.09 | 0.0% | +213.4% | 16d | SMA-OK | RS-OK | +4.16% |
| [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA)<br><sub>✓ SAFE . ↘111Cr · 115Cr . ↑CMF15d</sub> | 521.70 | -3.3% | +120.0% | 16d | SMA-OK | RS-OK | +1.95% |
| [JYOTICNC](https://in.tradingview.com/chart/?symbol=NSE:JYOTICNC)<br><sub>✓ SAFE . ↘40Cr · 87Cr . ↑CMF18d</sub> | 1092.60 | -1.9% | +86.6% | 16d | SMA-OK | RS-OK | +3.21% |
| [ACE](https://in.tradingview.com/chart/?symbol=NSE:ACE)<br><sub>✓ SAFE . ↗83Cr · 83Cr . ↑CMF2d</sub> | 1343.40 | 0.0% | +79.4% | 16d | SMA-OK | RS-OK | +1.34% |
| [DYNAMATECH](https://in.tradingview.com/chart/?symbol=NSE:DYNAMATECH)<br><sub>✓ SAFE . →22Cr · 64Cr . ↑CMF12d</sub> | 14759.00 | 0.0% | +86.8% | 16d | SMA-OK | RS-OK | +6.36% |
| [RKFORGE](https://in.tradingview.com/chart/?symbol=NSE:RKFORGE)<br><sub>✓ SAFE . ↘46Cr · 57Cr . ↑CMF23d</sub> | 782.75 | -1.1% | +69.2% | 16d | SMA-OK | RS-OK | +0.19% |
| [TVSMOTOR](https://in.tradingview.com/chart/?symbol=NSE:TVSMOTOR)<br><sub>✓ SAFE . ↗435Cr · 676Cr . ↑CMF25d</sub> | 4613.90 | 0.0% | +40.5% | 18d | SMA-OK | RS-OK | +1.93% |
| [HFCL](https://in.tradingview.com/chart/?symbol=NSE:HFCL)<br><sub>✓ SAFE . ↘364Cr · 386Cr . ↑CMF20d</sub> | 226.27 | -10.0% | +271.2% | 18d | SMA-OK | RS-OK | -4.38% |
| [MAHABANK](https://in.tradingview.com/chart/?symbol=NSE:MAHABANK)<br><sub>✓ SAFE . →216Cr · 157Cr . ↑CMF24d</sub> | 98.90 | -0.6% | +75.9% | 18d | SMA-OK | RS-OK | +3.31% |
| [KDDL](https://in.tradingview.com/chart/?symbol=NSE:KDDL)<br><sub>✓ SAFE . ↗117Cr · 37Cr . ↑CMF17d</sub> | 4808.10 | -1.4% | +137.3% | 18d | SMA-OK | RS-OK | +6.36% |
| [GAIL](https://in.tradingview.com/chart/?symbol=NSE:GAIL)<br><sub>✓ SAFE . →202Cr · 575Cr . ↑CMF17d</sub> | 190.63 | -0.8% | +40.8% | 19d | SMA-OK | RS-OK | +3.04% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>✓ SAFE . →94Cr · 141Cr . ↑CMF13d</sub> | 531.90 | -1.5% | +107.5% | 19d | SMA-OK | RS-OK | +3.78% |
| [ANTHEM](https://in.tradingview.com/chart/?symbol=NSE:ANTHEM)<br><sub>✓ SAFE . ↘44Cr · 131Cr . ↑CMF26d</sub> | 1020.65 | 0.0% | +73.6% | 19d | SMA-OK | RS-OK | +3.71% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>✓ SAFE . ↘51Cr · 39Cr . ↑CMF18d</sub> | 4921.70 | -1.1% | +65.7% | 19d | SMA-OK | RS-OK | +2.01% |
| [RPEL](https://in.tradingview.com/chart/?symbol=NSE:RPEL)<br><sub>✓ SAFE . ↘22Cr · 38Cr . ↑CMF30d</sub> | 2005.70 | 0.0% | +254.1% | 19d | SMA-OK | RS-OK | +5.36% |
| [MCX](https://in.tradingview.com/chart/?symbol=NSE:MCX)<br><sub>✓ SAFE . ↘1026Cr · 1282Cr . ↑CMF24d</sub> | 4100.70 | 0.0% | +107.8% | 20d | SMA-OK | RS-OK | +5.15% |
| [APOLLO](https://in.tradingview.com/chart/?symbol=NSE:APOLLO)<br><sub>✓ SAFE . ↘358Cr · 646Cr . ↑CMF4d</sub> | 440.05 | -7.5% | +141.6% | 20d | SMA-OK | RS-OK | +1.04% |
| [AUROPHARMA](https://in.tradingview.com/chart/?symbol=NSE:AUROPHARMA)<br><sub>✓ SAFE . ↘218Cr · 347Cr . ↑CMF23d</sub> | 1858.00 | 0.0% | +65.6% | 20d | SMA-OK | RS-OK | +3.69% |
| [EMCURE](https://in.tradingview.com/chart/?symbol=NSE:EMCURE)<br><sub>✓ SAFE . ↘35Cr · 118Cr . ↑CMF26d</sub> | 2323.10 | -1.6% | +70.3% | 20d | SMA-OK | RS-OK | +0.63% |
| [ICIL](https://in.tradingview.com/chart/?symbol=NSE:ICIL)<br><sub>✓ SAFE . →100Cr · 659Cr . ↑CMF22d</sub> | 641.60 | 0.0% | +185.8% | 21d | SMA-OK | RS-OK | +8.45% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>✓ SAFE . ↘160Cr · 207Cr . ↑CMF20d</sub> | 2779.00 | -2.0% | +44.7% | 21d | SMA-OK | RS-OK | -1.97% |
| [SANSERA](https://in.tradingview.com/chart/?symbol=NSE:SANSERA)<br><sub>✓ SAFE . ↘74Cr · 181Cr . ↑CMF14d</sub> | 4871.10 | 0.0% | +199.0% | 21d | SMA-OK | RS-OK | +2.72% |
| [INDGN](https://in.tradingview.com/chart/?symbol=NSE:INDGN)<br><sub>✓ SAFE . ↘34Cr · 66Cr . ↓CMF20d</sub> | 668.35 | -0.3% | +57.8% | 21d | SMA-OK | RS-OK | -0.34% |
| [RUBICON](https://in.tradingview.com/chart/?symbol=NSE:RUBICON)<br><sub>✓ SAFE . →38Cr · 62Cr . ↑CMF26d</sub> | 1866.70 | -0.1% | +203.4% | 21d | SMA-OK | RS-OK | -0.14% |
| [BOSCHLTD](https://in.tradingview.com/chart/?symbol=NSE:BOSCHLTD)<br><sub>✓ SAFE . →232Cr · 1196Cr . ↑CMF21d</sub> | 53100.00 | 0.0% | +84.7% | 22d | SMA-OK | RS-OK | +7.99% |
| [NAVINFLUOR](https://in.tradingview.com/chart/?symbol=NSE:NAVINFLUOR)<br><sub>✓ SAFE . →222Cr · 282Cr . ↑CMF24d</sub> | 10390.50 | -0.6% | +86.8% | 22d | SMA-OK | RS-OK | -0.63% |
| [WELSPUNLIV](https://in.tradingview.com/chart/?symbol=NSE:WELSPUNLIV)<br><sub>✓ SAFE . ↘224Cr · 176Cr . ↑CMF20d . DEL44%(T-1)</sub> | 286.78 | 0.0% | +164.8% | 22d | SMA-OK | RS-OK | +0.44% |
| [SAILIFE](https://in.tradingview.com/chart/?symbol=NSE:SAILIFE)<br><sub>✓ SAFE . ↘113Cr · 145Cr . ↑CMF21d</sub> | 1827.60 | -5.2% | +129.9% | 22d | SMA-OK | RS-OK | +1.19% |
| [KPRMILL](https://in.tradingview.com/chart/?symbol=NSE:KPRMILL)<br><sub>✓ SAFE . ↗67Cr · 44Cr . ↓CMF3d</sub> | 1214.30 | -0.3% | +49.7% | 22d | SMA-OK | RS-OK | -0.25% |
| [DIVISLAB](https://in.tradingview.com/chart/?symbol=NSE:DIVISLAB)<br><sub>✓ SAFE . ↘825Cr · 1189Cr . ↑CMF22d</sub> | 12158.50 | 0.0% | +108.9% | 23d | SMA-OK | RS-OK | +5.18% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>⚠ CAUTION . ↗168Cr · 374Cr . ↑CMF17d</sub> | 2331.60 | 0.0% | +57.8% | 23d | SMA-OK | RS-OK | +4.57% |
| [ETERNAL](https://in.tradingview.com/chart/?symbol=NSE:ETERNAL)<br><sub>⚠ CAUTION . →843Cr · 1218Cr . ↑CMF20d</sub> | 381.80 | 0.0% | +77.0% | 24d | SMA-OK | RS-OK | +5.18% |
| [PPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:PPLPHARMA)<br><sub>✓ SAFE . ↗150Cr · 216Cr . ↑CMF23d</sub> | 239.93 | -2.6% | +80.0% | 24d | SMA-OK | RS-OK | +3.87% |
| [LUMAXTECH](https://in.tradingview.com/chart/?symbol=NSE:LUMAXTECH)<br><sub>✓ SAFE . ↘31Cr · 60Cr . ↑CMF2d</sub> | 2499.30 | 0.0% | +94.1% | 24d | SMA-OK | RS-OK | +7.37% |
| [SONACOMS](https://in.tradingview.com/chart/?symbol=NSE:SONACOMS)<br><sub>✓ SAFE . →179Cr · 340Cr . ↑CMF25d</sub> | 918.90 | -0.8% | +106.7% | 25d | SMA-OK | RS-OK | +4.54% |
| [GLAND](https://in.tradingview.com/chart/?symbol=NSE:GLAND)<br><sub>✓ SAFE . ↘84Cr · 227Cr . ↑CMF30d</sub> | 3468.80 | 0.0% | +117.2% | 25d | SMA-OK | RS-OK | +3.18% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>✓ SAFE . →51Cr · 70Cr . ↑CMF20d</sub> | 1026.45 | 0.0% | +73.4% | 25d | SMA-OK | RS-OK | +1.11% |
| [INDHOTEL](https://in.tradingview.com/chart/?symbol=NSE:INDHOTEL)<br><sub>✓ SAFE . ↘343Cr · 518Cr . ↑CMF25d</sub> | 894.30 | -1.9% | +56.6% | 26d | SMA-OK | RS-OK | +1.07% |
| [ATHERENERG](https://in.tradingview.com/chart/?symbol=NSE:ATHERENERG)<br><sub>✓ SAFE . ↘330Cr · 396Cr . ↑CMF25d</sub> | 2002.80 | 0.0% | +233.1% | 26d | SMA-OK | RS-OK | +6.06% |
| [ACUTAAS](https://in.tradingview.com/chart/?symbol=NSE:ACUTAAS)<br><sub>✓ SAFE . →160Cr · 315Cr . ↑CMF0d</sub> | 4085.00 | 0.0% | +154.9% | 26d | SMA-OK | RS-OK | +0.25% |
| [STLTECH](https://in.tradingview.com/chart/?symbol=NSE:STLTECH)<br><sub>✓ SAFE . →292Cr · 255Cr . ↑CMF30d</sub> | 405.15 | 0.0% | +560.0% | 28d | SMA-OK | RS-OK | +1.72% |
| [CCAVENUE](https://in.tradingview.com/chart/?symbol=NSE:CCAVENUE)<br><sub>✓ SAFE . ↗23Cr · 64Cr . ↑CMF1d</sub> | 119.30 | -13.7% | +807.2% | 31d | SMA-OK | RS-OK | +0.18% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>✓ SAFE . ↗1522Cr · 7262Cr . ↑CMF0d</sub> | 2099.90 | -2.0% | +95.5% | 32d | SMA-OK | RS-OK | +1.40% |
| [SOUTHBANK](https://in.tradingview.com/chart/?symbol=NSE:SOUTHBANK)<br><sub>✓ SAFE . →79Cr · 87Cr . ↓CMF2d</sub> | 57.97 | -6.3% | +72.5% | 37d | SMA-OK | RS-OK | -0.26% |
| [PVRINOX](https://in.tradingview.com/chart/?symbol=NSE:PVRINOX)<br><sub>✓ SAFE . ↘112Cr · 105Cr . ↑CMF3d</sub> | 1645.10 | -4.0% | +79.1% | 44d | SMA-OK | RS-OK | -2.02% |
| [CUPID](https://in.tradingview.com/chart/?symbol=NSE:CUPID)<br><sub>✓ SAFE . ↘445Cr · 1429Cr . ↑CMF12d</sub> | 419.95 | 0.0% | +494.8% | 45d | SMA-OK | RS-OK | +7.82% |
| [ABDL](https://in.tradingview.com/chart/?symbol=NSE:ABDL)<br><sub>✓ SAFE . ↗76Cr · 130Cr . ↑CMF8d</sub> | 864.30 | 0.0% | +125.0% | 46d | SMA-OK | RS-OK | +3.14% |
| [SBC](https://in.tradingview.com/chart/?symbol=NSE:SBC)<br><sub>✓ SAFE . →73Cr · 91Cr . ↓CMF23d</sub> | 70.10 | -0.4% | +163.3% | 66d | SMA-OK | RS-OK | +2.94% |
| [SHREEJISPG](https://in.tradingview.com/chart/?symbol=NSE:SHREEJISPG)<br><sub>✓ SAFE . →57Cr · 68Cr . ↑CMF30d</sub> | 922.55 | -0.1% | +201.1% | 66d | SMA-OK | RS-OK | -0.12% |
| [THELEELA](https://in.tradingview.com/chart/?symbol=NSE:THELEELA)<br><sub>✓ SAFE . ↗35Cr · 87Cr . ↑CMF12d</sub> | 709.85 | 0.0% | +82.2% | 75d | SMA-OK | RS-OK | +2.88% |
| [RAYMOND](https://in.tradingview.com/chart/?symbol=NSE:RAYMOND)<br><sub>✓ SAFE . →78Cr · 147Cr . ↑CMF12d</sub> | 1279.50 | -1.6% | +297.5% | 76d | SMA-OK | RS-OK | +0.07% |
| [RATNAVEER](https://in.tradingview.com/chart/?symbol=NSE:RATNAVEER)<br><sub>✓ SAFE . ↗143Cr · 103Cr . ↓CMF1d</sub> | 388.10 | -4.2% | +195.6% | 93d | SMA-OK | RS-OK | -2.56% |
| [TFCILTD](https://in.tradingview.com/chart/?symbol=NSE:TFCILTD)<br><sub>✓ SAFE . ↘117Cr · 195Cr . ↑CMF24d</sub> | 174.52 | -0.2% | +215.9% | 96d | SMA-OK | RS-OK | +0.32% |
| [LAURUSLABS](https://in.tradingview.com/chart/?symbol=NSE:LAURUSLABS)<br><sub>✓ SAFE . →732Cr · 711Cr . ↑CMF23d</sub> | 2573.70 | 0.0% | +176.7% | 141d | SMA-OK | RS-OK | +2.77% |

### By Trend Age

**<2 WEEKS** (42)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ACMESOLAR,NSE:AETHER,NSE:ASTRAMICRO,NSE:BAJAJHLDNG,NSE:BHEL,NSE:CDSL,NSE:CPPLUS,NSE:CYIENT,NSE:DELTACORP,NSE:DHAMPURSUG,NSE:ENGINERSIN,NSE:FINEORG,NSE:GESHIP,NSE:GLAXO,NSE:GRAPHITE,NSE:HAL,NSE:IGIL,NSE:INOXINDIA,NSE:JSWINFRA,NSE:LENSKART,NSE:MANKIND,NSE:MENONBE,NSE:MOTHERSON,NSE:NYKAA,NSE:ONEPOINT,NSE:PARAS,NSE:PAYTM,NSE:PRESTIGE,NSE:PTCIL,NSE:PWL,NSE:QPOWER,NSE:RAYMONDREL,NSE:ROLEXRINGS,NSE:SAMBHV,NSE:SHAILY,NSE:SOLARINDS,NSE:SPORTKING,NSE:SYRMA,NSE:TI,NSE:TORNTPHARM,NSE:UNOMINDA,NSE:WOCKPHARMA
```

**2-4 WEEKS** (46)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ABCAPITAL,NSE:ACE,NSE:AGARWALEYE,NSE:ANTHEM,NSE:APOLLO,NSE:AUROPHARMA,NSE:BALUFORGE,NSE:BEML,NSE:CRAFTSMAN,NSE:DLF,NSE:DYNAMATECH,NSE:EMCURE,NSE:FEDERALBNK,NSE:FILATEX,NSE:FLUOROCHEM,NSE:GABRIEL,NSE:GAIL,NSE:GLENMARK,NSE:GREAVESCOT,NSE:HFCL,NSE:HINDOILEXP,NSE:HONASA,NSE:ICIL,NSE:INDGN,NSE:INDIGO,NSE:JYOTICNC,NSE:KALYANKJIL,NSE:KDDL,NSE:KOTAKBANK,NSE:LODHA,NSE:LTTS,NSE:MAHABANK,NSE:MCX,NSE:MOTILALOFS,NSE:PDSL,NSE:PETRONET,NSE:POONAWALLA,NSE:RADICO,NSE:RKFORGE,NSE:RPEL,NSE:RUBICON,NSE:SANSERA,NSE:SHALPAINTS,NSE:STYLEBAAZA,NSE:TVSMOTOR,NSE:URBANCO
```

**1-2 MONTHS** (20)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:AARTIPHARM,NSE:ACUTAAS,NSE:ATHERENERG,NSE:BOSCHLTD,NSE:CCAVENUE,NSE:COFORGE,NSE:DIVISLAB,NSE:ETERNAL,NSE:GLAND,NSE:INDHOTEL,NSE:KPRMILL,NSE:LUMAXTECH,NSE:NAVINFLUOR,NSE:PHOENIXLTD,NSE:PPLPHARMA,NSE:SAILIFE,NSE:SONACOMS,NSE:SOUTHBANK,NSE:STLTECH,NSE:WELSPUNLIV
```

**2-3 MONTHS** (3)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ABDL,NSE:CUPID,NSE:PVRINOX
```

**3-6 MONTHS** (6)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:RATNAVEER,NSE:RAYMOND,NSE:SBC,NSE:SHREEJISPG,NSE:TFCILTD,NSE:THELEELA
```

**6+ MONTHS** (1)
```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LAURUSLABS
```
---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
