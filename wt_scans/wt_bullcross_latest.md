> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# WaveTrend Bull Cross Scan — 2026-12-03
*Generated 2026-12-03 15:53 IST*

### Scan definition
| Filter | Value |
|--------|-------|
| Exchange | NSE common equity |
| Price | > ₹50 |
| Market cap | ₹1,000 Cr – ₹5 Lakh Cr |
| Label | Description from stock_labels.json |
| RS filter | None — WT captures pre-RS-turn reversals |
| RS | 🔄/↑/↓ state + IBD percentile vs NIFTY MIDSML 400 — e.g. 🔄82 |
| C/AvgC | Close / EMA(10) ratio — ↑ rising momentum |
| Erly | Squeeze(40)+RS-transition(30)+ZL freshness(0-20)+C/AvgC freshness(0-10) |
| ZL | ZLEMA25 direction + days since turn — e.g. ↑6d |
| Flags | SQ=squeeze  PV=pocket-pivot  SQ·PV=both  —=neither |
| WT | WT1/WT2 oscillator values |
| Sort | Weekly RS gate (📶W9) first → Rank desc → Erly desc |
| Min rank | Any bull cross (rank ≥ 1) |
| W↑Nd in Symbol | Days in weekly WT bull-cross zone (any cross; ends on weekly bear cross) |
| ⚠️TRAP in Symbol | RS falling AND price below EMA50 on the cross bar — structural context broken, treat as suspect |
| 🔥PHX in Symbol | Deep oversold (wt2 < -65) V-bottom cross — fast reversal, not a flat base |
| 🎯SLING in Symbol | Oversold cross off a flat multi-bar base (extended base breakout) |
| ÷DIV in Symbol | Bullish divergence — today's price low undercuts the prior 10-bar OS trough while wt2 makes a higher low |
| RS-Confirmed table | Separate table below, rs_state ≠ weak — informational only, all signals still listed in category tables |
| 📶W9 in Symbol | Daily RS > Weekly RS EMA9 AND Weekly RS EMA9 rising (same gate as ema25_zl_scanner RS_MODE=weekly_ema9) — highest sort priority in every table |

---

