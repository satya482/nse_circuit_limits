> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# WaveTrend Bull Cross Scan — 2026-12-02
*Generated 2026-12-02 15:48 IST*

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

**Total bull crosses today: 74** · 27 inside active squeeze

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:SALSTEEL,NSE:KALAMANDIR,NSE:NELCAST,NSE:TECHNOE,NSE:VSSL,NSE:ZYDUSLIFE,NSE:MBEL,NSE:PGHL,NSE:VRLLOG,NSE:PARAGMILK,NSE:ORIENTHOT,NSE:TTKHLTCARE,NSE:APLLTD,NSE:TANLA,NSE:DSSL,NSE:IGL,NSE:NILKAMAL,NSE:GREENLAM,NSE:SHADOWFAX,NSE:JKLAKSHMI,NSE:BANCOINDIA,NSE:MAHABANK,NSE:STYLEBAAZA,NSE:LEMONTREE,NSE:AYMSYNTEX,NSE:WINDLAS,NSE:EMUDHRA,NSE:DOLLAR,NSE:CORDELIA,NSE:SUNCLAY,NSE:TCI,NSE:RAMRAT,NSE:IPCALAB,NSE:REFEX,NSE:GMRP&UI,NSE:JBMA,NSE:CMLL,NSE:GRANULES,NSE:STEELCAS,NSE:TIIL,NSE:GMBREW,NSE:XTRANET,NSE:AGI,NSE:KUSUMGAR,NSE:LOTUSDEV,NSE:AVANTIFEED,NSE:IPL,NSE:NATCOPHARM,NSE:MOLDTKPAC,NSE:SIKA,NSE:SAKAR,NSE:AEROENTER,NSE:INDOSTAR,NSE:GALLANTT,NSE:INNOVACAP,NSE:HARIOMPIPE,NSE:NIRLON,NSE:CENTUM,NSE:JSWENERGY,NSE:CRIZAC,NSE:WONDERLA,NSE:KIRLOSBROS,NSE:FEDDERSHOL,NSE:TORNTPOWER,NSE:LLOYDSENGG,NSE:MARKSANS,NSE:HARSHA,NSE:APOLLOPIPE,NSE:JINDALPOLY,NSE:APLAPOLLO,NSE:DCAL,NSE:MAHLOG,NSE:TATAPOWER,NSE:DYCL
```

### 📶 WEEKLY RS GATE — RS ≥ Weekly RS EMA9 (rising) vs NIFTY MIDSML 400 (24)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [SALSTEEL](https://in.tradingview.com/chart/?symbol=NSE:SALSTEEL)<br><sub>📶W9 · ↑CMF0d</sub> | ✓ SAFE | Sponge iron and ferroalloys manufacturer for domestic steel mills | ⚡ BULL_ANY_PPV | 89 | 🔄95 | ↑1.034 | ↑1d | SQ·PV | +4.4% | 4.04/0.01 | +4.39% | 5% 🟥 |
| [KALAMANDIR](https://in.tradingview.com/chart/?symbol=NSE:KALAMANDIR)<br><sub>📶W9 · W↑23d · ↑CMF20d</sub> | ✓ SAFE | Ethnic silk sarees and apparel retail South India | ⚡ BULL_ANY_PPV | 70 | 🔄39 | ↑1.032 | ↑21d | SQ·PV | +42.3% | 40.02/39.28 | +2.89% | 20% |
| [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST)<br><sub>📶W9 · W↑48d · 🚀SS·21x · ↓CMF1d</sub> | ✓ SAFE | Iron castings for commercial vehicles and tractors | ⚡ BULL_ANY_PPV | 54 | 🔄85 | ↑1.029 | ↑1d | PV | +5.7% | 2.63/-2.8 | +5.70% | 20% |
| [TECHNOE](https://in.tradingview.com/chart/?symbol=NSE:TECHNOE)<br><sub>📶W9 · W↑17d · RVOL53x · ↑CMF0d</sub> | ✓ SAFE | Power infrastructure EPC contractor for generation and transmission | ⚡ BULL_ANY_PPV | 49 | 🔄42 | ↑1.061 | ↑1d | PV | +8.4% | -11.71/-20.6 | +8.37% | 20% |
| [VSSL](https://in.tradingview.com/chart/?symbol=NSE:VSSL)<br><sub>📶W9 · ↑CMF6d</sub> | ✓ SAFE | Alloy steel bars billets automotive OEM supplier | 📈 BULL_ANY_MID | 99 | 🔄84 | ↑1.009 | ↑1d | SQ | +1.3% | 6.84/6.19 | +1.32% | 20% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>📶W9 · ↓CMF4d</sub> | ✓ SAFE | Pharma generics branded drugs consumer health manufacturing | 📈 BULL_ANY_MID | 98 | 🔄76 | ↑1.006 | ↑2d | SQ | +1.8% | 0.6/-0.42 | +0.30% | 20% |
| [MBEL](https://in.tradingview.com/chart/?symbol=NSE:MBEL)<br><sub>📶W9 · W↑43d · ↑CMF30d</sub> | ✓ SAFE | Structural steel components, PEB roofing, industrial manufacturing solutions | 📈 BULL_ANY_MID | 94 | 🔄51 | ↑1.020 | ↑1d | SQ | +2.5% | -1.3/-3.83 | +2.53% | 20% |
| [PGHL](https://in.tradingview.com/chart/?symbol=NSE:PGHL)<br><sub>📶W9 · W↑23d · ↓CMF4d</sub> | ⚠ CAUTION | Vitamins minerals supplements healthcare products consumer wellness | 📈 BULL_ANY_MID | 86 | 🔄57 | ↑1.016 | ↑9d | SQ | +4.5% | 22.53/19.87 | +1.58% | 20% |
| [VRLLOG](https://in.tradingview.com/chart/?symbol=NSE:VRLLOG)<br><sub>📶W9 · W↑23d · ↓CMF0d</sub> | ✓ SAFE | Surface transport and logistics, pan-India goods movement | 📈 BULL_ANY_MID | 63 | ↑81 | ↑1.026 | ↑2d | SQ | +7.2% | 10.49/8.29 | +0.88% | 20% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>📶W9 · W↑17d · ↑CMF20d</sub> | ✓ SAFE | Cow milk processing, branded dairy products, Indian consumers | 📈 BULL_ANY_MID | 58 | ↑89 | ↓1.012 | ↑2d | SQ | +4.4% | 22.44/21.52 | -1.55% | 20% |
| [ORIENTHOT](https://in.tradingview.com/chart/?symbol=NSE:ORIENTHOT)<br><sub>📶W9 · W↑38d · ↓CMF0d</sub> | ✓ SAFE | Taj-branded hotels, resorts, Southern India hospitality operations | 📈 BULL_ANY_MID | 57 | ↑95 | ↓1.018 | ↑3d | SQ | +4.1% | 47.96/45.9 | -1.13% | 20% |
| [TTKHLTCARE](https://in.tradingview.com/chart/?symbol=NSE:TTKHLTCARE)<br><sub>📶W9 · W↑8d · 🚀SS · ↑CMF11d</sub> | ✓ SAFE | Condoms, medical devices, animal health, OTC consumer brands | 📈 BULL_ANY_MID | 48 | 🔄63 | ↑1.015 | ↑12d | — | +14.7% | 23.79/23.13 | +0.85% | 20% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>📶W9 · W↑23d · 🚀SS · ↓CMF4d</sub> | ✓ SAFE | Generic drugs and APIs for global markets | 📈 BULL_ANY_MID | 35 | 🔄88 | ↑1.025 | ↑25d | — | +34.2% | 33.05/31.07 | +2.47% | 20% |
| [TANLA](https://in.tradingview.com/chart/?symbol=NSE:TANLA)<br><sub>📶W9 · W↑38d · ↑CMF15d</sub> | ✓ SAFE | SMS and voice messaging platform for enterprise communications | 📈 BULL_ANY_MID | 29 | ↑86 | ↑1.014 | ↑1d | — | +0.7% | -1.48/-1.61 | +0.70% | 20% |
| [DSSL](https://in.tradingview.com/chart/?symbol=NSE:DSSL)<br><sub>📶W9 · W↑17d · 🚀SS · ↓CMF30d</sub> | ✓ SAFE | IT infrastructure integration, cloud, networking for BFSI | 📈 BULL_ANY_MID | 23 | ↑58 | ↑1.021 | ↑2d | — | +4.4% | 3.83/-0.9 | +0.75% | 20% |
| [IGL](https://in.tradingview.com/chart/?symbol=NSE:IGL)<br><sub>📶W9 · W↑17d · ↑CMF30d</sub> | ⚠ CAUTION | Natural gas distribution Delhi NCR transport domestic industrial | 📈 BULL_ANY_MID | 18 | ↑37 | ↓1.018 | ↑2d | — | +3.5% | 29.05/26.05 | +0.29% | 20% |
| [NILKAMAL](https://in.tradingview.com/chart/?symbol=NSE:NILKAMAL)<br><sub>📶W9 · ↓CMF0d</sub> | ✓ SAFE | Plastic furniture, storage, material handling solutions, households and offices | 📈 BULL_ANY_MID | 18 | ↓85 | ↓0.998 | ↓2d | — | +2.7% | -7.55/-7.6 | -1.04% | 20% |
| [GREENLAM](https://in.tradingview.com/chart/?symbol=NSE:GREENLAM)<br><sub>📶W9 · W↑13d · 🚀SS · ↑CMF10d</sub> | ✓ SAFE | Laminates and veneers for furniture and construction surfaces | 📈 BULL_ANY_MID | 18 | ↑46 | ↑1.048 | ↑2d | — | +7.4% | 26.57/18.08 | +4.15% | 20% |
| [SHADOWFAX](https://in.tradingview.com/chart/?symbol=NSE:SHADOWFAX)<br><sub>📶W9 · W↑8d · ↑CMF30d</sub> | ✓ SAFE | Last-mile delivery platform for e-commerce merchants | 📈 BULL_ANY_MID | 7 | ↑50 | ↓1.015 | ↑13d | — | +10.1% | 57.16/56.65 | -0.13% | 20% |
| [JKLAKSHMI](https://in.tradingview.com/chart/?symbol=NSE:JKLAKSHMI)<br><sub>📶W9 · W↑33d · ↑CMF15d</sub> | ⚠ CAUTION | Integrated cement manufacturer, North West East India | 📈 BULL_ANY_MID | 7 | ↑35 | ↑1.022 | ↑18d | — | +18.4% | 49.52/48.7 | +0.72% | 20% |
| [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA)<br><sub>📶W9 · W↑17d · 🚀SS · ↑CMF17d</sub> | ✓ SAFE | Engine cooling modules and sealing systems for automotive OEMs | 📈 BULL_ANY_MID | 5 | ↑69 | ↑1.021 | ↑23d | — | +23.4% | 40.94/39.3 | +0.93% | 20% |
| [MAHABANK](https://in.tradingview.com/chart/?symbol=NSE:MAHABANK)<br><sub>📶W9 · W↑17d · ★ · ↑CMF26d</sub> | ✓ SAFE | Public sector bank, retail and corporate lending | 📈 BULL_ANY_MID | 0 | ↑88 | ↓1.025 | ↑20d | — | +25.1% | 52.37/51.45 | -0.12% | -% |
| [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA)<br><sub>📶W9 · W↑17d · ★ · ↑CMF17d</sub> | ✓ SAFE | Value fashion apparel retailer Eastern India families | 📈 BULL_ANY_MID | 0 | ↑96 | ↑1.069 | ↑21d | — | +53.8% | 54.55/52.48 | +3.41% | 10% 🟩 |
| [LEMONTREE](https://in.tradingview.com/chart/?symbol=NSE:LEMONTREE)<br><sub>📶W9 · W↑48d · ↓CMF4d</sub> | ✓ SAFE | Mid-market hotel chain business leisure travelers India | 📈 BULL_ANY_MID | 0 | ↑68 | ↓1.012 | ↑23d | — | +15.9% | 49.43/48.93 | -0.98% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:SALSTEEL,NSE:KALAMANDIR,NSE:NELCAST,NSE:TECHNOE,NSE:VSSL,NSE:ZYDUSLIFE,NSE:MBEL,NSE:PGHL,NSE:VRLLOG,NSE:PARAGMILK,NSE:ORIENTHOT,NSE:TTKHLTCARE,NSE:APLLTD,NSE:TANLA,NSE:DSSL,NSE:IGL,NSE:NILKAMAL,NSE:GREENLAM,NSE:SHADOWFAX,NSE:JKLAKSHMI,NSE:BANCOINDIA,NSE:MAHABANK,NSE:STYLEBAAZA,NSE:LEMONTREE
```

