> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# WaveTrend Bull Cross Scan — 2026-12-10
*Generated 2026-12-10 15:48 IST*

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

**Total bull crosses today: 65** · 36 inside active squeeze

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:FIEMIND,NSE:ARKADE,NSE:HINDOILEXP,NSE:MEDPLUS,NSE:EXIDEIND,NSE:AARTIPHARM,NSE:INDIANB,NSE:CEATLTD,NSE:GVT&D,NSE:SYSTMTXC,NSE:FAZE3Q,NSE:PIDILITIND,NSE:GREENLAM,NSE:BAJAJNIV,NSE:UBL,NSE:IGL,NSE:SHAILY,NSE:AAVAS,NSE:SHRIPISTON,NSE:EIEL,NSE:SUNDARMFIN,NSE:JTEKTINDIA,NSE:KIRLPNU,NSE:IRCON,NSE:GOODLUCK,NSE:SWIGGY,NSE:NITCO,NSE:MUFIN,NSE:MMTC,NSE:CAPACITE,NSE:SOLARA,NSE:GENUSPOWER,NSE:SIGNPOST,NSE:PRUDENT,NSE:BHAGCHEM,NSE:DBCORP,NSE:VOLTAMP,NSE:AADHARHFC,NSE:BLKASHYAP,NSE:LINCOLN,NSE:IFGLEXPOR,NSE:SBIFUNDS,NSE:IEX,NSE:TIIL,NSE:SJS,NSE:NIRLON,NSE:LTFOODS,NSE:INDOSTAR,NSE:AHLUCONT,NSE:MASFIN,NSE:ELECON,NSE:GODREJIND,NSE:RELIGARE,NSE:INDORAMA,NSE:CGPOWER,NSE:DIAMONDYD,NSE:GODIGIT,NSE:ALIVUS,NSE:HDBFS,NSE:MOREPENLAB,NSE:SHREEPUSHK,NSE:ELGIEQUIP,NSE:KINGFA,NSE:NBCC,NSE:TATACAP
```

### 📶 WEEKLY RS GATE — RS ≥ Weekly RS EMA9 (rising) vs NIFTY MIDSML 400 (17)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [FIEMIND](https://in.tradingview.com/chart/?symbol=NSE:FIEMIND)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Automotive lighting, mirrors, plastic parts for two and four wheeler | ⚡ BULL_ANY_PPV | 89 | 🔄52 | ↑1.032 | ↑1d | SQ·PV | +4.0% | 7.5/3.2 | +4.01% | 20% |
| [ARKADE](https://in.tradingview.com/chart/?symbol=NSE:ARKADE)<br><sub>📶W9 · W↑14d · RVOL9x · ↑CMF0d</sub> | ✓ SAFE | Premium residential commercial real estate developer MMR Mumbai | ⚡ BULL_ANY_PPV | 88 | 🔄49 | ↑1.065 | ↑2d | SQ·PV | +9.0% | 26.94/18.96 | +7.73% | 20% |
| [HINDOILEXP](https://in.tradingview.com/chart/?symbol=NSE:HINDOILEXP)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF21d</sub> | ✓ SAFE | Crude oil natural gas exploration production onshore offshore | ⚡ BULL_ANY_PPV | 70 | 🔄89 | ↑1.071 | ↑22d | SQ·PV | +54.1% | 40.75/35.39 | +8.11% | 20% |
| [MEDPLUS](https://in.tradingview.com/chart/?symbol=NSE:MEDPLUS)<br><sub>📶W9 · W↑23d · ↑CMF11d</sub> | ✓ SAFE | Retail pharmacy chain with diagnostics and wellness products | ⚡ BULL_ANY_PPV | 48 | 🔄23 | ↑1.065 | ↑2d | PV | +8.8% | 16.07/-1.67 | +7.52% | 20% |
| [EXIDEIND](https://in.tradingview.com/chart/?symbol=NSE:EXIDEIND)<br><sub>📶W9 · W↑19d · ↑CMF1d</sub> | ✓ SAFE | Lead-acid batteries automotive industrial UPS applications | ⚡ BULL_ANY_PPV | 23 | ↑58 | ↑1.023 | ↑2d | PV | +6.1% | -5.44/-9.33 | +1.67% | 20% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>📶W9 · W↑28d · ★ · ↑CMF1d</sub> | ✓ SAFE | API manufacturer, advanced intermediates, global pharma supply | ⚡ BULL_ANY_PPV | 0 | ↑94 | ↑1.066 | ↑28d | PV | +33.5% | 68.49/67.69 | +5.51% | 20% |
| [INDIANB](https://in.tradingview.com/chart/?symbol=NSE:INDIANB)<br><sub>📶W9 · W↑37d · 🚀SS · ↓CMF5d</sub> | ✓ SAFE | Public sector bank deposits loans retail corporate banking | 📈 BULL_ANY_MID | 99 | 🔄67 | ↑1.003 | ↑1d | SQ | +0.3% | 11.47/10.54 | +0.26% | 20% |
| [CEATLTD](https://in.tradingview.com/chart/?symbol=NSE:CEATLTD)<br><sub>📶W9 · W↑29d · 🚀SS · ↓CMF10d</sub> | ✓ SAFE | Tyre manufacturer for two-wheelers cars trucks buses | 📈 BULL_ANY_MID | 99 | 🔄61 | ↑1.011 | ↑1d | SQ | +1.6% | 13.76/11.3 | +1.61% | 20% |
| [GVT&D](https://in.tradingview.com/chart/?symbol=NSE:GVT&D)<br><sub>📶W9 · W↑22d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Power transformers and switchgear for electrical grid infrastructure | 📈 BULL_ANY_MID | 88 | 🔄65 | ↓1.007 | ↑2d | SQ | +2.0% | 17.91/15.46 | +0.13% | 20% |
| [SYSTMTXC](https://in.tradingview.com/chart/?symbol=NSE:SYSTMTXC)<br><sub>📶W9 · W↑66d · 🚀SS · ↑CMF3d</sub> | ⚠ CAUTION | Investment advisory and wealth management for institutional clients | 📈 BULL_ANY_MID | 63 | ↑62 | ↑1.021 | ↑2d | SQ | +5.0% | 36.57/32.71 | +1.04% | 5% |
| [FAZE3Q](https://in.tradingview.com/chart/?symbol=NSE:FAZE3Q)<br><sub>📶W9 · W↑29d · ↓CMF6d</sub> | ✓ SAFE | Floor coverings and home textiles manufacturer for retail export | 📈 BULL_ANY_MID | 58 | ↑79 | ↑1.032 | ↑2d | SQ | +4.7% | 14.41/8.96 | +1.92% | 20% 🟦 |
| [PIDILITIND](https://in.tradingview.com/chart/?symbol=NSE:PIDILITIND)<br><sub>📶W9 · W↑22d · 🚀SS · ↓CMF8d</sub> | ⚠ CAUTION | Adhesives sealants construction chemicals consumer craftsmen products | 📈 BULL_ANY_MID | 54 | 🔄63 | ↑1.020 | ↑1d | — | +3.4% | 9.27/6.65 | +3.35% | 20% |
| [GREENLAM](https://in.tradingview.com/chart/?symbol=NSE:GREENLAM)<br><sub>📶W9 · W↑19d · ↑CMF16d</sub> | ✓ SAFE | Laminates and veneers for furniture and construction surfaces | 📈 BULL_ANY_MID | 52 | ↑43 | ↓1.010 | ↑8d | SQ | +5.9% | 37.7/36.38 | -1.32% | 20% |
| [BAJAJNIV](https://in.tradingview.com/chart/?symbol=NSE:BAJAJNIV)<br><sub>📶W9 · W↑13d · 🚀SS · ↑CMF15d</sub> | ⚠ CAUTION |  | 📈 BULL_ANY_MID | 44 | 🔄46 | ↑1.010 | ↑16d | — | +7.0% | 41.18/40.0 | +0.84% | 20% |
| [UBL](https://in.tradingview.com/chart/?symbol=NSE:UBL)<br><sub>📶W9 · W↑34d · ↑CMF4d</sub> | ⚠ CAUTION | Beer manufacturer selling to Indian retail and hospitality markets | 📈 BULL_ANY_MID | 37 | 🔄33 | ↑1.022 | ↑18d | — | +9.1% | 47.72/45.95 | +2.26% | 20% |
| [IGL](https://in.tradingview.com/chart/?symbol=NSE:IGL)<br><sub>📶W9 · W↑23d · ↑CMF30d</sub> | ⚠ CAUTION | Natural gas distribution Delhi NCR transport domestic industrial | 📈 BULL_ANY_MID | 22 | ↑39 | ↑1.016 | ↑3d | — | +4.0% | 17.02/12.07 | +1.12% | 20% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>📶W9 · W↑18d · 🚀SS · ↑CMF10d</sub> | ✓ SAFE | Precision injection molded plastic components for automotive OEMs | 📈 BULL_ANY_MID | 9 | ↑84 | ↑1.047 | ↑11d | — | +22.9% | 46.79/44.26 | +3.58% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:FIEMIND,NSE:ARKADE,NSE:HINDOILEXP,NSE:MEDPLUS,NSE:EXIDEIND,NSE:AARTIPHARM,NSE:INDIANB,NSE:CEATLTD,NSE:GVT&D,NSE:SYSTMTXC,NSE:FAZE3Q,NSE:PIDILITIND,NSE:GREENLAM,NSE:BAJAJNIV,NSE:UBL,NSE:IGL,NSE:SHAILY
```