**Total bull crosses today: 52** · 21 inside active squeeze

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:QUESS,NSE:MARSONS,NSE:ZENSARTECH,NSE:FORTIS,NSE:EXICOM,NSE:UNOMINDA,NSE:COHANCE,NSE:NH,NSE:HIKAL,NSE:TIPSMUSIC,NSE:LMW,NSE:GREENPANEL,NSE:ADANIPORTS,NSE:ZYDUSLIFE,NSE:BOROLTD,NSE:FLUOROCHEM,NSE:RAINBOW,NSE:MARICO,NSE:TANLA,NSE:ROTO,NSE:INDRAMEDCO,NSE:MANIPALHOS,NSE:THOMASCOOK,NSE:HONASA,NSE:ABREL,NSE:CEIGALL,NSE:BFUTILITIE,NSE:AARTIIND,NSE:HAPPSTMNDS,NSE:OAL,NSE:PRABHA,NSE:LLOYDSME,NSE:IKIO,NSE:KPIGREEN,NSE:DLINKINDIA,NSE:ICEMAKE,NSE:TATACOMM,NSE:CCL,NSE:GARUDA,NSE:SAGCEM,NSE:KAYNES,NSE:63MOONS,NSE:MOREPENLAB,NSE:FERMENTA,NSE:OLECTRA,NSE:MGL,NSE:BANSALWIRE,NSE:EPACK,NSE:BLUSPRING,NSE:V2RETAIL,NSE:DISAQ,NSE:BHARATRAS
```

### 📶 WEEKLY RS GATE — RS ≥ Weekly RS EMA9 (rising) vs NIFTY MIDSML 400 (25)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [QUESS](https://in.tradingview.com/chart/?symbol=NSE:QUESS)<br><sub>📶W9 · 🚀SS · ↑CMF26d</sub> | ✓ SAFE | Staffing solutions, payroll processing, workforce management services | ⚡ BULL_ANY_PPV | 94 | 🔄88 | ↑1.025 | ↑1d | SQ·PV | +5.2% | -17.11/-17.6 | +5.25% | 20% |
| [MARSONS](https://in.tradingview.com/chart/?symbol=NSE:MARSONS)<br><sub>📶W9 · 🚀SS · ↓CMF9d · DEL60%(T-1)</sub> | ✓ SAFE | Power distribution transformers manufacturer for electrical infrastructure | ⚡ BULL_ANY_PPV | 89 | 🔄50 | ↑1.105 | ↑1d | SQ·PV | +15.7% | 20.56/14.72 | +15.74% | 20% |
| [ZENSARTECH](https://in.tradingview.com/chart/?symbol=NSE:ZENSARTECH)<br><sub>📶W9 · W↑44d · 🚀SS · ↓CMF1d</sub> | ✓ SAFE | Digital solutions and cloud infrastructure for global enterprises | ⚡ BULL_ANY_PPV | 54 | 🔄64 | ↑1.024 | ↑1d | PV | +3.6% | 10.8/6.53 | +3.59% | 20% |
| [FORTIS](https://in.tradingview.com/chart/?symbol=NSE:FORTIS)<br><sub>📶W9 · W↑24d · 🚀SS · ↑CMF23d</sub> | ✓ SAFE | Multi-specialty hospitals, diagnostics, quaternary care services, India | ⚡ BULL_ANY_PPV | 49 | 🔄41 | ↑1.056 | ↑1d | PV | +8.3% | 49.21/47.39 | +8.28% | 20% |
| [EXICOM](https://in.tradingview.com/chart/?symbol=NSE:EXICOM)<br><sub>📶W9 · 🚀SS·38x · ↑CMF0d</sub> | ✓ SAFE | EV chargers and critical power systems manufacturer | ⚡ BULL_ANY_PPV | 49 | 🔄66 | ↑1.085 | ↑1d | PV | +13.5% | -29.44/-39.52 | +13.54% | 20% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF22d</sub> | ✓ SAFE | Automotive components supplier to OEM vehicle manufacturers | ⚡ BULL_ANY_PPV | 40 | ↑76 | ↑1.036 | ↑23d | SQ·PV | +32.1% | 41.05/37.63 | +3.62% | 20% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>📶W9 · W↑13d · 🚀SS·12x · ↑CMF0d</sub> | ✓ SAFE | Pharma CDMO drug development manufacturing lifecycle solutions | ⚡ BULL_ANY_PPV | 39 | 🔄79 | ↑1.061 | ↑11d | PV | +15.2% | 53.6/50.3 | +7.06% | 20% |
| [NH](https://in.tradingview.com/chart/?symbol=NSE:NH)<br><sub>📶W9 · W↑24d · 🚀SS · ↑CMF0d</sub> | ⚠ CAUTION | Cardiac surgery hospitals, affordable tertiary care, mass market patients | ⚡ BULL_ANY_PPV | 0 | ↑65 | ↑1.036 | ↑28d | PV | +23.4% | 53.36/51.99 | +3.53% | 20% |
| [HIKAL](https://in.tradingview.com/chart/?symbol=NSE:HIKAL)<br><sub>📶W9 · W↑18d · 🚀SS · ↓CMF24d</sub> | ✓ SAFE | Pharma crop protection active ingredients intermediates research services | 📈 BULL_ANY_MID | 97 | 🔄71 | ↑1.005 | ↑3d | SQ | +1.8% | 37.93/37.87 | +0.39% | 20% |
| [TIPSMUSIC](https://in.tradingview.com/chart/?symbol=NSE:TIPSMUSIC)<br><sub>📶W9 · W↑39d · 🚀SS · ↑CMF5d</sub> | ✓ SAFE | Music content production, distribution, digital monetization | 📈 BULL_ANY_MID | 94 | 🔄88 | ↑1.019 | ↑1d | SQ | +2.6% | 5.03/2.2 | +2.63% | 20% |
| [LMW](https://in.tradingview.com/chart/?symbol=NSE:LMW)<br><sub>📶W9 · W↑18d · 🚀SS · ↓CMF3d</sub> | ⚠ CAUTION | Textile spinning machinery, CNC tools, castings manufacturer | 📈 BULL_ANY_MID | 89 | 🔄65 | ↑1.035 | ↑1d | SQ | +4.3% | 7.98/1.63 | +4.32% | 20% |
| [GREENPANEL](https://in.tradingview.com/chart/?symbol=NSE:GREENPANEL)<br><sub>📶W9 · W↑18d · ↑CMF16d · ÷DIV</sub> | ⚠ CAUTION | MDF plywood panels for furniture construction applications | 📈 BULL_ANY_MID | 75 | 🔄18 | ↑1.016 | ↑21d | SQ | +13.8% | 22.0/21.31 | +2.23% | 20% |
| [ADANIPORTS](https://in.tradingview.com/chart/?symbol=NSE:ADANIPORTS)<br><sub>📶W9 · W↑28d · 🚀SS · ↓CMF4d</sub> | ✓ SAFE | Port operations and logistics across Indian coastline | 📈 BULL_ANY_MID | 68 | ↑76 | ↑1.012 | ↑2d | SQ | +2.9% | 10.35/9.58 | +0.94% | 20% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>📶W9 · ↓CMF4d</sub> | ✓ SAFE | Pharma generics branded drugs consumer health manufacturing | 📈 BULL_ANY_MID | 68 | ↑74 | ↑1.008 | ↑2d | SQ | +0.9% | 6.63/4.36 | +0.57% | 20% |
| [BOROLTD](https://in.tradingview.com/chart/?symbol=NSE:BOROLTD)<br><sub>📶W9 · W↑24d · ↑CMF24d</sub> | ✓ SAFE | Borosilicate glassware, kitchenware, laboratory products for households | 📈 BULL_ANY_MID | 67 | ↑84 | ↑1.011 | ↑3d | SQ | +5.2% | 9.26/7.59 | +0.47% | 20% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>📶W9 · W↑17d · ↑CMF28d</sub> | ⚠ CAUTION | Fluorochemicals PTFE polymers specialty chemicals manufacturing | 📈 BULL_ANY_MID | 59 | ↑84 | ↑1.026 | ↑6d | SQ | +5.3% | 40.49/36.72 | +2.25% | 20% |
| [RAINBOW](https://in.tradingview.com/chart/?symbol=NSE:RAINBOW)<br><sub>📶W9 · W↑14d · 🚀SS · ↓CMF10d</sub> | ⚠ CAUTION | Pediatric obstetric gynecology hospital chain India | 📈 BULL_ANY_MID | 58 | ↑52 | ↑1.051 | ↑2d | SQ | +7.3% | 24.9/12.78 | +5.48% | 20% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF26d</sub> | ✓ SAFE | Coconut oil, hair care, edible oils consumer goods | 📈 BULL_ANY_MID | 40 | 🔄76 | ↑1.015 | ↑25d | — | +22.0% | 43.76/43.38 | +1.55% | 20% |
| [TANLA](https://in.tradingview.com/chart/?symbol=NSE:TANLA)<br><sub>📶W9 · W↑37d · ↑CMF30d</sub> | ✓ SAFE | SMS and voice messaging platform for enterprise communications | 📈 BULL_ANY_MID | 18 | ↓82 | ↓0.992 | ↓2d | — | -1.7% | 2.88/1.54 | -2.35% | 20% |
| [ROTO](https://in.tradingview.com/chart/?symbol=NSE:ROTO)<br><sub>📶W9 · W↑18d · ↓CMF15d</sub> | ✓ SAFE | Progressive cavity pumps for industrial wastewater and sugar processing | 📈 BULL_ANY_MID | 18 | ↑73 | ↓1.007 | ↑2d | — | +2.1% | 20.77/18.69 | -0.21% | 20% |
| [INDRAMEDCO](https://in.tradingview.com/chart/?symbol=NSE:INDRAMEDCO)<br><sub>📶W9 · W↑24d · 🚀SS · ↑CMF21d</sub> | ✓ SAFE | Tertiary care hospital chain, multi-specialty, Delhi metro region | 📈 BULL_ANY_MID | 10 | ↑34 | ↑1.012 | ↑23d | — | +15.6% | 39.65/39.16 | +0.91% | 20% |
| [MANIPALHOS](https://in.tradingview.com/chart/?symbol=NSE:MANIPALHOS)<br><sub>📶W9 · 🚀SS · ↑CMF13d</sub> | ✓ SAFE | Multispecialty hospital network tertiary quaternary healthcare services India | 📈 BULL_ANY_MID | 2 | ↑50 | ↑1.070 | ↑18d | — | +18.0% | 55.58/48.25 | +6.63% | 20% |
| [THOMASCOOK](https://in.tradingview.com/chart/?symbol=NSE:THOMASCOOK)<br><sub>📶W9 · W↑17d · ↑CMF14d</sub> | ✓ SAFE | Travel booking, forex, insurance, leisure tourism services | 📈 BULL_ANY_MID | 0 | ↑80 | ↓1.041 | ↑20d | — | +47.7% | 50.12/50.1 | +0.10% | 20% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>📶W9 · W↑17d · 🚀SS · ↑CMF14d</sub> | ✓ SAFE | Direct-to-consumer beauty brands targeting millennial Indian consumers | 📈 BULL_ANY_MID | 0 | ↑92 | ↑1.036 | ↑23d | — | +23.9% | 53.19/51.16 | +1.69% | 20% |
| [ABREL](https://in.tradingview.com/chart/?symbol=NSE:ABREL)<br><sub>📶W9 · W↑18d · ↑CMF15d</sub> | ✓ SAFE | Residential commercial real estate projects urban India | 📈 BULL_ANY_MID | 0 | ↑47 | ↑1.034 | ↑22d | — | +27.4% | 53.27/53.16 | +1.00% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:QUESS,NSE:MARSONS,NSE:ZENSARTECH,NSE:FORTIS,NSE:EXICOM,NSE:UNOMINDA,NSE:COHANCE,NSE:NH,NSE:HIKAL,NSE:TIPSMUSIC,NSE:LMW,NSE:GREENPANEL,NSE:ADANIPORTS,NSE:ZYDUSLIFE,NSE:BOROLTD,NSE:FLUOROCHEM,NSE:RAINBOW,NSE:MARICO,NSE:TANLA,NSE:ROTO,NSE:INDRAMEDCO,NSE:MANIPALHOS,NSE:THOMASCOOK,NSE:HONASA,NSE:ABREL
```