---

### 📶 RS-CONFIRMED — RS strong (↑) or transitioning (🔄) vs NIFTY MIDSML 400 (45)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [SALSTEEL](https://in.tradingview.com/chart/?symbol=NSE:SALSTEEL)<br><sub>📶W9 · ↑CMF0d</sub> | ✓ SAFE | Sponge iron and ferroalloys manufacturer for domestic steel mills | ⚡ BULL_ANY_PPV | 89 | 🔄95 | ↑1.034 | ↑1d | SQ·PV | +4.4% | 4.04/0.01 | +4.39% | 5% 🟥 |
| [KALAMANDIR](https://in.tradingview.com/chart/?symbol=NSE:KALAMANDIR)<br><sub>📶W9 · W↑23d · ↑CMF20d</sub> | ✓ SAFE | Ethnic silk sarees and apparel retail South India | ⚡ BULL_ANY_PPV | 70 | 🔄39 | ↑1.032 | ↑21d | SQ·PV | +42.3% | 40.02/39.28 | +2.89% | 20% |
| [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST)<br><sub>📶W9 · W↑48d · 🚀SS·21x · ↓CMF1d</sub> | ✓ SAFE | Iron castings for commercial vehicles and tractors | ⚡ BULL_ANY_PPV | 54 | 🔄85 | ↑1.029 | ↑1d | PV | +5.7% | 2.63/-2.8 | +5.70% | 20% |
| [TECHNOE](https://in.tradingview.com/chart/?symbol=NSE:TECHNOE)<br><sub>📶W9 · W↑17d · RVOL53x · ↑CMF0d</sub> | ✓ SAFE | Power infrastructure EPC contractor for generation and transmission | ⚡ BULL_ANY_PPV | 49 | 🔄42 | ↑1.061 | ↑1d | PV | +8.4% | -11.71/-20.6 | +8.37% | 20% |
| [VSSL](https://in.tradingview.com/chart/?symbol=NSE:VSSL)<br><sub>📶W9 · ↑CMF6d</sub> | ✓ SAFE | Alloy steel bars billets automotive OEM supplier | 📈 BULL_ANY_MID | 99 | 🔄84 | ↑1.009 | ↑1d | SQ | +1.3% | 6.84/6.19 | +1.32% | 20% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>📶W9 · ↓CMF4d</sub> | ✓ SAFE | Pharma generics branded drugs consumer health manufacturing | 📈 BULL_ANY_MID | 98 | 🔄76 | ↑1.006 | ↑2d | SQ | +1.8% | 0.6/-0.42 | +0.30% | 20% |
| [MBEL](https://in.tradingview.com/chart/?symbol=NSE:MBEL)<br><sub>📶W9 · W↑43d · ↑CMF30d</sub> | ✓ SAFE | Structural steel components, PEB roofing, industrial manufacturing solutions | 📈 BULL_ANY_MID | 94 | 🔄51 | ↑1.020 | ↑1d | SQ | +2.5% | -1.3/-3.83 | +2.53% | 20% |
| [PGHL](https://in.tradingview.com/chart/?symbol=NSE:PGHL)<br><sub>📶W9 · W↑23d · ↓CMF4d</sub> | ⚠ CAUTION | Vitamins minerals supplements healthcare products consumer wellness | 📈 BULL_ANY_MID | 86 | 🔄57 | ↑1.016 | ↑9d | SQ | +4.5% | 22.53/19.87 | +1.58% | 20% |
| [VRLLOG](https://in.tradingview.com/chart/?symbol=NSE:VRLLOG)<br><sub>📶W9 · W↑23d · ↓CMF0d</sub> | ✓ SAFE | Surface transport and logistics, pan-India goods movement | 📈 BULL_ANY_MID | 63 | ↑81 | ↑1.026 | ↑2d | SQ | +7.2% | 10.49/8.29 | +0.88% | 20% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>📶W9 · W↑17d · ↑CMF20d</sub> | ✓ SAFE | Cow milk processing, branded dairy products, Indian consumers | 📈 BULL_ANY_MID | 58 | ↑89 | ↓1.012 | ↑2d | SQ | +4.4% | 22.44/21.52 | -1.55% | 20% |
| [ORIENTHOT](https://in.tradingview.com/chart/?symbol=NSE:ORIENTHOT)<br><sub>📶W9 · W↑38d · ↓CMF0d</sub> | ✓ SAFE | Taj-branded hotels, resorts, Southern India hospitality operations | 📈 BULL_ANY_MID | 57 | ↑95 | ↓1.018 | ↑3d | SQ | +4.1% | 47.96/45.9 | -1.13% | 20% |
| [TTKHLTCARE](https://in.tradingview.com/chart/?symbol=NSE:TTKHLTCARE)<br><sub>📶W9 · W↑8d · 🚀SS · ↑CMF11d</sub> | ✓ SAFE | Condoms, medical devices, animal health, OTC consumer brands | 📈 BULL_ANY_MID | 48 | 🔄63 | ↑1.015 | ↑12d | — | +14.7% | 23.79/23.13 | +0.85% | 20% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>📶W9 · W↑23d · 🚀SS · ↓CMF4d</sub> | ✓ SAFE | Generic drugs and APIs for global markets | 📈 BULL_ANY_MID | 35 | 🔄88 | ↑1.025 | ↑25d | — | +34.2% | 33.05/31.07 | +2.47% | 20% |
| [TANLA](https://in.tradingview.com/chart/?symbol=NSE:TANLA)<br><sub>📶W9 · W↑38d · ↑CMF15d</sub> | ✓ SAFE | SMS and voice messaging platform for enterprise communications | 📈 BULL_ANY_MID | 29 | ↑86 | ↑1.014 | ↑1d | — | +0.7% | -1.48/-1.61 | +0.70% | 20% |
| [DSSL](https://in.tradingview.com/chart/?symbol=NSE:DSSL)<br><sub>📶W9 · W↑17d · 🚀SS · ↓CMF30d</sub> | ✓ SAFE | IT infrastructure integration, cloud, networking for BFSI | 📈 BULL_ANY_MID | 23 | ↑58 | ↑1.021 | ↑2d | — | +4.4% | 3.83/-0.9 | +0.75% | 20% |
| [IGL](https://in.tradingview.com/chart/?symbol=NSE:IGL)<br><sub>📶W9 · W↑17d · ↑CMF30d</sub> | ⚠ CAUTION | Natural gas distribution Delhi NCR transport domestic industrial | 📈 BULL_ANY_MID | 18 | ↑37 | ↓1.018 | ↑2d | — | +3.5% | 29.05/26.05 | +0.29% | 20% |
| [GREENLAM](https://in.tradingview.com/chart/?symbol=NSE:GREENLAM)<br><sub>📶W9 · W↑13d · 🚀SS · ↑CMF10d</sub> | ✓ SAFE | Laminates and veneers for furniture and construction surfaces | 📈 BULL_ANY_MID | 18 | ↑46 | ↑1.048 | ↑2d | — | +7.4% | 26.57/18.08 | +4.15% | 20% |
| [SHADOWFAX](https://in.tradingview.com/chart/?symbol=NSE:SHADOWFAX)<br><sub>📶W9 · W↑8d · ↑CMF30d</sub> | ✓ SAFE | Last-mile delivery platform for e-commerce merchants | 📈 BULL_ANY_MID | 7 | ↑50 | ↓1.015 | ↑13d | — | +10.1% | 57.16/56.65 | -0.13% | 20% |
| [JKLAKSHMI](https://in.tradingview.com/chart/?symbol=NSE:JKLAKSHMI)<br><sub>📶W9 · W↑33d · ↑CMF15d</sub> | ⚠ CAUTION | Integrated cement manufacturer, North West East India | 📈 BULL_ANY_MID | 7 | ↑35 | ↑1.022 | ↑18d | — | +18.4% | 49.52/48.7 | +0.72% | 20% |
| [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA)<br><sub>📶W9 · W↑17d · 🚀SS · ↑CMF17d</sub> | ✓ SAFE | Engine cooling modules and sealing systems for automotive OEMs | 📈 BULL_ANY_MID | 5 | ↑69 | ↑1.021 | ↑23d | — | +23.4% | 40.94/39.3 | +0.93% | 20% |
| [MAHABANK](https://in.tradingview.com/chart/?symbol=NSE:MAHABANK)<br><sub>📶W9 · W↑17d · ★ · ↑CMF26d</sub> | ✓ SAFE | Public sector bank, retail and corporate lending | 📈 BULL_ANY_MID | 0 | ↑88 | ↓1.025 | ↑20d | — | +25.1% | 52.37/51.45 | -0.12% | -% |
| [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA)<br><sub>📶W9 · W↑17d · ★ · ↑CMF17d</sub> | ✓ SAFE | Value fashion apparel retailer Eastern India families | 📈 BULL_ANY_MID | 0 | ↑96 | ↑1.069 | ↑21d | — | +53.8% | 54.55/52.48 | +3.41% | 10% 🟩 |
| [LEMONTREE](https://in.tradingview.com/chart/?symbol=NSE:LEMONTREE)<br><sub>📶W9 · W↑48d · ↓CMF4d</sub> | ✓ SAFE | Mid-market hotel chain business leisure travelers India | 📈 BULL_ANY_MID | 0 | ↑68 | ↓1.012 | ↑23d | — | +15.9% | 49.43/48.93 | -0.98% | 20% |
| [AYMSYNTEX](https://in.tradingview.com/chart/?symbol=NSE:AYMSYNTEX)<br><sub>W↑3d · RVOL26x · ↓CMF1d</sub> | ✓ SAFE | Polyester nylon filament yarn manufacturer textile sector | ⚡ BULL_ANY_PPV | 99 | 🔄77 | ↑1.007 | ↑1d | SQ·PV | +2.2% | 6.15/-0.06 | +2.25% | 20% |
| [WINDLAS](https://in.tradingview.com/chart/?symbol=NSE:WINDLAS)<br><sub>↑CMF19d</sub> | ✓ SAFE | Pharma CDMO oral solid liquid dosage forms | ⚡ BULL_ANY_PPV | 94 | 🔄64 | ↑1.017 | ↑1d | SQ·PV | +2.2% | -8.19/-13.3 | +2.25% | 20% |
| [EMUDHRA](https://in.tradingview.com/chart/?symbol=NSE:EMUDHRA)<br><sub>↑CMF3d</sub> | ✓ SAFE | Digital signature certificates and cybersecurity solutions for Indian enterprises | ⚡ BULL_ANY_PPV | 88 | 🔄6 | ↑1.038 | ↑2d | SQ·PV | +6.9% | -21.96/-33.59 | +4.52% | 10% 🟨 |
| [DOLLAR](https://in.tradingview.com/chart/?symbol=NSE:DOLLAR)<br><sub>🚀SS · ↑CMF1d</sub> | ✓ SAFE | Hosiery innerwear knitwear manufacturer organized segment leader | ⚡ BULL_ANY_PPV | 54 | 🔄43 | ↑1.022 | ↑1d | PV | +3.0% | -16.81/-23.96 | +3.01% | 20% |
| [CORDELIA](https://in.tradingview.com/chart/?symbol=NSE:CORDELIA)<br><sub>RVOL11x · ↑CMF0d</sub> | ✓ SAFE | Luxury ocean cruises with Indian cultural immersion experiences | ⚡ BULL_ANY_PPV | 30 | 🔄50 | ↑1.049 | ↑40d | PV | -12.3% | -45.01/-50.91 | +9.74% | 10% 🟩 |
| [IPCALAB](https://in.tradingview.com/chart/?symbol=NSE:IPCALAB)<br><sub>↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Pharma APIs formulations branded generics domestic focus | 🟡 BULL_OS_L2 | 40 | 🔄66 | ↑1.008 | ↓31d | — | +0.3% | -55.77/-59.07 | +4.96% | 20% |
| [CMLL](https://in.tradingview.com/chart/?symbol=NSE:CMLL)<br><sub>🚀SS · ↓CMF14d</sub> | ✓ SAFE | Coal extraction and logistics for mining operators | 📈 BULL_ANY_MID | 99 | 🔄50 | ↑1.011 | ↑1d | SQ | +1.2% | 1.83/1.59 | +1.24% | 20% |
| [GRANULES](https://in.tradingview.com/chart/?symbol=NSE:GRANULES)<br><sub>W↑3d · 🚀SS · ↑CMF18d</sub> | ✓ SAFE | APIs and finished pharmaceutical formulations manufacturer | 📈 BULL_ANY_MID | 98 | 🔄77 | ↑1.012 | ↑2d | SQ | +2.8% | 17.0/16.03 | +1.33% | 20% |
| [STEELCAS](https://in.tradingview.com/chart/?symbol=NSE:STEELCAS)<br><sub>🚀SS · ↑CMF27d</sub> | ⚠ CAUTION | Steel alloy castings for heavy engineering OEMs | 📈 BULL_ANY_MID | 97 | 🔄88 | ↑1.004 | ↓3d | SQ | +3.6% | -3.98/-5.19 | +1.66% | 20% |
| [TIIL](https://in.tradingview.com/chart/?symbol=NSE:TIIL)<br><sub>W↑13d · ↓CMF7d</sub> | ✓ SAFE | Drum closures, scaffolding systems, textiles manufacturing and engineering | 📈 BULL_ANY_MID | 88 | 🔄66 | ↓1.003 | ↑2d | SQ | +1.3% | 13.97/8.99 | -0.22% | 20% |
| [GMBREW](https://in.tradingview.com/chart/?symbol=NSE:GMBREW)<br><sub>W↑13d · ↑CMF4d</sub> | ✓ SAFE | Country liquor and IMFL manufacturer, Maharashtra-based spirits producer | 📈 BULL_ANY_MID | 88 | 🔄30 | ↓1.004 | ↑2d | SQ | +1.4% | 7.31/4.05 | -0.40% | 20% |
| [XTRANET](https://in.tradingview.com/chart/?symbol=NSE:XTRANET)<br><sub>↓CMF22d</sub> | ✓ SAFE | AI cloud transformation, compliance automation, enterprise software | 📈 BULL_ANY_MID | 80 | 🔄50 | ↑1.006 | ↓22d | SQ | -7.7% | -41.58/-42.97 | +1.55% | 5% 🟥 |
| [AGI](https://in.tradingview.com/chart/?symbol=NSE:AGI)<br><sub>↓CMF30d</sub> | ✓ SAFE | Glass bottles, PET containers, closures for beverage pharma | 📈 BULL_ANY_MID | 59 | 🔄53 | ↑1.009 | ↑1d | — | +2.3% | -36.52/-40.32 | +2.32% | 20% |
| [KUSUMGAR](https://in.tradingview.com/chart/?symbol=NSE:KUSUMGAR)<br><sub>↓CMF18d</sub> | ✓ SAFE | Synthetic engineered fabrics polyamide polyester high-performance industrial applications | 📈 BULL_ANY_MID | 59 | 🔄50 | ↑1.008 | ↑1d | — | +1.7% | -36.5/-38.71 | +1.70% | 20% |
| [LOTUSDEV](https://in.tradingview.com/chart/?symbol=NSE:LOTUSDEV)<br><sub>★ · ↑CMF0d</sub> | ✓ SAFE | Ultra-luxury residential redevelopment projects Mumbai | 📈 BULL_ANY_MID | 58 | ↑92 | ↓1.008 | ↓2d | SQ | +4.5% | -28.7/-33.87 | -0.44% | 20% |
| [SAKAR](https://in.tradingview.com/chart/?symbol=NSE:SAKAR)<br><sub>↑CMF3d</sub> | ✓ SAFE | Pharma manufacturing, R&D, therapeutic drugs, domestic market | 📈 BULL_ANY_MID | 54 | 🔄93 | ↑1.024 | ↑1d | — | +3.4% | -14.51/-18.13 | +3.35% | 20% 🟦 |
| [AEROENTER](https://in.tradingview.com/chart/?symbol=NSE:AEROENTER)<br><sub>🚀SS · ↓CMF0d</sub> | ✓ SAFE | Diversified holding company trading merchandise manufacturing leasing assets | 📈 BULL_ANY_MID | 54 | 🔄78 | ↑1.017 | ↑1d | — | +2.5% | 2.72/0.2 | +2.48% | 20% |
| [INDOSTAR](https://in.tradingview.com/chart/?symbol=NSE:INDOSTAR)<br><sub>↑CMF27d</sub> | ✓ SAFE | Commercial vehicle finance NBFC for underserved markets | 📈 BULL_ANY_MID | 54 | 🔄8 | ↑1.021 | ↑1d | — | +1.9% | -23.77/-29.28 | +1.90% | 20% |
| [INNOVACAP](https://in.tradingview.com/chart/?symbol=NSE:INNOVACAP)<br><sub>🚀SS · ↓CMF9d</sub> | ✓ SAFE | Pharma manufacturing, research, contract services, domestic India | 📈 BULL_ANY_MID | 42 | 🔄71 | ↑1.007 | ↓18d | — | -2.1% | -21.93/-25.07 | +2.00% | 20% |
| [HARIOMPIPE](https://in.tradingview.com/chart/?symbol=NSE:HARIOMPIPE)<br><sub>↑CMF22d</sub> | ✓ SAFE | Steel pipe and scaffolding systems manufacturer for construction | 📈 BULL_ANY_MID | 40 | 🔄32 | ↑1.005 | ↓22d | — | +6.4% | -25.8/-27.08 | +1.38% | 20% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>🚀SS · ★ · ↓CMF26d</sub> | ✓ SAFE | Aerospace defense electronics design manufacturing systems | 📈 BULL_ANY_MID | 23 | ↑84 | ↑1.017 | ↑2d | — | +4.3% | -2.59/-5.5 | +0.79% | 20% |
| [WONDERLA](https://in.tradingview.com/chart/?symbol=NSE:WONDERLA)<br><sub>W↑13d · ↑CMF2d</sub> | ⚠ CAUTION | Theme parks and resorts for leisure tourism India | 📈 BULL_ANY_MID | 18 | ↑44 | ↓1.006 | ↑2d | — | +2.0% | -3.47/-7.36 | -0.56% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:SALSTEEL,NSE:KALAMANDIR,NSE:NELCAST,NSE:TECHNOE,NSE:VSSL,NSE:ZYDUSLIFE,NSE:MBEL,NSE:PGHL,NSE:VRLLOG,NSE:PARAGMILK,NSE:ORIENTHOT,NSE:TTKHLTCARE,NSE:APLLTD,NSE:TANLA,NSE:DSSL,NSE:IGL,NSE:GREENLAM,NSE:SHADOWFAX,NSE:JKLAKSHMI,NSE:BANCOINDIA,NSE:MAHABANK,NSE:STYLEBAAZA,NSE:LEMONTREE,NSE:AYMSYNTEX,NSE:WINDLAS,NSE:EMUDHRA,NSE:DOLLAR,NSE:CORDELIA,NSE:IPCALAB,NSE:CMLL,NSE:GRANULES,NSE:STEELCAS,NSE:TIIL,NSE:GMBREW,NSE:XTRANET,NSE:AGI,NSE:KUSUMGAR,NSE:LOTUSDEV,NSE:SAKAR,NSE:AEROENTER,NSE:INDOSTAR,NSE:INNOVACAP,NSE:HARIOMPIPE,NSE:CENTUM,NSE:WONDERLA
```

---

### 🎯 SQUEEZE BREAKOUT — WT cross inside active BB-KC squeeze (27)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [SALSTEEL](https://in.tradingview.com/chart/?symbol=NSE:SALSTEEL)<br><sub>📶W9 · ↑CMF0d</sub> | ✓ SAFE | Sponge iron and ferroalloys manufacturer for domestic steel mills | ⚡ BULL_ANY_PPV | 89 | 🔄95 | ↑1.034 | ↑1d | SQ·PV | +4.4% | 4.04/0.01 | +4.39% | 5% 🟥 |
| [KALAMANDIR](https://in.tradingview.com/chart/?symbol=NSE:KALAMANDIR)<br><sub>📶W9 · W↑23d · ↑CMF20d</sub> | ✓ SAFE | Ethnic silk sarees and apparel retail South India | ⚡ BULL_ANY_PPV | 70 | 🔄39 | ↑1.032 | ↑21d | SQ·PV | +42.3% | 40.02/39.28 | +2.89% | 20% |
| [VSSL](https://in.tradingview.com/chart/?symbol=NSE:VSSL)<br><sub>📶W9 · ↑CMF6d</sub> | ✓ SAFE | Alloy steel bars billets automotive OEM supplier | 📈 BULL_ANY_MID | 99 | 🔄84 | ↑1.009 | ↑1d | SQ | +1.3% | 6.84/6.19 | +1.32% | 20% |
| [ZYDUSLIFE](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSLIFE)<br><sub>📶W9 · ↓CMF4d</sub> | ✓ SAFE | Pharma generics branded drugs consumer health manufacturing | 📈 BULL_ANY_MID | 98 | 🔄76 | ↑1.006 | ↑2d | SQ | +1.8% | 0.6/-0.42 | +0.30% | 20% |
| [MBEL](https://in.tradingview.com/chart/?symbol=NSE:MBEL)<br><sub>📶W9 · W↑43d · ↑CMF30d</sub> | ✓ SAFE | Structural steel components, PEB roofing, industrial manufacturing solutions | 📈 BULL_ANY_MID | 94 | 🔄51 | ↑1.020 | ↑1d | SQ | +2.5% | -1.3/-3.83 | +2.53% | 20% |
| [PGHL](https://in.tradingview.com/chart/?symbol=NSE:PGHL)<br><sub>📶W9 · W↑23d · ↓CMF4d</sub> | ⚠ CAUTION | Vitamins minerals supplements healthcare products consumer wellness | 📈 BULL_ANY_MID | 86 | 🔄57 | ↑1.016 | ↑9d | SQ | +4.5% | 22.53/19.87 | +1.58% | 20% |
| [VRLLOG](https://in.tradingview.com/chart/?symbol=NSE:VRLLOG)<br><sub>📶W9 · W↑23d · ↓CMF0d</sub> | ✓ SAFE | Surface transport and logistics, pan-India goods movement | 📈 BULL_ANY_MID | 63 | ↑81 | ↑1.026 | ↑2d | SQ | +7.2% | 10.49/8.29 | +0.88% | 20% |
| [PARAGMILK](https://in.tradingview.com/chart/?symbol=NSE:PARAGMILK)<br><sub>📶W9 · W↑17d · ↑CMF20d</sub> | ✓ SAFE | Cow milk processing, branded dairy products, Indian consumers | 📈 BULL_ANY_MID | 58 | ↑89 | ↓1.012 | ↑2d | SQ | +4.4% | 22.44/21.52 | -1.55% | 20% |
| [ORIENTHOT](https://in.tradingview.com/chart/?symbol=NSE:ORIENTHOT)<br><sub>📶W9 · W↑38d · ↓CMF0d</sub> | ✓ SAFE | Taj-branded hotels, resorts, Southern India hospitality operations | 📈 BULL_ANY_MID | 57 | ↑95 | ↓1.018 | ↑3d | SQ | +4.1% | 47.96/45.9 | -1.13% | 20% |
| [AYMSYNTEX](https://in.tradingview.com/chart/?symbol=NSE:AYMSYNTEX)<br><sub>W↑3d · RVOL26x · ↓CMF1d</sub> | ✓ SAFE | Polyester nylon filament yarn manufacturer textile sector | ⚡ BULL_ANY_PPV | 99 | 🔄77 | ↑1.007 | ↑1d | SQ·PV | +2.2% | 6.15/-0.06 | +2.25% | 20% |
| [WINDLAS](https://in.tradingview.com/chart/?symbol=NSE:WINDLAS)<br><sub>↑CMF19d</sub> | ✓ SAFE | Pharma CDMO oral solid liquid dosage forms | ⚡ BULL_ANY_PPV | 94 | 🔄64 | ↑1.017 | ↑1d | SQ·PV | +2.2% | -8.19/-13.3 | +2.25% | 20% |
| [EMUDHRA](https://in.tradingview.com/chart/?symbol=NSE:EMUDHRA)<br><sub>↑CMF3d</sub> | ✓ SAFE | Digital signature certificates and cybersecurity solutions for Indian enterprises | ⚡ BULL_ANY_PPV | 88 | 🔄6 | ↑1.038 | ↑2d | SQ·PV | +6.9% | -21.96/-33.59 | +4.52% | 10% 🟨 |
| [RAMRAT](https://in.tradingview.com/chart/?symbol=NSE:RAMRAT)<br><sub>🚀SS · ↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Enameled copper wires for motors and transformers | 🟡 BULL_OS_L2 | 45 | ↓83 | ↑0.995 | ↓55d | SQ | -4.1% | -52.96/-53.1 | +1.17% | 20% |
| [CMLL](https://in.tradingview.com/chart/?symbol=NSE:CMLL)<br><sub>🚀SS · ↓CMF14d</sub> | ✓ SAFE | Coal extraction and logistics for mining operators | 📈 BULL_ANY_MID | 99 | 🔄50 | ↑1.011 | ↑1d | SQ | +1.2% | 1.83/1.59 | +1.24% | 20% |
| [GRANULES](https://in.tradingview.com/chart/?symbol=NSE:GRANULES)<br><sub>W↑3d · 🚀SS · ↑CMF18d</sub> | ✓ SAFE | APIs and finished pharmaceutical formulations manufacturer | 📈 BULL_ANY_MID | 98 | 🔄77 | ↑1.012 | ↑2d | SQ | +2.8% | 17.0/16.03 | +1.33% | 20% |
| [STEELCAS](https://in.tradingview.com/chart/?symbol=NSE:STEELCAS)<br><sub>🚀SS · ↑CMF27d</sub> | ⚠ CAUTION | Steel alloy castings for heavy engineering OEMs | 📈 BULL_ANY_MID | 97 | 🔄88 | ↑1.004 | ↓3d | SQ | +3.6% | -3.98/-5.19 | +1.66% | 20% |
| [TIIL](https://in.tradingview.com/chart/?symbol=NSE:TIIL)<br><sub>W↑13d · ↓CMF7d</sub> | ✓ SAFE | Drum closures, scaffolding systems, textiles manufacturing and engineering | 📈 BULL_ANY_MID | 88 | 🔄66 | ↓1.003 | ↑2d | SQ | +1.3% | 13.97/8.99 | -0.22% | 20% |
| [GMBREW](https://in.tradingview.com/chart/?symbol=NSE:GMBREW)<br><sub>W↑13d · ↑CMF4d</sub> | ✓ SAFE | Country liquor and IMFL manufacturer, Maharashtra-based spirits producer | 📈 BULL_ANY_MID | 88 | 🔄30 | ↓1.004 | ↑2d | SQ | +1.4% | 7.31/4.05 | -0.40% | 20% |
| [XTRANET](https://in.tradingview.com/chart/?symbol=NSE:XTRANET)<br><sub>↓CMF22d</sub> | ✓ SAFE | AI cloud transformation, compliance automation, enterprise software | 📈 BULL_ANY_MID | 80 | 🔄50 | ↑1.006 | ↓22d | SQ | -7.7% | -41.58/-42.97 | +1.55% | 5% 🟥 |
| [LOTUSDEV](https://in.tradingview.com/chart/?symbol=NSE:LOTUSDEV)<br><sub>★ · ↑CMF0d</sub> | ✓ SAFE | Ultra-luxury residential redevelopment projects Mumbai | 📈 BULL_ANY_MID | 58 | ↑92 | ↓1.008 | ↓2d | SQ | +4.5% | -28.7/-33.87 | -0.44% | 20% |
| [AVANTIFEED](https://in.tradingview.com/chart/?symbol=NSE:AVANTIFEED)<br><sub>W↑23d · ↑CMF14d</sub> | ✓ SAFE | Shrimp feed manufacturing, aquaculture processing, export market | 📈 BULL_ANY_MID | 58 | ↓10 | ↓0.998 | ↓2d | SQ | +1.8% | -15.1/-15.89 | -0.65% | 20% |
| [IPL](https://in.tradingview.com/chart/?symbol=NSE:IPL)<br><sub>W↑13d · ↑CMF9d</sub> | ✓ SAFE | Fungicides, APIs, agrochemicals manufacturer for global farmers | 📈 BULL_ANY_MID | 58 | ↓8 | ↓0.995 | ↓2d | SQ | +0.3% | -24.17/-24.28 | -0.74% | 20% |
| [NATCOPHARM](https://in.tradingview.com/chart/?symbol=NSE:NATCOPHARM)<br><sub>W↑23d · ↓CMF12d</sub> | ✓ SAFE | Generic oncology drugs manufacturing for global markets | 📈 BULL_ANY_MID | 57 | ↓30 | ↓0.999 | ↓3d | SQ | +0.6% | -0.54/-2.29 | -0.17% | 20% |
| [MOLDTKPAC](https://in.tradingview.com/chart/?symbol=NSE:MOLDTKPAC)<br><sub>W↑13d · ↑CMF21d · ⚠️TRAP</sub> | ⚠ CAUTION | Injection-molded rigid plastic containers for automotive lubricants paint food | 📈 BULL_ANY_MID | 57 | ↓1 | ↓0.994 | ↑3d | SQ | +2.3% | -9.33/-9.8 | -1.57% | 20% |
| [SIKA](https://in.tradingview.com/chart/?symbol=NSE:SIKA)<br><sub>🚀SS · ↓CMF6d</sub> | ✓ SAFE | Aerospace defense space components systems provider India | 📈 BULL_ANY_MID | 57 | ↓50 | ↑1.000 | ↓8d | SQ | -2.1% | -44.35/-45.82 | +1.37% | 20% |
| [GALLANTT](https://in.tradingview.com/chart/?symbol=NSE:GALLANTT)<br><sub>W↑8d · ↓CMF14d</sub> | ✓ SAFE | Integrated steel manufacturing with mining operations Eastern India | 📈 BULL_ANY_MID | 50 | ↓37 | ↓1.001 | ↑10d | SQ | +1.6% | 10.82/9.9 | -0.44% | 20% 🟦 |
| [NIRLON](https://in.tradingview.com/chart/?symbol=NSE:NIRLON)<br><sub>↑CMF0d</sub> | ⚠ CAUTION | Commercial IT Park developer Mumbai Goregaon | 📈 BULL_ANY_MID | 40 | ↓50 | ↓1.000 | ↓41d | SQ | +5.8% | 19.22/16.53 | +0.00% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:SALSTEEL,NSE:KALAMANDIR,NSE:VSSL,NSE:ZYDUSLIFE,NSE:MBEL,NSE:PGHL,NSE:VRLLOG,NSE:PARAGMILK,NSE:ORIENTHOT,NSE:AYMSYNTEX,NSE:WINDLAS,NSE:EMUDHRA,NSE:RAMRAT,NSE:CMLL,NSE:GRANULES,NSE:STEELCAS,NSE:TIIL,NSE:GMBREW,NSE:XTRANET,NSE:LOTUSDEV,NSE:AVANTIFEED,NSE:IPL,NSE:NATCOPHARM,NSE:MOLDTKPAC,NSE:SIKA,NSE:GALLANTT,NSE:NIRLON
```

---

### 🔥 MAJOR — PPV confirmed (5)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [NELCAST](https://in.tradingview.com/chart/?symbol=NSE:NELCAST)<br><sub>📶W9 · W↑48d · 🚀SS·21x · ↓CMF1d</sub> | ✓ SAFE | Iron castings for commercial vehicles and tractors | ⚡ BULL_ANY_PPV | 54 | 🔄85 | ↑1.029 | ↑1d | PV | +5.7% | 2.63/-2.8 | +5.70% | 20% |
| [TECHNOE](https://in.tradingview.com/chart/?symbol=NSE:TECHNOE)<br><sub>📶W9 · W↑17d · RVOL53x · ↑CMF0d</sub> | ✓ SAFE | Power infrastructure EPC contractor for generation and transmission | ⚡ BULL_ANY_PPV | 49 | 🔄42 | ↑1.061 | ↑1d | PV | +8.4% | -11.71/-20.6 | +8.37% | 20% |
| [DOLLAR](https://in.tradingview.com/chart/?symbol=NSE:DOLLAR)<br><sub>🚀SS · ↑CMF1d</sub> | ✓ SAFE | Hosiery innerwear knitwear manufacturer organized segment leader | ⚡ BULL_ANY_PPV | 54 | 🔄43 | ↑1.022 | ↑1d | PV | +3.0% | -16.81/-23.96 | +3.01% | 20% |
| [CORDELIA](https://in.tradingview.com/chart/?symbol=NSE:CORDELIA)<br><sub>RVOL11x · ↑CMF0d</sub> | ✓ SAFE | Luxury ocean cruises with Indian cultural immersion experiences | ⚡ BULL_ANY_PPV | 30 | 🔄50 | ↑1.049 | ↑40d | PV | -12.3% | -45.01/-50.91 | +9.74% | 10% 🟩 |
| [SUNCLAY](https://in.tradingview.com/chart/?symbol=NSE:SUNCLAY)<br><sub>↓CMF18d · 🎯SLING</sub> | ⚠ CAUTION | Aluminium die-cast components for commercial vehicle engines | ⚡ BULL_ANY_PPV | 10 | ↓11 | ↑0.992 | ↓15d | PV | -3.8% | -53.42/-53.69 | +1.17% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:NELCAST,NSE:TECHNOE,NSE:DOLLAR,NSE:CORDELIA,NSE:SUNCLAY
```

### 🟢 OVERSOLD — reversal from −53/−60 (5)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [TCI](https://in.tradingview.com/chart/?symbol=NSE:TCI)<br><sub>↑CMF0d · 🎯SLING</sub> | ✓ SAFE | Freight logistics, supply chain, multimodal transport services | 🟢 BULL_OVERSOLD | 7 | ↓12 | ↑0.985 | ↓18d | — | -11.8% | -66.1/-68.97 | +1.59% | 20% |
| [IPCALAB](https://in.tradingview.com/chart/?symbol=NSE:IPCALAB)<br><sub>↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Pharma APIs formulations branded generics domestic focus | 🟡 BULL_OS_L2 | 40 | 🔄66 | ↑1.008 | ↓31d | — | +0.3% | -55.77/-59.07 | +4.96% | 20% |
| [REFEX](https://in.tradingview.com/chart/?symbol=NSE:REFEX)<br><sub>↓CMF30d · 🎯SLING</sub> | ✓ SAFE | Refrigerant gases, coal trading, ash handling solutions | 🟡 BULL_OS_L2 | 8 | ↓5 | ↑0.986 | ↓17d | — | -9.0% | -55.11/-55.41 | +1.36% | 20% |
| [GMRP&UI](https://in.tradingview.com/chart/?symbol=NSE:GMRP&UI)<br><sub>↓CMF29d · 🎯SLING</sub> | ✓ SAFE | Power plants, airports, urban infrastructure development, India | 🟡 BULL_OS_L2 | 5 | ↓25 | ↑0.999 | ↓34d | — | -10.8% | -57.7/-59.6 | +1.98% | 20% |
| [JBMA](https://in.tradingview.com/chart/?symbol=NSE:JBMA)<br><sub>↓CMF30d · ⚠️TRAP</sub> | ✓ SAFE | Auto components, EVs, buses, sheet metal tooling | 🟡 BULL_OS_L2 | 2 | ↓9 | ↓0.984 | ↓18d | — | -5.8% | -56.41/-56.8 | -0.83% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:TCI,NSE:IPCALAB,NSE:REFEX,NSE:GMRP&UI,NSE:JBMA
```

### 📈 MID-RANGE — any cross, WT2 > −53, no PPV (37)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [TTKHLTCARE](https://in.tradingview.com/chart/?symbol=NSE:TTKHLTCARE)<br><sub>📶W9 · W↑8d · 🚀SS · ↑CMF11d</sub> | ✓ SAFE | Condoms, medical devices, animal health, OTC consumer brands | 📈 BULL_ANY_MID | 48 | 🔄63 | ↑1.015 | ↑12d | — | +14.7% | 23.79/23.13 | +0.85% | 20% |
| [APLLTD](https://in.tradingview.com/chart/?symbol=NSE:APLLTD)<br><sub>📶W9 · W↑23d · 🚀SS · ↓CMF4d</sub> | ✓ SAFE | Generic drugs and APIs for global markets | 📈 BULL_ANY_MID | 35 | 🔄88 | ↑1.025 | ↑25d | — | +34.2% | 33.05/31.07 | +2.47% | 20% |
| [TANLA](https://in.tradingview.com/chart/?symbol=NSE:TANLA)<br><sub>📶W9 · W↑38d · ↑CMF15d</sub> | ✓ SAFE | SMS and voice messaging platform for enterprise communications | 📈 BULL_ANY_MID | 29 | ↑86 | ↑1.014 | ↑1d | — | +0.7% | -1.48/-1.61 | +0.70% | 20% |
| [DSSL](https://in.tradingview.com/chart/?symbol=NSE:DSSL)<br><sub>📶W9 · W↑17d · 🚀SS · ↓CMF30d</sub> | ✓ SAFE | IT infrastructure integration, cloud, networking for BFSI | 📈 BULL_ANY_MID | 23 | ↑58 | ↑1.021 | ↑2d | — | +4.4% | 3.83/-0.9 | +0.75% | 20% |
| [IGL](https://in.tradingview.com/chart/?symbol=NSE:IGL)<br><sub>📶W9 · W↑17d · ↑CMF30d</sub> | ⚠ CAUTION | Natural gas distribution Delhi NCR transport domestic industrial | 📈 BULL_ANY_MID | 18 | ↑37 | ↓1.018 | ↑2d | — | +3.5% | 29.05/26.05 | +0.29% | 20% |
| [NILKAMAL](https://in.tradingview.com/chart/?symbol=NSE:NILKAMAL)<br><sub>📶W9 · ↓CMF0d</sub> | ✓ SAFE | Plastic furniture, storage, material handling solutions, households and offices | 📈 BULL_ANY_MID | 18 | ↓85 | ↓0.998 | ↓2d | — | +2.7% | -7.55/-7.6 | -1.04% | 20% |
| [GREENLAM](https://in.tradingview.com/chart/?symbol=NSE:GREENLAM)<br><sub>📶W9 · W↑13d · 🚀SS · ↑CMF10d</sub> | ✓ SAFE | Laminates and veneers for furniture and construction surfaces | 📈 BULL_ANY_MID | 18 | ↑46 | ↑1.048 | ↑2d | — | +7.4% | 26.57/18.08 | +4.15% | 20% |
| [SHADOWFAX](https://in.tradingview.com/chart/?symbol=NSE:SHADOWFAX)<br><sub>📶W9 · W↑8d · ↑CMF30d</sub> | ✓ SAFE | Last-mile delivery platform for e-commerce merchants | 📈 BULL_ANY_MID | 7 | ↑50 | ↓1.015 | ↑13d | — | +10.1% | 57.16/56.65 | -0.13% | 20% |
| [JKLAKSHMI](https://in.tradingview.com/chart/?symbol=NSE:JKLAKSHMI)<br><sub>📶W9 · W↑33d · ↑CMF15d</sub> | ⚠ CAUTION | Integrated cement manufacturer, North West East India | 📈 BULL_ANY_MID | 7 | ↑35 | ↑1.022 | ↑18d | — | +18.4% | 49.52/48.7 | +0.72% | 20% |
| [BANCOINDIA](https://in.tradingview.com/chart/?symbol=NSE:BANCOINDIA)<br><sub>📶W9 · W↑17d · 🚀SS · ↑CMF17d</sub> | ✓ SAFE | Engine cooling modules and sealing systems for automotive OEMs | 📈 BULL_ANY_MID | 5 | ↑69 | ↑1.021 | ↑23d | — | +23.4% | 40.94/39.3 | +0.93% | 20% |
| [MAHABANK](https://in.tradingview.com/chart/?symbol=NSE:MAHABANK)<br><sub>📶W9 · W↑17d · ★ · ↑CMF26d</sub> | ✓ SAFE | Public sector bank, retail and corporate lending | 📈 BULL_ANY_MID | 0 | ↑88 | ↓1.025 | ↑20d | — | +25.1% | 52.37/51.45 | -0.12% | -% |
| [STYLEBAAZA](https://in.tradingview.com/chart/?symbol=NSE:STYLEBAAZA)<br><sub>📶W9 · W↑17d · ★ · ↑CMF17d</sub> | ✓ SAFE | Value fashion apparel retailer Eastern India families | 📈 BULL_ANY_MID | 0 | ↑96 | ↑1.069 | ↑21d | — | +53.8% | 54.55/52.48 | +3.41% | 10% 🟩 |
| [LEMONTREE](https://in.tradingview.com/chart/?symbol=NSE:LEMONTREE)<br><sub>📶W9 · W↑48d · ↓CMF4d</sub> | ✓ SAFE | Mid-market hotel chain business leisure travelers India | 📈 BULL_ANY_MID | 0 | ↑68 | ↓1.012 | ↑23d | — | +15.9% | 49.43/48.93 | -0.98% | 20% |
| [AGI](https://in.tradingview.com/chart/?symbol=NSE:AGI)<br><sub>↓CMF30d</sub> | ✓ SAFE | Glass bottles, PET containers, closures for beverage pharma | 📈 BULL_ANY_MID | 59 | 🔄53 | ↑1.009 | ↑1d | — | +2.3% | -36.52/-40.32 | +2.32% | 20% |
| [KUSUMGAR](https://in.tradingview.com/chart/?symbol=NSE:KUSUMGAR)<br><sub>↓CMF18d</sub> | ✓ SAFE | Synthetic engineered fabrics polyamide polyester high-performance industrial applications | 📈 BULL_ANY_MID | 59 | 🔄50 | ↑1.008 | ↑1d | — | +1.7% | -36.5/-38.71 | +1.70% | 20% |
| [SAKAR](https://in.tradingview.com/chart/?symbol=NSE:SAKAR)<br><sub>↑CMF3d</sub> | ✓ SAFE | Pharma manufacturing, R&D, therapeutic drugs, domestic market | 📈 BULL_ANY_MID | 54 | 🔄93 | ↑1.024 | ↑1d | — | +3.4% | -14.51/-18.13 | +3.35% | 20% 🟦 |
| [AEROENTER](https://in.tradingview.com/chart/?symbol=NSE:AEROENTER)<br><sub>🚀SS · ↓CMF0d</sub> | ✓ SAFE | Diversified holding company trading merchandise manufacturing leasing assets | 📈 BULL_ANY_MID | 54 | 🔄78 | ↑1.017 | ↑1d | — | +2.5% | 2.72/0.2 | +2.48% | 20% |
| [INDOSTAR](https://in.tradingview.com/chart/?symbol=NSE:INDOSTAR)<br><sub>↑CMF27d</sub> | ✓ SAFE | Commercial vehicle finance NBFC for underserved markets | 📈 BULL_ANY_MID | 54 | 🔄8 | ↑1.021 | ↑1d | — | +1.9% | -23.77/-29.28 | +1.90% | 20% |
| [INNOVACAP](https://in.tradingview.com/chart/?symbol=NSE:INNOVACAP)<br><sub>🚀SS · ↓CMF9d</sub> | ✓ SAFE | Pharma manufacturing, research, contract services, domestic India | 📈 BULL_ANY_MID | 42 | 🔄71 | ↑1.007 | ↓18d | — | -2.1% | -21.93/-25.07 | +2.00% | 20% |
| [HARIOMPIPE](https://in.tradingview.com/chart/?symbol=NSE:HARIOMPIPE)<br><sub>↑CMF22d</sub> | ✓ SAFE | Steel pipe and scaffolding systems manufacturer for construction | 📈 BULL_ANY_MID | 40 | 🔄32 | ↑1.005 | ↓22d | — | +6.4% | -25.8/-27.08 | +1.38% | 20% |
| [CENTUM](https://in.tradingview.com/chart/?symbol=NSE:CENTUM)<br><sub>🚀SS · ★ · ↓CMF26d</sub> | ✓ SAFE | Aerospace defense electronics design manufacturing systems | 📈 BULL_ANY_MID | 23 | ↑84 | ↑1.017 | ↑2d | — | +4.3% | -2.59/-5.5 | +0.79% | 20% |
| [JSWENERGY](https://in.tradingview.com/chart/?symbol=NSE:JSWENERGY)<br><sub>W↑23d · ↓CMF0d · ⚠️TRAP</sub> | ⚠ CAUTION | Thermal and renewable power generation, transmission, trading | 📈 BULL_ANY_MID | 18 | ↓45 | ↓1.001 | ↓2d | — | +4.0% | -27.89/-31.4 | -1.53% | 20% |
| [CRIZAC](https://in.tradingview.com/chart/?symbol=NSE:CRIZAC)<br><sub>W↑17d · ↓CMF0d · ⚠️TRAP</sub> | ✓ SAFE | EdTech platform connecting students to global universities | 📈 BULL_ANY_MID | 18 | ↓6 | ↓0.987 | ↓2d | — | +0.8% | -34.71/-35.64 | -2.54% | 20% |
| [WONDERLA](https://in.tradingview.com/chart/?symbol=NSE:WONDERLA)<br><sub>W↑13d · ↑CMF2d</sub> | ⚠ CAUTION | Theme parks and resorts for leisure tourism India | 📈 BULL_ANY_MID | 18 | ↑44 | ↓1.006 | ↑2d | — | +2.0% | -3.47/-7.36 | -0.56% | 20% |
| [KIRLOSBROS](https://in.tradingview.com/chart/?symbol=NSE:KIRLOSBROS)<br><sub>🚀SS · ↓CMF2d</sub> | ⚠ CAUTION | Pumps and fluid systems for water infrastructure projects | 📈 BULL_ANY_MID | 16 | ↓30 | ↑0.996 | ↓9d | — | -1.4% | -48.91/-50.09 | +0.45% | 20% |
| [FEDDERSHOL](https://in.tradingview.com/chart/?symbol=NSE:FEDDERSHOL)<br><sub>↓CMF30d · DEL47%</sub> | ✓ SAFE | Investment holding, finance consultancy, project manufacturing operations | 📈 BULL_ANY_MID | 15 | ↓50 | ↑0.994 | ↓10d | — | -4.5% | -30.5/-31.15 | +0.90% | 20% |
| [TORNTPOWER](https://in.tradingview.com/chart/?symbol=NSE:TORNTPOWER)<br><sub>↓CMF13d</sub> | ⚠ CAUTION | Power generation transmission distribution utilities Gujarat Maharashtra | 📈 BULL_ANY_MID | 15 | ↓26 | ↑0.997 | ↓10d | — | -2.5% | -42.61/-44.16 | -0.04% | 20% |
| [LLOYDSENGG](https://in.tradingview.com/chart/?symbol=NSE:LLOYDSENGG)<br><sub>↓CMF28d · ⚠️TRAP</sub> | ✓ SAFE | Heavy equipment manufacturing for oil gas power plants | 📈 BULL_ANY_MID | 10 | ↓86 | ↓0.989 | ↓10d | — | -5.2% | -42.96/-43.62 | -0.83% | 20% |
| [MARKSANS](https://in.tradingview.com/chart/?symbol=NSE:MARKSANS)<br><sub>↓CMF30d</sub> | ✓ SAFE | Generic pharma formulations for US UK Australia Europe markets | 📈 BULL_ANY_MID | 10 | ↓75 | ↑0.986 | ↓15d | — | -9.1% | -48.84/-49.01 | +0.32% | 20% |
| [HARSHA](https://in.tradingview.com/chart/?symbol=NSE:HARSHA)<br><sub>↓CMF0d</sub> | ✓ SAFE | Precision bearing cages manufacturer exports automotive industrial | 📈 BULL_ANY_MID | 10 | ↓64 | ↓1.000 | ↓10d | — | +0.0% | -28.21/-30.07 | -0.23% | 20% |
| [APOLLOPIPE](https://in.tradingview.com/chart/?symbol=NSE:APOLLOPIPE)<br><sub>↓CMF0d</sub> | ✓ SAFE | CPVC UPVC HDPE pipes agriculture water construction | 📈 BULL_ANY_MID | 9 | ↓70 | ↓0.994 | ↓11d | — | -1.7% | -20.44/-21.62 | -0.50% | 20% |
| [JINDALPOLY](https://in.tradingview.com/chart/?symbol=NSE:JINDALPOLY)<br><sub>↓CMF8d · ⚠️TRAP</sub> | ✓ SAFE | BOPET BOPP films manufacturer flexible packaging India | 📈 BULL_ANY_MID | 6 | ↓39 | ↓0.982 | ↓14d | — | -8.0% | -50.64/-51.21 | -0.89% | 20% 🟦 |
| [APLAPOLLO](https://in.tradingview.com/chart/?symbol=NSE:APLAPOLLO)<br><sub>🚀SS · ↓CMF0d</sub> | ✓ SAFE | Structural steel tubes manufacturer for construction infrastructure applications | 📈 BULL_ANY_MID | 5 | ↓12 | ↑0.954 | ↓27d | — | -22.0% | -48.87/-50.63 | +2.05% | 20% |
| [DCAL](https://in.tradingview.com/chart/?symbol=NSE:DCAL)<br><sub>↓CMF12d</sub> | ✓ SAFE | Pharma CDMO contract manufacturing research development services | 📈 BULL_ANY_MID | 5 | ↓2 | ↑0.982 | ↓23d | — | -20.4% | -30.16/-31.1 | +0.36% | 20% |
| [MAHLOG](https://in.tradingview.com/chart/?symbol=NSE:MAHLOG)<br><sub>↓CMF6d</sub> | ✓ SAFE | Supply chain logistics automotive pharma consumer goods | 📈 BULL_ANY_MID | 5 | ↓52 | ↑0.995 | ↓21d | — | -9.6% | -34.38/-35.23 | +0.34% | 20% |
| [TATAPOWER](https://in.tradingview.com/chart/?symbol=NSE:TATAPOWER)<br><sub>↓CMF12d · ⚠️TRAP</sub> | ✓ SAFE | Power generation transmission distribution renewable energy utility | 📈 BULL_ANY_MID | 0 | ↓28 | ↓0.985 | ↓21d | — | -5.3% | -43.65/-44.47 | -1.06% | 20% |
| [DYCL](https://in.tradingview.com/chart/?symbol=NSE:DYCL)<br><sub>↓CMF30d</sub> | ✓ SAFE | Power cables and conductors for energy infrastructure industrial applications | 📈 BULL_ANY_MID | 0 | ↓36 | ↓0.982 | ↓20d | — | -5.9% | -42.49/-43.37 | -0.54% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:TTKHLTCARE,NSE:APLLTD,NSE:TANLA,NSE:DSSL,NSE:IGL,NSE:NILKAMAL,NSE:GREENLAM,NSE:SHADOWFAX,NSE:JKLAKSHMI,NSE:BANCOINDIA,NSE:MAHABANK,NSE:STYLEBAAZA,NSE:LEMONTREE,NSE:AGI,NSE:KUSUMGAR,NSE:SAKAR,NSE:AEROENTER,NSE:INDOSTAR,NSE:INNOVACAP,NSE:HARIOMPIPE,NSE:CENTUM,NSE:JSWENERGY,NSE:CRIZAC,NSE:WONDERLA,NSE:KIRLOSBROS,NSE:FEDDERSHOL,NSE:TORNTPOWER,NSE:LLOYDSENGG,NSE:MARKSANS,NSE:HARSHA,NSE:APOLLOPIPE,NSE:JINDALPOLY,NSE:APLAPOLLO,NSE:DCAL,NSE:MAHLOG,NSE:TATAPOWER,NSE:DYCL
```

---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
