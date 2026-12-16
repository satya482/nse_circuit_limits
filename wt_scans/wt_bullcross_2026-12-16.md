> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# WaveTrend Bull Cross Scan — 2026-12-16
*Generated 2026-12-16 15:49 IST*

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

**Total bull crosses today: 70** · 27 inside active squeeze

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:PVRINOX,NSE:SYSTMTXC,NSE:TARC,NSE:JAIBALAJI,NSE:WAKEFIT,NSE:FSL,NSE:KOLTEPATIL,NSE:INA,NSE:BHEL,NSE:KOPRAN,NSE:HUBTOWN,NSE:ENRIN,NSE:DATAPATTNS,NSE:GLENMARK,NSE:PROTEAN,NSE:PRIMESECU,NSE:NESTLEIND,NSE:NIRLON,NSE:HITECH,NSE:PGEL,NSE:NDRAUTO,NSE:GILLETTE,NSE:VSSL,NSE:SEDEMAC,NSE:XPROINDIA,NSE:CMPDI,NSE:NYKAA,NSE:ABB,NSE:LUPIN,NSE:SOLARINDS,NSE:KALYANKJIL,NSE:HARSHA,NSE:DYCL,NSE:CARTRADE,NSE:3BBLACKBIO,NSE:DEEPINDS,NSE:JKPAPER,NSE:LANDMARK,NSE:USHAMART,NSE:CONCOR,NSE:VIDHIING,NSE:ATLANTAELE,NSE:SBFC,NSE:NORTHARC,NSE:SIGNPOST,NSE:BAJAJHFL,NSE:RATNAMANI,NSE:IONEXCHANG,NSE:AMAGI,NSE:BAYERCROP,NSE:GABRIEL,NSE:NITTAGELA,NSE:ASTRAZEN,NSE:RHIM,NSE:KANSAINER,NSE:MPSLTD,NSE:KPEL,NSE:UTLSOLAR,NSE:VHL,NSE:PARACABLES,NSE:REFEX,NSE:MOREPENLAB,NSE:TATASTEEL,NSE:COMSYN,NSE:BASF,NSE:CUMMINSIND,NSE:HGINFRA,NSE:NILKAMAL,NSE:IIFL,NSE:FEDFINA
```

### 📶 WEEKLY RS GATE — RS ≥ Weekly RS EMA9 (rising) vs NIFTY MIDSML 400 (31)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [PVRINOX](https://in.tradingview.com/chart/?symbol=NSE:PVRINOX)<br><sub>📶W9 · 🚀SS · ↓CMF11d</sub> | ✓ SAFE | Cinema chains, multiplexes, theatrical film exhibition across India | ⚡ BULL_ANY_PPV | 94 | 🔄94 | ↑1.024 | ↑1d | SQ·PV | +3.3% | 35.75/30.71 | +3.30% | 20% |
| [SYSTMTXC](https://in.tradingview.com/chart/?symbol=NSE:SYSTMTXC)<br><sub>📶W9 · W↑70d · ↑CMF1d · ÷DIV</sub> | ⚠ CAUTION | Investment advisory and wealth management for institutional clients | ⚡ BULL_ANY_PPV | 58 | ↑70 | ↑1.083 | ↑2d | SQ·PV | +11.7% | 29.39/24.59 | +9.78% | 5% |
| [TARC](https://in.tradingview.com/chart/?symbol=NSE:TARC)<br><sub>📶W9 · W↑27d · ↑CMF3d</sub> | ✓ SAFE | Luxury residential developer NCR metro Delhi Gurugram | ⚡ BULL_ANY_PPV | 54 | 🔄44 | ↑1.024 | ↑1d | PV | +4.8% | -5.46/-6.2 | +4.77% | 20% |
| [JAIBALAJI](https://in.tradingview.com/chart/?symbol=NSE:JAIBALAJI)<br><sub>📶W9 · 🚀SS·216x · ↑CMF0d · 🎯SLING</sub> | ✓ SAFE | Value-added steel products, automotive and engineering sectors | ⚡ BULL_ANY_PPV | 49 | 🔄60 | ↑1.115 | ↑1d | PV | +18.3% | -43.43/-55.75 | +18.30% | 10% 🟩 |
| [WAKEFIT](https://in.tradingview.com/chart/?symbol=NSE:WAKEFIT)<br><sub>📶W9 · W↑13d · RVOL205x · ↑CMF13d</sub> | ✓ SAFE | Direct-to-consumer mattresses, furniture, home furnishings | ⚡ BULL_ANY_PPV | 49 | 🔄50 | ↑1.126 | ↑1d | PV | +19.5% | 2.51/-3.42 | +19.54% | 20% |
| [FSL](https://in.tradingview.com/chart/?symbol=NSE:FSL)<br><sub>📶W9 · W↑8d · ↑CMF0d</sub> | ✓ SAFE | BPO services healthcare banking financial services outsourcing | ⚡ BULL_ANY_PPV | 45 | 🔄70 | ↑1.020 | ↑10d | PV | +9.8% | 20.22/18.33 | +2.82% | 20% |
| [KOLTEPATIL](https://in.tradingview.com/chart/?symbol=NSE:KOLTEPATIL)<br><sub>📶W9 · W↑8d · 🚀SS · ↓CMF9d</sub> | ✓ SAFE | Residential commercial real estate developer Pune Mumbai Bengaluru | ⚡ BULL_ANY_PPV | 40 | 🔄84 | ↑1.056 | ↑10d | PV | +12.7% | 42.56/40.53 | +6.87% | 20% |
| [INA](https://in.tradingview.com/chart/?symbol=NSE:INA)<br><sub>📶W9 · W↑13d · 🚀SS·85x · ↑CMF6d</sub> | ✓ SAFE | Solar PV module manufacturing for utility and commercial installations | ⚡ BULL_ANY_PPV | 37 | 🔄50 | ↑1.156 | ↑13d | PV | +28.3% | 43.98/36.66 | +21.52% | 20% |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL)<br><sub>📶W9 · W↑22d · ↑CMF1d</sub> | ✓ SAFE | Thermal power plant equipment manufacturer for utilities sector | ⚡ BULL_ANY_PPV | 23 | ↑85 | ↑1.030 | ↑2d | PV | +4.8% | 21.07/15.05 | +3.28% | 20% |
| [KOPRAN](https://in.tradingview.com/chart/?symbol=NSE:KOPRAN)<br><sub>📶W9 · W↑22d · ↑CMF30d</sub> | ✓ SAFE | APIs and formulations manufacturer, global pharma supply | ⚡ BULL_ANY_PPV | 18 | ↑97 | ↑1.046 | ↑2d | PV | +8.5% | 43.31/38.7 | +1.81% | 20% |
| [HUBTOWN](https://in.tradingview.com/chart/?symbol=NSE:HUBTOWN)<br><sub>📶W9 · W↑37d · ↑CMF15d</sub> | ✓ SAFE | Residential commercial real estate developer MMR focus | ⚡ BULL_ANY_PPV | 3 | ↑84 | ↑1.075 | ↑17d | PV | +48.3% | 53.94/52.54 | +5.18% | 20% |
| [ENRIN](https://in.tradingview.com/chart/?symbol=NSE:ENRIN)<br><sub>📶W9 · W↑26d · 🚀SS · ↑CMF12d</sub> | ✓ SAFE | Power generation transmission equipment solutions energy sector | ⚡ BULL_ANY_PPV | 3 | ↑67 | ↓1.019 | ↑17d | PV | +16.2% | 54.18/53.29 | +0.35% | -% |
| [DATAPATTNS](https://in.tradingview.com/chart/?symbol=NSE:DATAPATTNS)<br><sub>📶W9 · W↑22d · ↑CMF0d</sub> | ✓ SAFE | Defense aerospace electronics systems manufacturing India | ⚡ BULL_ANY_PPV | 0 | ↑88 | ↑1.087 | ↑26d | PV | +36.3% | 62.39/59.45 | +8.93% | -% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>📶W9 · W↑32d · ↑CMF30d</sub> | ✓ SAFE | Generic drugs, specialty pharmaceuticals, global markets | ⚡ BULL_ANY_PPV | 0 | ↑89 | ↑1.043 | ↑36d | PV | +40.6% | 61.86/61.02 | +1.29% | 20% |
| [PROTEAN](https://in.tradingview.com/chart/?symbol=NSE:PROTEAN)<br><sub>📶W9 · 🚀SS · ↓CMF9d</sub> | ✓ SAFE | Digital infrastructure platforms for government citizen services | 📈 BULL_ANY_MID | 94 | 🔄78 | ↑1.015 | ↑1d | SQ | +2.7% | -25.11/-25.84 | +2.68% | 10% 🟨 |
| [PRIMESECU](https://in.tradingview.com/chart/?symbol=NSE:PRIMESECU)<br><sub>📶W9 · W↑27d · 🚀SS · ↓CMF9d</sub> | ⚠ CAUTION | Investment banking advisory mergers acquisitions capital markets | 📈 BULL_ANY_MID | 94 | 🔄68 | ↑1.025 | ↑1d | SQ | +3.3% | 7.61/0.51 | +3.30% | 20% |
| [NESTLEIND](https://in.tradingview.com/chart/?symbol=NSE:NESTLEIND)<br><sub>📶W9 · W↑21d · ↓CMF6d</sub> | ⚠ CAUTION | FMCG foods beverages packaged consumer staples manufacturer distributor | 📈 BULL_ANY_MID | 68 | ↑52 | ↑1.013 | ↑2d | SQ | +2.5% | 2.55/0.41 | +1.44% | 20% |
| [NIRLON](https://in.tradingview.com/chart/?symbol=NSE:NIRLON)<br><sub>📶W9 · 🚀SS · ↓CMF8d</sub> | ⚠ CAUTION | Commercial IT Park developer Mumbai Goregaon | 📈 BULL_ANY_MID | 67 | ↑50 | ↑1.002 | ↑3d | SQ | +0.3% | 24.74/20.97 | +0.16% | 20% |
| [HITECH](https://in.tradingview.com/chart/?symbol=NSE:HITECH)<br><sub>📶W9 · W↑33d · ↑CMF18d</sub> | ✓ SAFE | ERW steel pipes tubes manufacturing construction infrastructure | 📈 BULL_ANY_MID | 59 | 🔄47 | ↑1.013 | ↑1d | — | +2.9% | -7.0/-8.18 | +2.88% | 20% |
| [PGEL](https://in.tradingview.com/chart/?symbol=NSE:PGEL)<br><sub>📶W9 · W↑32d · ↑CMF30d</sub> | ✓ SAFE | Plastic injection molding EMS electronics consumer appliances | 📈 BULL_ANY_MID | 58 | ↑61 | ↓1.000 | ↓2d | SQ | +2.5% | -6.23/-7.94 | -1.49% | 20% |
| [NDRAUTO](https://in.tradingview.com/chart/?symbol=NSE:NDRAUTO)<br><sub>📶W9 · W↑33d · ↓CMF0d</sub> | ⚠ CAUTION | Automotive seat frames and trims for passenger cars | 📈 BULL_ANY_MID | 58 | ↑50 | ↓1.007 | ↑2d | SQ | +3.0% | -23.15/-27.75 | +0.00% | 20% |
| [GILLETTE](https://in.tradingview.com/chart/?symbol=NSE:GILLETTE)<br><sub>📶W9 · W↑48d · 🚀SS · ↑CMF3d</sub> | ⚠ CAUTION | Razors blades shaving gels oral care FMCG grooming products | 📈 BULL_ANY_MID | 57 | 🔄48 | ↑1.014 | ↑3d | — | +2.5% | 40.25/37.46 | +1.71% | 20% |
| [VSSL](https://in.tradingview.com/chart/?symbol=NSE:VSSL)<br><sub>📶W9 · W↑17d · ↓CMF4d</sub> | ✓ SAFE | Alloy steel bars billets automotive OEM supplier | 📈 BULL_ANY_MID | 57 | ↑84 | ↑1.041 | ↑3d | SQ | +8.6% | 46.8/42.86 | +2.92% | 20% |
| [SEDEMAC](https://in.tradingview.com/chart/?symbol=NSE:SEDEMAC)<br><sub>📶W9 · W↑13d · ↑CMF30d</sub> | ✓ SAFE | Engine control electronics manufacturer for automotive and off-highway | 📈 BULL_ANY_MID | 38 | 🔄50 | ↑1.021 | ↑17d | — | +13.4% | 43.2/43.04 | +2.70% | 20% |
| [XPROINDIA](https://in.tradingview.com/chart/?symbol=NSE:XPROINDIA)<br><sub>📶W9 · W↑26d · 🚀SS · ↑CMF1d</sub> | ✓ SAFE | Polymer films and sheets for packaging and industrial applications | 📈 BULL_ANY_MID | 19 | ↑67 | ↑1.044 | ↑1d | — | +5.1% | -7.0/-15.1 | +5.08% | 20% |
| [CMPDI](https://in.tradingview.com/chart/?symbol=NSE:CMPDI)<br><sub>📶W9 · ↑CMF1d</sub> | ✓ SAFE | Coal mine planning design engineering consultancy | 📈 BULL_ANY_MID | 18 | ↑50 | ↓1.029 | ↑2d | — | +7.4% | 31.89/29.3 | -1.62% | 20% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>📶W9 · W↑32d · ↑CMF30d</sub> | ✓ SAFE | Beauty cosmetics fashion retail omni-channel platform India | 📈 BULL_ANY_MID | 12 | ↑86 | ↓1.012 | ↑8d | — | +5.5% | 58.49/57.99 | -0.53% | 20% |
| [ABB](https://in.tradingview.com/chart/?symbol=NSE:ABB)<br><sub>📶W9 · W↑26d · ↑CMF30d</sub> | ✓ SAFE | Power equipment automation electrification solutions manufacturing | 📈 BULL_ANY_MID | 10 | ↑74 | ↑1.010 | ↑31d | — | +13.5% | 53.95/53.73 | +0.22% | 20% |
| [LUPIN](https://in.tradingview.com/chart/?symbol=NSE:LUPIN)<br><sub>📶W9 · W↑27d · ↑CMF12d</sub> | ✓ SAFE | Generic and branded drugs, APIs, biotechnology products globally | 📈 BULL_ANY_MID | 9 | ↑52 | ↑1.020 | ↑16d | — | +8.8% | 48.86/46.76 | +1.94% | 20% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>📶W9 · W↑13d · ↓CMF0d</sub> | ✓ SAFE | Explosives and detonators for mining construction defense | 📈 BULL_ANY_MID | 6 | ↑80 | ↓1.004 | ↑14d | — | +9.5% | 21.79/21.43 | -0.15% | 20% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>📶W9 · W↑26d · ↑CMF27d</sub> | ✓ SAFE | Gold jewelry retail, pan-India stores, mass-affluent consumers | 📈 BULL_ANY_MID | 0 | ↑92 | ↓1.011 | ↑30d | — | +38.3% | 38.63/38.45 | -0.59% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:PVRINOX,NSE:SYSTMTXC,NSE:TARC,NSE:JAIBALAJI,NSE:WAKEFIT,NSE:FSL,NSE:KOLTEPATIL,NSE:INA,NSE:BHEL,NSE:KOPRAN,NSE:HUBTOWN,NSE:ENRIN,NSE:DATAPATTNS,NSE:GLENMARK,NSE:PROTEAN,NSE:PRIMESECU,NSE:NESTLEIND,NSE:NIRLON,NSE:HITECH,NSE:PGEL,NSE:NDRAUTO,NSE:GILLETTE,NSE:VSSL,NSE:SEDEMAC,NSE:XPROINDIA,NSE:CMPDI,NSE:NYKAA,NSE:ABB,NSE:LUPIN,NSE:SOLARINDS,NSE:KALYANKJIL
```

