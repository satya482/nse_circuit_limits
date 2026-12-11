> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# WaveTrend Bull Cross Scan — 2026-12-11
*Generated 2026-12-11 15:47 IST*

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

**Total bull crosses today: 47** · 24 inside active squeeze

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:SAPPHIRE,NSE:BANCOINDIA,NSE:ISGEC,NSE:AJAXENGG,NSE:GHCLTEXTIL,NSE:MINDACORP,NSE:NUVOCO,NSE:M&M,NSE:ASIANPAINT,NSE:PHOENIXLTD,NSE:LOTUSDEV,NSE:SUMMITSEC,NSE:GYFTR,NSE:HAWKINCOOK,NSE:SHADOWFAX,NSE:MARICO,NSE:ENRIN,NSE:AXISBANK,NSE:PFIZER,NSE:AXISCADES,NSE:JMFINANCIL,NSE:TMPV,NSE:DEVYANI,NSE:GPIL,NSE:MARKSANS,NSE:DBREALTY,NSE:EDELWEISS,NSE:AYE,NSE:BATAINDIA,NSE:ASIANENE,NSE:GAEL,NSE:UEL,NSE:VINDHYATEL,NSE:TARSONS,NSE:AJANTPHARM,NSE:HLEGLAS,NSE:SANDHAR,NSE:RAJOOENG,NSE:KCP,NSE:ALLTIME,NSE:KISSHT,NSE:NAVNETEDUL,NSE:CHOLAFIN,NSE:MOREPENLAB,NSE:RSL,NSE:SSWL,NSE:BUILDPRO
```

### 📶 WEEKLY RS GATE — RS ≥ Weekly RS EMA9 (rising) vs NIFTY MIDSML 400 (18)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [SAPPHIRE](https://in.tradingview.com/chart/?symbol=NSE:SAPPHIRE)<br><sub>📶W9 · W↑5d · ↓CMF6d</sub> | ⚠ CAUTION | KFC Pizza Hut franchisee QSR restaurants India | ⚡ BULL_ANY_PPV | 94 | 🔄58 | ↑1.026 | ↑1d | SQ·PV | +3.9% | 10.8/4.93 | +3.91% | 20% |
| [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA)<br><sub>📶W9 · W↑23d · RVOL81x · ↑CMF0d</sub> | ✓ SAFE | Engine cooling modules and sealing systems for automotive OEMs | ⚡ BULL_ANY_PPV | 89 | 🔄79 | ↑1.100 | ↑1d | SQ·PV | +13.0% | 54.77/42.62 | +12.97% | 20% |
| [ISGEC](https://in.tradingview.com/chart/?symbol=NSE:ISGEC)<br><sub>📶W9 · W↑70d · ↑CMF30d</sub> | ⚠ CAUTION | Heavy machinery manufacturing, process equipment, industrial sector | ⚡ BULL_ANY_PPV | 69 | ↑77 | ↑1.011 | ↑1d | SQ·PV | +1.1% | 10.35/9.27 | +1.14% | 20% |
| [AJAXENGG](https://in.tradingview.com/chart/?symbol=NSE:AJAXENGG)<br><sub>📶W9 · W↑20d · ↑CMF20d</sub> | ✓ SAFE | Concrete mixers, pumps, pavers manufacturing India | ⚡ BULL_ANY_PPV | 63 | ↑66 | ↑1.020 | ↑2d | SQ·PV | +3.2% | 22.2/16.13 | +1.49% | 20% |
| [GHCLTEXTIL](https://in.tradingview.com/chart/?symbol=NSE:GHCLTEXTIL)<br><sub>📶W9 · W↑20d · ↑CMF1d</sub> | ✓ SAFE | Cotton yarn and fabric manufacturing for apparel mills | ⚡ BULL_ANY_PPV | 0 | ↑96 | ↑1.044 | ↑28d | PV | +32.7% | 56.48/53.59 | +1.75% | 20% |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP)<br><sub>📶W9 · W↑23d · 🚀SS · ↓CMF5d</sub> | ✓ SAFE | Automotive components, mechatronics, electronics for vehicles | 📈 BULL_ANY_MID | 99 | 🔄75 | ↑1.014 | ↑1d | SQ | +2.1% | 0.01/-3.44 | +2.13% | 20% |
| [NUVOCO](https://in.tradingview.com/chart/?symbol=NSE:NUVOCO)<br><sub>📶W9 · W↑40d · ↓CMF30d</sub> | ✓ SAFE | Cement and ready-mix concrete producer serving construction | 📈 BULL_ANY_MID | 99 | 🔄69 | ↑1.010 | ↑1d | SQ | +1.3% | 20.03/19.47 | +1.28% | 20% |
| [M&M](https://in.tradingview.com/chart/?symbol=NSE:M&M)<br><sub>📶W9 · W↑29d · ↑CMF27d</sub> | ⚠ CAUTION | Tractors, SUVs, commercial vehicles, farm equipment manufacturing | 📈 BULL_ANY_MID | 94 | 🔄65 | ↑1.019 | ↑1d | SQ | +2.4% | 16.45/14.43 | +2.42% | 20% |
| [ASIANPAINT](https://in.tradingview.com/chart/?symbol=NSE:ASIANPAINT)<br><sub>📶W9 · W↑29d · ↓CMF10d</sub> | ⚠ CAUTION | Paint manufacturer decorative industrial coatings home décor | 📈 BULL_ANY_MID | 94 | 🔄56 | ↑1.017 | ↑1d | SQ | +2.3% | 27.31/23.69 | +2.28% | 20% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>📶W9 · W↑34d · ↓CMF2d</sub> | ✓ SAFE | Retail malls, mixed-use real estate, tier-1 cities | 📈 BULL_ANY_MID | 63 | ↑85 | ↑1.019 | ↑2d | SQ | +2.5% | 25.13/23.1 | +1.58% | 20% |
| [LOTUSDEV](https://in.tradingview.com/chart/?symbol=NSE:LOTUSDEV)<br><sub>📶W9 · 🚀SS · ★ · ↑CMF1d</sub> | ✓ SAFE | Ultra-luxury residential redevelopment projects Mumbai | 📈 BULL_ANY_MID | 63 | ↑92 | ↑1.021 | ↑2d | SQ | +5.1% | -2.03/-9.56 | +1.15% | 20% |
| [SUMMITSEC](https://in.tradingview.com/chart/?symbol=NSE:SUMMITSEC)<br><sub>📶W9 · W↑35d · ↑CMF0d</sub> | ⚠ CAUTION | Securities holding company, NBFC, portfolio management | 📈 BULL_ANY_MID | 63 | ↑32 | ↑1.020 | ↑2d | SQ | +3.0% | 15.19/14.0 | +1.74% | 20% |
| [GYFTR](https://in.tradingview.com/chart/?symbol=NSE:GYFTR)<br><sub>📶W9 · ↓CMF5d</sub> | ✓ SAFE | Gift card platform, digital commerce, urban consumers | 📈 BULL_ANY_MID | 58 | ↑50 | ↓1.003 | ↓2d | SQ | +2.1% | 1.98/-0.67 | -0.83% | 20% |
| [HAWKINCOOK](https://in.tradingview.com/chart/?symbol=NSE:HAWKINCOOK)<br><sub>📶W9 · ↓CMF30d</sub> | ⚠ CAUTION | Pressure cookers and cookware for Indian households | 📈 BULL_ANY_MID | 50 | ↑50 | ↑1.006 | ↑25d | SQ | +9.2% | 24.97/23.73 | +0.61% | 20% |
| [SHADOWFAX](https://in.tradingview.com/chart/?symbol=NSE:SHADOWFAX)<br><sub>📶W9 · W↑14d · ↑CMF30d</sub> | ✓ SAFE | Last-mile delivery platform for e-commerce merchants | 📈 BULL_ANY_MID | 49 | 🔄50 | ↑1.035 | ↑1d | — | +5.3% | 49.45/49.37 | +5.32% | 20% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>📶W9 · W↑29d · ↑CMF30d</sub> | ✓ SAFE | Coconut oil, hair care, edible oils consumer goods | 📈 BULL_ANY_MID | 35 | 🔄79 | ↑1.018 | ↑31d | — | +23.6% | 43.08/42.44 | +2.10% | 20% |
| [ENRIN](https://in.tradingview.com/chart/?symbol=NSE:ENRIN)<br><sub>📶W9 · W↑23d · ↑CMF9d</sub> | ✓ SAFE | Power generation transmission equipment solutions energy sector | 📈 BULL_ANY_MID | 6 | ↑64 | ↓1.027 | ↑14d | — | +15.7% | 53.27/53.13 | +0.17% | -% |
| [AXISBANK](https://in.tradingview.com/chart/?symbol=NSE:AXISBANK)<br><sub>📶W9 · W↑29d · ↑CMF0d</sub> | ⚠ CAUTION | Private bank retail corporate wholesale lending deposits | 📈 BULL_ANY_MID | 5 | ↑72 | ↑1.028 | ↑28d | — | +21.4% | 51.86/51.75 | +3.03% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:SAPPHIRE,NSE:BANCOINDIA,NSE:ISGEC,NSE:AJAXENGG,NSE:GHCLTEXTIL,NSE:MINDACORP,NSE:NUVOCO,NSE:M&M,NSE:ASIANPAINT,NSE:PHOENIXLTD,NSE:LOTUSDEV,NSE:SUMMITSEC,NSE:GYFTR,NSE:HAWKINCOOK,NSE:SHADOWFAX,NSE:MARICO,NSE:ENRIN,NSE:AXISBANK
```