---

### 📶 RS-CONFIRMED — RS strong (↑) or transitioning (🔄) vs NIFTY MIDSML 400 (38)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [QUESS](https://in.tradingview.com/chart/?symbol=NSE:QUESS)<br><sub>📶W9 · 🚀SS · ↑CMF26d</sub> | ✓ SAFE | Staffing solutions, payroll processing, workforce management services | ⚡ BULL_ANY_PPV | 94 | 🔄88 | ↑1.025 | ↑1d | SQ·PV | +5.2% | -17.11/-17.6 | +5.25% | 20% |
| [MARSONS](https://in.tradingview.com/chart/?symbol=NSE:MARSONS)<br><sub>📶W9 · 🚀SS · ↓CMF9d · DEL60%(T-1)</sub> | ✓ SAFE | Power distribution transformers manufacturer for electrical infrastructure | ⚡ BULL_ANY_PPV | 89 | 🔄50 | ↑1.105 | ↑1d | SQ·PV | +15.7% | 20.56/14.72 | +15.74% | 20% |
| [ZENSARTECH](https://in.tradingview.com/chart/?symbol=NSE:ZENSARTECH)<br><sub>📶W9 · W↑44d · 🚀SS · ↓CMF1d</sub> | ✓ SAFE | Digital solutions and cloud infrastructure for global enterprises | ⚡ BULL_ANY_PPV | 54 | 🔄64 | ↑1.024 | ↑1d | PV | +3.6% | 10.8/6.53 | +3.59% | 20% |
| [FORTIS](https://in.tradingview.com/chart/?symbol=NSE:FORTIS)<br><sub>📶W9 · W↑24d · 🚀SS · ↑CMF23d</sub> | ✓ SAFE | Multi-specialty hospitals, diagnostics, quaternary care services, India | ⚡ BULL_ANY_PPV | 49 | 🔄41 | ↑1.056 | ↑1d | PV | +8.3% | 49.21/47.39 | +8.28% | 20% |
| [EXICOM](https://in.tradingview.com/chart/?symbol=NSE:EXICOM)<br><sub>📶W9 · 🚀SS·38x · ↑CMF0d</sub> | ✓ SAFE | EV chargers and critical power systems manufacturer | ⚡ BULL_ANY_PPV | 49 | 🔄66 | ↑1.085 | ↑1d | PV | +13.5% | -29.44/-39.52 | +13.54% | 20% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF22d</sub> | ✓ SAFE | Automotive components supplier to OEM vehicle manufacturers | ⚡ BULL_ANY_PPV | 40 | ↑76 | ↑1.036 | ↑23d | SQ·PV | +32.1% | 41.05/37.63 | +3.62% | 20% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>📶W9 · W↑13d · 🚀SS·12x · ↑CMF0d</sub> | ✓ SAFE | Pharma CDMO drug development manufacturing lifecycle solutions | ⚡ BULL_ANY_PPV | 39 | 🔄79 | ↑1.061 | ↑11d | PV | +15.2% | 53.6/50.3 | +7.06% | 20% |
| [NH](https://in.tradingview.com/chart/?symbol=NSE:NH)<br><sub>📶W9 · W↑24d · 🚀SS · ↑CMF0d</sub> | ⚠ CAUTION | Cardiac surgery hospitals, affordable tertiary care, mass market patients | ⚡ BULL_ANY_PPV | 0 | ↑65 | ↑1.036 | ↑28d | PV | +23.4% | 53.36/51.99 | +3.53% | 20% |
| [HIKAL](https://in.tradingview.com/chart/?symbol=NSE:HIKAL)<br><sub>📶W9 · W↑18d · 🚀SS · ↓CMF24d</sub> | ✓ SAFE | Pharma crop protection active ingredients intermediates research services | 📈 BULL_ANY_MID | 97 | 🔄71 | ↑1.005 | ↑3d | SQ | +1.8% | 37.93/37.87 | +0.39% | 20% |
| [TIPSMUSIC](https://in.tradingview.com/chart/?symbol=NSE:TIPSMUSIC)<br><sub>📶W9 · W↑39d · 🚀SS · ↑CMF5d</sub> | ✓ SAFE | Music content production, distribution, digital monetization | 📈 BULL_ANY_MID | 94 | 🔄88 | ↑1.019 | ↑1d | SQ | +2.6% | 5.03/2.2 | +2.63% | 20% |
| [LMW](https://in.tradingview.com/chart/?symbol=NSE:LMW)<br><sub>📶W9 · W↑18d · 🚀SS · ↓CMF3d</sub> | ⚠ CAUTION | Textile spinning machinery, CNC tools, castings manufacturer | 📈 BULL_ANY_MID | 89 | 🔄65 | ↑1.035 | ↑1d | SQ | +4.3% | 7.98/1.63 | +4.32% | 20% |
| [GREENPANEL](https://in.tradingview.com/chart/?symbol=NSE:GREENPANEL)<br><sub>📶W9 · W↑18d · ↑CMF16d · ÷DIV</sub> | ⚠ CAUTION | MDF plywood panels for furniture construction applications | 📈 BULL_ANY_MID | 75 | 🔄18 | ↑1.016 | ↑21d | SQ | +13.8% | 22.0/21.31 | +2.23% | 20% |
| [ADANIPORTS](https://in.tradingview.com/chart/?symbol=NSE:ADANIPORTS)<br><sub>📶W9 · W↑28d · 🚀SS · ↓CMF4d</sub> | ✓ SAFE | Port operations and logistics across Indian coastline | 📈 BULL_ANY_MID | 68 | ↑76 | ↑1.012 | ↑2d | SQ | +2.9% | 10.35/9.58 | +0.94% | 20% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>📶W9 · ↓CMF4d</sub> | ✓ SAFE | Pharma generics branded drugs consumer health manufacturing | 📈 BULL_ANY_MID | 68 | ↑74 | ↑1.008 | ↑2d | SQ | +0.9% | 6.63/4.36 | +0.57% | 20% |
| [BOROLTD](https://in.tradingview.com/chart/?symbol=NSE:BOROLTD)<br><sub>📶W9 · W↑24d · ↑CMF24d</sub> | ✓ SAFE | Borosilicate glassware, kitchenware, laboratory products for households | 📈 BULL_ANY_MID | 67 | ↑84 | ↑1.011 | ↑3d | SQ | +5.2% | 9.26/7.59 | +0.47% | 20% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>📶W9 · W↑17d · ↑CMF28d</sub> | ⚠ CAUTION | Fluorochemicals PTFE polymers specialty chemicals manufacturing | 📈 BULL_ANY_MID | 59 | ↑84 | ↑1.026 | ↑6d | SQ | +5.3% | 40.49/36.72 | +2.25% | 20% |
| [RAINBOW](https://in.tradingview.com/chart/?symbol=NSE:RAINBOW)<br><sub>📶W9 · W↑14d · 🚀SS · ↓CMF10d</sub> | ⚠ CAUTION | Pediatric obstetric gynecology hospital chain India | 📈 BULL_ANY_MID | 58 | ↑52 | ↑1.051 | ↑2d | SQ | +7.3% | 24.9/12.78 | +5.48% | 20% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF26d</sub> | ✓ SAFE | Coconut oil, hair care, edible oils consumer goods | 📈 BULL_ANY_MID | 40 | 🔄76 | ↑1.015 | ↑25d | — | +22.0% | 43.76/43.38 | +1.55% | 20% |
| [ROTO](https://in.tradingview.com/chart/?symbol=NSE:ROTO)<br><sub>📶W9 · W↑18d · ↓CMF15d</sub> | ✓ SAFE | Progressive cavity pumps for industrial wastewater and sugar processing | 📈 BULL_ANY_MID | 18 | ↑73 | ↓1.007 | ↑2d | — | +2.1% | 20.77/18.69 | -0.21% | 20% |
| [INDRAMEDCO](https://in.tradingview.com/chart/?symbol=NSE:INDRAMEDCO)<br><sub>📶W9 · W↑24d · 🚀SS · ↑CMF21d</sub> | ✓ SAFE | Tertiary care hospital chain, multi-specialty, Delhi metro region | 📈 BULL_ANY_MID | 10 | ↑34 | ↑1.012 | ↑23d | — | +15.6% | 39.65/39.16 | +0.91% | 20% |
| [MANIPALHOS](https://in.tradingview.com/chart/?symbol=NSE:MANIPALHOS)<br><sub>📶W9 · 🚀SS · ↑CMF13d</sub> | ✓ SAFE | Multispecialty hospital network tertiary quaternary healthcare services India | 📈 BULL_ANY_MID | 2 | ↑50 | ↑1.070 | ↑18d | — | +18.0% | 55.58/48.25 | +6.63% | 20% |
| [THOMASCOOK](https://in.tradingview.com/chart/?symbol=NSE:THOMASCOOK)<br><sub>📶W9 · W↑17d · ↑CMF14d</sub> | ✓ SAFE | Travel booking, forex, insurance, leisure tourism services | 📈 BULL_ANY_MID | 0 | ↑80 | ↓1.041 | ↑20d | — | +47.7% | 50.12/50.1 | +0.10% | 20% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>📶W9 · W↑17d · 🚀SS · ↑CMF14d</sub> | ✓ SAFE | Direct-to-consumer beauty brands targeting millennial Indian consumers | 📈 BULL_ANY_MID | 0 | ↑92 | ↑1.036 | ↑23d | — | +23.9% | 53.19/51.16 | +1.69% | 20% |
| [ABREL](https://in.tradingview.com/chart/?symbol=NSE:ABREL)<br><sub>📶W9 · W↑18d · ↑CMF15d</sub> | ✓ SAFE | Residential commercial real estate projects urban India | 📈 BULL_ANY_MID | 0 | ↑47 | ↑1.034 | ↑22d | — | +27.4% | 53.27/53.16 | +1.00% | 20% |
| [CEIGALL](https://in.tradingview.com/chart/?symbol=NSE:CEIGALL)<br><sub>↑CMF30d</sub> | ✓ SAFE | Highway and bridge construction contractor for Indian infrastructure | ⚡ BULL_ANY_PPV | 99 | 🔄83 | ↑1.014 | ↑1d | SQ·PV | +1.9% | -30.91/-34.34 | +1.87% | 20% |
| [BFUTILITIE](https://in.tradingview.com/chart/?symbol=NSE:BFUTILITIE)<br><sub>W↑18d · 🚀SS · ↑CMF14d</sub> | ✓ SAFE | Wind power generation and infrastructure project development | ⚡ BULL_ANY_PPV | 94 | 🔄21 | ↑1.020 | ↑1d | SQ·PV | +4.3% | 1.56/-2.72 | +4.29% | 20% |
| [AARTIIND](https://in.tradingview.com/chart/?symbol=NSE:AARTIIND)<br><sub>↓CMF25d</sub> | ⚠ CAUTION | Specialty chemicals and aromatic intermediates for pharma | ⚡ BULL_ANY_PPV | 54 | 🔄55 | ↑1.027 | ↑1d | PV | +3.3% | -18.26/-25.04 | +3.32% | 20% |
| [HAPPSTMNDS](https://in.tradingview.com/chart/?symbol=NSE:HAPPSTMNDS)<br><sub>🚀SS·70x · ↑CMF0d</sub> | ✓ SAFE | Digital transformation IT services for enterprise clients | ⚡ BULL_ANY_PPV | 49 | 🔄15 | ↑1.053 | ↑1d | PV | +10.0% | -39.37/-49.2 | +10.00% | 20% |
| [OAL](https://in.tradingview.com/chart/?symbol=NSE:OAL)<br><sub>↑CMF9d</sub> | ✓ SAFE | Fragrance chemicals, flavors, aroma compounds for cosmetics globally | ⚡ BULL_ANY_PPV | 49 | 🔄91 | ↑1.032 | ↑1d | PV | +9.2% | -19.85/-22.12 | +9.25% | 20% 🟦 |
| [PRABHA](https://in.tradingview.com/chart/?symbol=NSE:PRABHA)<br><sub>↓CMF30d</sub> | ⚠ CAUTION | CBM extraction and production, unconventional gas sector | ⚡ BULL_ANY_PPV | 49 | 🔄51 | ↑1.007 | ↓11d | PV | -5.4% | -44.05/-48.59 | +2.05% | 20% |
| [IKIO](https://in.tradingview.com/chart/?symbol=NSE:IKIO)<br><sub>W↑18d · ↑CMF19d</sub> | ✓ SAFE | LED lighting and electronics manufacturing for retail markets | 📈 BULL_ANY_MID | 97 | 🔄68 | ↑1.008 | ↑3d | SQ | +2.4% | 0.39/-1.08 | +0.94% | 20% |
| [ICEMAKE](https://in.tradingview.com/chart/?symbol=NSE:ICEMAKE)<br><sub>W↑24d · ↑CMF30d</sub> | ⚠ CAUTION | Commercial refrigeration units, cold storage systems, industrial cooling | 📈 BULL_ANY_MID | 68 | ↑34 | ↑1.005 | ↑2d | SQ | +1.0% | -3.84/-8.72 | +0.25% | 20% |
| [TATACOMM](https://in.tradingview.com/chart/?symbol=NSE:TATACOMM)<br><sub>W↑24d · ↑CMF16d</sub> | ⚠ CAUTION | Global telecom infrastructure, voice data internet managed services | 📈 BULL_ANY_MID | 59 | 🔄50 | ↑1.008 | ↑1d | — | +1.4% | -3.32/-4.27 | +1.38% | 20% |
| [CCL](https://in.tradingview.com/chart/?symbol=NSE:CCL)<br><sub>🚀SS · ↓CMF7d</sub> | ✓ SAFE | Instant coffee manufacturer, global export, beverage processing | 📈 BULL_ANY_MID | 54 | 🔄35 | ↑1.022 | ↑1d | — | +3.6% | -25.53/-33.17 | +3.63% | 20% |
| [SAGCEM](https://in.tradingview.com/chart/?symbol=NSE:SAGCEM)<br><sub>W↑24d · ↓CMF30d</sub> | ⚠ CAUTION | Cement manufacturer regional India construction infrastructure | 📈 BULL_ANY_MID | 50 | ↑15 | ↑1.007 | ↑23d | SQ | +14.0% | 22.17/21.06 | +0.37% | 20% |
| [KAYNES](https://in.tradingview.com/chart/?symbol=NSE:KAYNES)<br><sub>🚀SS · ↓CMF12d</sub> | ✓ SAFE | Electronics manufacturing IoT solutions contract manufacturing | 📈 BULL_ANY_MID | 49 | 🔄9 | ↑1.042 | ↑1d | — | +8.7% | -35.1/-39.74 | +8.65% | 20% |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [FERMENTA](https://in.tradingview.com/chart/?symbol=NSE:FERMENTA)<br><sub>🚀SS · ↓CMF2d</sub> | ✓ SAFE | Vitamin D3 and enzyme ingredients for pharma nutrition | 📈 BULL_ANY_MID | 29 | ↑50 | ↑1.014 | ↑1d | — | +1.4% | -28.88/-34.27 | +1.35% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:QUESS,NSE:MARSONS,NSE:ZENSARTECH,NSE:FORTIS,NSE:EXICOM,NSE:UNOMINDA,NSE:COHANCE,NSE:NH,NSE:HIKAL,NSE:TIPSMUSIC,NSE:LMW,NSE:GREENPANEL,NSE:ADANIPORTS,NSE:ZYDUSLIFE,NSE:BOROLTD,NSE:FLUOROCHEM,NSE:RAINBOW,NSE:MARICO,NSE:ROTO,NSE:INDRAMEDCO,NSE:MANIPALHOS,NSE:THOMASCOOK,NSE:HONASA,NSE:ABREL,NSE:CEIGALL,NSE:BFUTILITIE,NSE:AARTIIND,NSE:HAPPSTMNDS,NSE:OAL,NSE:PRABHA,NSE:IKIO,NSE:ICEMAKE,NSE:TATACOMM,NSE:CCL,NSE:SAGCEM,NSE:KAYNES,NSE:MOREPENLAB,NSE:FERMENTA
```

---

### 🎯 SQUEEZE BREAKOUT — WT cross inside active BB-KC squeeze (21)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [QUESS](https://in.tradingview.com/chart/?symbol=NSE:QUESS)<br><sub>📶W9 · 🚀SS · ↑CMF26d</sub> | ✓ SAFE | Staffing solutions, payroll processing, workforce management services | ⚡ BULL_ANY_PPV | 94 | 🔄88 | ↑1.025 | ↑1d | SQ·PV | +5.2% | -17.11/-17.6 | +5.25% | 20% |
| [MARSONS](https://in.tradingview.com/chart/?symbol=NSE:MARSONS)<br><sub>📶W9 · 🚀SS · ↓CMF9d · DEL60%(T-1)</sub> | ✓ SAFE | Power distribution transformers manufacturer for electrical infrastructure | ⚡ BULL_ANY_PPV | 89 | 🔄50 | ↑1.105 | ↑1d | SQ·PV | +15.7% | 20.56/14.72 | +15.74% | 20% |
| [UNOMINDA](https://in.tradingview.com/chart/?symbol=NSE:UNOMINDA)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF22d</sub> | ✓ SAFE | Automotive components supplier to OEM vehicle manufacturers | ⚡ BULL_ANY_PPV | 40 | ↑76 | ↑1.036 | ↑23d | SQ·PV | +32.1% | 41.05/37.63 | +3.62% | 20% |
| [HIKAL](https://in.tradingview.com/chart/?symbol=NSE:HIKAL)<br><sub>📶W9 · W↑18d · 🚀SS · ↓CMF24d</sub> | ✓ SAFE | Pharma crop protection active ingredients intermediates research services | 📈 BULL_ANY_MID | 97 | 🔄71 | ↑1.005 | ↑3d | SQ | +1.8% | 37.93/37.87 | +0.39% | 20% |
| [TIPSMUSIC](https://in.tradingview.com/chart/?symbol=NSE:TIPSMUSIC)<br><sub>📶W9 · W↑39d · 🚀SS · ↑CMF5d</sub> | ✓ SAFE | Music content production, distribution, digital monetization | 📈 BULL_ANY_MID | 94 | 🔄88 | ↑1.019 | ↑1d | SQ | +2.6% | 5.03/2.2 | +2.63% | 20% |
| [LMW](https://in.tradingview.com/chart/?symbol=NSE:LMW)<br><sub>📶W9 · W↑18d · 🚀SS · ↓CMF3d</sub> | ⚠ CAUTION | Textile spinning machinery, CNC tools, castings manufacturer | 📈 BULL_ANY_MID | 89 | 🔄65 | ↑1.035 | ↑1d | SQ | +4.3% | 7.98/1.63 | +4.32% | 20% |
| [GREENPANEL](https://in.tradingview.com/chart/?symbol=NSE:GREENPANEL)<br><sub>📶W9 · W↑18d · ↑CMF16d · ÷DIV</sub> | ⚠ CAUTION | MDF plywood panels for furniture construction applications | 📈 BULL_ANY_MID | 75 | 🔄18 | ↑1.016 | ↑21d | SQ | +13.8% | 22.0/21.31 | +2.23% | 20% |
| [ADANIPORTS](https://in.tradingview.com/chart/?symbol=NSE:ADANIPORTS)<br><sub>📶W9 · W↑28d · 🚀SS · ↓CMF4d</sub> | ✓ SAFE | Port operations and logistics across Indian coastline | 📈 BULL_ANY_MID | 68 | ↑76 | ↑1.012 | ↑2d | SQ | +2.9% | 10.35/9.58 | +0.94% | 20% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>📶W9 · ↓CMF4d</sub> | ✓ SAFE | Pharma generics branded drugs consumer health manufacturing | 📈 BULL_ANY_MID | 68 | ↑74 | ↑1.008 | ↑2d | SQ | +0.9% | 6.63/4.36 | +0.57% | 20% |
| [BOROLTD](https://in.tradingview.com/chart/?symbol=NSE:BOROLTD)<br><sub>📶W9 · W↑24d · ↑CMF24d</sub> | ✓ SAFE | Borosilicate glassware, kitchenware, laboratory products for households | 📈 BULL_ANY_MID | 67 | ↑84 | ↑1.011 | ↑3d | SQ | +5.2% | 9.26/7.59 | +0.47% | 20% |
| [FLUOROCHEM](https://in.tradingview.com/chart/?symbol=NSE:FLUOROCHEM)<br><sub>📶W9 · W↑17d · ↑CMF28d</sub> | ⚠ CAUTION | Fluorochemicals PTFE polymers specialty chemicals manufacturing | 📈 BULL_ANY_MID | 59 | ↑84 | ↑1.026 | ↑6d | SQ | +5.3% | 40.49/36.72 | +2.25% | 20% |
| [RAINBOW](https://in.tradingview.com/chart/?symbol=NSE:RAINBOW)<br><sub>📶W9 · W↑14d · 🚀SS · ↓CMF10d</sub> | ⚠ CAUTION | Pediatric obstetric gynecology hospital chain India | 📈 BULL_ANY_MID | 58 | ↑52 | ↑1.051 | ↑2d | SQ | +7.3% | 24.9/12.78 | +5.48% | 20% |
| [CEIGALL](https://in.tradingview.com/chart/?symbol=NSE:CEIGALL)<br><sub>↑CMF30d</sub> | ✓ SAFE | Highway and bridge construction contractor for Indian infrastructure | ⚡ BULL_ANY_PPV | 99 | 🔄83 | ↑1.014 | ↑1d | SQ·PV | +1.9% | -30.91/-34.34 | +1.87% | 20% |
| [BFUTILITIE](https://in.tradingview.com/chart/?symbol=NSE:BFUTILITIE)<br><sub>W↑18d · 🚀SS · ↑CMF14d</sub> | ✓ SAFE | Wind power generation and infrastructure project development | ⚡ BULL_ANY_PPV | 94 | 🔄21 | ↑1.020 | ↑1d | SQ·PV | +4.3% | 1.56/-2.72 | +4.29% | 20% |
| [IKIO](https://in.tradingview.com/chart/?symbol=NSE:IKIO)<br><sub>W↑18d · ↑CMF19d</sub> | ✓ SAFE | LED lighting and electronics manufacturing for retail markets | 📈 BULL_ANY_MID | 97 | 🔄68 | ↑1.008 | ↑3d | SQ | +2.4% | 0.39/-1.08 | +0.94% | 20% |
| [KPIGREEN](https://in.tradingview.com/chart/?symbol=NSE:KPIGREEN)<br><sub>W↑18d · 🚀SS · ↑CMF12d</sub> | ✓ SAFE | Solar wind hybrid power producer IPP captive energy | 📈 BULL_ANY_MID | 69 | ↓28 | ↑1.001 | ↑1d | SQ | +0.3% | -3.72/-5.27 | +0.35% | 20% |
| [DLINKINDIA](https://in.tradingview.com/chart/?symbol=NSE:DLINKINDIA)<br><sub>🚀SS · ↓CMF7d</sub> | ✓ SAFE | Networking equipment distribution for consumers and businesses | 📈 BULL_ANY_MID | 69 | ↓34 | ↑1.000 | ↑1d | SQ | +0.3% | -25.78/-27.22 | +0.33% | 20% |
| [ICEMAKE](https://in.tradingview.com/chart/?symbol=NSE:ICEMAKE)<br><sub>W↑24d · ↑CMF30d</sub> | ⚠ CAUTION | Commercial refrigeration units, cold storage systems, industrial cooling | 📈 BULL_ANY_MID | 68 | ↑34 | ↑1.005 | ↑2d | SQ | +1.0% | -3.84/-8.72 | +0.25% | 20% |
| [GARUDA](https://in.tradingview.com/chart/?symbol=NSE:GARUDA)<br><sub>🚀SS · ↓CMF3d</sub> | ✓ SAFE | Civil construction EPC residential commercial industrial projects | 📈 BULL_ANY_MID | 53 | ↓15 | ↑0.992 | ↓12d | SQ | -2.9% | -39.53/-40.11 | +0.33% | 20% |
| [SAGCEM](https://in.tradingview.com/chart/?symbol=NSE:SAGCEM)<br><sub>W↑24d · ↓CMF30d</sub> | ⚠ CAUTION | Cement manufacturer regional India construction infrastructure | 📈 BULL_ANY_MID | 50 | ↑15 | ↑1.007 | ↑23d | SQ | +14.0% | 22.17/21.06 | +0.37% | 20% |
| [63MOONS](https://in.tradingview.com/chart/?symbol=NSE:63MOONS)<br><sub>↓CMF8d · ⚠️TRAP</sub> | ✓ SAFE | Financial tech software for banks and trading platforms | 📈 BULL_ANY_MID | 47 | ↓81 | ↓0.996 | ↓13d | SQ | -3.7% | -20.22/-20.43 | -0.53% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:QUESS,NSE:MARSONS,NSE:UNOMINDA,NSE:HIKAL,NSE:TIPSMUSIC,NSE:LMW,NSE:GREENPANEL,NSE:ADANIPORTS,NSE:ZYDUSLIFE,NSE:BOROLTD,NSE:FLUOROCHEM,NSE:RAINBOW,NSE:CEIGALL,NSE:BFUTILITIE,NSE:IKIO,NSE:KPIGREEN,NSE:DLINKINDIA,NSE:ICEMAKE,NSE:GARUDA,NSE:SAGCEM,NSE:63MOONS
```

---

### 🔥 MAJOR — PPV confirmed (9)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [ZENSARTECH](https://in.tradingview.com/chart/?symbol=NSE:ZENSARTECH)<br><sub>📶W9 · W↑44d · 🚀SS · ↓CMF1d</sub> | ✓ SAFE | Digital solutions and cloud infrastructure for global enterprises | ⚡ BULL_ANY_PPV | 54 | 🔄64 | ↑1.024 | ↑1d | PV | +3.6% | 10.8/6.53 | +3.59% | 20% |
| [FORTIS](https://in.tradingview.com/chart/?symbol=NSE:FORTIS)<br><sub>📶W9 · W↑24d · 🚀SS · ↑CMF23d</sub> | ✓ SAFE | Multi-specialty hospitals, diagnostics, quaternary care services, India | ⚡ BULL_ANY_PPV | 49 | 🔄41 | ↑1.056 | ↑1d | PV | +8.3% | 49.21/47.39 | +8.28% | 20% |
| [EXICOM](https://in.tradingview.com/chart/?symbol=NSE:EXICOM)<br><sub>📶W9 · 🚀SS·38x · ↑CMF0d</sub> | ✓ SAFE | EV chargers and critical power systems manufacturer | ⚡ BULL_ANY_PPV | 49 | 🔄66 | ↑1.085 | ↑1d | PV | +13.5% | -29.44/-39.52 | +13.54% | 20% |
| [COHANCE](https://in.tradingview.com/chart/?symbol=NSE:COHANCE)<br><sub>📶W9 · W↑13d · 🚀SS·12x · ↑CMF0d</sub> | ✓ SAFE | Pharma CDMO drug development manufacturing lifecycle solutions | ⚡ BULL_ANY_PPV | 39 | 🔄79 | ↑1.061 | ↑11d | PV | +15.2% | 53.6/50.3 | +7.06% | 20% |
| [NH](https://in.tradingview.com/chart/?symbol=NSE:NH)<br><sub>📶W9 · W↑24d · 🚀SS · ↑CMF0d</sub> | ⚠ CAUTION | Cardiac surgery hospitals, affordable tertiary care, mass market patients | ⚡ BULL_ANY_PPV | 0 | ↑65 | ↑1.036 | ↑28d | PV | +23.4% | 53.36/51.99 | +3.53% | 20% |
| [AARTIIND](https://in.tradingview.com/chart/?symbol=NSE:AARTIIND)<br><sub>↓CMF25d</sub> | ⚠ CAUTION | Specialty chemicals and aromatic intermediates for pharma | ⚡ BULL_ANY_PPV | 54 | 🔄55 | ↑1.027 | ↑1d | PV | +3.3% | -18.26/-25.04 | +3.32% | 20% |
| [HAPPSTMNDS](https://in.tradingview.com/chart/?symbol=NSE:HAPPSTMNDS)<br><sub>🚀SS·70x · ↑CMF0d</sub> | ✓ SAFE | Digital transformation IT services for enterprise clients | ⚡ BULL_ANY_PPV | 49 | 🔄15 | ↑1.053 | ↑1d | PV | +10.0% | -39.37/-49.2 | +10.00% | 20% |
| [OAL](https://in.tradingview.com/chart/?symbol=NSE:OAL)<br><sub>↑CMF9d</sub> | ✓ SAFE | Fragrance chemicals, flavors, aroma compounds for cosmetics globally | ⚡ BULL_ANY_PPV | 49 | 🔄91 | ↑1.032 | ↑1d | PV | +9.2% | -19.85/-22.12 | +9.25% | 20% 🟦 |
| [PRABHA](https://in.tradingview.com/chart/?symbol=NSE:PRABHA)<br><sub>↓CMF30d</sub> | ⚠ CAUTION | CBM extraction and production, unconventional gas sector | ⚡ BULL_ANY_PPV | 49 | 🔄51 | ↑1.007 | ↓11d | PV | -5.4% | -44.05/-48.59 | +2.05% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:ZENSARTECH,NSE:FORTIS,NSE:EXICOM,NSE:COHANCE,NSE:NH,NSE:AARTIIND,NSE:HAPPSTMNDS,NSE:OAL,NSE:PRABHA
```

### 🟢 OVERSOLD — reversal from −53/−60 (1)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [LLOYDSME](https://in.tradingview.com/chart/?symbol=NSE:LLOYDSME)<br><sub>🚀SS · ↓CMF13d · 🎯SLING</sub> | ✓ SAFE | Iron ore mining, sponge iron production, power generation | 🟢 BULL_OVERSOLD | 6 | ↓53 | ↑0.964 | ↓19d | — | -14.5% | -73.13/-74.74 | +0.48% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:LLOYDSME
```

### 📈 MID-RANGE — any cross, WT2 > −53, no PPV (21)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF26d</sub> | ✓ SAFE | Coconut oil, hair care, edible oils consumer goods | 📈 BULL_ANY_MID | 40 | 🔄76 | ↑1.015 | ↑25d | — | +22.0% | 43.76/43.38 | +1.55% | 20% |
| [TANLA](https://in.tradingview.com/chart/?symbol=NSE:TANLA)<br><sub>📶W9 · W↑37d · ↑CMF30d</sub> | ✓ SAFE | SMS and voice messaging platform for enterprise communications | 📈 BULL_ANY_MID | 18 | ↓82 | ↓0.992 | ↓2d | — | -1.7% | 2.88/1.54 | -2.35% | 20% |
| [ROTO](https://in.tradingview.com/chart/?symbol=NSE:ROTO)<br><sub>📶W9 · W↑18d · ↓CMF15d</sub> | ✓ SAFE | Progressive cavity pumps for industrial wastewater and sugar processing | 📈 BULL_ANY_MID | 18 | ↑73 | ↓1.007 | ↑2d | — | +2.1% | 20.77/18.69 | -0.21% | 20% |
| [INDRAMEDCO](https://in.tradingview.com/chart/?symbol=NSE:INDRAMEDCO)<br><sub>📶W9 · W↑24d · 🚀SS · ↑CMF21d</sub> | ✓ SAFE | Tertiary care hospital chain, multi-specialty, Delhi metro region | 📈 BULL_ANY_MID | 10 | ↑34 | ↑1.012 | ↑23d | — | +15.6% | 39.65/39.16 | +0.91% | 20% |
| [MANIPALHOS](https://in.tradingview.com/chart/?symbol=NSE:MANIPALHOS)<br><sub>📶W9 · 🚀SS · ↑CMF13d</sub> | ✓ SAFE | Multispecialty hospital network tertiary quaternary healthcare services India | 📈 BULL_ANY_MID | 2 | ↑50 | ↑1.070 | ↑18d | — | +18.0% | 55.58/48.25 | +6.63% | 20% |
| [THOMASCOOK](https://in.tradingview.com/chart/?symbol=NSE:THOMASCOOK)<br><sub>📶W9 · W↑17d · ↑CMF14d</sub> | ✓ SAFE | Travel booking, forex, insurance, leisure tourism services | 📈 BULL_ANY_MID | 0 | ↑80 | ↓1.041 | ↑20d | — | +47.7% | 50.12/50.1 | +0.10% | 20% |
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>📶W9 · W↑17d · 🚀SS · ↑CMF14d</sub> | ✓ SAFE | Direct-to-consumer beauty brands targeting millennial Indian consumers | 📈 BULL_ANY_MID | 0 | ↑92 | ↑1.036 | ↑23d | — | +23.9% | 53.19/51.16 | +1.69% | 20% |
| [ABREL](https://in.tradingview.com/chart/?symbol=NSE:ABREL)<br><sub>📶W9 · W↑18d · ↑CMF15d</sub> | ✓ SAFE | Residential commercial real estate projects urban India | 📈 BULL_ANY_MID | 0 | ↑47 | ↑1.034 | ↑22d | — | +27.4% | 53.27/53.16 | +1.00% | 20% |
| [TATACOMM](https://in.tradingview.com/chart/?symbol=NSE:TATACOMM)<br><sub>W↑24d · ↑CMF16d</sub> | ⚠ CAUTION | Global telecom infrastructure, voice data internet managed services | 📈 BULL_ANY_MID | 59 | 🔄50 | ↑1.008 | ↑1d | — | +1.4% | -3.32/-4.27 | +1.38% | 20% |
| [CCL](https://in.tradingview.com/chart/?symbol=NSE:CCL)<br><sub>🚀SS · ↓CMF7d</sub> | ✓ SAFE | Instant coffee manufacturer, global export, beverage processing | 📈 BULL_ANY_MID | 54 | 🔄35 | ↑1.022 | ↑1d | — | +3.6% | -25.53/-33.17 | +3.63% | 20% |
| [KAYNES](https://in.tradingview.com/chart/?symbol=NSE:KAYNES)<br><sub>🚀SS · ↓CMF12d</sub> | ✓ SAFE | Electronics manufacturing IoT solutions contract manufacturing | 📈 BULL_ANY_MID | 49 | 🔄9 | ↑1.042 | ↑1d | — | +8.7% | -35.1/-39.74 | +8.65% | 20% |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [FERMENTA](https://in.tradingview.com/chart/?symbol=NSE:FERMENTA)<br><sub>🚀SS · ↓CMF2d</sub> | ✓ SAFE | Vitamin D3 and enzyme ingredients for pharma nutrition | 📈 BULL_ANY_MID | 29 | ↑50 | ↑1.014 | ↑1d | — | +1.4% | -28.88/-34.27 | +1.35% | 20% |
| [OLECTRA](https://in.tradingview.com/chart/?symbol=NSE:OLECTRA)<br><sub>W↑18d · 🚀SS · ↓CMF30d</sub> | ✓ SAFE | Electric buses and polymer insulators for power infrastructure | 📈 BULL_ANY_MID | 20 | ↓17 | ↑0.998 | ↓5d | — | +0.9% | -27.43/-27.51 | +0.32% | 20% |
| [MGL](https://in.tradingview.com/chart/?symbol=NSE:MGL)<br><sub>W↑24d · ↓CMF2d</sub> | ✓ SAFE | Natural gas distribution Mumbai Maharashtra households industries | 📈 BULL_ANY_MID | 20 | ↓49 | ↑1.003 | ↓10d | — | -1.1% | -11.77/-11.99 | +0.58% | 20% |
| [BANSALWIRE](https://in.tradingview.com/chart/?symbol=NSE:BANSALWIRE)<br><sub>W↑4d · 🚀SS · ↓CMF19d</sub> | ✓ SAFE | Steel wire manufacturer, stainless specialty, automotive fasteners | 📈 BULL_ANY_MID | 18 | ↓0 | ↑0.994 | ↑7d | — | -0.2% | -31.65/-32.04 | +2.34% | 20% |
| [EPACK](https://in.tradingview.com/chart/?symbol=NSE:EPACK)<br><sub>W↑18d · 🚀SS · ↑CMF28d</sub> | ✓ SAFE | Room air conditioner manufacturer for Indian consumer durables market | 📈 BULL_ANY_MID | 14 | ↓3 | ↑0.983 | ↓11d | — | +0.7% | -47.7/-48.89 | +0.21% | 20% |
| [BLUSPRING](https://in.tradingview.com/chart/?symbol=NSE:BLUSPRING)<br><sub>↓CMF18d</sub> | ✓ SAFE | Infrastructure management, facilities, industrial operations | 📈 BULL_ANY_MID | 13 | ↓96 | ↑0.996 | ↓12d | — | -5.4% | -39.32/-40.03 | +1.44% | 20% 🟦 |
| [V2RETAIL](https://in.tradingview.com/chart/?symbol=NSE:V2RETAIL)<br><sub>↑CMF11d · ⚠️TRAP</sub> | ✓ SAFE | Budget apparel and goods for tier-two and tier-three cities | 📈 BULL_ANY_MID | 10 | ↓3 | ↓0.988 | ↓10d | — | -6.5% | -30.32/-31.36 | -1.29% | 20% |
| [DISAQ](https://in.tradingview.com/chart/?symbol=NSE:DISAQ)<br><sub>🚀SS · ↓CMF5d</sub> | ⚠ CAUTION | Foundry molding machines and sand preparation equipment manufacturer | 📈 BULL_ANY_MID | 7 | ↓50 | ↑0.999 | ↓18d | — | -4.0% | -28.83/-32.67 | +0.22% | 20% |
| [BHARATRAS](https://in.tradingview.com/chart/?symbol=NSE:BHARATRAS)<br><sub>↓CMF30d</sub> | ✓ SAFE | Technical pesticides and agrochemical intermediates for farming | 📈 BULL_ANY_MID | 5 | ↓1 | ↑0.982 | ↓22d | — | -9.5% | -44.49/-44.49 | +0.81% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:MARICO,NSE:TANLA,NSE:ROTO,NSE:INDRAMEDCO,NSE:MANIPALHOS,NSE:THOMASCOOK,NSE:HONASA,NSE:ABREL,NSE:TATACOMM,NSE:CCL,NSE:KAYNES,NSE:MOREPENLAB,NSE:FERMENTA,NSE:OLECTRA,NSE:MGL,NSE:BANSALWIRE,NSE:EPACK,NSE:BLUSPRING,NSE:V2RETAIL,NSE:DISAQ,NSE:BHARATRAS
```

---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