---

### 📶 RS-CONFIRMED — RS strong (↑) or transitioning (🔄) vs NIFTY MIDSML 400 (52)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [FIEMIND](https://in.tradingview.com/chart/?symbol=NSE:FIEMIND)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Automotive lighting, mirrors, plastic parts for two and four wheeler | ⚡ BULL_ANY_PPV | 89 | 🔄52 | ↑1.032 | ↑1d | SQ·PV | +4.0% | 7.5/3.2 | +4.01% | 20% |
| [ARKADE](https://in.tradingview.com/chart/?symbol=NSE:ARKADE)<br><sub>📶W9 · W↑14d · RVOL9x · ↑CMF0d</sub> | ✓ SAFE | Premium residential commercial real estate developer MMR Mumbai | ⚡ BULL_ANY_PPV | 88 | 🔄49 | ↑1.065 | ↑2d | SQ·PV | +9.0% | 26.94/18.96 | +7.73% | 20% |
| [HINDOILEXP](https://in.tradingview.com/chart/?symbol=NSE:HINDOILEXP)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF21d</sub> | ✓ SAFE | Crude oil natural gas exploration production onshore offshore | ⚡ BULL_ANY_PPV | 70 | 🔄89 | ↑1.071 | ↑22d | SQ·PV | +54.1% | 40.75/35.39 | +8.11% | 20% |
| [MEDPLUS](https://in.tradingview.com/chart/?symbol=NSE:MEDPLUS)<br><sub>📶W9 · W↑23d · ↑CMF11d</sub> | ✓ SAFE | Retail pharmacy chain with diagnostics and wellness products | ⚡ BULL_ANY_PPV | 48 | 🔄23 | ↑1.065 | ↑2d | PV | +8.8% | 16.07/-1.67 | +7.52% | 20% |
| [EXIDEIND](https://in.tradingview.com/chart/?symbol=NSE:EXIDEIND)<br><sub>📶W9 · W↑19d · ↑CMF1d</sub> | ✓ SAFE | Lead-acid batteries automotive industrial UPS applications | ⚡ BULL_ANY_PPV | 23 | ↑58 | ↑1.023 | ↑2d | PV | +6.1% | -5.44/-9.33 | +1.67% | 20% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>📶W9 · W↑28d · ★ · ↑CMF1d</sub> | ✓ SAFE | API manufacturer, advanced intermediates, global pharma supply | ⚡ BULL_ANY_PPV | 0 | ↑94 | ↑1.066 | ↑28d | PV | +33.5% | 68.49/67.69 | +5.51% | 20% |
| [INDIANB](https://in.tradingview.com/chart/?symbol=NSE:INDIANB)<br><sub>📶W9 · W↑37d · 🚀SS · ↓CMF5d</sub> | ✓ SAFE | Public sector bank deposits loans retail corporate banking | 📈 BULL_ANY_MID | 99 | 🔄67 | ↑1.003 | ↑1d | SQ | +0.3% | 11.47/10.54 | +0.26% | 20% |
| [CEATLTD](https://in.tradingview.com/chart/?symbol=NSE:CEATLTD)<br><sub>📶W9 · W↑29d · 🚀SS · ↓CMF10d</sub> | ✓ SAFE | Tyre manufacturer for two-wheelers cars trucks buses | 📈 BULL_ANY_MID | 99 | 🔄61 | ↑1.011 | ↑1d | SQ | +1.6% | 13.76/11.3 | +1.61% | 20% |
| [GVT&D](https://in.tradingview.com/chart/?symbol=NSE:GVT&D)<br><sub>📶W9 · W↑22d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Power transformers and switchgear for electrical grid infrastructure | 📈 BULL_ANY_MID | 88 | 🔄65 | ↓1.007 | ↑2d | SQ | +2.0% | 17.91/15.46 | +0.13% | 20% |
| [SYSTMTXC](https://in.tradingview.com/chart/?symbol=NSE:SYSTMTXC)<br><sub>📶W9 · W↑66d · 🚀SS · ↑CMF3d</sub> | ⚠ CAUTION | Investment advisory and wealth management for institutional clients | 📈 BULL_ANY_MID | 63 | ↑62 | ↑1.021 | ↑2d | SQ | +5.0% | 36.57/32.71 | +1.04% | 5% |
| [FAZE3Q](https://in.tradingview.com/chart/?symbol=NSE:FAZE3Q)<br><sub>📶W9 · W↑29d · ↓CMF6d</sub> | ✓ SAFE | Floor coverings and home textiles manufacturer for retail export | 📈 BULL_ANY_MID | 58 | ↑79 | ↑1.032 | ↑2d | SQ | +4.7% | 14.41/8.96 | +1.92% | 20% 🟦 |
| [PIDILITIND](https://in.tradingview.com/chart/?symbol=NSE:PIDILITIND)<br><sub>📶W9 · W↑22d · 🚀SS · ↓CMF8d</sub> | ⚠ CAUTION | Adhesives sealants construction chemicals consumer craftsmen products | 📈 BULL_ANY_MID | 54 | 🔄63 | ↑1.020 | ↑1d | — | +3.4% | 9.27/6.65 | +3.35% | 20% |
| [GREENLAM](https://in.tradingview.com/chart/?symbol=NSE:GREENLAM)<br><sub>📶W9 · W↑19d · ↑CMF16d</sub> | ✓ SAFE | Laminates and veneers for furniture and construction surfaces | 📈 BULL_ANY_MID | 52 | ↑43 | ↓1.010 | ↑8d | SQ | +5.9% | 37.7/36.38 | -1.32% | 20% |
| [BAJAJNIV](https://in.tradingview.com/chart/?symbol=NSE:BAJAJNIV)<br><sub>📶W9 · W↑13d · 🚀SS · ↑CMF15d</sub> | ⚠ CAUTION |  | 📈 BULL_ANY_MID | 44 | 🔄46 | ↑1.010 | ↑16d | — | +7.0% | 41.18/40.0 | +0.84% | 20% |
| [UBL](https://in.tradingview.com/chart/?symbol=NSE:UBL)<br><sub>📶W9 · W↑34d · ↑CMF4d</sub> | ⚠ CAUTION | Beer manufacturer selling to Indian retail and hospitality markets | 📈 BULL_ANY_MID | 37 | 🔄33 | ↑1.022 | ↑18d | — | +9.1% | 47.72/45.95 | +2.26% | 20% |
| [IGL](https://in.tradingview.com/chart/?symbol=NSE:IGL)<br><sub>📶W9 · W↑23d · ↑CMF30d</sub> | ⚠ CAUTION | Natural gas distribution Delhi NCR transport domestic industrial | 📈 BULL_ANY_MID | 22 | ↑39 | ↑1.016 | ↑3d | — | +4.0% | 17.02/12.07 | +1.12% | 20% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>📶W9 · W↑18d · 🚀SS · ↑CMF10d</sub> | ✓ SAFE | Precision injection molded plastic components for automotive OEMs | 📈 BULL_ANY_MID | 9 | ↑84 | ↑1.047 | ↑11d | — | +22.9% | 46.79/44.26 | +3.58% | 20% |
| [AAVAS](https://in.tradingview.com/chart/?symbol=NSE:AAVAS)<br><sub>W↑4d · ↓CMF30d · 🎯SLING</sub> | ✓ SAFE | Housing loans for rural low-income homebuyers | 🔥 BULL_OS_PPV | 89 | 🔄20 | ↑1.034 | ↑1d | SQ·PV | +5.9% | -55.01/-63.02 | +5.93% | 20% |
| [SHRIPISTON](https://in.tradingview.com/chart/?symbol=NSE:SHRIPISTON)<br><sub>🚀SS · ↑CMF7d</sub> | ✓ SAFE | Piston rings, pistons, valves for auto engines | ⚡ BULL_ANY_PPV | 99 | 🔄80 | ↑1.011 | ↑1d | SQ·PV | +3.0% | -30.51/-33.72 | +2.96% | 20% |
| [EIEL](https://in.tradingview.com/chart/?symbol=NSE:EIEL)<br><sub>W↑9d · 🚀SS · ↓CMF30d</sub> | ✓ SAFE | Water wastewater treatment infrastructure government contracts | ⚡ BULL_ANY_PPV | 94 | 🔄37 | ↑1.025 | ↑1d | SQ·PV | +4.6% | -5.08/-12.2 | +4.59% | 20% |
| [SUNDARMFIN](https://in.tradingview.com/chart/?symbol=NSE:SUNDARMFIN)<br><sub>W↑23d · ↓CMF5d</sub> | ⚠ CAUTION | Vehicle and equipment financing for retail customers | ⚡ BULL_ANY_PPV | 94 | 🔄33 | ↑1.024 | ↑1d | SQ·PV | +4.4% | -23.95/-28.44 | +4.37% | 20% |
| [JTEKTINDIA](https://in.tradingview.com/chart/?symbol=NSE:JTEKTINDIA)<br><sub>W↑29d · 🚀SS · ↓CMF2d</sub> | ⚠ CAUTION | Steering systems and driveline components for Indian vehicles | ⚡ BULL_ANY_PPV | 80 | 🔄37 | ↑1.004 | ↓29d | SQ·PV | +8.0% | -16.97/-19.5 | +1.37% | 20% |
| [KIRLPNU](https://in.tradingview.com/chart/?symbol=NSE:KIRLPNU)<br><sub>W↑23d · RVOL15x · ↓CMF3d</sub> | ⚠ CAUTION | Air compressors and compression equipment for industrial applications | ⚡ BULL_ANY_PPV | 79 | 🔄4 | ↑1.034 | ↑11d | SQ·PV | +9.6% | 35.09/31.31 | +5.16% | 20% |
| [GOODLUCK](https://in.tradingview.com/chart/?symbol=NSE:GOODLUCK)<br><sub>↓CMF6d</sub> | ✓ SAFE | Steel pipes forgings export oriented engineering manufacturer | ⚡ BULL_ANY_PPV | 59 | 🔄3 | ↑1.006 | ↑1d | PV | +2.3% | -40.64/-42.29 | +2.31% | 20% |
| [SWIGGY](https://in.tradingview.com/chart/?symbol=NSE:SWIGGY)<br><sub>W↑9d · 🚀SS · ↑CMF0d</sub> | ✓ SAFE | Food delivery, quick commerce, hyperlocal logistics platform | ⚡ BULL_ANY_PPV | 58 | ↑2 | ↑1.057 | ↑2d | SQ·PV | +10.8% | -14.37/-24.29 | +6.05% | 20% |
| [NITCO](https://in.tradingview.com/chart/?symbol=NSE:NITCO)<br><sub>RVOL192x · ↑CMF0d</sub> | ✓ SAFE | Ceramic tiles, marble, mosaic manufacturing for residential commercial construction | ⚡ BULL_ANY_PPV | 54 | 🔄35 | ↑1.023 | ↑1d | PV | +6.9% | -39.24/-42.46 | +6.91% | 20% |
| [MUFIN](https://in.tradingview.com/chart/?symbol=NSE:MUFIN)<br><sub>RVOL13x · ↑CMF0d</sub> | ✓ SAFE | EV financing NBFC for clean mobility ecosystem | ⚡ BULL_ANY_PPV | 54 | 🔄69 | ↑1.020 | ↑1d | PV | +5.2% | -46.51/-50.94 | +5.20% | 20% |
| [MMTC](https://in.tradingview.com/chart/?symbol=NSE:MMTC)<br><sub>W↑4d · 🚀SS · ↓CMF30d</sub> | ✓ SAFE | Government minerals and metals trading corporation | ⚡ BULL_ANY_PPV | 54 | 🔄25 | ↑1.026 | ↑1d | PV | +3.8% | -10.47/-21.73 | +3.80% | 20% |
| [CAPACITE](https://in.tradingview.com/chart/?symbol=NSE:CAPACITE)<br><sub>W↑23d · ↓CMF2d</sub> | ✓ SAFE | EPC contractor building high-rise residential commercial projects | ⚡ BULL_ANY_PPV | 54 | 🔄9 | ↑1.015 | ↑1d | PV | +2.6% | 2.26/-2.79 | +2.63% | 20% |
| [SOLARA](https://in.tradingview.com/chart/?symbol=NSE:SOLARA)<br><sub>🚀SS · ↓CMF30d</sub> | ✓ SAFE | Specialized API manufacturer, contract pharma research services, global markets | ⚡ BULL_ANY_PPV | 54 | 🔄69 | ↑1.027 | ↑1d | PV | +3.2% | -12.8/-20.75 | +3.23% | 20% |
| [GENUSPOWER](https://in.tradingview.com/chart/?symbol=NSE:GENUSPOWER)<br><sub>🚀SS·15x · ↓CMF8d · DEL80%(T-1)</sub> | ✓ SAFE | Smart metering infrastructure solutions for utilities and distribution companies | ⚡ BULL_ANY_PPV | 40 | 🔄15 | ↑1.003 | ↓27d | PV | -6.7% | -45.68/-48.7 | +4.81% | 20% |
| [SIGNPOST](https://in.tradingview.com/chart/?symbol=NSE:SIGNPOST)<br><sub>🚀SS · ↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Digital advertising displays buses metro transit infrastructure | 🟢 BULL_OVERSOLD | 84 | 🔄16 | ↑1.001 | ↓16d | SQ | -3.5% | -56.02/-60.29 | +2.16% | 20% |
| [BHAGCHEM](https://in.tradingview.com/chart/?symbol=NSE:BHAGCHEM)<br><sub>↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Insecticides fungicides herbicides intermediates agrochemical manufacturer | 🟡 BULL_OS_L2 | 99 | 🔄5 | ↑1.011 | ↑1d | SQ | +4.1% | -57.32/-58.75 | +4.08% | 20% |
| [VOLTAMP](https://in.tradingview.com/chart/?symbol=NSE:VOLTAMP)<br><sub>↓CMF13d</sub> | ⚠ CAUTION | Oil and dry-type power transformers for utilities infrastructure | 📈 BULL_ANY_MID | 99 | 🔄55 | ↑1.010 | ↑1d | SQ | +1.1% | -33.9/-38.6 | +1.07% | 20% |
| [AADHARHFC](https://in.tradingview.com/chart/?symbol=NSE:AADHARHFC)<br><sub>↑CMF0d</sub> | ⚠ CAUTION | Low-income housing loans, affordable home segment | 📈 BULL_ANY_MID | 99 | 🔄31 | ↑1.005 | ↑1d | SQ | +1.2% | -26.38/-28.84 | +1.21% | 20% |
| [BLKASHYAP](https://in.tradingview.com/chart/?symbol=NSE:BLKASHYAP)<br><sub>↑CMF15d</sub> | ✓ SAFE | High-rise building construction EPC residential commercial institutional | 📈 BULL_ANY_MID | 99 | 🔄57 | ↑1.005 | ↑1d | SQ | +1.1% | -27.9/-31.03 | +1.12% | 20% |
| [LINCOLN](https://in.tradingview.com/chart/?symbol=NSE:LINCOLN)<br><sub>W↑4d · 🚀SS · ↓CMF4d</sub> | ⚠ CAUTION | Pharmaceutical manufacturing and marketing therapeutic molecules globally | 📈 BULL_ANY_MID | 99 | 🔄22 | ↑1.008 | ↑1d | SQ | +1.5% | -23.41/-24.71 | +1.52% | 20% |
| [IFGLEXPOR](https://in.tradingview.com/chart/?symbol=NSE:IFGLEXPOR)<br><sub>W↑19d · 🚀SS · ↓CMF30d</sub> | ⚠ CAUTION | Refractory bricks and flow control systems for steel mills | 📈 BULL_ANY_MID | 99 | 🔄36 | ↑1.008 | ↑1d | SQ | +1.7% | 5.67/5.32 | +1.68% | 20% |
| [SBIFUNDS](https://in.tradingview.com/chart/?symbol=NSE:SBIFUNDS)<br><sub>↑CMF28d</sub> | ⚠ CAUTION | Mutual funds, passive assets, wealth management platform | 📈 BULL_ANY_MID | 98 | 🔄50 | ↑1.003 | ↑2d | SQ | +1.1% | 1.54/1.4 | +0.10% | 20% |
| [IEX](https://in.tradingview.com/chart/?symbol=NSE:IEX)<br><sub>W↑29d · ↓CMF15d</sub> | ✓ SAFE | Electricity trading platform, renewable energy certificates | 📈 BULL_ANY_MID | 93 | 🔄32 | ↑1.019 | ↑2d | SQ | +3.8% | -9.82/-15.96 | +1.78% | 20% |
| [TIIL](https://in.tradingview.com/chart/?symbol=NSE:TIIL)<br><sub>↓CMF13d</sub> | ✓ SAFE | Drum closures, scaffolding systems, textiles manufacturing and engineering | 📈 BULL_ANY_MID | 93 | 🔄67 | ↑1.020 | ↑2d | SQ | +3.1% | -8.87/-14.43 | +2.05% | 20% |
| [SJS](https://in.tradingview.com/chart/?symbol=NSE:SJS)<br><sub>↓CMF24d</sub> | ✓ SAFE | Decorative graphics films manufacturing for automotive appliances | 📈 BULL_ANY_MID | 88 | 🔄64 | ↓1.006 | ↑2d | SQ | +1.9% | -0.75/-5.51 | +0.11% | 20% |
| [LTFOODS](https://in.tradingview.com/chart/?symbol=NSE:LTFOODS)<br><sub>↓CMF15d</sub> | ✓ SAFE | Rice and rice-based foods global FMCG player | 📈 BULL_ANY_MID | 59 | 🔄51 | ↑1.010 | ↑1d | — | +1.5% | -24.2/-27.79 | +1.54% | 20% |
| [INDOSTAR](https://in.tradingview.com/chart/?symbol=NSE:INDOSTAR)<br><sub>🚀SS · ↓CMF3d</sub> | ✓ SAFE | Commercial vehicle finance NBFC for underserved markets | 📈 BULL_ANY_MID | 59 | 🔄8 | ↑1.003 | ↑1d | — | +1.5% | -5.71/-7.94 | +1.51% | 20% |
| [AHLUCONT](https://in.tradingview.com/chart/?symbol=NSE:AHLUCONT)<br><sub>W↑39d · ↓CMF25d</sub> | ✓ SAFE | Construction contractor for infrastructure and building projects | 📈 BULL_ANY_MID | 59 | 🔄4 | ↑1.005 | ↑1d | — | +1.0% | -30.66/-33.47 | +0.98% | 20% |
| [MASFIN](https://in.tradingview.com/chart/?symbol=NSE:MASFIN)<br><sub>W↑4d · 🚀SS · ↓CMF30d</sub> | ⚠ CAUTION | NBFC retail financing MSMEs home two-wheeler used car loans | 📈 BULL_ANY_MID | 59 | 🔄23 | ↑1.014 | ↑1d | — | +3.0% | -43.46/-49.94 | +2.99% | 20% |
| [GODREJIND](https://in.tradingview.com/chart/?symbol=NSE:GODREJIND)<br><sub>W↑23d · ↓CMF0d</sub> | ✓ SAFE | Oleochemicals, real estate, agriculture, chemicals manufacturer | 📈 BULL_ANY_MID | 58 | ↑55 | ↓1.005 | ↑2d | SQ | +3.2% | 3.65/-1.1 | -1.12% | 20% |
| [INDORAMA](https://in.tradingview.com/chart/?symbol=NSE:INDORAMA)<br><sub>🚀SS · ↓CMF30d</sub> | ✓ SAFE | Polyester yarn fiber manufacturer for textiles apparel | 📈 BULL_ANY_MID | 58 | 🔄92 | ↑1.008 | ↑2d | — | +3.6% | -3.94/-5.1 | +0.92% | 5% 🟥 |
| [HDBFS](https://in.tradingview.com/chart/?symbol=NSE:HDBFS)<br><sub>🚀SS · ↓CMF4d</sub> | ⚠ CAUTION | Auto loans, two-wheeler finance, used vehicle lending | 📈 BULL_ANY_MID | 40 | 🔄8 | ↑1.003 | ↓26d | — | +3.5% | -36.93/-37.24 | +2.38% | 20% |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [SHREEPUSHK](https://in.tradingview.com/chart/?symbol=NSE:SHREEPUSHK)<br><sub>🚀SS · ↓CMF11d</sub> | ✓ SAFE | Phosphatic fertilizers, chemicals, agricultural sector integration | 📈 BULL_ANY_MID | 35 | 🔄77 | ↑0.997 | ↓33d | — | -3.4% | -51.41/-51.98 | +3.63% | 20% |
| [ELGIEQUIP](https://in.tradingview.com/chart/?symbol=NSE:ELGIEQUIP)<br><sub>W↑4d · ↑CMF24d</sub> | ⚠ CAUTION | Air compressors and automotive garage equipment manufacturer | 📈 BULL_ANY_MID | 23 | ↑55 | ↑1.018 | ↑2d | — | +3.2% | 20.17/13.06 | +1.27% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:FIEMIND,NSE:ARKADE,NSE:HINDOILEXP,NSE:MEDPLUS,NSE:EXIDEIND,NSE:AARTIPHARM,NSE:INDIANB,NSE:CEATLTD,NSE:GVT&D,NSE:SYSTMTXC,NSE:FAZE3Q,NSE:PIDILITIND,NSE:GREENLAM,NSE:BAJAJNIV,NSE:UBL,NSE:IGL,NSE:SHAILY,NSE:AAVAS,NSE:SHRIPISTON,NSE:EIEL,NSE:SUNDARMFIN,NSE:JTEKTINDIA,NSE:KIRLPNU,NSE:GOODLUCK,NSE:SWIGGY,NSE:NITCO,NSE:MUFIN,NSE:MMTC,NSE:CAPACITE,NSE:SOLARA,NSE:GENUSPOWER,NSE:SIGNPOST,NSE:BHAGCHEM,NSE:VOLTAMP,NSE:AADHARHFC,NSE:BLKASHYAP,NSE:LINCOLN,NSE:IFGLEXPOR,NSE:SBIFUNDS,NSE:IEX,NSE:TIIL,NSE:SJS,NSE:LTFOODS,NSE:INDOSTAR,NSE:AHLUCONT,NSE:MASFIN,NSE:GODREJIND,NSE:INDORAMA,NSE:HDBFS,NSE:MOREPENLAB,NSE:SHREEPUSHK,NSE:ELGIEQUIP
```

---

### 🎯 SQUEEZE BREAKOUT — WT cross inside active BB-KC squeeze (36)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [FIEMIND](https://in.tradingview.com/chart/?symbol=NSE:FIEMIND)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Automotive lighting, mirrors, plastic parts for two and four wheeler | ⚡ BULL_ANY_PPV | 89 | 🔄52 | ↑1.032 | ↑1d | SQ·PV | +4.0% | 7.5/3.2 | +4.01% | 20% |
| [ARKADE](https://in.tradingview.com/chart/?symbol=NSE:ARKADE)<br><sub>📶W9 · W↑14d · RVOL9x · ↑CMF0d</sub> | ✓ SAFE | Premium residential commercial real estate developer MMR Mumbai | ⚡ BULL_ANY_PPV | 88 | 🔄49 | ↑1.065 | ↑2d | SQ·PV | +9.0% | 26.94/18.96 | +7.73% | 20% |
| [HINDOILEXP](https://in.tradingview.com/chart/?symbol=NSE:HINDOILEXP)<br><sub>📶W9 · W↑23d · 🚀SS · ↑CMF21d</sub> | ✓ SAFE | Crude oil natural gas exploration production onshore offshore | ⚡ BULL_ANY_PPV | 70 | 🔄89 | ↑1.071 | ↑22d | SQ·PV | +54.1% | 40.75/35.39 | +8.11% | 20% |
| [INDIANB](https://in.tradingview.com/chart/?symbol=NSE:INDIANB)<br><sub>📶W9 · W↑37d · 🚀SS · ↓CMF5d</sub> | ✓ SAFE | Public sector bank deposits loans retail corporate banking | 📈 BULL_ANY_MID | 99 | 🔄67 | ↑1.003 | ↑1d | SQ | +0.3% | 11.47/10.54 | +0.26% | 20% |
| [CEATLTD](https://in.tradingview.com/chart/?symbol=NSE:CEATLTD)<br><sub>📶W9 · W↑29d · 🚀SS · ↓CMF10d</sub> | ✓ SAFE | Tyre manufacturer for two-wheelers cars trucks buses | 📈 BULL_ANY_MID | 99 | 🔄61 | ↑1.011 | ↑1d | SQ | +1.6% | 13.76/11.3 | +1.61% | 20% |
| [GVT&D](https://in.tradingview.com/chart/?symbol=NSE:GVT&D)<br><sub>📶W9 · W↑22d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Power transformers and switchgear for electrical grid infrastructure | 📈 BULL_ANY_MID | 88 | 🔄65 | ↓1.007 | ↑2d | SQ | +2.0% | 17.91/15.46 | +0.13% | 20% |
| [SYSTMTXC](https://in.tradingview.com/chart/?symbol=NSE:SYSTMTXC)<br><sub>📶W9 · W↑66d · 🚀SS · ↑CMF3d</sub> | ⚠ CAUTION | Investment advisory and wealth management for institutional clients | 📈 BULL_ANY_MID | 63 | ↑62 | ↑1.021 | ↑2d | SQ | +5.0% | 36.57/32.71 | +1.04% | 5% |
| [FAZE3Q](https://in.tradingview.com/chart/?symbol=NSE:FAZE3Q)<br><sub>📶W9 · W↑29d · ↓CMF6d</sub> | ✓ SAFE | Floor coverings and home textiles manufacturer for retail export | 📈 BULL_ANY_MID | 58 | ↑79 | ↑1.032 | ↑2d | SQ | +4.7% | 14.41/8.96 | +1.92% | 20% 🟦 |
| [GREENLAM](https://in.tradingview.com/chart/?symbol=NSE:GREENLAM)<br><sub>📶W9 · W↑19d · ↑CMF16d</sub> | ✓ SAFE | Laminates and veneers for furniture and construction surfaces | 📈 BULL_ANY_MID | 52 | ↑43 | ↓1.010 | ↑8d | SQ | +5.9% | 37.7/36.38 | -1.32% | 20% |
| [AAVAS](https://in.tradingview.com/chart/?symbol=NSE:AAVAS)<br><sub>W↑4d · ↓CMF30d · 🎯SLING</sub> | ✓ SAFE | Housing loans for rural low-income homebuyers | 🔥 BULL_OS_PPV | 89 | 🔄20 | ↑1.034 | ↑1d | SQ·PV | +5.9% | -55.01/-63.02 | +5.93% | 20% |
| [SHRIPISTON](https://in.tradingview.com/chart/?symbol=NSE:SHRIPISTON)<br><sub>🚀SS · ↑CMF7d</sub> | ✓ SAFE | Piston rings, pistons, valves for auto engines | ⚡ BULL_ANY_PPV | 99 | 🔄80 | ↑1.011 | ↑1d | SQ·PV | +3.0% | -30.51/-33.72 | +2.96% | 20% |
| [EIEL](https://in.tradingview.com/chart/?symbol=NSE:EIEL)<br><sub>W↑9d · 🚀SS · ↓CMF30d</sub> | ✓ SAFE | Water wastewater treatment infrastructure government contracts | ⚡ BULL_ANY_PPV | 94 | 🔄37 | ↑1.025 | ↑1d | SQ·PV | +4.6% | -5.08/-12.2 | +4.59% | 20% |
| [SUNDARMFIN](https://in.tradingview.com/chart/?symbol=NSE:SUNDARMFIN)<br><sub>W↑23d · ↓CMF5d</sub> | ⚠ CAUTION | Vehicle and equipment financing for retail customers | ⚡ BULL_ANY_PPV | 94 | 🔄33 | ↑1.024 | ↑1d | SQ·PV | +4.4% | -23.95/-28.44 | +4.37% | 20% |
| [JTEKTINDIA](https://in.tradingview.com/chart/?symbol=NSE:JTEKTINDIA)<br><sub>W↑29d · 🚀SS · ↓CMF2d</sub> | ⚠ CAUTION | Steering systems and driveline components for Indian vehicles | ⚡ BULL_ANY_PPV | 80 | 🔄37 | ↑1.004 | ↓29d | SQ·PV | +8.0% | -16.97/-19.5 | +1.37% | 20% |
| [KIRLPNU](https://in.tradingview.com/chart/?symbol=NSE:KIRLPNU)<br><sub>W↑23d · RVOL15x · ↓CMF3d</sub> | ⚠ CAUTION | Air compressors and compression equipment for industrial applications | ⚡ BULL_ANY_PPV | 79 | 🔄4 | ↑1.034 | ↑11d | SQ·PV | +9.6% | 35.09/31.31 | +5.16% | 20% |
| [IRCON](https://in.tradingview.com/chart/?symbol=NSE:IRCON)<br><sub>W↑29d · ↓CMF30d</sub> | ✓ SAFE | Railway infrastructure construction, PSU contractor | ⚡ BULL_ANY_PPV | 59 | ↓16 | ↑0.999 | ↓6d | SQ·PV | +0.4% | -3.57/-5.08 | +0.12% | 20% |
| [SWIGGY](https://in.tradingview.com/chart/?symbol=NSE:SWIGGY)<br><sub>W↑9d · 🚀SS · ↑CMF0d</sub> | ✓ SAFE | Food delivery, quick commerce, hyperlocal logistics platform | ⚡ BULL_ANY_PPV | 58 | ↑2 | ↑1.057 | ↑2d | SQ·PV | +10.8% | -14.37/-24.29 | +6.05% | 20% |
| [SIGNPOST](https://in.tradingview.com/chart/?symbol=NSE:SIGNPOST)<br><sub>🚀SS · ↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Digital advertising displays buses metro transit infrastructure | 🟢 BULL_OVERSOLD | 84 | 🔄16 | ↑1.001 | ↓16d | SQ | -3.5% | -56.02/-60.29 | +2.16% | 20% |
| [BHAGCHEM](https://in.tradingview.com/chart/?symbol=NSE:BHAGCHEM)<br><sub>↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Insecticides fungicides herbicides intermediates agrochemical manufacturer | 🟡 BULL_OS_L2 | 99 | 🔄5 | ↑1.011 | ↑1d | SQ | +4.1% | -57.32/-58.75 | +4.08% | 20% |
| [VOLTAMP](https://in.tradingview.com/chart/?symbol=NSE:VOLTAMP)<br><sub>↓CMF13d</sub> | ⚠ CAUTION | Oil and dry-type power transformers for utilities infrastructure | 📈 BULL_ANY_MID | 99 | 🔄55 | ↑1.010 | ↑1d | SQ | +1.1% | -33.9/-38.6 | +1.07% | 20% |
| [AADHARHFC](https://in.tradingview.com/chart/?symbol=NSE:AADHARHFC)<br><sub>↑CMF0d</sub> | ⚠ CAUTION | Low-income housing loans, affordable home segment | 📈 BULL_ANY_MID | 99 | 🔄31 | ↑1.005 | ↑1d | SQ | +1.2% | -26.38/-28.84 | +1.21% | 20% |
| [BLKASHYAP](https://in.tradingview.com/chart/?symbol=NSE:BLKASHYAP)<br><sub>↑CMF15d</sub> | ✓ SAFE | High-rise building construction EPC residential commercial institutional | 📈 BULL_ANY_MID | 99 | 🔄57 | ↑1.005 | ↑1d | SQ | +1.1% | -27.9/-31.03 | +1.12% | 20% |
| [LINCOLN](https://in.tradingview.com/chart/?symbol=NSE:LINCOLN)<br><sub>W↑4d · 🚀SS · ↓CMF4d</sub> | ⚠ CAUTION | Pharmaceutical manufacturing and marketing therapeutic molecules globally | 📈 BULL_ANY_MID | 99 | 🔄22 | ↑1.008 | ↑1d | SQ | +1.5% | -23.41/-24.71 | +1.52% | 20% |
| [IFGLEXPOR](https://in.tradingview.com/chart/?symbol=NSE:IFGLEXPOR)<br><sub>W↑19d · 🚀SS · ↓CMF30d</sub> | ⚠ CAUTION | Refractory bricks and flow control systems for steel mills | 📈 BULL_ANY_MID | 99 | 🔄36 | ↑1.008 | ↑1d | SQ | +1.7% | 5.67/5.32 | +1.68% | 20% |
| [SBIFUNDS](https://in.tradingview.com/chart/?symbol=NSE:SBIFUNDS)<br><sub>↑CMF28d</sub> | ⚠ CAUTION | Mutual funds, passive assets, wealth management platform | 📈 BULL_ANY_MID | 98 | 🔄50 | ↑1.003 | ↑2d | SQ | +1.1% | 1.54/1.4 | +0.10% | 20% |
| [IEX](https://in.tradingview.com/chart/?symbol=NSE:IEX)<br><sub>W↑29d · ↓CMF15d</sub> | ✓ SAFE | Electricity trading platform, renewable energy certificates | 📈 BULL_ANY_MID | 93 | 🔄32 | ↑1.019 | ↑2d | SQ | +3.8% | -9.82/-15.96 | +1.78% | 20% |
| [TIIL](https://in.tradingview.com/chart/?symbol=NSE:TIIL)<br><sub>↓CMF13d</sub> | ✓ SAFE | Drum closures, scaffolding systems, textiles manufacturing and engineering | 📈 BULL_ANY_MID | 93 | 🔄67 | ↑1.020 | ↑2d | SQ | +3.1% | -8.87/-14.43 | +2.05% | 20% |
| [SJS](https://in.tradingview.com/chart/?symbol=NSE:SJS)<br><sub>↓CMF24d</sub> | ✓ SAFE | Decorative graphics films manufacturing for automotive appliances | 📈 BULL_ANY_MID | 88 | 🔄64 | ↓1.006 | ↑2d | SQ | +1.9% | -0.75/-5.51 | +0.11% | 20% |
| [NIRLON](https://in.tradingview.com/chart/?symbol=NSE:NIRLON)<br><sub>↓CMF4d</sub> | ⚠ CAUTION | Commercial IT Park developer Mumbai Goregaon | 📈 BULL_ANY_MID | 62 | ↓50 | ↑1.000 | ↓3d | SQ | -0.0% | 23.45/22.61 | +0.00% | 20% |
| [ELECON](https://in.tradingview.com/chart/?symbol=NSE:ELECON)<br><sub>W↑23d · RVOL11x · ↓CMF0d · ⚠️TRAP</sub> | ✓ SAFE | Industrial gears, material handling systems, power transmission equipment manufacturer | 📈 BULL_ANY_MID | 58 | ↓48 | ↓0.993 | ↓2d | SQ | +0.3% | 11.64/6.73 | -1.61% | 20% |
| [GODREJIND](https://in.tradingview.com/chart/?symbol=NSE:GODREJIND)<br><sub>W↑23d · ↓CMF0d</sub> | ✓ SAFE | Oleochemicals, real estate, agriculture, chemicals manufacturer | 📈 BULL_ANY_MID | 58 | ↑55 | ↓1.005 | ↑2d | SQ | +3.2% | 3.65/-1.1 | -1.12% | 20% |
| [RELIGARE](https://in.tradingview.com/chart/?symbol=NSE:RELIGARE)<br><sub>↓CMF5d · ⚠️TRAP</sub> | ✓ SAFE | Diversified financials: insurance, broking, SME lending | 📈 BULL_ANY_MID | 58 | ↓38 | ↓0.993 | ↓2d | SQ | +2.1% | -27.57/-29.07 | -1.90% | 20% |
| [CGPOWER](https://in.tradingview.com/chart/?symbol=NSE:CGPOWER)<br><sub>W↑4d · ↓CMF0d</sub> | ✓ SAFE | Electrical transformers switchgear distribution equipment utilities industries | 📈 BULL_ANY_MID | 57 | ↓49 | ↓0.995 | ↓3d | SQ | -0.1% | 1.98/-0.89 | -0.51% | 20% |
| [DIAMONDYD](https://in.tradingview.com/chart/?symbol=NSE:DIAMONDYD)<br><sub>↑CMF1d · ⚠️TRAP</sub> | ⚠ CAUTION | Potato chips, namkeen, extruded snacks manufacturer for retail consumers | 📈 BULL_ANY_MID | 57 | ↓40 | ↓0.994 | ↓3d | SQ | -0.3% | -11.53/-11.64 | -1.34% | 20% |
| [GODIGIT](https://in.tradingview.com/chart/?symbol=NSE:GODIGIT)<br><sub>↓CMF21d</sub> | ⚠ CAUTION | Digital-first non-life insurance, motor and health products | 📈 BULL_ANY_MID | 49 | ↓16 | ↓0.997 | ↓11d | SQ | -1.0% | -33.9/-35.72 | -0.64% | 20% |
| [ALIVUS](https://in.tradingview.com/chart/?symbol=NSE:ALIVUS)<br><sub>↓CMF21d</sub> | ✓ SAFE | Specialty APIs for chronic disease therapies, global pharma | 📈 BULL_ANY_MID | 45 | ↓84 | ↑0.999 | ↓32d | SQ | +11.6% | -37.05/-39.01 | +0.64% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:FIEMIND,NSE:ARKADE,NSE:HINDOILEXP,NSE:INDIANB,NSE:CEATLTD,NSE:GVT&D,NSE:SYSTMTXC,NSE:FAZE3Q,NSE:GREENLAM,NSE:AAVAS,NSE:SHRIPISTON,NSE:EIEL,NSE:SUNDARMFIN,NSE:JTEKTINDIA,NSE:KIRLPNU,NSE:IRCON,NSE:SWIGGY,NSE:SIGNPOST,NSE:BHAGCHEM,NSE:VOLTAMP,NSE:AADHARHFC,NSE:BLKASHYAP,NSE:LINCOLN,NSE:IFGLEXPOR,NSE:SBIFUNDS,NSE:IEX,NSE:TIIL,NSE:SJS,NSE:NIRLON,NSE:ELECON,NSE:GODREJIND,NSE:RELIGARE,NSE:CGPOWER,NSE:DIAMONDYD,NSE:GODIGIT,NSE:ALIVUS
```

---

### 🔥 MAJOR — PPV confirmed (10)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [MEDPLUS](https://in.tradingview.com/chart/?symbol=NSE:MEDPLUS)<br><sub>📶W9 · W↑23d · ↑CMF11d</sub> | ✓ SAFE | Retail pharmacy chain with diagnostics and wellness products | ⚡ BULL_ANY_PPV | 48 | 🔄23 | ↑1.065 | ↑2d | PV | +8.8% | 16.07/-1.67 | +7.52% | 20% |
| [EXIDEIND](https://in.tradingview.com/chart/?symbol=NSE:EXIDEIND)<br><sub>📶W9 · W↑19d · ↑CMF1d</sub> | ✓ SAFE | Lead-acid batteries automotive industrial UPS applications | ⚡ BULL_ANY_PPV | 23 | ↑58 | ↑1.023 | ↑2d | PV | +6.1% | -5.44/-9.33 | +1.67% | 20% |
| [AARTIPHARM](https://in.tradingview.com/chart/?symbol=NSE:AARTIPHARM)<br><sub>📶W9 · W↑28d · ★ · ↑CMF1d</sub> | ✓ SAFE | API manufacturer, advanced intermediates, global pharma supply | ⚡ BULL_ANY_PPV | 0 | ↑94 | ↑1.066 | ↑28d | PV | +33.5% | 68.49/67.69 | +5.51% | 20% |
| [GOODLUCK](https://in.tradingview.com/chart/?symbol=NSE:GOODLUCK)<br><sub>↓CMF6d</sub> | ✓ SAFE | Steel pipes forgings export oriented engineering manufacturer | ⚡ BULL_ANY_PPV | 59 | 🔄3 | ↑1.006 | ↑1d | PV | +2.3% | -40.64/-42.29 | +2.31% | 20% |
| [NITCO](https://in.tradingview.com/chart/?symbol=NSE:NITCO)<br><sub>RVOL192x · ↑CMF0d</sub> | ✓ SAFE | Ceramic tiles, marble, mosaic manufacturing for residential commercial construction | ⚡ BULL_ANY_PPV | 54 | 🔄35 | ↑1.023 | ↑1d | PV | +6.9% | -39.24/-42.46 | +6.91% | 20% |
| [MUFIN](https://in.tradingview.com/chart/?symbol=NSE:MUFIN)<br><sub>RVOL13x · ↑CMF0d</sub> | ✓ SAFE | EV financing NBFC for clean mobility ecosystem | ⚡ BULL_ANY_PPV | 54 | 🔄69 | ↑1.020 | ↑1d | PV | +5.2% | -46.51/-50.94 | +5.20% | 20% |
| [MMTC](https://in.tradingview.com/chart/?symbol=NSE:MMTC)<br><sub>W↑4d · 🚀SS · ↓CMF30d</sub> | ✓ SAFE | Government minerals and metals trading corporation | ⚡ BULL_ANY_PPV | 54 | 🔄25 | ↑1.026 | ↑1d | PV | +3.8% | -10.47/-21.73 | +3.80% | 20% |
| [CAPACITE](https://in.tradingview.com/chart/?symbol=NSE:CAPACITE)<br><sub>W↑23d · ↓CMF2d</sub> | ✓ SAFE | EPC contractor building high-rise residential commercial projects | ⚡ BULL_ANY_PPV | 54 | 🔄9 | ↑1.015 | ↑1d | PV | +2.6% | 2.26/-2.79 | +2.63% | 20% |
| [SOLARA](https://in.tradingview.com/chart/?symbol=NSE:SOLARA)<br><sub>🚀SS · ↓CMF30d</sub> | ✓ SAFE | Specialized API manufacturer, contract pharma research services, global markets | ⚡ BULL_ANY_PPV | 54 | 🔄69 | ↑1.027 | ↑1d | PV | +3.2% | -12.8/-20.75 | +3.23% | 20% |
| [GENUSPOWER](https://in.tradingview.com/chart/?symbol=NSE:GENUSPOWER)<br><sub>🚀SS·15x · ↓CMF8d · DEL80%(T-1)</sub> | ✓ SAFE | Smart metering infrastructure solutions for utilities and distribution companies | ⚡ BULL_ANY_PPV | 40 | 🔄15 | ↑1.003 | ↓27d | PV | -6.7% | -45.68/-48.7 | +4.81% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:MEDPLUS,NSE:EXIDEIND,NSE:AARTIPHARM,NSE:GOODLUCK,NSE:NITCO,NSE:MUFIN,NSE:MMTC,NSE:CAPACITE,NSE:SOLARA,NSE:GENUSPOWER
```

### 🟢 OVERSOLD — reversal from −53/−60 (2)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [PRUDENT](https://in.tradingview.com/chart/?symbol=NSE:PRUDENT)<br><sub>↓CMF13d · 🎯SLING</sub> | ⚠ CAUTION | Retail wealth management, mutual funds, insurance distribution platform | 🟢 BULL_OVERSOLD | 14 | ↓49 | ↑0.995 | ↓11d | — | -3.5% | -59.79/-61.8 | +0.59% | 20% |
| [DBCORP](https://in.tradingview.com/chart/?symbol=NSE:DBCORP)<br><sub>W↑23d · 🚀SS · ↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Hindi newspaper publishing, radio, digital platforms | 🟡 BULL_OS_L2 | 15 | ↓3 | ↑0.995 | ↓10d | — | -2.3% | -58.84/-59.09 | +1.42% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:PRUDENT,NSE:DBCORP
```

### 📈 MID-RANGE — any cross, WT2 > −53, no PPV (17)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [PIDILITIND](https://in.tradingview.com/chart/?symbol=NSE:PIDILITIND)<br><sub>📶W9 · W↑22d · 🚀SS · ↓CMF8d</sub> | ⚠ CAUTION | Adhesives sealants construction chemicals consumer craftsmen products | 📈 BULL_ANY_MID | 54 | 🔄63 | ↑1.020 | ↑1d | — | +3.4% | 9.27/6.65 | +3.35% | 20% |
| [BAJAJNIV](https://in.tradingview.com/chart/?symbol=NSE:BAJAJNIV)<br><sub>📶W9 · W↑13d · 🚀SS · ↑CMF15d</sub> | ⚠ CAUTION |  | 📈 BULL_ANY_MID | 44 | 🔄46 | ↑1.010 | ↑16d | — | +7.0% | 41.18/40.0 | +0.84% | 20% |
| [UBL](https://in.tradingview.com/chart/?symbol=NSE:UBL)<br><sub>📶W9 · W↑34d · ↑CMF4d</sub> | ⚠ CAUTION | Beer manufacturer selling to Indian retail and hospitality markets | 📈 BULL_ANY_MID | 37 | 🔄33 | ↑1.022 | ↑18d | — | +9.1% | 47.72/45.95 | +2.26% | 20% |
| [IGL](https://in.tradingview.com/chart/?symbol=NSE:IGL)<br><sub>📶W9 · W↑23d · ↑CMF30d</sub> | ⚠ CAUTION | Natural gas distribution Delhi NCR transport domestic industrial | 📈 BULL_ANY_MID | 22 | ↑39 | ↑1.016 | ↑3d | — | +4.0% | 17.02/12.07 | +1.12% | 20% |
| [SHAILY](https://in.tradingview.com/chart/?symbol=NSE:SHAILY)<br><sub>📶W9 · W↑18d · 🚀SS · ↑CMF10d</sub> | ✓ SAFE | Precision injection molded plastic components for automotive OEMs | 📈 BULL_ANY_MID | 9 | ↑84 | ↑1.047 | ↑11d | — | +22.9% | 46.79/44.26 | +3.58% | 20% |
| [LTFOODS](https://in.tradingview.com/chart/?symbol=NSE:LTFOODS)<br><sub>↓CMF15d</sub> | ✓ SAFE | Rice and rice-based foods global FMCG player | 📈 BULL_ANY_MID | 59 | 🔄51 | ↑1.010 | ↑1d | — | +1.5% | -24.2/-27.79 | +1.54% | 20% |
| [INDOSTAR](https://in.tradingview.com/chart/?symbol=NSE:INDOSTAR)<br><sub>🚀SS · ↓CMF3d</sub> | ✓ SAFE | Commercial vehicle finance NBFC for underserved markets | 📈 BULL_ANY_MID | 59 | 🔄8 | ↑1.003 | ↑1d | — | +1.5% | -5.71/-7.94 | +1.51% | 20% |
| [AHLUCONT](https://in.tradingview.com/chart/?symbol=NSE:AHLUCONT)<br><sub>W↑39d · ↓CMF25d</sub> | ✓ SAFE | Construction contractor for infrastructure and building projects | 📈 BULL_ANY_MID | 59 | 🔄4 | ↑1.005 | ↑1d | — | +1.0% | -30.66/-33.47 | +0.98% | 20% |
| [MASFIN](https://in.tradingview.com/chart/?symbol=NSE:MASFIN)<br><sub>W↑4d · 🚀SS · ↓CMF30d</sub> | ⚠ CAUTION | NBFC retail financing MSMEs home two-wheeler used car loans | 📈 BULL_ANY_MID | 59 | 🔄23 | ↑1.014 | ↑1d | — | +3.0% | -43.46/-49.94 | +2.99% | 20% |
| [INDORAMA](https://in.tradingview.com/chart/?symbol=NSE:INDORAMA)<br><sub>🚀SS · ↓CMF30d</sub> | ✓ SAFE | Polyester yarn fiber manufacturer for textiles apparel | 📈 BULL_ANY_MID | 58 | 🔄92 | ↑1.008 | ↑2d | — | +3.6% | -3.94/-5.1 | +0.92% | 5% 🟥 |
| [HDBFS](https://in.tradingview.com/chart/?symbol=NSE:HDBFS)<br><sub>🚀SS · ↓CMF4d</sub> | ⚠ CAUTION | Auto loans, two-wheeler finance, used vehicle lending | 📈 BULL_ANY_MID | 40 | 🔄8 | ↑1.003 | ↓26d | — | +3.5% | -36.93/-37.24 | +2.38% | 20% |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [SHREEPUSHK](https://in.tradingview.com/chart/?symbol=NSE:SHREEPUSHK)<br><sub>🚀SS · ↓CMF11d</sub> | ✓ SAFE | Phosphatic fertilizers, chemicals, agricultural sector integration | 📈 BULL_ANY_MID | 35 | 🔄77 | ↑0.997 | ↓33d | — | -3.4% | -51.41/-51.98 | +3.63% | 20% |
| [ELGIEQUIP](https://in.tradingview.com/chart/?symbol=NSE:ELGIEQUIP)<br><sub>W↑4d · ↑CMF24d</sub> | ⚠ CAUTION | Air compressors and automotive garage equipment manufacturer | 📈 BULL_ANY_MID | 23 | ↑55 | ↑1.018 | ↑2d | — | +3.2% | 20.17/13.06 | +1.27% | 20% |
| [KINGFA](https://in.tradingview.com/chart/?symbol=NSE:KINGFA)<br><sub>🚀SS · ↓CMF2d</sub> | ⚠ CAUTION | Reinforced plastics compounds for automotive consumer appliances | 📈 BULL_ANY_MID | 16 | ↓80 | ↑0.998 | ↓9d | — | -2.6% | -38.15/-38.49 | +1.00% | 20% |
| [NBCC](https://in.tradingview.com/chart/?symbol=NSE:NBCC)<br><sub>↓CMF8d</sub> | ✓ SAFE | Construction, PMC, engineering for infrastructure projects | 📈 BULL_ANY_MID | 5 | ↓11 | ↑0.989 | ↓29d | — | +6.2% | -38.74/-39.47 | +0.07% | 20% |
| [TATACAP](https://in.tradingview.com/chart/?symbol=NSE:TATACAP)<br><sub>↓CMF3d</sub> | ⚠ CAUTION | NBFC retail lending corporate advisory Tata Group | 📈 BULL_ANY_MID | 5 | ↓53 | ↓0.998 | ↓15d | — | -0.2% | -21.71/-22.22 | -0.29% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:PIDILITIND,NSE:BAJAJNIV,NSE:UBL,NSE:IGL,NSE:SHAILY,NSE:LTFOODS,NSE:INDOSTAR,NSE:AHLUCONT,NSE:MASFIN,NSE:INDORAMA,NSE:HDBFS,NSE:MOREPENLAB,NSE:SHREEPUSHK,NSE:ELGIEQUIP,NSE:KINGFA,NSE:NBCC,NSE:TATACAP
```

---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