---

### 📶 RS-CONFIRMED — RS strong (↑) or transitioning (🔄) vs NIFTY MIDSML 400 (36)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [SAPPHIRE](https://in.tradingview.com/chart/?symbol=NSE:SAPPHIRE)<br><sub>📶W9 · W↑5d · ↓CMF6d</sub> | ⚠ CAUTION | KFC Pizza Hut franchisee QSR restaurants India | ⚡ BULL_ANY_PPV | 94 | 🔄58 | ↑1.026 | ↑1d | SQ·PV | +3.9% | 10.8/4.93 | +3.91% | 20% |
| [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA)<br><sub>📶W9 · W↑23d · RVOL81x · ↑CMF0d</sub> | ✓ SAFE | Engine cooling modules and sealing systems for automotive OEMs | ⚡ BULL_ANY_PPV | 89 | 🔄79 | ↑1.100 | ↑1d | SQ·PV | +13.0% | 54.77/42.62 | +12.97% | 20% |
| [ISGEC](https://in.tradingview.com/chart/?symbol=NSE:ISGEC)<br><sub>📶W9 · W↑70d · ↑CMF30d</sub> | ⚠ CAUTION | Heavy machinery manufacturing, process equipment, industrial sector | ⚡ BULL_ANY_PPV | 69 | ↑77 | ↑1.011 | ↑1d | SQ·PV | +1.1% | 10.35/9.27 | +1.14% | 20% |
| [AJAXENGG](https://in.tradingview.com/chart/?symbol=NSE:AJAXENGG)<br><sub>📶W9 · W↑20d · ↑CMF20d</sub> | ✓ SAFE | Concrete mixers, pumps, pavers manufacturing India | ⚡ BULL_ANY_PPV | 63 | ↑66 | ↑1.020 | ↑2d | SQ·PV | +3.2% | 22.2/16.13 | +1.49% | 20% |
| [GHCLTEXTIL](https://in.tradingview.com/chart/?symbol=NSE:GHCLTEXTIL)<br><sub>📶W9 · W↑20d · ↑CMF1d</sub> | ✓ SAFE | Cotton yarn and fabric manufacturing for apparel mills | ⚡ BULL_ANY_PPV | 0 | ↑96 | ↑1.044 | ↑28d | PV | +32.7% | 56.48/53.59 | +1.75% | 20% |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP)<br><sub>📶W9 · W↑23d · 🚀SS · ↓CMF5d</sub> | ✓ SAFE | Automotive components, mechatronics, electronics for vehicles | 📈 BULL_ANY_MID | 99 | 🔄75 | ↑1.014 | ↑1d | SQ | +2.1% | 0.01/-3.44 | +2.13% | 20% |
| [NUVOCO](https://in.tradingview.com/chart/?symbol=NSE:NUVOCO)<br><sub>📶W9 · W↑40d · ↓CMF30d</sub> | ✓ SAFE | Cement and ready-mix concrete producer serving construction | 📈 BULL_ANY_MID | 99 | 🔄69 | ↑1.010 | ↑1d | SQ | +1.3% | 20.03/19.47 | +1.28% | 20% |
| [M&M](https://in.tradingview.com/chart/?symbol=NSE:M&M)<br><sub>📶W9 · W↑29d · ↑CMF27d</sub> | ⚠ CAUTION | Tractors, SUVs, commercial vehicles, farm equipment manufacturing | 📈 BULL_ANY_MID | 94 | 🔄65 | ↑1.019 | ↑1d | SQ | +2.4% | 16.45/14.43 | +2.42% | 20% |
| [ASIANPAINT](https://in.tradingview.com/chart/?symbol=NSE:ASIANPAINT)<br><sub>📶W9 · W↑29d · ↓CMF10d</sub> | ⚠ CAUTION | Paint manufacturer decorative industrial coatings home décor | 📈 BULL_ANY_MID | 94 | 🔄56 | ↑1.017 | ↑1d | SQ | +2.3% | 27.31/23.69 | +2.28% | 20% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>📶W9 · W↑34d · ↓CMF2d</sub> | ✓ SAFE | Retail malls, mixed-use real estate, tier-1 cities | 📈 BULL_ANY_MID | 63 | ↑85 | ↑1.019 | ↑2d | SQ | +2.5% | 25.13/23.1 | +1.58% | 20% |
| [LOTUSDEV](https://in.tradingview.com/chart/?symbol=NSE:LOTUSDEV)<br><sub>📶W9 · 🚀SS · ★ · ↑CMF1d</sub> | ✓ SAFE | Ultra-luxury residential redevelopment projects Mumbai | 📈 BULL_ANY_MID | 63 | ↑92 | ↑1.021 | ↑2d | SQ | +5.1% | -2.03/-9.56 | +1.15% | 20% |
| [SUMMITSEC](https://in.tradingview.com/chart/?symbol=NSE:SUMMITSEC)<br><sub>📶W9 · W↑35d · ↑CMF0d</sub> | ⚠ CAUTION | Securities holding company, NBFC, portfolio management | 📈 BULL_ANY_MID | 63 | ↑32 | ↑1.020 | ↑2d | SQ | +3.0% | 15.19/14.0 | +1.74% | 20% |
| [GYFTR](https://in.tradingview.com/chart/?symbol=NSE:GYFTR)<br><sub>📶W9 · ↓CMF5d</sub> | ✓ SAFE | Gift card platform, digital commerce, urban consumers | 📈 BULL_ANY_MID | 58 | ↑50 | ↓1.003 | ↓2d | SQ | +2.1% | 1.98/-0.67 | -0.83% | 20% |
| [HAWKINCOOK](https://in.tradingview.com/chart/?symbol=NSE:HAWKINCOOK)<br><sub>📶W9 · ↓CMF30d</sub> | ⚠ CAUTION | Pressure cookers and cookware for Indian households | 📈 BULL_ANY_MID | 50 | ↑50 | ↑1.006 | ↑25d | SQ | +9.2% | 24.97/23.73 | +0.61% | 20% |
| [SHADOWFAX](https://in.tradingview.com/chart/?symbol=NSE:SHADOWFAX)<br><sub>📶W9 · W↑14d · ↑CMF30d</sub> | ✓ SAFE | Last-mile delivery platform for e-commerce merchants | 📈 BULL_ANY_MID | 49 | 🔄50 | ↑1.035 | ↑1d | — | +5.3% | 49.45/49.37 | +5.32% | 20% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>📶W9 · W↑29d · ↑CMF30d</sub> | ✓ SAFE | Coconut oil, hair care, edible oils consumer goods | 📈 BULL_ANY_MID | 35 | 🔄79 | ↑1.018 | ↑31d | — | +23.6% | 43.08/42.44 | +2.10% | 20% |
| [ENRIN](https://in.tradingview.com/chart/?symbol=NSE:ENRIN)<br><sub>📶W9 · W↑23d · ↑CMF9d</sub> | ✓ SAFE | Power generation transmission equipment solutions energy sector | 📈 BULL_ANY_MID | 6 | ↑64 | ↓1.027 | ↑14d | — | +15.7% | 53.27/53.13 | +0.17% | -% |
| [AXISBANK](https://in.tradingview.com/chart/?symbol=NSE:AXISBANK)<br><sub>📶W9 · W↑29d · ↑CMF0d</sub> | ⚠ CAUTION | Private bank retail corporate wholesale lending deposits | 📈 BULL_ANY_MID | 5 | ↑72 | ↑1.028 | ↑28d | — | +21.4% | 51.86/51.75 | +3.03% | 20% |
| [PFIZER](https://in.tradingview.com/chart/?symbol=NSE:PFIZER)<br><sub>W↑24d · RVOL17x · ↓CMF8d · DEL93%(T-1)</sub> | ⚠ CAUTION | Pharmaceutical manufacturing vaccines antibiotics oncology drugs India | ⚡ BULL_ANY_PPV | 99 | 🔄20 | ↑1.002 | ↑1d | SQ·PV | +0.8% | -37.5/-41.36 | +0.76% | 20% |
| [AXISCADES](https://in.tradingview.com/chart/?symbol=NSE:AXISCADES)<br><sub>↓CMF9d</sub> | ✓ SAFE | Engineering CAD solutions for automotive OEM suppliers globally | ⚡ BULL_ANY_PPV | 99 | 🔄70 | ↑1.004 | ↑1d | SQ·PV | +0.8% | -2.32/-3.97 | +0.79% | 20% |
| [JMFINANCIL](https://in.tradingview.com/chart/?symbol=NSE:JMFINANCIL)<br><sub>↓CMF5d</sub> | ⚠ CAUTION | Investment banking mortgage lending distressed credit asset management | ⚡ BULL_ANY_PPV | 99 | 🔄24 | ↑1.006 | ↑1d | SQ·PV | +1.8% | -46.45/-47.8 | +1.78% | 20% |
| [TMPV](https://in.tradingview.com/chart/?symbol=NSE:TMPV)<br><sub>↓CMF19d</sub> | ✓ SAFE | Passenger cars and utility vehicles manufacturing India | ⚡ BULL_ANY_PPV | 94 | 🔄11 | ↑1.017 | ↑1d | SQ·PV | +3.3% | -22.01/-25.21 | +3.32% | 20% |
| [DEVYANI](https://in.tradingview.com/chart/?symbol=NSE:DEVYANI)<br><sub>W↑5d · ↑CMF12d</sub> | ✓ SAFE | Yum Brands franchisee, QSR outlets, Indian quick service restaurants | ⚡ BULL_ANY_PPV | 94 | 🔄57 | ↑1.016 | ↑1d | SQ·PV | +2.6% | 12.19/9.69 | +2.59% | 20% |
| [MARKSANS](https://in.tradingview.com/chart/?symbol=NSE:MARKSANS)<br><sub>↓CMF30d</sub> | ✓ SAFE | Generic pharma formulations for US UK Australia Europe markets | ⚡ BULL_ANY_PPV | 54 | 🔄80 | ↑1.020 | ↑1d | PV | +4.2% | -34.1/-38.33 | +4.18% | 20% |
| [DBREALTY](https://in.tradingview.com/chart/?symbol=NSE:DBREALTY)<br><sub>W↑24d · RVOL9x · ↑CMF0d</sub> | ✓ SAFE | Residential commercial real estate developer Mumbai projects | ⚡ BULL_ANY_PPV | 49 | 🔄10 | ↑1.059 | ↑1d | PV | +9.7% | -41.87/-50.12 | +9.68% | 10% 🟩 |
| [EDELWEISS](https://in.tradingview.com/chart/?symbol=NSE:EDELWEISS)<br><sub>↓CMF6d</sub> | ✓ SAFE | Diversified financial services: credit, asset management, insurance | ⚡ BULL_ANY_PPV | 40 | 🔄56 | ↑1.010 | ↓27d | PV | -1.3% | -48.87/-50.11 | +5.14% | 20% |
| [AYE](https://in.tradingview.com/chart/?symbol=NSE:AYE)<br><sub>↓CMF13d</sub> | ✓ SAFE | Micro-enterprise unsecured loans, working capital NBFC | ⚡ BULL_ANY_PPV | 40 | 🔄50 | ↑1.004 | ↓26d | PV | -1.6% | -34.29/-35.85 | +1.68% | 20% |
| [AJANTPHARM](https://in.tradingview.com/chart/?symbol=NSE:AJANTPHARM)<br><sub>↓CMF30d</sub> | ⚠ CAUTION | Branded generic pharmaceuticals formulations Asia Africa markets | 📈 BULL_ANY_MID | 68 | ↑62 | ↑1.003 | ↑2d | SQ | +1.8% | -23.97/-26.1 | +0.20% | 20% |
| [HLEGLAS](https://in.tradingview.com/chart/?symbol=NSE:HLEGLAS)<br><sub>↓CMF30d</sub> | ✓ SAFE | Glass-lined reactors for pharma chemical processing | 📈 BULL_ANY_MID | 59 | 🔄67 | ↑1.015 | ↑1d | — | +2.5% | -18.94/-19.67 | +2.52% | 5% 🟥 |
| [SANDHAR](https://in.tradingview.com/chart/?symbol=NSE:SANDHAR)<br><sub>↑CMF19d</sub> | ✓ SAFE | Automotive safety systems and components manufacturer | 📈 BULL_ANY_MID | 59 | 🔄17 | ↑1.006 | ↑1d | — | +1.7% | -19.39/-20.48 | +1.71% | 20% |
| [KCP](https://in.tradingview.com/chart/?symbol=NSE:KCP)<br><sub>W↑5d · ↓CMF9d · ⚠️TRAP</sub> | ⚠ CAUTION | Cement sugar heavy engineering diversified conglomerate | 📈 BULL_ANY_MID | 58 | ↑31 | ↓1.008 | ↑2d | SQ | +3.4% | -3.01/-7.82 | -0.47% | 20% |
| [ALLTIME](https://in.tradingview.com/chart/?symbol=NSE:ALLTIME)<br><sub>W↑35d · ↓CMF21d</sub> | ⚠ CAUTION | Injection-moulded plastic kitchenware and containers for households | 📈 BULL_ANY_MID | 58 | ↑26 | ↓1.014 | ↑2d | SQ | +5.6% | -26.13/-34.21 | +0.00% | 20% |
| [KISSHT](https://in.tradingview.com/chart/?symbol=NSE:KISSHT)<br><sub>↓CMF30d</sub> | ✓ SAFE | Digital lending platform for mass-market consumption and small business | 📈 BULL_ANY_MID | 51 | 🔄50 | ↑1.002 | ↓9d | — | -1.9% | -36.32/-37.41 | +1.00% | 20% |
| [CHOLAFIN](https://in.tradingview.com/chart/?symbol=NSE:CHOLAFIN)<br><sub>W↑29d · ↑CMF30d</sub> | ✓ SAFE | Vehicle finance and home loans NBFC | 📈 BULL_ANY_MID | 40 | 🔄58 | ↑1.001 | ↓32d | — | +20.6% | -15.86/-15.89 | +0.28% | 20% |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [BUILDPRO](https://in.tradingview.com/chart/?symbol=NSE:BUILDPRO)<br><sub>↑CMF1d</sub> | ✓ SAFE | Building materials retail and distribution, South-West India | 📈 BULL_ANY_MID | 1 | ↑50 | ↑1.032 | ↑19d | — | -10.5% | -41.56/-47.3 | +3.68% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:SAPPHIRE,NSE:BANCOINDIA,NSE:ISGEC,NSE:AJAXENGG,NSE:GHCLTEXTIL,NSE:MINDACORP,NSE:NUVOCO,NSE:M&M,NSE:ASIANPAINT,NSE:PHOENIXLTD,NSE:LOTUSDEV,NSE:SUMMITSEC,NSE:GYFTR,NSE:HAWKINCOOK,NSE:SHADOWFAX,NSE:MARICO,NSE:ENRIN,NSE:AXISBANK,NSE:PFIZER,NSE:AXISCADES,NSE:JMFINANCIL,NSE:TMPV,NSE:DEVYANI,NSE:MARKSANS,NSE:DBREALTY,NSE:EDELWEISS,NSE:AYE,NSE:AJANTPHARM,NSE:HLEGLAS,NSE:SANDHAR,NSE:KCP,NSE:ALLTIME,NSE:KISSHT,NSE:CHOLAFIN,NSE:MOREPENLAB,NSE:BUILDPRO
```

---

### 🎯 SQUEEZE BREAKOUT — WT cross inside active BB-KC squeeze (24)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [SAPPHIRE](https://in.tradingview.com/chart/?symbol=NSE:SAPPHIRE)<br><sub>📶W9 · W↑5d · ↓CMF6d</sub> | ⚠ CAUTION | KFC Pizza Hut franchisee QSR restaurants India | ⚡ BULL_ANY_PPV | 94 | 🔄58 | ↑1.026 | ↑1d | SQ·PV | +3.9% | 10.8/4.93 | +3.91% | 20% |
| [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA)<br><sub>📶W9 · W↑23d · RVOL81x · ↑CMF0d</sub> | ✓ SAFE | Engine cooling modules and sealing systems for automotive OEMs | ⚡ BULL_ANY_PPV | 89 | 🔄79 | ↑1.100 | ↑1d | SQ·PV | +13.0% | 54.77/42.62 | +12.97% | 20% |
| [ISGEC](https://in.tradingview.com/chart/?symbol=NSE:ISGEC)<br><sub>📶W9 · W↑70d · ↑CMF30d</sub> | ⚠ CAUTION | Heavy machinery manufacturing, process equipment, industrial sector | ⚡ BULL_ANY_PPV | 69 | ↑77 | ↑1.011 | ↑1d | SQ·PV | +1.1% | 10.35/9.27 | +1.14% | 20% |
| [AJAXENGG](https://in.tradingview.com/chart/?symbol=NSE:AJAXENGG)<br><sub>📶W9 · W↑20d · ↑CMF20d</sub> | ✓ SAFE | Concrete mixers, pumps, pavers manufacturing India | ⚡ BULL_ANY_PPV | 63 | ↑66 | ↑1.020 | ↑2d | SQ·PV | +3.2% | 22.2/16.13 | +1.49% | 20% |
| [MINDACORP](https://in.tradingview.com/chart/?symbol=NSE:MINDACORP)<br><sub>📶W9 · W↑23d · 🚀SS · ↓CMF5d</sub> | ✓ SAFE | Automotive components, mechatronics, electronics for vehicles | 📈 BULL_ANY_MID | 99 | 🔄75 | ↑1.014 | ↑1d | SQ | +2.1% | 0.01/-3.44 | +2.13% | 20% |
| [NUVOCO](https://in.tradingview.com/chart/?symbol=NSE:NUVOCO)<br><sub>📶W9 · W↑40d · ↓CMF30d</sub> | ✓ SAFE | Cement and ready-mix concrete producer serving construction | 📈 BULL_ANY_MID | 99 | 🔄69 | ↑1.010 | ↑1d | SQ | +1.3% | 20.03/19.47 | +1.28% | 20% |
| [M&M](https://in.tradingview.com/chart/?symbol=NSE:M&M)<br><sub>📶W9 · W↑29d · ↑CMF27d</sub> | ⚠ CAUTION | Tractors, SUVs, commercial vehicles, farm equipment manufacturing | 📈 BULL_ANY_MID | 94 | 🔄65 | ↑1.019 | ↑1d | SQ | +2.4% | 16.45/14.43 | +2.42% | 20% |
| [ASIANPAINT](https://in.tradingview.com/chart/?symbol=NSE:ASIANPAINT)<br><sub>📶W9 · W↑29d · ↓CMF10d</sub> | ⚠ CAUTION | Paint manufacturer decorative industrial coatings home décor | 📈 BULL_ANY_MID | 94 | 🔄56 | ↑1.017 | ↑1d | SQ | +2.3% | 27.31/23.69 | +2.28% | 20% |
| [PHOENIXLTD](https://in.tradingview.com/chart/?symbol=NSE:PHOENIXLTD)<br><sub>📶W9 · W↑34d · ↓CMF2d</sub> | ✓ SAFE | Retail malls, mixed-use real estate, tier-1 cities | 📈 BULL_ANY_MID | 63 | ↑85 | ↑1.019 | ↑2d | SQ | +2.5% | 25.13/23.1 | +1.58% | 20% |
| [LOTUSDEV](https://in.tradingview.com/chart/?symbol=NSE:LOTUSDEV)<br><sub>📶W9 · 🚀SS · ★ · ↑CMF1d</sub> | ✓ SAFE | Ultra-luxury residential redevelopment projects Mumbai | 📈 BULL_ANY_MID | 63 | ↑92 | ↑1.021 | ↑2d | SQ | +5.1% | -2.03/-9.56 | +1.15% | 20% |
| [SUMMITSEC](https://in.tradingview.com/chart/?symbol=NSE:SUMMITSEC)<br><sub>📶W9 · W↑35d · ↑CMF0d</sub> | ⚠ CAUTION | Securities holding company, NBFC, portfolio management | 📈 BULL_ANY_MID | 63 | ↑32 | ↑1.020 | ↑2d | SQ | +3.0% | 15.19/14.0 | +1.74% | 20% |
| [GYFTR](https://in.tradingview.com/chart/?symbol=NSE:GYFTR)<br><sub>📶W9 · ↓CMF5d</sub> | ✓ SAFE | Gift card platform, digital commerce, urban consumers | 📈 BULL_ANY_MID | 58 | ↑50 | ↓1.003 | ↓2d | SQ | +2.1% | 1.98/-0.67 | -0.83% | 20% |
| [HAWKINCOOK](https://in.tradingview.com/chart/?symbol=NSE:HAWKINCOOK)<br><sub>📶W9 · ↓CMF30d</sub> | ⚠ CAUTION | Pressure cookers and cookware for Indian households | 📈 BULL_ANY_MID | 50 | ↑50 | ↑1.006 | ↑25d | SQ | +9.2% | 24.97/23.73 | +0.61% | 20% |
| [PFIZER](https://in.tradingview.com/chart/?symbol=NSE:PFIZER)<br><sub>W↑24d · RVOL17x · ↓CMF8d · DEL93%(T-1)</sub> | ⚠ CAUTION | Pharmaceutical manufacturing vaccines antibiotics oncology drugs India | ⚡ BULL_ANY_PPV | 99 | 🔄20 | ↑1.002 | ↑1d | SQ·PV | +0.8% | -37.5/-41.36 | +0.76% | 20% |
| [AXISCADES](https://in.tradingview.com/chart/?symbol=NSE:AXISCADES)<br><sub>↓CMF9d</sub> | ✓ SAFE | Engineering CAD solutions for automotive OEM suppliers globally | ⚡ BULL_ANY_PPV | 99 | 🔄70 | ↑1.004 | ↑1d | SQ·PV | +0.8% | -2.32/-3.97 | +0.79% | 20% |
| [JMFINANCIL](https://in.tradingview.com/chart/?symbol=NSE:JMFINANCIL)<br><sub>↓CMF5d</sub> | ⚠ CAUTION | Investment banking mortgage lending distressed credit asset management | ⚡ BULL_ANY_PPV | 99 | 🔄24 | ↑1.006 | ↑1d | SQ·PV | +1.8% | -46.45/-47.8 | +1.78% | 20% |
| [TMPV](https://in.tradingview.com/chart/?symbol=NSE:TMPV)<br><sub>↓CMF19d</sub> | ✓ SAFE | Passenger cars and utility vehicles manufacturing India | ⚡ BULL_ANY_PPV | 94 | 🔄11 | ↑1.017 | ↑1d | SQ·PV | +3.3% | -22.01/-25.21 | +3.32% | 20% |
| [DEVYANI](https://in.tradingview.com/chart/?symbol=NSE:DEVYANI)<br><sub>W↑5d · ↑CMF12d</sub> | ✓ SAFE | Yum Brands franchisee, QSR outlets, Indian quick service restaurants | ⚡ BULL_ANY_PPV | 94 | 🔄57 | ↑1.016 | ↑1d | SQ·PV | +2.6% | 12.19/9.69 | +2.59% | 20% |
| [GPIL](https://in.tradingview.com/chart/?symbol=NSE:GPIL)<br><sub>W↑24d · ↑CMF19d</sub> | ✓ SAFE | Steel and sponge iron maker from iron ore mining operations | ⚡ BULL_ANY_PPV | 62 | ↓19 | ↑0.999 | ↓3d | SQ·PV | +0.2% | 3.8/2.29 | +0.19% | 20% |
| [AJANTPHARM](https://in.tradingview.com/chart/?symbol=NSE:AJANTPHARM)<br><sub>↓CMF30d</sub> | ⚠ CAUTION | Branded generic pharmaceuticals formulations Asia Africa markets | 📈 BULL_ANY_MID | 68 | ↑62 | ↑1.003 | ↑2d | SQ | +1.8% | -23.97/-26.1 | +0.20% | 20% |
| [RAJOOENG](https://in.tradingview.com/chart/?symbol=NSE:RAJOOENG)<br><sub>W↑24d · ↓CMF0d</sub> | ✓ SAFE | Plastic extrusion machinery manufacturer for packaging films | 📈 BULL_ANY_MID | 58 | ↓43 | ↓0.999 | ↓2d | SQ | +0.4% | 8.73/3.48 | -1.40% | 20% |
| [KCP](https://in.tradingview.com/chart/?symbol=NSE:KCP)<br><sub>W↑5d · ↓CMF9d · ⚠️TRAP</sub> | ⚠ CAUTION | Cement sugar heavy engineering diversified conglomerate | 📈 BULL_ANY_MID | 58 | ↑31 | ↓1.008 | ↑2d | SQ | +3.4% | -3.01/-7.82 | -0.47% | 20% |
| [ALLTIME](https://in.tradingview.com/chart/?symbol=NSE:ALLTIME)<br><sub>W↑35d · ↓CMF21d</sub> | ⚠ CAUTION | Injection-moulded plastic kitchenware and containers for households | 📈 BULL_ANY_MID | 58 | ↑26 | ↓1.014 | ↑2d | SQ | +5.6% | -26.13/-34.21 | +0.00% | 20% |
| [NAVNETEDUL](https://in.tradingview.com/chart/?symbol=NSE:NAVNETEDUL)<br><sub>↓CMF30d</sub> | ⚠ CAUTION | Educational books stationery publishing school supplies | 📈 BULL_ANY_MID | 45 | ↓24 | ↑0.999 | ↓33d | SQ | -3.1% | -41.27/-43.49 | +0.65% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:SAPPHIRE,NSE:BANCOINDIA,NSE:ISGEC,NSE:AJAXENGG,NSE:MINDACORP,NSE:NUVOCO,NSE:M&M,NSE:ASIANPAINT,NSE:PHOENIXLTD,NSE:LOTUSDEV,NSE:SUMMITSEC,NSE:GYFTR,NSE:HAWKINCOOK,NSE:PFIZER,NSE:AXISCADES,NSE:JMFINANCIL,NSE:TMPV,NSE:DEVYANI,NSE:GPIL,NSE:AJANTPHARM,NSE:RAJOOENG,NSE:KCP,NSE:ALLTIME,NSE:NAVNETEDUL
```

---

### 🔥 MAJOR — PPV confirmed (5)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [GHCLTEXTIL](https://in.tradingview.com/chart/?symbol=NSE:GHCLTEXTIL)<br><sub>📶W9 · W↑20d · ↑CMF1d</sub> | ✓ SAFE | Cotton yarn and fabric manufacturing for apparel mills | ⚡ BULL_ANY_PPV | 0 | ↑96 | ↑1.044 | ↑28d | PV | +32.7% | 56.48/53.59 | +1.75% | 20% |
| [MARKSANS](https://in.tradingview.com/chart/?symbol=NSE:MARKSANS)<br><sub>↓CMF30d</sub> | ✓ SAFE | Generic pharma formulations for US UK Australia Europe markets | ⚡ BULL_ANY_PPV | 54 | 🔄80 | ↑1.020 | ↑1d | PV | +4.2% | -34.1/-38.33 | +4.18% | 20% |
| [DBREALTY](https://in.tradingview.com/chart/?symbol=NSE:DBREALTY)<br><sub>W↑24d · RVOL9x · ↑CMF0d</sub> | ✓ SAFE | Residential commercial real estate developer Mumbai projects | ⚡ BULL_ANY_PPV | 49 | 🔄10 | ↑1.059 | ↑1d | PV | +9.7% | -41.87/-50.12 | +9.68% | 10% 🟩 |
| [EDELWEISS](https://in.tradingview.com/chart/?symbol=NSE:EDELWEISS)<br><sub>↓CMF6d</sub> | ✓ SAFE | Diversified financial services: credit, asset management, insurance | ⚡ BULL_ANY_PPV | 40 | 🔄56 | ↑1.010 | ↓27d | PV | -1.3% | -48.87/-50.11 | +5.14% | 20% |
| [AYE](https://in.tradingview.com/chart/?symbol=NSE:AYE)<br><sub>↓CMF13d</sub> | ✓ SAFE | Micro-enterprise unsecured loans, working capital NBFC | ⚡ BULL_ANY_PPV | 40 | 🔄50 | ↑1.004 | ↓26d | PV | -1.6% | -34.29/-35.85 | +1.68% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:GHCLTEXTIL,NSE:MARKSANS,NSE:DBREALTY,NSE:EDELWEISS,NSE:AYE
```

### 🟢 OVERSOLD — reversal from −53/−60 (6)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [BATAINDIA](https://in.tradingview.com/chart/?symbol=NSE:BATAINDIA)<br><sub>↓CMF8d · 🎯SLING</sub> | ⚠ CAUTION | Footwear manufacturing and retail, consumer discretionary, mass market | 🟢 BULL_OVERSOLD | 5 | ↓20 | ↑0.996 | ↓27d | — | -4.1% | -60.92/-61.57 | +1.15% | 20% |
| [ASIANENE](https://in.tradingview.com/chart/?symbol=NSE:ASIANENE)<br><sub>↓CMF15d · 🎯SLING · ÷DIV</sub> | ✓ SAFE | Seismic acquisition, oilfield services, oil and gas exploration | 🟢 BULL_OVERSOLD | 5 | ↓20 | ↑0.954 | ↓32d | — | -23.8% | -68.3/-68.53 | +0.32% | 20% |
| [GAEL](https://in.tradingview.com/chart/?symbol=NSE:GAEL)<br><sub>↓CMF23d · ⚠️TRAP</sub> | ⚠ CAUTION | Corn starch soya feed cotton yarn edible oils processing | 🟢 BULL_OVERSOLD | 0 | ↓36 | ↓0.980 | ↓25d | — | -11.0% | -60.14/-60.47 | -0.89% | 20% |
| [UEL](https://in.tradingview.com/chart/?symbol=NSE:UEL)<br><sub>↓CMF30d · ⚠️TRAP</sub> | ⚠ CAUTION | Solar power generation and EV manufacturing | 🟢 BULL_OVERSOLD | 0 | ↓55 | ↓0.963 | ↓25d | — | -13.8% | -64.67/-66.35 | -3.70% | 10% 🟩 |
| [VINDHYATEL](https://in.tradingview.com/chart/?symbol=NSE:VINDHYATEL)<br><sub>↓CMF28d · 🎯SLING</sub> | ✓ SAFE | Telecom cables, railway cables, solar cables, EPC projects | 🟡 BULL_OS_L2 | 15 | ↓86 | ↑0.990 | ↓10d | — | -4.5% | -55.26/-56.07 | +0.92% | 20% |
| [TARSONS](https://in.tradingview.com/chart/?symbol=NSE:TARSONS)<br><sub>↓CMF30d · 🎯SLING</sub> | ✓ SAFE | Plastic laboratory consumables and equipment manufacturer India | 🟡 BULL_OS_L2 | 5 | ↓74 | ↑0.984 | ↓21d | — | -10.4% | -54.34/-54.54 | +0.72% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:BATAINDIA,NSE:ASIANENE,NSE:GAEL,NSE:UEL,NSE:VINDHYATEL,NSE:TARSONS
```

### 📈 MID-RANGE — any cross, WT2 > −53, no PPV (12)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [SHADOWFAX](https://in.tradingview.com/chart/?symbol=NSE:SHADOWFAX)<br><sub>📶W9 · W↑14d · ↑CMF30d</sub> | ✓ SAFE | Last-mile delivery platform for e-commerce merchants | 📈 BULL_ANY_MID | 49 | 🔄50 | ↑1.035 | ↑1d | — | +5.3% | 49.45/49.37 | +5.32% | 20% |
| [MARICO](https://in.tradingview.com/chart/?symbol=NSE:MARICO)<br><sub>📶W9 · W↑29d · ↑CMF30d</sub> | ✓ SAFE | Coconut oil, hair care, edible oils consumer goods | 📈 BULL_ANY_MID | 35 | 🔄79 | ↑1.018 | ↑31d | — | +23.6% | 43.08/42.44 | +2.10% | 20% |
| [ENRIN](https://in.tradingview.com/chart/?symbol=NSE:ENRIN)<br><sub>📶W9 · W↑23d · ↑CMF9d</sub> | ✓ SAFE | Power generation transmission equipment solutions energy sector | 📈 BULL_ANY_MID | 6 | ↑64 | ↓1.027 | ↑14d | — | +15.7% | 53.27/53.13 | +0.17% | -% |
| [AXISBANK](https://in.tradingview.com/chart/?symbol=NSE:AXISBANK)<br><sub>📶W9 · W↑29d · ↑CMF0d</sub> | ⚠ CAUTION | Private bank retail corporate wholesale lending deposits | 📈 BULL_ANY_MID | 5 | ↑72 | ↑1.028 | ↑28d | — | +21.4% | 51.86/51.75 | +3.03% | 20% |
| [HLEGLAS](https://in.tradingview.com/chart/?symbol=NSE:HLEGLAS)<br><sub>↓CMF30d</sub> | ✓ SAFE | Glass-lined reactors for pharma chemical processing | 📈 BULL_ANY_MID | 59 | 🔄67 | ↑1.015 | ↑1d | — | +2.5% | -18.94/-19.67 | +2.52% | 5% 🟥 |
| [SANDHAR](https://in.tradingview.com/chart/?symbol=NSE:SANDHAR)<br><sub>↑CMF19d</sub> | ✓ SAFE | Automotive safety systems and components manufacturer | 📈 BULL_ANY_MID | 59 | 🔄17 | ↑1.006 | ↑1d | — | +1.7% | -19.39/-20.48 | +1.71% | 20% |
| [KISSHT](https://in.tradingview.com/chart/?symbol=NSE:KISSHT)<br><sub>↓CMF30d</sub> | ✓ SAFE | Digital lending platform for mass-market consumption and small business | 📈 BULL_ANY_MID | 51 | 🔄50 | ↑1.002 | ↓9d | — | -1.9% | -36.32/-37.41 | +1.00% | 20% |
| [CHOLAFIN](https://in.tradingview.com/chart/?symbol=NSE:CHOLAFIN)<br><sub>W↑29d · ↑CMF30d</sub> | ✓ SAFE | Vehicle finance and home loans NBFC | 📈 BULL_ANY_MID | 40 | 🔄58 | ↑1.001 | ↓32d | — | +20.6% | -15.86/-15.89 | +0.28% | 20% |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [RSL](https://in.tradingview.com/chart/?symbol=NSE:RSL)<br><sub>↓CMF30d · ⚠️TRAP</sub> | ✓ SAFE | Stainless steel bars billets rods domestic international markets | 📈 BULL_ANY_MID | 11 | ↓50 | ↓0.990 | ↓9d | — | -1.2% | -23.65/-24.54 | -0.92% | 20% |
| [SSWL](https://in.tradingview.com/chart/?symbol=NSE:SSWL)<br><sub>↓CMF8d</sub> | ✓ SAFE | Steel and alloy wheel rims manufacturer for automobiles | 📈 BULL_ANY_MID | 5 | ↓97 | ↑0.981 | ↓35d | — | +12.5% | -38.69/-38.86 | +1.77% | 20% |
| [BUILDPRO](https://in.tradingview.com/chart/?symbol=NSE:BUILDPRO)<br><sub>↑CMF1d</sub> | ✓ SAFE | Building materials retail and distribution, South-West India | 📈 BULL_ANY_MID | 1 | ↑50 | ↑1.032 | ↑19d | — | -10.5% | -41.56/-47.3 | +3.68% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:SHADOWFAX,NSE:MARICO,NSE:ENRIN,NSE:AXISBANK,NSE:HLEGLAS,NSE:SANDHAR,NSE:KISSHT,NSE:CHOLAFIN,NSE:MOREPENLAB,NSE:RSL,NSE:SSWL,NSE:BUILDPRO
```

---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