---

### 📶 RS-CONFIRMED — RS strong (↑) or transitioning (🔄) vs NIFTY MIDSML 400 (58)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [PVRINOX](https://in.tradingview.com/chart/?symbol=NSE:PVRINOX)<br><sub>📶W9 · 🚀SS · ↓CMF11d</sub> | ✓ SAFE | Cinema chains, multiplexes, theatrical film exhibition across India | ⚡ BULL_ANY_PPV | 94 | 🔄94 | ↑1.024 | ↑1d | SQ·PV | +3.3% | 35.75/30.71 | +3.30% | 20% |
| [SYSTMTXC](https://in.tradingview.com/chart/?symbol=NSE:SYSTMTXC)<br><sub>📶W9 · W↑70d · ↑CMF1d · ÷DIV</sub> | ⚠ CAUTION | Investment advisory and wealth management for institutional clients | ⚡ BULL_ANY_PPV | 58 | ↑70 | ↑1.083 | ↑2d | SQ·PV | +11.7% | 29.39/24.59 | +9.78% | 5% |
| [TARC](https://in.tradingview.com/chart/?symbol=NSE:TARC)<br><sub>📶W9 · W↑27d · ↑CMF3d</sub> | ✓ SAFE | Luxury residential developer NCR metro Delhi Gurugram | ⚡ BULL_ANY_PPV | 54 | 🔄44 | ↑1.024 | ↑1d | PV | +4.8% | -5.46/-6.2 | +4.77% | 20% |
| [JAIBALAJI](https://in.tradingview.com/chart/?symbol=NSE:JAIBALAJI)<br><sub>📶W9 · 🚀SS·216x · ↑CMF0d · 🎯SLING</sub> | ✓ SAFE | Value-added steel products, automotive and engineering sectors | ⚡ BULL_ANY_PPV | 49 | 🔄60 | ↑1.115 | ↑1d | PV | +18.3% | -43.43/-55.75 | +18.30% | 10% 🟩 |
| [WAKEFIT](https://in.tradingview.com/chart/?symbol=NSE:WAKEFIT)<br><sub>📶W9 · W↑13d · RVOL205x · ↑CMF13d</sub> | ✓ SAFE | Direct-to-consumer mattresses, furniture, home furnishings | ⚡ BULL_ANY_PPV | 49 | 🔄50 | ↑1.126 | ↑1d | PV | +19.5% | 2.51/-3.42 | +19.54% | 20% |
| [FSL](https://in.tradingview.com/chart/?symbol=NSE:FSL)<br><sub>📶W9 · W↑8d · ↑CMF0d</sub> | ✓ SAFE | BPO services healthcare banking financial services outsourcing | ⚡ BULL_ANY_PPV | 45 | 🔄70 | ↑1.020 | ↑10d | PV | +9.8% | 20.22/18.33 | +2.82% | 20% |
| [KOLTEPATIL](https://in.tradingview.com/chart/?symbol=NSE:KOLTEPATIL)<br><sub>📶W9 · W↑8d · 🚀SS · ↓CMF9d</sub> | ✓ SAFE | Residential commercial real estate developer Pune Mumbai Bengaluru | ⚡ BULL_ANY_PPV | 40 | 🔄84 | ↑1.056 | ↑10d | PV | +12.7% | 42.56/40.53 | +6.87% | 20% |
| [INA](https://in.tradingview.com/chart/?symbol=NSE:INA)<br><sub>📶W9 · W↑13d · 🚀SS·85x · ↑CMF6d</sub> | ✓ SAFE | Solar PV module manufacturing for utility and commercial installations | ⚡ BULL_ANY_PPV | 37 | 🔄50 | ↑1.156 | ↑13d | PV | +28.3% | 43.98/36.66 | +21.52% | 20% |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL)<br><sub>📶W9 · W↑22d · ↑CMF1d</sub> | ✓ SAFE | Thermal power plant equipment manufacturer for utilities sector | ⚡ BULL_ANY_PPV | 23 | ↑85 | ↑1.030 | ↑2d | PV | +4.8% | 21.07/15.05 | +3.28% | 20% |
| [KOPRAN](https://in.tradingview.com/chart/?symbol=NSE:KOPRAN)<br><sub>📶W9 · W↑22d · ↑CMF30d</sub> | ✓ SAFE | APIs and formulations manufacturer, global pharma supply | ⚡ BULL_ANY_PPV | 18 | ↑97 | ↑1.046 | ↑2d | PV | +8.5% | 43.31/38.7 | +1.81% | 20% |
| [HUBTOWN](https://in.tradingview.com/chart/?symbol=NSE:HUBTOWN)<br><sub>📶W9 · W↑37d · ↑CMF15d</sub> | ✓ SAFE | Residential commercial real estate developer MMR focus | ⚡ BULL_ANY_PPV | 3 | ↑84 | ↑1.075 | ↑17d | PV | +48.3% | 53.94/52.54 | +5.18% | 20% |
| [ENRIN](https://in.tradingview.com/chart/?symbol=NSE:ENRIN)<br><sub>📶W9 · W↑26d · 🚀SS · ↑CMF12d</sub> | ✓ SAFE | Power generation transmission equipment solutions energy sector | ⚡ BULL_ANY_PPV | 3 | ↑67 | ↓1.019 | ↑17d | PV | +16.2% | 54.18/53.29 | +0.35% | -% |
| [DATAPATTNS](https://in.tradingview.com/chart/?symbol=NSE:DATAPATTNS)<br><sub>📶W9 · W↑22d · ↑CMF0d</sub> | ✓ SAFE | Defense aerospace electronics systems manufacturing India | ⚡ BULL_ANY_PPV | 0 | ↑88 | ↑1.087 | ↑26d | PV | +36.3% | 62.39/59.45 | +8.93% | -% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>📶W9 · W↑32d · ↑CMF30d</sub> | ✓ SAFE | Generic drugs, specialty pharmaceuticals, global markets | ⚡ BULL_ANY_PPV | 0 | ↑89 | ↑1.043 | ↑36d | PV | +40.6% | 61.86/61.02 | +1.29% | 20% |
| [PROTEAN](https://in.tradingview.com/chart/?symbol=NSE:PROTEAN)<br><sub>📶W9 · 🚀SS · ↓CMF9d</sub> | ✓ SAFE | Digital infrastructure platforms for government citizen services | 📈 BULL_ANY_MID | 94 | 🔄78 | ↑1.015 | ↑1d | SQ | +2.7% | -25.11/-25.84 | +2.68% | 10% 🟨 |
| [PRIMESECU](https://in.tradingview.com/chart/?symbol=NSE:PRIMESECU)<br><sub>📶W9 · W↑27d · 🚀SS · ↓CMF9d</sub> | ⚠ CAUTION | Investment banking advisory mergers acquisitions capital markets | 📈 BULL_ANY_MID | 94 | 🔄68 | ↑1.025 | ↑1d | SQ | +3.3% | 7.61/0.51 | +3.30% | 20% |
| [NESTLEIND](https://in.tradingview.com/chart/?symbol=NSE:NESTLEIND)<br><sub>📶W9 · W↑21d · ↓CMF6d</sub> | ⚠ CAUTION | FMCG foods beverages packaged consumer staples manufacturer distributor | 📈 BULL_ANY_MID | 68 | ↑52 | ↑1.013 | ↑2d | SQ | +2.5% | 2.55/0.41 | +1.44% | 20% |
| [NIRLON](https://in.tradingview.com/chart/?symbol=NSE:NIRLON)<br><sub>📶W9 · 🚀SS · ↓CMF8d</sub> | ⚠ CAUTION | Commercial IT Park developer Mumbai Goregaon | 📈 BULL_ANY_MID | 67 | ↑50 | ↑1.002 | ↑3d | SQ | +0.3% | 24.74/20.97 | +0.16% | 20% |
| [HITECH](https://in.tradingview.com/chart/?symbol=NSE:HITECH)<br><sub>📶W9 · W↑33d · ↑CMF18d</sub> | ✓ SAFE | ERW steel pipes tubes manufacturing construction infrastructure | 📈 BULL_ANY_MID | 59 | 🔄47 | ↑1.013 | ↑1d | — | +2.9% | -7.0/-8.18 | +2.88% | 20% |
| [PGEL](https://in.tradingview.com/chart/?symbol=NSE:PGEL)<br><sub>📶W9 · W↑32d · ↑CMF30d</sub> | ✓ SAFE | Plastic injection molding EMS electronics consumer appliances | 📈 BULL_ANY_MID | 58 | ↑61 | ↓1.000 | ↓2d | SQ | +2.5% | -6.23/-7.94 | -1.49% | 20% |
| [NDRAUTO](https://in.tradingview.com/chart/?symbol=NSE:NDRAUTO)<br><sub>📶W9 · W↑33d · ↓CMF0d</sub> | ⚠ CAUTION | Automotive seat frames and trims for passenger cars | 📈 BULL_ANY_MID | 58 | ↑50 | ↓1.007 | ↑2d | SQ | +3.0% | -23.15/-27.75 | +0.00% | 20% |
| [GILLETTE](https://in.tradingview.com/chart/?symbol=NSE:GILLETTE)<br><sub>📶W9 · W↑48d · 🚀SS · ↑CMF3d</sub> | ⚠ CAUTION | Razors blades shaving gels oral care FMCG grooming products | 📈 BULL_ANY_MID | 57 | 🔄48 | ↑1.014 | ↑3d | — | +2.5% | 40.25/37.46 | +1.71% | 20% |
| [VSSL](https://in.tradingview.com/chart/?symbol=NSE:VSSL)<br><sub>📶W9 · W↑17d · ↓CMF4d</sub> | ✓ SAFE | Alloy steel bars billets automotive OEM supplier | 📈 BULL_ANY_MID | 57 | ↑84 | ↑1.041 | ↑3d | SQ | +8.6% | 46.8/42.86 | +2.92% | 20% |
| [SEDEMAC](https://in.tradingview.com/chart/?symbol=NSE:SEDEMAC)<br><sub>📶W9 · W↑13d · ↑CMF30d</sub> | ✓ SAFE | Engine control electronics manufacturer for automotive and off-highway | 📈 BULL_ANY_MID | 38 | 🔄50 | ↑1.021 | ↑17d | — | +13.4% | 43.2/43.04 | +2.70% | 20% |
| [XPROINDIA](https://in.tradingview.com/chart/?symbol=NSE:XPROINDIA)<br><sub>📶W9 · W↑26d · 🚀SS · ↑CMF1d</sub> | ✓ SAFE | Polymer films and sheets for packaging and industrial applications | 📈 BULL_ANY_MID | 19 | ↑67 | ↑1.044 | ↑1d | — | +5.1% | -7.0/-15.1 | +5.08% | 20% |
| [CMPDI](https://in.tradingview.com/chart/?symbol=NSE:CMPDI)<br><sub>📶W9 · ↑CMF1d</sub> | ✓ SAFE | Coal mine planning design engineering consultancy | 📈 BULL_ANY_MID | 18 | ↑50 | ↓1.029 | ↑2d | — | +7.4% | 31.89/29.3 | -1.62% | 20% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>📶W9 · W↑32d · ↑CMF30d</sub> | ✓ SAFE | Beauty cosmetics fashion retail omni-channel platform India | 📈 BULL_ANY_MID | 12 | ↑86 | ↓1.012 | ↑8d | — | +5.5% | 58.49/57.99 | -0.53% | 20% |
| [ABB](https://in.tradingview.com/chart/?symbol=NSE:ABB)<br><sub>📶W9 · W↑26d · ↑CMF30d</sub> | ✓ SAFE | Power equipment automation electrification solutions manufacturing | 📈 BULL_ANY_MID | 10 | ↑74 | ↑1.010 | ↑31d | — | +13.5% | 53.95/53.73 | +0.22% | 20% |
| [LUPIN](https://in.tradingview.com/chart/?symbol=NSE:LUPIN)<br><sub>📶W9 · W↑27d · ↑CMF12d</sub> | ✓ SAFE | Generic and branded drugs, APIs, biotechnology products globally | 📈 BULL_ANY_MID | 9 | ↑52 | ↑1.020 | ↑16d | — | +8.8% | 48.86/46.76 | +1.94% | 20% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>📶W9 · W↑13d · ↓CMF0d</sub> | ✓ SAFE | Explosives and detonators for mining construction defense | 📈 BULL_ANY_MID | 6 | ↑80 | ↓1.004 | ↑14d | — | +9.5% | 21.79/21.43 | -0.15% | 20% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>📶W9 · W↑26d · ↑CMF27d</sub> | ✓ SAFE | Gold jewelry retail, pan-India stores, mass-affluent consumers | 📈 BULL_ANY_MID | 0 | ↑92 | ↓1.011 | ↑30d | — | +38.3% | 38.63/38.45 | -0.59% | 20% |
| [HARSHA](https://in.tradingview.com/chart/?symbol=NSE:HARSHA)<br><sub>🚀SS · ↑CMF0d</sub> | ⚠ CAUTION | Precision bearing cages manufacturer exports automotive industrial | ⚡ BULL_ANY_PPV | 99 | 🔄65 | ↑1.012 | ↑1d | SQ·PV | +2.9% | -34.13/-36.78 | +2.91% | 20% |
| [DYCL](https://in.tradingview.com/chart/?symbol=NSE:DYCL)<br><sub>RVOL33x · ↓CMF30d</sub> | ✓ SAFE | Power cables and conductors for energy infrastructure industrial applications | ⚡ BULL_ANY_PPV | 94 | 🔄46 | ↑1.025 | ↑1d | SQ·PV | +5.1% | -24.37/-30.24 | +5.06% | 20% |
| [CARTRADE](https://in.tradingview.com/chart/?symbol=NSE:CARTRADE)<br><sub>↓CMF10d</sub> | ✓ SAFE | Online automotive marketplace for new used vehicle trading | ⚡ BULL_ANY_PPV | 94 | 🔄61 | ↑1.018 | ↑1d | SQ·PV | +2.8% | -11.52/-13.72 | +2.76% | 20% |
| [3BBLACKBIO](https://in.tradingview.com/chart/?symbol=NSE:3BBLACKBIO)<br><sub>↓CMF15d · 🎯SLING</sub> | ✓ SAFE | Molecular diagnostic kits PCR reagents Indian healthcare | ⚡ BULL_ANY_PPV | 94 | 🔄50 | ↑1.024 | ↑1d | SQ·PV | +6.1% | -57.64/-59.84 | +6.10% | 20% |
| [DEEPINDS](https://in.tradingview.com/chart/?symbol=NSE:DEEPINDS)<br><sub>🚀SS · ↑CMF0d</sub> | ✓ SAFE | Offshore drilling, compression, workover services for oil-gas | ⚡ BULL_ANY_PPV | 63 | ↑82 | ↑1.018 | ↑2d | SQ·PV | +4.1% | -38.24/-46.64 | +2.09% | 20% |
| [LANDMARK](https://in.tradingview.com/chart/?symbol=NSE:LANDMARK)<br><sub>🚀SS·17x · ↓CMF15d</sub> | ✓ SAFE | Premium car dealership for Mercedes, Honda, Jeep, Volkswagen | ⚡ BULL_ANY_PPV | 49 | 🔄47 | ↑1.030 | ↑1d | PV | +5.4% | -44.51/-51.59 | +5.36% | 20% |
| [USHAMART](https://in.tradingview.com/chart/?symbol=NSE:USHAMART)<br><sub>RVOL10x · ↑CMF0d · 🎯SLING</sub> | ⚠ CAUTION | Wire ropes manufacturing for oil mining elevators infrastructure | ⚡ BULL_ANY_PPV | 40 | 🔄44 | ↑1.002 | ↓20d | PV | -3.8% | -55.44/-56.01 | +3.37% | 20% |
| [VIDHIING](https://in.tradingview.com/chart/?symbol=NSE:VIDHIING)<br><sub>↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Food grade synthetic natural colors pharmaceuticals beverages confectionery | 🟢 BULL_OVERSOLD | 44 | 🔄27 | ↑0.996 | ↓11d | — | -5.0% | -72.05/-75.12 | +1.45% | 20% |
| [ATLANTAELE](https://in.tradingview.com/chart/?symbol=NSE:ATLANTAELE)<br><sub>🚀SS · ↓CMF10d · 🔥PHX</sub> | ✓ SAFE | High-voltage transformers for power generation transmission distribution | 🟢 BULL_OVERSOLD | 41 | 🔄57 | ↑0.999 | ↓14d | — | -5.7% | -61.93/-65.03 | +2.32% | 20% |
| [SIGNPOST](https://in.tradingview.com/chart/?symbol=NSE:SIGNPOST)<br><sub>↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Digital advertising displays buses metro transit infrastructure | 🟡 BULL_OS_L2 | 59 | 🔄23 | ↑1.007 | ↑1d | — | +3.1% | -54.52/-54.95 | +3.12% | 20% |
| [BAJAJHFL](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHFL)<br><sub>↓CMF17d · 🎯SLING</sub> | ⚠ CAUTION | Housing finance company lending mortgages residential properties | 🟡 BULL_OS_L2 | 35 | 🔄33 | ↑0.999 | ↓20d | — | -3.7% | -58.01/-59.69 | +1.77% | 20% |
| [RATNAMANI](https://in.tradingview.com/chart/?symbol=NSE:RATNAMANI)<br><sub>↓CMF14d · 🎯SLING</sub> | ⚠ CAUTION | Stainless steel seamless welded pipes tubes oil gas | 🟡 BULL_OS_L2 | 35 | 🔄24 | ↑0.996 | ↓27d | — | -7.9% | -53.17/-54.01 | +1.23% | 20% |
| [AMAGI](https://in.tradingview.com/chart/?symbol=NSE:AMAGI)<br><sub>🚀SS · ↓CMF1d</sub> | ✓ SAFE | Cloud TV platform for broadcast and streaming monetization | 📈 BULL_ANY_MID | 99 | 🔄50 | ↑1.005 | ↑1d | SQ | +0.9% | -7.85/-8.79 | +0.89% | 20% |
| [BAYERCROP](https://in.tradingview.com/chart/?symbol=NSE:BAYERCROP)<br><sub>W↑27d · ↓CMF6d</sub> | ✓ SAFE | Agrochemicals and corn seeds for Indian farmers | 📈 BULL_ANY_MID | 98 | 🔄14 | ↑1.014 | ↑2d | SQ | +2.6% | -13.81/-20.61 | +1.70% | 20% |
| [GABRIEL](https://in.tradingview.com/chart/?symbol=NSE:GABRIEL)<br><sub>↑CMF2d</sub> | ✓ SAFE | Shock absorbers struts two-wheeler four-wheeler automotive OEM aftermarket | 📈 BULL_ANY_MID | 88 | 🔄87 | ↑0.999 | ↓7d | SQ | +2.2% | -5.23/-5.72 | +0.07% | 20% |
| [NITTAGELA](https://in.tradingview.com/chart/?symbol=NSE:NITTAGELA)<br><sub>↓CMF14d</sub> | ⚠ CAUTION | Gelatin collagen peptides pharma food capsules | 📈 BULL_ANY_MID | 81 | 🔄50 | ↑1.006 | ↓19d | SQ | -4.5% | -43.61/-44.43 | +1.79% | 20% |
| [ASTRAZEN](https://in.tradingview.com/chart/?symbol=NSE:ASTRAZEN)<br><sub>W↑43d · ↓CMF24d · DEL80%(T-1)</sub> | ✓ SAFE | Prescription drugs oncology cardiovascular respiratory gastroenterology for Indian patients | 📈 BULL_ANY_MID | 69 | ↑12 | ↑1.012 | ↑1d | SQ | +1.5% | -13.6/-19.8 | +1.46% | 20% |
| [RHIM](https://in.tradingview.com/chart/?symbol=NSE:RHIM)<br><sub>W↑3d · ↓CMF1d · DEL93%(T-1)</sub> | ✓ SAFE | Refractory products for steel mills high-temperature processing | 📈 BULL_ANY_MID | 58 | ↑34 | ↓1.001 | ↑2d | SQ | +1.1% | -13.04/-20.53 | -0.20% | 20% |
| [KANSAINER](https://in.tradingview.com/chart/?symbol=NSE:KANSAINER)<br><sub>W↑33d · ↓CMF5d</sub> | ⚠ CAUTION | Paint manufacturer, industrial coatings leader, decorative segment | 📈 BULL_ANY_MID | 58 | ↑47 | ↓1.006 | ↑2d | SQ | +2.3% | -29.61/-33.84 | +0.13% | 20% |
| [UTLSOLAR](https://in.tradingview.com/chart/?symbol=NSE:UTLSOLAR)<br><sub>🚀SS · ↑CMF8d</sub> | ✓ SAFE | Solar panels rooftop systems on-grid off-grid hybrid | 📈 BULL_ANY_MID | 54 | 🔄72 | ↑1.029 | ↑1d | — | +4.9% | -20.37/-25.93 | +4.88% | 20% |
| [VHL](https://in.tradingview.com/chart/?symbol=NSE:VHL)<br><sub>↓CMF29d · ⚠️TRAP</sub> | ⚠ CAUTION | NBFC lending and investment portfolio management Vardhman Group | 📈 BULL_ANY_MID | 50 | ↑57 | ↓0.995 | ↓10d | SQ | -2.1% | -23.75/-24.14 | -0.73% | 20% |
| [PARACABLES](https://in.tradingview.com/chart/?symbol=NSE:PARACABLES)<br><sub>↓CMF22d</sub> | ✓ SAFE | Power telecom railway cables manufacturer India | 📈 BULL_ANY_MID | 47 | ↑81 | ↓1.004 | ↓13d | SQ | +3.8% | -21.72/-25.39 | +0.07% | 20% 🟦 |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [TATASTEEL](https://in.tradingview.com/chart/?symbol=NSE:TATASTEEL)<br><sub>↓CMF13d</sub> | ✓ SAFE | Steel manufacturing mining iron ore coal processing distribution | 📈 BULL_ANY_MID | 35 | 🔄28 | ↑0.994 | ↓31d | — | -3.4% | -37.85/-38.28 | +0.79% | 20% |
| [COMSYN](https://in.tradingview.com/chart/?symbol=NSE:COMSYN)<br><sub>↓CMF2d</sub> | ✓ SAFE | Synthetic bags and flexible packaging for agriculture industry | 📈 BULL_ANY_MID | 35 | 🔄85 | ↑0.994 | ↓31d | — | +22.2% | -22.22/-22.7 | +0.00% | 20% 🟦 |
| [BASF](https://in.tradingview.com/chart/?symbol=NSE:BASF)<br><sub>W↑13d · ↑CMF9d</sub> | ⚠ CAUTION | Chemicals, agrochemicals, coatings, plastics for agriculture and industry | 📈 BULL_ANY_MID | 28 | ↑20 | ↑1.014 | ↑2d | — | +3.5% | 1.47/-0.98 | +0.59% | 20% |
| [CUMMINSIND](https://in.tradingview.com/chart/?symbol=NSE:CUMMINSIND)<br><sub>W↑13d · ↑CMF26d</sub> | ✓ SAFE | Diesel engines, generators, power systems for industry | 📈 BULL_ANY_MID | 16 | ↑28 | ↑1.007 | ↑14d | — | +5.0% | 8.28/4.48 | +0.16% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:PVRINOX,NSE:SYSTMTXC,NSE:TARC,NSE:JAIBALAJI,NSE:WAKEFIT,NSE:FSL,NSE:KOLTEPATIL,NSE:INA,NSE:BHEL,NSE:KOPRAN,NSE:HUBTOWN,NSE:ENRIN,NSE:DATAPATTNS,NSE:GLENMARK,NSE:PROTEAN,NSE:PRIMESECU,NSE:NESTLEIND,NSE:NIRLON,NSE:HITECH,NSE:PGEL,NSE:NDRAUTO,NSE:GILLETTE,NSE:VSSL,NSE:SEDEMAC,NSE:XPROINDIA,NSE:CMPDI,NSE:NYKAA,NSE:ABB,NSE:LUPIN,NSE:SOLARINDS,NSE:KALYANKJIL,NSE:HARSHA,NSE:DYCL,NSE:CARTRADE,NSE:3BBLACKBIO,NSE:DEEPINDS,NSE:LANDMARK,NSE:USHAMART,NSE:VIDHIING,NSE:ATLANTAELE,NSE:SIGNPOST,NSE:BAJAJHFL,NSE:RATNAMANI,NSE:AMAGI,NSE:BAYERCROP,NSE:GABRIEL,NSE:NITTAGELA,NSE:ASTRAZEN,NSE:RHIM,NSE:KANSAINER,NSE:UTLSOLAR,NSE:VHL,NSE:PARACABLES,NSE:MOREPENLAB,NSE:TATASTEEL,NSE:COMSYN,NSE:BASF,NSE:CUMMINSIND
```

---

### 🎯 SQUEEZE BREAKOUT — WT cross inside active BB-KC squeeze (27)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [PVRINOX](https://in.tradingview.com/chart/?symbol=NSE:PVRINOX)<br><sub>📶W9 · 🚀SS · ↓CMF11d</sub> | ✓ SAFE | Cinema chains, multiplexes, theatrical film exhibition across India | ⚡ BULL_ANY_PPV | 94 | 🔄94 | ↑1.024 | ↑1d | SQ·PV | +3.3% | 35.75/30.71 | +3.30% | 20% |
| [SYSTMTXC](https://in.tradingview.com/chart/?symbol=NSE:SYSTMTXC)<br><sub>📶W9 · W↑70d · ↑CMF1d · ÷DIV</sub> | ⚠ CAUTION | Investment advisory and wealth management for institutional clients | ⚡ BULL_ANY_PPV | 58 | ↑70 | ↑1.083 | ↑2d | SQ·PV | +11.7% | 29.39/24.59 | +9.78% | 5% |
| [PROTEAN](https://in.tradingview.com/chart/?symbol=NSE:PROTEAN)<br><sub>📶W9 · 🚀SS · ↓CMF9d</sub> | ✓ SAFE | Digital infrastructure platforms for government citizen services | 📈 BULL_ANY_MID | 94 | 🔄78 | ↑1.015 | ↑1d | SQ | +2.7% | -25.11/-25.84 | +2.68% | 10% 🟨 |
| [PRIMESECU](https://in.tradingview.com/chart/?symbol=NSE:PRIMESECU)<br><sub>📶W9 · W↑27d · 🚀SS · ↓CMF9d</sub> | ⚠ CAUTION | Investment banking advisory mergers acquisitions capital markets | 📈 BULL_ANY_MID | 94 | 🔄68 | ↑1.025 | ↑1d | SQ | +3.3% | 7.61/0.51 | +3.30% | 20% |
| [NESTLEIND](https://in.tradingview.com/chart/?symbol=NSE:NESTLEIND)<br><sub>📶W9 · W↑21d · ↓CMF6d</sub> | ⚠ CAUTION | FMCG foods beverages packaged consumer staples manufacturer distributor | 📈 BULL_ANY_MID | 68 | ↑52 | ↑1.013 | ↑2d | SQ | +2.5% | 2.55/0.41 | +1.44% | 20% |
| [NIRLON](https://in.tradingview.com/chart/?symbol=NSE:NIRLON)<br><sub>📶W9 · 🚀SS · ↓CMF8d</sub> | ⚠ CAUTION | Commercial IT Park developer Mumbai Goregaon | 📈 BULL_ANY_MID | 67 | ↑50 | ↑1.002 | ↑3d | SQ | +0.3% | 24.74/20.97 | +0.16% | 20% |
| [PGEL](https://in.tradingview.com/chart/?symbol=NSE:PGEL)<br><sub>📶W9 · W↑32d · ↑CMF30d</sub> | ✓ SAFE | Plastic injection molding EMS electronics consumer appliances | 📈 BULL_ANY_MID | 58 | ↑61 | ↓1.000 | ↓2d | SQ | +2.5% | -6.23/-7.94 | -1.49% | 20% |
| [NDRAUTO](https://in.tradingview.com/chart/?symbol=NSE:NDRAUTO)<br><sub>📶W9 · W↑33d · ↓CMF0d</sub> | ⚠ CAUTION | Automotive seat frames and trims for passenger cars | 📈 BULL_ANY_MID | 58 | ↑50 | ↓1.007 | ↑2d | SQ | +3.0% | -23.15/-27.75 | +0.00% | 20% |
| [VSSL](https://in.tradingview.com/chart/?symbol=NSE:VSSL)<br><sub>📶W9 · W↑17d · ↓CMF4d</sub> | ✓ SAFE | Alloy steel bars billets automotive OEM supplier | 📈 BULL_ANY_MID | 57 | ↑84 | ↑1.041 | ↑3d | SQ | +8.6% | 46.8/42.86 | +2.92% | 20% |
| [HARSHA](https://in.tradingview.com/chart/?symbol=NSE:HARSHA)<br><sub>🚀SS · ↑CMF0d</sub> | ⚠ CAUTION | Precision bearing cages manufacturer exports automotive industrial | ⚡ BULL_ANY_PPV | 99 | 🔄65 | ↑1.012 | ↑1d | SQ·PV | +2.9% | -34.13/-36.78 | +2.91% | 20% |
| [DYCL](https://in.tradingview.com/chart/?symbol=NSE:DYCL)<br><sub>RVOL33x · ↓CMF30d</sub> | ✓ SAFE | Power cables and conductors for energy infrastructure industrial applications | ⚡ BULL_ANY_PPV | 94 | 🔄46 | ↑1.025 | ↑1d | SQ·PV | +5.1% | -24.37/-30.24 | +5.06% | 20% |
| [CARTRADE](https://in.tradingview.com/chart/?symbol=NSE:CARTRADE)<br><sub>↓CMF10d</sub> | ✓ SAFE | Online automotive marketplace for new used vehicle trading | ⚡ BULL_ANY_PPV | 94 | 🔄61 | ↑1.018 | ↑1d | SQ·PV | +2.8% | -11.52/-13.72 | +2.76% | 20% |
| [3BBLACKBIO](https://in.tradingview.com/chart/?symbol=NSE:3BBLACKBIO)<br><sub>↓CMF15d · 🎯SLING</sub> | ✓ SAFE | Molecular diagnostic kits PCR reagents Indian healthcare | ⚡ BULL_ANY_PPV | 94 | 🔄50 | ↑1.024 | ↑1d | SQ·PV | +6.1% | -57.64/-59.84 | +6.10% | 20% |
| [DEEPINDS](https://in.tradingview.com/chart/?symbol=NSE:DEEPINDS)<br><sub>🚀SS · ↑CMF0d</sub> | ✓ SAFE | Offshore drilling, compression, workover services for oil-gas | ⚡ BULL_ANY_PPV | 63 | ↑82 | ↑1.018 | ↑2d | SQ·PV | +4.1% | -38.24/-46.64 | +2.09% | 20% |
| [JKPAPER](https://in.tradingview.com/chart/?symbol=NSE:JKPAPER)<br><sub>🚀SS · ↓CMF25d</sub> | ✓ SAFE | Copier paper, coated paper, packaging boards manufacturer | ⚡ BULL_ANY_PPV | 62 | ↓36 | ↑0.994 | ↓3d | SQ·PV | -0.5% | -25.0/-28.11 | +0.88% | 20% |
| [AMAGI](https://in.tradingview.com/chart/?symbol=NSE:AMAGI)<br><sub>🚀SS · ↓CMF1d</sub> | ✓ SAFE | Cloud TV platform for broadcast and streaming monetization | 📈 BULL_ANY_MID | 99 | 🔄50 | ↑1.005 | ↑1d | SQ | +0.9% | -7.85/-8.79 | +0.89% | 20% |
| [BAYERCROP](https://in.tradingview.com/chart/?symbol=NSE:BAYERCROP)<br><sub>W↑27d · ↓CMF6d</sub> | ✓ SAFE | Agrochemicals and corn seeds for Indian farmers | 📈 BULL_ANY_MID | 98 | 🔄14 | ↑1.014 | ↑2d | SQ | +2.6% | -13.81/-20.61 | +1.70% | 20% |
| [GABRIEL](https://in.tradingview.com/chart/?symbol=NSE:GABRIEL)<br><sub>↑CMF2d</sub> | ✓ SAFE | Shock absorbers struts two-wheeler four-wheeler automotive OEM aftermarket | 📈 BULL_ANY_MID | 88 | 🔄87 | ↑0.999 | ↓7d | SQ | +2.2% | -5.23/-5.72 | +0.07% | 20% |
| [NITTAGELA](https://in.tradingview.com/chart/?symbol=NSE:NITTAGELA)<br><sub>↓CMF14d</sub> | ⚠ CAUTION | Gelatin collagen peptides pharma food capsules | 📈 BULL_ANY_MID | 81 | 🔄50 | ↑1.006 | ↓19d | SQ | -4.5% | -43.61/-44.43 | +1.79% | 20% |
| [ASTRAZEN](https://in.tradingview.com/chart/?symbol=NSE:ASTRAZEN)<br><sub>W↑43d · ↓CMF24d · DEL80%(T-1)</sub> | ✓ SAFE | Prescription drugs oncology cardiovascular respiratory gastroenterology for Indian patients | 📈 BULL_ANY_MID | 69 | ↑12 | ↑1.012 | ↑1d | SQ | +1.5% | -13.6/-19.8 | +1.46% | 20% |
| [RHIM](https://in.tradingview.com/chart/?symbol=NSE:RHIM)<br><sub>W↑3d · ↓CMF1d · DEL93%(T-1)</sub> | ✓ SAFE | Refractory products for steel mills high-temperature processing | 📈 BULL_ANY_MID | 58 | ↑34 | ↓1.001 | ↑2d | SQ | +1.1% | -13.04/-20.53 | -0.20% | 20% |
| [KANSAINER](https://in.tradingview.com/chart/?symbol=NSE:KANSAINER)<br><sub>W↑33d · ↓CMF5d</sub> | ⚠ CAUTION | Paint manufacturer, industrial coatings leader, decorative segment | 📈 BULL_ANY_MID | 58 | ↑47 | ↓1.006 | ↑2d | SQ | +2.3% | -29.61/-33.84 | +0.13% | 20% |
| [MPSLTD](https://in.tradingview.com/chart/?symbol=NSE:MPSLTD)<br><sub>🚀SS · ↓CMF0d · ÷DIV</sub> | ✓ SAFE | Content creation and platform solutions for education publishing | 📈 BULL_ANY_MID | 58 | ↓53 | ↑0.990 | ↓7d | SQ | +2.2% | -44.32/-44.47 | +0.14% | 20% |
| [KPEL](https://in.tradingview.com/chart/?symbol=NSE:KPEL)<br><sub>W↑27d · ↓CMF6d · ⚠️TRAP</sub> | ✓ SAFE | Wind solar hybrid project engineering and construction | 📈 BULL_ANY_MID | 58 | ↓2 | ↓0.992 | ↓2d | SQ | +2.9% | -42.72/-44.39 | -2.11% | 20% |
| [VHL](https://in.tradingview.com/chart/?symbol=NSE:VHL)<br><sub>↓CMF29d · ⚠️TRAP</sub> | ⚠ CAUTION | NBFC lending and investment portfolio management Vardhman Group | 📈 BULL_ANY_MID | 50 | ↑57 | ↓0.995 | ↓10d | SQ | -2.1% | -23.75/-24.14 | -0.73% | 20% |
| [PARACABLES](https://in.tradingview.com/chart/?symbol=NSE:PARACABLES)<br><sub>↓CMF22d</sub> | ✓ SAFE | Power telecom railway cables manufacturer India | 📈 BULL_ANY_MID | 47 | ↑81 | ↓1.004 | ↓13d | SQ | +3.8% | -21.72/-25.39 | +0.07% | 20% 🟦 |
| [REFEX](https://in.tradingview.com/chart/?symbol=NSE:REFEX)<br><sub>🚀SS · ↓CMF30d</sub> | ✓ SAFE | Refrigerant gases, coal trading, ash handling solutions | 📈 BULL_ANY_MID | 45 | ↓6 | ↑0.991 | ↓27d | SQ | -10.8% | -44.01/-45.83 | +0.55% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:PVRINOX,NSE:SYSTMTXC,NSE:PROTEAN,NSE:PRIMESECU,NSE:NESTLEIND,NSE:NIRLON,NSE:PGEL,NSE:NDRAUTO,NSE:VSSL,NSE:HARSHA,NSE:DYCL,NSE:CARTRADE,NSE:3BBLACKBIO,NSE:DEEPINDS,NSE:JKPAPER,NSE:AMAGI,NSE:BAYERCROP,NSE:GABRIEL,NSE:NITTAGELA,NSE:ASTRAZEN,NSE:RHIM,NSE:KANSAINER,NSE:MPSLTD,NSE:KPEL,NSE:VHL,NSE:PARACABLES,NSE:REFEX
```

---

### 🔥 MAJOR — PPV confirmed (15)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [TARC](https://in.tradingview.com/chart/?symbol=NSE:TARC)<br><sub>📶W9 · W↑27d · ↑CMF3d</sub> | ✓ SAFE | Luxury residential developer NCR metro Delhi Gurugram | ⚡ BULL_ANY_PPV | 54 | 🔄44 | ↑1.024 | ↑1d | PV | +4.8% | -5.46/-6.2 | +4.77% | 20% |
| [JAIBALAJI](https://in.tradingview.com/chart/?symbol=NSE:JAIBALAJI)<br><sub>📶W9 · 🚀SS·216x · ↑CMF0d · 🎯SLING</sub> | ✓ SAFE | Value-added steel products, automotive and engineering sectors | ⚡ BULL_ANY_PPV | 49 | 🔄60 | ↑1.115 | ↑1d | PV | +18.3% | -43.43/-55.75 | +18.30% | 10% 🟩 |
| [WAKEFIT](https://in.tradingview.com/chart/?symbol=NSE:WAKEFIT)<br><sub>📶W9 · W↑13d · RVOL205x · ↑CMF13d</sub> | ✓ SAFE | Direct-to-consumer mattresses, furniture, home furnishings | ⚡ BULL_ANY_PPV | 49 | 🔄50 | ↑1.126 | ↑1d | PV | +19.5% | 2.51/-3.42 | +19.54% | 20% |
| [FSL](https://in.tradingview.com/chart/?symbol=NSE:FSL)<br><sub>📶W9 · W↑8d · ↑CMF0d</sub> | ✓ SAFE | BPO services healthcare banking financial services outsourcing | ⚡ BULL_ANY_PPV | 45 | 🔄70 | ↑1.020 | ↑10d | PV | +9.8% | 20.22/18.33 | +2.82% | 20% |
| [KOLTEPATIL](https://in.tradingview.com/chart/?symbol=NSE:KOLTEPATIL)<br><sub>📶W9 · W↑8d · 🚀SS · ↓CMF9d</sub> | ✓ SAFE | Residential commercial real estate developer Pune Mumbai Bengaluru | ⚡ BULL_ANY_PPV | 40 | 🔄84 | ↑1.056 | ↑10d | PV | +12.7% | 42.56/40.53 | +6.87% | 20% |
| [INA](https://in.tradingview.com/chart/?symbol=NSE:INA)<br><sub>📶W9 · W↑13d · 🚀SS·85x · ↑CMF6d</sub> | ✓ SAFE | Solar PV module manufacturing for utility and commercial installations | ⚡ BULL_ANY_PPV | 37 | 🔄50 | ↑1.156 | ↑13d | PV | +28.3% | 43.98/36.66 | +21.52% | 20% |
| [BHEL](https://in.tradingview.com/chart/?symbol=NSE:BHEL)<br><sub>📶W9 · W↑22d · ↑CMF1d</sub> | ✓ SAFE | Thermal power plant equipment manufacturer for utilities sector | ⚡ BULL_ANY_PPV | 23 | ↑85 | ↑1.030 | ↑2d | PV | +4.8% | 21.07/15.05 | +3.28% | 20% |
| [KOPRAN](https://in.tradingview.com/chart/?symbol=NSE:KOPRAN)<br><sub>📶W9 · W↑22d · ↑CMF30d</sub> | ✓ SAFE | APIs and formulations manufacturer, global pharma supply | ⚡ BULL_ANY_PPV | 18 | ↑97 | ↑1.046 | ↑2d | PV | +8.5% | 43.31/38.7 | +1.81% | 20% |
| [HUBTOWN](https://in.tradingview.com/chart/?symbol=NSE:HUBTOWN)<br><sub>📶W9 · W↑37d · ↑CMF15d</sub> | ✓ SAFE | Residential commercial real estate developer MMR focus | ⚡ BULL_ANY_PPV | 3 | ↑84 | ↑1.075 | ↑17d | PV | +48.3% | 53.94/52.54 | +5.18% | 20% |
| [ENRIN](https://in.tradingview.com/chart/?symbol=NSE:ENRIN)<br><sub>📶W9 · W↑26d · 🚀SS · ↑CMF12d</sub> | ✓ SAFE | Power generation transmission equipment solutions energy sector | ⚡ BULL_ANY_PPV | 3 | ↑67 | ↓1.019 | ↑17d | PV | +16.2% | 54.18/53.29 | +0.35% | -% |
| [DATAPATTNS](https://in.tradingview.com/chart/?symbol=NSE:DATAPATTNS)<br><sub>📶W9 · W↑22d · ↑CMF0d</sub> | ✓ SAFE | Defense aerospace electronics systems manufacturing India | ⚡ BULL_ANY_PPV | 0 | ↑88 | ↑1.087 | ↑26d | PV | +36.3% | 62.39/59.45 | +8.93% | -% |
| [GLENMARK](https://in.tradingview.com/chart/?symbol=NSE:GLENMARK)<br><sub>📶W9 · W↑32d · ↑CMF30d</sub> | ✓ SAFE | Generic drugs, specialty pharmaceuticals, global markets | ⚡ BULL_ANY_PPV | 0 | ↑89 | ↑1.043 | ↑36d | PV | +40.6% | 61.86/61.02 | +1.29% | 20% |
| [LANDMARK](https://in.tradingview.com/chart/?symbol=NSE:LANDMARK)<br><sub>🚀SS·17x · ↓CMF15d</sub> | ✓ SAFE | Premium car dealership for Mercedes, Honda, Jeep, Volkswagen | ⚡ BULL_ANY_PPV | 49 | 🔄47 | ↑1.030 | ↑1d | PV | +5.4% | -44.51/-51.59 | +5.36% | 20% |
| [USHAMART](https://in.tradingview.com/chart/?symbol=NSE:USHAMART)<br><sub>RVOL10x · ↑CMF0d · 🎯SLING</sub> | ⚠ CAUTION | Wire ropes manufacturing for oil mining elevators infrastructure | ⚡ BULL_ANY_PPV | 40 | 🔄44 | ↑1.002 | ↓20d | PV | -3.8% | -55.44/-56.01 | +3.37% | 20% |
| [CONCOR](https://in.tradingview.com/chart/?symbol=NSE:CONCOR)<br><sub>🚀SS · ↓CMF30d · 🎯SLING</sub> | ✓ SAFE | Rail container logistics, ports, cold chain management | ⚡ BULL_ANY_PPV | 5 | ↓18 | ↑0.990 | ↓31d | PV | -3.7% | -55.47/-56.23 | +1.10% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:TARC,NSE:JAIBALAJI,NSE:WAKEFIT,NSE:FSL,NSE:KOLTEPATIL,NSE:INA,NSE:BHEL,NSE:KOPRAN,NSE:HUBTOWN,NSE:ENRIN,NSE:DATAPATTNS,NSE:GLENMARK,NSE:LANDMARK,NSE:USHAMART,NSE:CONCOR
```

### 🟢 OVERSOLD — reversal from −53/−60 (8)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [VIDHIING](https://in.tradingview.com/chart/?symbol=NSE:VIDHIING)<br><sub>↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Food grade synthetic natural colors pharmaceuticals beverages confectionery | 🟢 BULL_OVERSOLD | 44 | 🔄27 | ↑0.996 | ↓11d | — | -5.0% | -72.05/-75.12 | +1.45% | 20% |
| [ATLANTAELE](https://in.tradingview.com/chart/?symbol=NSE:ATLANTAELE)<br><sub>🚀SS · ↓CMF10d · 🔥PHX</sub> | ✓ SAFE | High-voltage transformers for power generation transmission distribution | 🟢 BULL_OVERSOLD | 41 | 🔄57 | ↑0.999 | ↓14d | — | -5.7% | -61.93/-65.03 | +2.32% | 20% |
| [SBFC](https://in.tradingview.com/chart/?symbol=NSE:SBFC)<br><sub>🚀SS · ↓CMF15d · 🎯SLING</sub> | ⚠ CAUTION | MSME secured loans gold collateral financing NBFC | 🟢 BULL_OVERSOLD | 10 | ↓17 | ↑0.988 | ↓15d | — | -7.4% | -60.49/-60.85 | +1.93% | 20% |
| [NORTHARC](https://in.tradingview.com/chart/?symbol=NSE:NORTHARC)<br><sub>↓CMF10d · 🎯SLING</sub> | ✓ SAFE | NBFC retail lending underserved households small businesses | 🟢 BULL_OVERSOLD | 5 | ↓23 | ↑0.961 | ↓22d | — | -13.4% | -65.41/-65.55 | -0.71% | 20% |
| [SIGNPOST](https://in.tradingview.com/chart/?symbol=NSE:SIGNPOST)<br><sub>↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Digital advertising displays buses metro transit infrastructure | 🟡 BULL_OS_L2 | 59 | 🔄23 | ↑1.007 | ↑1d | — | +3.1% | -54.52/-54.95 | +3.12% | 20% |
| [BAJAJHFL](https://in.tradingview.com/chart/?symbol=NSE:BAJAJHFL)<br><sub>↓CMF17d · 🎯SLING</sub> | ⚠ CAUTION | Housing finance company lending mortgages residential properties | 🟡 BULL_OS_L2 | 35 | 🔄33 | ↑0.999 | ↓20d | — | -3.7% | -58.01/-59.69 | +1.77% | 20% |
| [RATNAMANI](https://in.tradingview.com/chart/?symbol=NSE:RATNAMANI)<br><sub>↓CMF14d · 🎯SLING</sub> | ⚠ CAUTION | Stainless steel seamless welded pipes tubes oil gas | 🟡 BULL_OS_L2 | 35 | 🔄24 | ↑0.996 | ↓27d | — | -7.9% | -53.17/-54.01 | +1.23% | 20% |
| [IONEXCHANG](https://in.tradingview.com/chart/?symbol=NSE:IONEXCHANG)<br><sub>↓CMF10d · 🎯SLING · ÷DIV</sub> | ✓ SAFE | Water treatment resins, systems, industrial environmental solutions | 🟡 BULL_OS_L2 | 5 | ↓2 | ↑0.969 | ↓60d+ | — | -40.9% | -59.17/-59.64 | +1.00% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:VIDHIING,NSE:ATLANTAELE,NSE:SBFC,NSE:NORTHARC,NSE:SIGNPOST,NSE:BAJAJHFL,NSE:RATNAMANI,NSE:IONEXCHANG
```

### 📈 MID-RANGE — any cross, WT2 > −53, no PPV (20)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [HITECH](https://in.tradingview.com/chart/?symbol=NSE:HITECH)<br><sub>📶W9 · W↑33d · ↑CMF18d</sub> | ✓ SAFE | ERW steel pipes tubes manufacturing construction infrastructure | 📈 BULL_ANY_MID | 59 | 🔄47 | ↑1.013 | ↑1d | — | +2.9% | -7.0/-8.18 | +2.88% | 20% |
| [GILLETTE](https://in.tradingview.com/chart/?symbol=NSE:GILLETTE)<br><sub>📶W9 · W↑48d · 🚀SS · ↑CMF3d</sub> | ⚠ CAUTION | Razors blades shaving gels oral care FMCG grooming products | 📈 BULL_ANY_MID | 57 | 🔄48 | ↑1.014 | ↑3d | — | +2.5% | 40.25/37.46 | +1.71% | 20% |
| [SEDEMAC](https://in.tradingview.com/chart/?symbol=NSE:SEDEMAC)<br><sub>📶W9 · W↑13d · ↑CMF30d</sub> | ✓ SAFE | Engine control electronics manufacturer for automotive and off-highway | 📈 BULL_ANY_MID | 38 | 🔄50 | ↑1.021 | ↑17d | — | +13.4% | 43.2/43.04 | +2.70% | 20% |
| [XPROINDIA](https://in.tradingview.com/chart/?symbol=NSE:XPROINDIA)<br><sub>📶W9 · W↑26d · 🚀SS · ↑CMF1d</sub> | ✓ SAFE | Polymer films and sheets for packaging and industrial applications | 📈 BULL_ANY_MID | 19 | ↑67 | ↑1.044 | ↑1d | — | +5.1% | -7.0/-15.1 | +5.08% | 20% |
| [CMPDI](https://in.tradingview.com/chart/?symbol=NSE:CMPDI)<br><sub>📶W9 · ↑CMF1d</sub> | ✓ SAFE | Coal mine planning design engineering consultancy | 📈 BULL_ANY_MID | 18 | ↑50 | ↓1.029 | ↑2d | — | +7.4% | 31.89/29.3 | -1.62% | 20% |
| [NYKAA](https://in.tradingview.com/chart/?symbol=NSE:NYKAA)<br><sub>📶W9 · W↑32d · ↑CMF30d</sub> | ✓ SAFE | Beauty cosmetics fashion retail omni-channel platform India | 📈 BULL_ANY_MID | 12 | ↑86 | ↓1.012 | ↑8d | — | +5.5% | 58.49/57.99 | -0.53% | 20% |
| [ABB](https://in.tradingview.com/chart/?symbol=NSE:ABB)<br><sub>📶W9 · W↑26d · ↑CMF30d</sub> | ✓ SAFE | Power equipment automation electrification solutions manufacturing | 📈 BULL_ANY_MID | 10 | ↑74 | ↑1.010 | ↑31d | — | +13.5% | 53.95/53.73 | +0.22% | 20% |
| [LUPIN](https://in.tradingview.com/chart/?symbol=NSE:LUPIN)<br><sub>📶W9 · W↑27d · ↑CMF12d</sub> | ✓ SAFE | Generic and branded drugs, APIs, biotechnology products globally | 📈 BULL_ANY_MID | 9 | ↑52 | ↑1.020 | ↑16d | — | +8.8% | 48.86/46.76 | +1.94% | 20% |
| [SOLARINDS](https://in.tradingview.com/chart/?symbol=NSE:SOLARINDS)<br><sub>📶W9 · W↑13d · ↓CMF0d</sub> | ✓ SAFE | Explosives and detonators for mining construction defense | 📈 BULL_ANY_MID | 6 | ↑80 | ↓1.004 | ↑14d | — | +9.5% | 21.79/21.43 | -0.15% | 20% |
| [KALYANKJIL](https://in.tradingview.com/chart/?symbol=NSE:KALYANKJIL)<br><sub>📶W9 · W↑26d · ↑CMF27d</sub> | ✓ SAFE | Gold jewelry retail, pan-India stores, mass-affluent consumers | 📈 BULL_ANY_MID | 0 | ↑92 | ↓1.011 | ↑30d | — | +38.3% | 38.63/38.45 | -0.59% | 20% |
| [UTLSOLAR](https://in.tradingview.com/chart/?symbol=NSE:UTLSOLAR)<br><sub>🚀SS · ↑CMF8d</sub> | ✓ SAFE | Solar panels rooftop systems on-grid off-grid hybrid | 📈 BULL_ANY_MID | 54 | 🔄72 | ↑1.029 | ↑1d | — | +4.9% | -20.37/-25.93 | +4.88% | 20% |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [TATASTEEL](https://in.tradingview.com/chart/?symbol=NSE:TATASTEEL)<br><sub>↓CMF13d</sub> | ✓ SAFE | Steel manufacturing mining iron ore coal processing distribution | 📈 BULL_ANY_MID | 35 | 🔄28 | ↑0.994 | ↓31d | — | -3.4% | -37.85/-38.28 | +0.79% | 20% |
| [COMSYN](https://in.tradingview.com/chart/?symbol=NSE:COMSYN)<br><sub>↓CMF2d</sub> | ✓ SAFE | Synthetic bags and flexible packaging for agriculture industry | 📈 BULL_ANY_MID | 35 | 🔄85 | ↑0.994 | ↓31d | — | +22.2% | -22.22/-22.7 | +0.00% | 20% 🟦 |
| [BASF](https://in.tradingview.com/chart/?symbol=NSE:BASF)<br><sub>W↑13d · ↑CMF9d</sub> | ⚠ CAUTION | Chemicals, agrochemicals, coatings, plastics for agriculture and industry | 📈 BULL_ANY_MID | 28 | ↑20 | ↑1.014 | ↑2d | — | +3.5% | 1.47/-0.98 | +0.59% | 20% |
| [CUMMINSIND](https://in.tradingview.com/chart/?symbol=NSE:CUMMINSIND)<br><sub>W↑13d · ↑CMF26d</sub> | ✓ SAFE | Diesel engines, generators, power systems for industry | 📈 BULL_ANY_MID | 16 | ↑28 | ↑1.007 | ↑14d | — | +5.0% | 8.28/4.48 | +0.16% | 20% |
| [HGINFRA](https://in.tradingview.com/chart/?symbol=NSE:HGINFRA)<br><sub>W↑33d · ↓CMF8d · ⚠️TRAP</sub> | ✓ SAFE | Road and highway construction EPC services India | 📈 BULL_ANY_MID | 12 | ↓3 | ↓0.976 | ↓8d | — | -6.4% | -42.52/-43.7 | -2.79% | 20% |
| [NILKAMAL](https://in.tradingview.com/chart/?symbol=NSE:NILKAMAL)<br><sub>↓CMF5d · ⚠️TRAP</sub> | ✓ SAFE | Plastic furniture, storage, material handling solutions, households and offices | 📈 BULL_ANY_MID | 8 | ↓77 | ↓0.968 | ↓12d | — | -8.1% | -45.04/-45.21 | -2.06% | 20% |
| [IIFL](https://in.tradingview.com/chart/?symbol=NSE:IIFL)<br><sub>🚀SS · ↓CMF20d</sub> | ✓ SAFE | Retail MSME gold home loans microfinance NBFC | 📈 BULL_ANY_MID | 5 | ↓46 | ↑0.985 | ↓31d | — | -1.4% | -44.51/-44.76 | +1.67% | 20% |
| [FEDFINA](https://in.tradingview.com/chart/?symbol=NSE:FEDFINA)<br><sub>↓CMF23d · ⚠️TRAP</sub> | ✓ SAFE | MSME gold loans home loans LAP business finance | 📈 BULL_ANY_MID | 0 | ↓24 | ↓0.977 | ↓31d | — | -15.9% | -48.72/-48.86 | -0.85% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:HITECH,NSE:GILLETTE,NSE:SEDEMAC,NSE:XPROINDIA,NSE:CMPDI,NSE:NYKAA,NSE:ABB,NSE:LUPIN,NSE:SOLARINDS,NSE:KALYANKJIL,NSE:UTLSOLAR,NSE:MOREPENLAB,NSE:TATASTEEL,NSE:COMSYN,NSE:BASF,NSE:CUMMINSIND,NSE:HGINFRA,NSE:NILKAMAL,NSE:IIFL,NSE:FEDFINA
```

---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
