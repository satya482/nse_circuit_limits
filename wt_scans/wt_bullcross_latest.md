> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# WaveTrend Bull Cross Scan — 2026-12-17
*Generated 2026-12-17 15:47 IST*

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

**Total bull crosses today: 71** · 20 inside active squeeze

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:HONASA,NSE:FERMENTA,NSE:PNBGILTS,NSE:APARINDS,NSE:ASHOKA,NSE:ORIENTELEC,NSE:UNICHEMLAB,NSE:INDOBORAX,NSE:AVTNPL,NSE:CHALET,NSE:INOXINDIA,NSE:INDOMIM,NSE:SBILIFE,NSE:UGROCAP,NSE:ERIS,NSE:IPCALAB,NSE:VADILALIND,NSE:NEPHROPLUS,NSE:GVT&D,NSE:PTCIL,NSE:POWERINDIA,NSE:RUSTOMJEE,NSE:BPLPHARMA,NSE:GREAVESCOT,NSE:PGIL,NSE:MANALIPETC,NSE:CGPOWER,NSE:EMIL,NSE:DIAMONDYD,NSE:CMRGREEN,NSE:ASHAPURMIN,NSE:SFL,NSE:SUMICHEM,NSE:MAPMYINDIA,NSE:MAHLIFE,NSE:RAJRATAN,NSE:RUBYMILLS,NSE:GREENPLY,NSE:CHENNPETRO,NSE:MEDIASSIST,NSE:STOVEKRAFT,NSE:SEAMECLTD,NSE:ORISSAMINE,NSE:INDOKEM,NSE:GOCLCORP,NSE:PRABHA,NSE:RRKABEL,NSE:INDOTECH,NSE:REDINGTON,NSE:MANINDS,NSE:FDC,NSE:THERMAX,NSE:TBOTEK,NSE:BETA,NSE:THEJO,NSE:SMCGLOBAL,NSE:TATACAP,NSE:SAIPARENT,NSE:GMRP&UI,NSE:SGFIN,NSE:SGMART,NSE:GRWRHITECH,NSE:MOREPENLAB,NSE:BERGEPAINT,NSE:POWERICA,NSE:CCL,NSE:JAGSNPHARM,NSE:SMARTWORKS,NSE:AIAENG,NSE:BHARTIHEXA,NSE:SOMANYCERA
```

### 📶 WEEKLY RS GATE — RS ≥ Weekly RS EMA9 (rising) vs NIFTY MIDSML 400 (25)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>📶W9 · W↑27d · RVOL14x · ↑CMF24d</sub> | ✓ SAFE | Direct-to-consumer beauty brands targeting millennial Indian consumers | ⚡ BULL_ANY_PPV | 58 | ↑94 | ↑1.039 | ↑2d | SQ·PV | +6.1% | 31.49/29.35 | +4.69% | 20% |
| [FERMENTA](https://in.tradingview.com/chart/?symbol=NSE:FERMENTA)<br><sub>📶W9 · ↓CMF8d · ÷DIV</sub> | ✓ SAFE | Vitamin D3 and enzyme ingredients for pharma nutrition | ⚡ BULL_ANY_PPV | 58 | ↑50 | ↑1.061 | ↑2d | SQ·PV | +10.9% | -10.66/-21.22 | +6.69% | 20% |
| [PNBGILTS](https://in.tradingview.com/chart/?symbol=NSE:PNBGILTS)<br><sub>📶W9 · W↑34d · ↑CMF30d</sub> | ✓ SAFE | Government securities dealer, primary dealer, debt market | ⚡ BULL_ANY_PPV | 55 | ↑65 | ↑1.030 | ↑10d | SQ·PV | +9.2% | 49.08/46.47 | +2.17% | 20% |
| [APARINDS](https://in.tradingview.com/chart/?symbol=NSE:APARINDS)<br><sub>📶W9 · 🚀SS · ↑CMF0d</sub> | ✓ SAFE | Electrical cables, transformers oils, specialty chemicals manufacturing | ⚡ BULL_ANY_PPV | 54 | 🔄79 | ↑1.029 | ↑1d | PV | +5.9% | 10.15/10.05 | +5.90% | 20% |
| [ASHOKA](https://in.tradingview.com/chart/?symbol=NSE:ASHOKA)<br><sub>📶W9 · W↑28d · ↑CMF0d</sub> | ✓ SAFE | Road construction EPC and BOT highway operator | ⚡ BULL_ANY_PPV | 54 | 🔄30 | ↑1.022 | ↑1d | PV | +4.2% | -23.06/-24.61 | +4.16% | 20% |
| [ORIENTELEC](https://in.tradingview.com/chart/?symbol=NSE:ORIENTELEC)<br><sub>📶W9 · RVOL310x · ↑CMF0d</sub> | ✓ SAFE | Fans, lighting, appliances, switchgear for Indian households | ⚡ BULL_ANY_PPV | 49 | 🔄67 | ↑1.059 | ↑1d | PV | +11.7% | -38.07/-45.16 | +11.67% | 20% |
| [UNICHEMLAB](https://in.tradingview.com/chart/?symbol=NSE:UNICHEMLAB)<br><sub>📶W9 · W↑4d · 🚀SS·388x · ↑CMF11d</sub> | ✓ SAFE | Pharma generics APIs contract manufacturing formulations | ⚡ BULL_ANY_PPV | 49 | 🔄80 | ↑1.144 | ↑1d | PV | +20.8% | -20.18/-38.14 | +20.81% | 20% |
| [INDOBORAX](https://in.tradingview.com/chart/?symbol=NSE:INDOBORAX)<br><sub>📶W9 · W↑4d · ↑CMF13d · ÷DIV</sub> | ✓ SAFE | Boron lithium chemicals manufacturer serving industrial pharmaceutical sectors | ⚡ BULL_ANY_PPV | 49 | 🔄79 | ↑1.048 | ↑1d | PV | +8.9% | 6.68/6.63 | +8.90% | 20% |
| [AVTNPL](https://in.tradingview.com/chart/?symbol=NSE:AVTNPL)<br><sub>📶W9 · W↑24d · ↓CMF29d</sub> | ✓ SAFE | Plant-based extracts for food beverage nutraceutical industries | ⚡ BULL_ANY_PPV | 49 | 🔄91 | ↑1.040 | ↑1d | PV | +5.4% | 38.57/37.42 | +5.42% | 20% |
| [CHALET](https://in.tradingview.com/chart/?symbol=NSE:CHALET)<br><sub>📶W9 · W↑18d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Luxury hotel owner operator metro India resorts | ⚡ BULL_ANY_PPV | 5 | ↑69 | ↑1.029 | ↑24d | PV | +12.1% | 51.41/49.72 | +3.42% | 20% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>📶W9 · W↑18d · RVOL12x · ★ · ↑CMF20d</sub> | ✓ SAFE | Cryogenic equipment manufacturer for LNG and industrial gases | ⚡ BULL_ANY_PPV | 0 | ↑96 | ↑1.107 | ↑22d | PV | +39.2% | 64.67/58.74 | +10.67% | 20% |
| [INDOMIM](https://in.tradingview.com/chart/?symbol=NSE:INDOMIM)<br><sub>📶W9 · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Metal injection molding precision components for automotive | ⚡ BULL_ANY_PPV | 0 | ↑50 | ↑1.075 | ↑20d | PV | +30.6% | 62.19/58.59 | +6.83% | 10% 🟩 |
| [SBILIFE](https://in.tradingview.com/chart/?symbol=NSE:SBILIFE)<br><sub>📶W9 · W↑33d · ↑CMF30d</sub> | ⚠ CAUTION | Life insurance products for retail and corporate customers | 📈 BULL_ANY_MID | 69 | ↑48 | ↑1.003 | ↑1d | SQ | +0.3% | -1.3/-3.1 | +0.35% | 20% |
| [UGROCAP](https://in.tradingview.com/chart/?symbol=NSE:UGROCAP)<br><sub>📶W9 · W↑24d · ↑CMF20d</sub> | ✓ SAFE | MSME lending platform, data-driven credit underwriting, small business | 📈 BULL_ANY_MID | 62 | ↑14 | ↑1.011 | ↑8d | SQ | +4.7% | 22.18/20.92 | +0.63% | 20% |
| [ERIS](https://in.tradingview.com/chart/?symbol=NSE:ERIS)<br><sub>📶W9 · W↑34d · ↑CMF1d</sub> | ⚠ CAUTION | Pharma manufacturing, cardiology diabetes gastroenterology dermatology chronic therapies | 📈 BULL_ANY_MID | 61 | ↑37 | ↑1.001 | ↓9d | SQ | +0.3% | -17.8/-19.28 | +0.56% | 20% |
| [IPCALAB](https://in.tradingview.com/chart/?symbol=NSE:IPCALAB)<br><sub>📶W9 · 🚀SS · ↓CMF30d</sub> | ⚠ CAUTION | Pharma APIs formulations branded generics domestic focus | 📈 BULL_ANY_MID | 59 | ↑70 | ↑1.042 | ↑1d | SQ | +5.3% | -12.94/-25.21 | +5.28% | 20% |
| [VADILALIND](https://in.tradingview.com/chart/?symbol=NSE:VADILALIND)<br><sub>📶W9 · W↑14d · ↑CMF6d</sub> | ✓ SAFE | Frozen ice cream and processed foods manufacturer India | 📈 BULL_ANY_MID | 59 | 🔄80 | ↑1.006 | ↑1d | — | +1.3% | 3.95/2.87 | +1.34% | 20% |
| [NEPHROPLUS](https://in.tradingview.com/chart/?symbol=NSE:NEPHROPLUS)<br><sub>📶W9 · W↑18d · ↓CMF7d</sub> | ⚠ CAUTION | Dialysis centers network for kidney failure patients India | 📈 BULL_ANY_MID | 57 | ↑50 | ↓1.010 | ↑3d | SQ | +2.2% | 38.9/36.97 | +0.11% | 20% |
| [GVT&D](https://in.tradingview.com/chart/?symbol=NSE:GVT&D)<br><sub>📶W9 · W↑27d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Power transformers and switchgear for electrical grid infrastructure | 📈 BULL_ANY_MID | 54 | 🔄63 | ↑1.016 | ↑1d | — | +2.9% | -6.59/-6.74 | +2.88% | 20% |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL)<br><sub>📶W9 · ★ · ↑CMF5d</sub> | ✓ SAFE | Precision metal castings for aerospace defense oil gas | 📈 BULL_ANY_MID | 28 | ↑85 | ↑1.010 | ↑2d | — | +2.5% | 14.91/14.85 | +0.63% | 20% |
| [POWERINDIA](https://in.tradingview.com/chart/?symbol=NSE:POWERINDIA)<br><sub>📶W9 · W↑27d · 🚀SS · ↑CMF23d</sub> | ✓ SAFE | Power grid solutions and electrical equipment for utilities | 📈 BULL_ANY_MID | 24 | ↑76 | ↑1.026 | ↑1d | — | +3.4% | 14.97/11.59 | +3.38% | 20% |
| [RUSTOMJEE](https://in.tradingview.com/chart/?symbol=NSE:RUSTOMJEE)<br><sub>📶W9 · W↑34d · ↑CMF11d</sub> | ⚠ CAUTION | Residential real estate developer Mumbai Metropolitan Region | 📈 BULL_ANY_MID | 18 | ↑58 | ↑1.055 | ↑2d | — | +8.2% | 19.48/13.77 | +5.89% | 20% |
| [BPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:BPLPHARMA)<br><sub>📶W9 · ↑CMF13d</sub> | ✓ SAFE | Injectable drugs manufacturer serving hospitals and clinics | 📈 BULL_ANY_MID | 18 | ↑50 | ↓1.050 | ↑2d | — | +12.7% | 39.69/36.95 | -0.12% | 20% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>📶W9 · W↑27d · ↑CMF30d · DEL40%(T-1)</sub> | ✓ SAFE | Engines, electric vehicles, agricultural equipment manufacturer | 📈 BULL_ANY_MID | 0 | ↑99 | ↑1.082 | ↑34d | — | +104.0% | 54.7/53.49 | +7.20% | 20% |
| [PGIL](https://in.tradingview.com/chart/?symbol=NSE:PGIL)<br><sub>📶W9 · W↑19d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Apparel manufacturing and export, global fashion brands | 📈 BULL_ANY_MID | 0 | ↑78 | ↑1.056 | ↑34d | — | +38.3% | 59.71/57.11 | +4.53% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:HONASA,NSE:FERMENTA,NSE:PNBGILTS,NSE:APARINDS,NSE:ASHOKA,NSE:ORIENTELEC,NSE:UNICHEMLAB,NSE:INDOBORAX,NSE:AVTNPL,NSE:CHALET,NSE:INOXINDIA,NSE:INDOMIM,NSE:SBILIFE,NSE:UGROCAP,NSE:ERIS,NSE:IPCALAB,NSE:VADILALIND,NSE:NEPHROPLUS,NSE:GVT&D,NSE:PTCIL,NSE:POWERINDIA,NSE:RUSTOMJEE,NSE:BPLPHARMA,NSE:GREAVESCOT,NSE:PGIL
```

---

### 📶 RS-CONFIRMED — RS strong (↑) or transitioning (🔄) vs NIFTY MIDSML 400 (49)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>📶W9 · W↑27d · RVOL14x · ↑CMF24d</sub> | ✓ SAFE | Direct-to-consumer beauty brands targeting millennial Indian consumers | ⚡ BULL_ANY_PPV | 58 | ↑94 | ↑1.039 | ↑2d | SQ·PV | +6.1% | 31.49/29.35 | +4.69% | 20% |
| [FERMENTA](https://in.tradingview.com/chart/?symbol=NSE:FERMENTA)<br><sub>📶W9 · ↓CMF8d · ÷DIV</sub> | ✓ SAFE | Vitamin D3 and enzyme ingredients for pharma nutrition | ⚡ BULL_ANY_PPV | 58 | ↑50 | ↑1.061 | ↑2d | SQ·PV | +10.9% | -10.66/-21.22 | +6.69% | 20% |
| [PNBGILTS](https://in.tradingview.com/chart/?symbol=NSE:PNBGILTS)<br><sub>📶W9 · W↑34d · ↑CMF30d</sub> | ✓ SAFE | Government securities dealer, primary dealer, debt market | ⚡ BULL_ANY_PPV | 55 | ↑65 | ↑1.030 | ↑10d | SQ·PV | +9.2% | 49.08/46.47 | +2.17% | 20% |
| [APARINDS](https://in.tradingview.com/chart/?symbol=NSE:APARINDS)<br><sub>📶W9 · 🚀SS · ↑CMF0d</sub> | ✓ SAFE | Electrical cables, transformers oils, specialty chemicals manufacturing | ⚡ BULL_ANY_PPV | 54 | 🔄79 | ↑1.029 | ↑1d | PV | +5.9% | 10.15/10.05 | +5.90% | 20% |
| [ASHOKA](https://in.tradingview.com/chart/?symbol=NSE:ASHOKA)<br><sub>📶W9 · W↑28d · ↑CMF0d</sub> | ✓ SAFE | Road construction EPC and BOT highway operator | ⚡ BULL_ANY_PPV | 54 | 🔄30 | ↑1.022 | ↑1d | PV | +4.2% | -23.06/-24.61 | +4.16% | 20% |
| [ORIENTELEC](https://in.tradingview.com/chart/?symbol=NSE:ORIENTELEC)<br><sub>📶W9 · RVOL310x · ↑CMF0d</sub> | ✓ SAFE | Fans, lighting, appliances, switchgear for Indian households | ⚡ BULL_ANY_PPV | 49 | 🔄67 | ↑1.059 | ↑1d | PV | +11.7% | -38.07/-45.16 | +11.67% | 20% |
| [UNICHEMLAB](https://in.tradingview.com/chart/?symbol=NSE:UNICHEMLAB)<br><sub>📶W9 · W↑4d · 🚀SS·388x · ↑CMF11d</sub> | ✓ SAFE | Pharma generics APIs contract manufacturing formulations | ⚡ BULL_ANY_PPV | 49 | 🔄80 | ↑1.144 | ↑1d | PV | +20.8% | -20.18/-38.14 | +20.81% | 20% |
| [INDOBORAX](https://in.tradingview.com/chart/?symbol=NSE:INDOBORAX)<br><sub>📶W9 · W↑4d · ↑CMF13d · ÷DIV</sub> | ✓ SAFE | Boron lithium chemicals manufacturer serving industrial pharmaceutical sectors | ⚡ BULL_ANY_PPV | 49 | 🔄79 | ↑1.048 | ↑1d | PV | +8.9% | 6.68/6.63 | +8.90% | 20% |
| [AVTNPL](https://in.tradingview.com/chart/?symbol=NSE:AVTNPL)<br><sub>📶W9 · W↑24d · ↓CMF29d</sub> | ✓ SAFE | Plant-based extracts for food beverage nutraceutical industries | ⚡ BULL_ANY_PPV | 49 | 🔄91 | ↑1.040 | ↑1d | PV | +5.4% | 38.57/37.42 | +5.42% | 20% |
| [CHALET](https://in.tradingview.com/chart/?symbol=NSE:CHALET)<br><sub>📶W9 · W↑18d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Luxury hotel owner operator metro India resorts | ⚡ BULL_ANY_PPV | 5 | ↑69 | ↑1.029 | ↑24d | PV | +12.1% | 51.41/49.72 | +3.42% | 20% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>📶W9 · W↑18d · RVOL12x · ★ · ↑CMF20d</sub> | ✓ SAFE | Cryogenic equipment manufacturer for LNG and industrial gases | ⚡ BULL_ANY_PPV | 0 | ↑96 | ↑1.107 | ↑22d | PV | +39.2% | 64.67/58.74 | +10.67% | 20% |
| [INDOMIM](https://in.tradingview.com/chart/?symbol=NSE:INDOMIM)<br><sub>📶W9 · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Metal injection molding precision components for automotive | ⚡ BULL_ANY_PPV | 0 | ↑50 | ↑1.075 | ↑20d | PV | +30.6% | 62.19/58.59 | +6.83% | 10% 🟩 |
| [SBILIFE](https://in.tradingview.com/chart/?symbol=NSE:SBILIFE)<br><sub>📶W9 · W↑33d · ↑CMF30d</sub> | ⚠ CAUTION | Life insurance products for retail and corporate customers | 📈 BULL_ANY_MID | 69 | ↑48 | ↑1.003 | ↑1d | SQ | +0.3% | -1.3/-3.1 | +0.35% | 20% |
| [UGROCAP](https://in.tradingview.com/chart/?symbol=NSE:UGROCAP)<br><sub>📶W9 · W↑24d · ↑CMF20d</sub> | ✓ SAFE | MSME lending platform, data-driven credit underwriting, small business | 📈 BULL_ANY_MID | 62 | ↑14 | ↑1.011 | ↑8d | SQ | +4.7% | 22.18/20.92 | +0.63% | 20% |
| [ERIS](https://in.tradingview.com/chart/?symbol=NSE:ERIS)<br><sub>📶W9 · W↑34d · ↑CMF1d</sub> | ⚠ CAUTION | Pharma manufacturing, cardiology diabetes gastroenterology dermatology chronic therapies | 📈 BULL_ANY_MID | 61 | ↑37 | ↑1.001 | ↓9d | SQ | +0.3% | -17.8/-19.28 | +0.56% | 20% |
| [IPCALAB](https://in.tradingview.com/chart/?symbol=NSE:IPCALAB)<br><sub>📶W9 · 🚀SS · ↓CMF30d</sub> | ⚠ CAUTION | Pharma APIs formulations branded generics domestic focus | 📈 BULL_ANY_MID | 59 | ↑70 | ↑1.042 | ↑1d | SQ | +5.3% | -12.94/-25.21 | +5.28% | 20% |
| [VADILALIND](https://in.tradingview.com/chart/?symbol=NSE:VADILALIND)<br><sub>📶W9 · W↑14d · ↑CMF6d</sub> | ✓ SAFE | Frozen ice cream and processed foods manufacturer India | 📈 BULL_ANY_MID | 59 | 🔄80 | ↑1.006 | ↑1d | — | +1.3% | 3.95/2.87 | +1.34% | 20% |
| [NEPHROPLUS](https://in.tradingview.com/chart/?symbol=NSE:NEPHROPLUS)<br><sub>📶W9 · W↑18d · ↓CMF7d</sub> | ⚠ CAUTION | Dialysis centers network for kidney failure patients India | 📈 BULL_ANY_MID | 57 | ↑50 | ↓1.010 | ↑3d | SQ | +2.2% | 38.9/36.97 | +0.11% | 20% |
| [GVT&D](https://in.tradingview.com/chart/?symbol=NSE:GVT&D)<br><sub>📶W9 · W↑27d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Power transformers and switchgear for electrical grid infrastructure | 📈 BULL_ANY_MID | 54 | 🔄63 | ↑1.016 | ↑1d | — | +2.9% | -6.59/-6.74 | +2.88% | 20% |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL)<br><sub>📶W9 · ★ · ↑CMF5d</sub> | ✓ SAFE | Precision metal castings for aerospace defense oil gas | 📈 BULL_ANY_MID | 28 | ↑85 | ↑1.010 | ↑2d | — | +2.5% | 14.91/14.85 | +0.63% | 20% |
| [POWERINDIA](https://in.tradingview.com/chart/?symbol=NSE:POWERINDIA)<br><sub>📶W9 · W↑27d · 🚀SS · ↑CMF23d</sub> | ✓ SAFE | Power grid solutions and electrical equipment for utilities | 📈 BULL_ANY_MID | 24 | ↑76 | ↑1.026 | ↑1d | — | +3.4% | 14.97/11.59 | +3.38% | 20% |
| [RUSTOMJEE](https://in.tradingview.com/chart/?symbol=NSE:RUSTOMJEE)<br><sub>📶W9 · W↑34d · ↑CMF11d</sub> | ⚠ CAUTION | Residential real estate developer Mumbai Metropolitan Region | 📈 BULL_ANY_MID | 18 | ↑58 | ↑1.055 | ↑2d | — | +8.2% | 19.48/13.77 | +5.89% | 20% |
| [BPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:BPLPHARMA)<br><sub>📶W9 · ↑CMF13d</sub> | ✓ SAFE | Injectable drugs manufacturer serving hospitals and clinics | 📈 BULL_ANY_MID | 18 | ↑50 | ↓1.050 | ↑2d | — | +12.7% | 39.69/36.95 | -0.12% | 20% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>📶W9 · W↑27d · ↑CMF30d · DEL40%(T-1)</sub> | ✓ SAFE | Engines, electric vehicles, agricultural equipment manufacturer | 📈 BULL_ANY_MID | 0 | ↑99 | ↑1.082 | ↑34d | — | +104.0% | 54.7/53.49 | +7.20% | 20% |
| [PGIL](https://in.tradingview.com/chart/?symbol=NSE:PGIL)<br><sub>📶W9 · W↑19d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Apparel manufacturing and export, global fashion brands | 📈 BULL_ANY_MID | 0 | ↑78 | ↑1.056 | ↑34d | — | +38.3% | 59.71/57.11 | +4.53% | 20% |
| [MANALIPETC](https://in.tradingview.com/chart/?symbol=NSE:MANALIPETC)<br><sub>🚀SS·24x · ↑CMF0d · 🎯SLING</sub> | ✓ SAFE | Propylene oxide, glycol, polyols manufacturer for industrial chemicals | 🔥 BULL_OS_PPV | 54 | 🔄64 | ↑1.022 | ↑1d | PV | +9.4% | -59.5/-60.31 | +9.45% | 20% |
| [CGPOWER](https://in.tradingview.com/chart/?symbol=NSE:CGPOWER)<br><sub>W↑4d · 🚀SS · ↓CMF5d</sub> | ✓ SAFE | Electrical transformers switchgear distribution equipment utilities industries | ⚡ BULL_ANY_PPV | 94 | 🔄52 | ↑1.015 | ↑1d | SQ·PV | +2.8% | -15.42/-21.28 | +2.78% | 20% |
| [EMIL](https://in.tradingview.com/chart/?symbol=NSE:EMIL)<br><sub>🚀SS·17x · ↑CMF4d · ÷DIV</sub> | ✓ SAFE | Electronics retail chain selling appliances and consumer durables | ⚡ BULL_ANY_PPV | 89 | 🔄67 | ↑1.053 | ↑1d | SQ·PV | +8.5% | -26.38/-33.82 | +8.47% | 20% |
| [DIAMONDYD](https://in.tradingview.com/chart/?symbol=NSE:DIAMONDYD)<br><sub>W↑4d · ↑CMF2d</sub> | ⚠ CAUTION | Potato chips, namkeen, extruded snacks manufacturer for retail consumers | ⚡ BULL_ANY_PPV | 63 | ↑46 | ↑1.016 | ↑2d | SQ·PV | +3.8% | -14.72/-26.94 | +0.52% | 20% |
| [CMRGREEN](https://in.tradingview.com/chart/?symbol=NSE:CMRGREEN)<br><sub>🚀SS·12x · ↓CMF30d</sub> | ✓ SAFE | Recycled aluminium zinc alloys casting Indian manufacturers | ⚡ BULL_ANY_PPV | 59 | 🔄50 | ↑1.005 | ↑1d | PV | +2.1% | -29.65/-38.34 | +2.08% | 20% |
| [ASHAPURMIN](https://in.tradingview.com/chart/?symbol=NSE:ASHAPURMIN)<br><sub>W↑19d · ↓CMF18d</sub> | ✓ SAFE | Bauxite mining processing distribution industrial minerals global | ⚡ BULL_ANY_PPV | 54 | 🔄4 | ↑1.028 | ↑1d | PV | +7.2% | -40.22/-42.12 | +7.25% | 20% |
| [SFL](https://in.tradingview.com/chart/?symbol=NSE:SFL)<br><sub>RVOL30x · ↓CMF6d</sub> | ✓ SAFE | Polyurethane foam and mattresses for Indian consumers | ⚡ BULL_ANY_PPV | 49 | 🔄32 | ↑1.033 | ↑1d | PV | +6.4% | -40.49/-47.05 | +6.40% | 20% |
| [SUMICHEM](https://in.tradingview.com/chart/?symbol=NSE:SUMICHEM)<br><sub>W↑14d · ↑CMF0d</sub> | ⚠ CAUTION | Agrochemicals pesticides fertilizers crop protection formulations | ⚡ BULL_ANY_PPV | 49 | 🔄16 | ↑1.036 | ↑1d | PV | +5.5% | 14.32/14.19 | +5.54% | 20% |
| [MAPMYINDIA](https://in.tradingview.com/chart/?symbol=NSE:MAPMYINDIA)<br><sub>↑CMF0d · 🎯SLING</sub> | ✓ SAFE | Digital mapping geospatial software location intelligence platform | ⚡ BULL_ANY_PPV | 24 | ↑14 | ↑1.028 | ↑1d | PV | +3.8% | -54.4/-59.91 | +3.76% | 20% |
| [MAHLIFE](https://in.tradingview.com/chart/?symbol=NSE:MAHLIFE)<br><sub>↓CMF20d · 🎯SLING</sub> | ⚠ CAUTION | Residential and industrial real estate developer for urban India | 🟢 BULL_OVERSOLD | 80 | 🔄13 | ↑1.003 | ↓26d | SQ | -7.3% | -58.46/-60.41 | +2.66% | 20% |
| [GOCLCORP](https://in.tradingview.com/chart/?symbol=NSE:GOCLCORP)<br><sub>↓CMF10d · 🎯SLING</sub> | ⚠ CAUTION | Detonators, explosives, mining services, infrastructure, real estate | 🟡 BULL_OS_L2 | 35 | 🔄28 | ↑0.998 | ↓31d | — | -5.0% | -58.51/-58.98 | +2.41% | 20% |
| [PRABHA](https://in.tradingview.com/chart/?symbol=NSE:PRABHA)<br><sub>↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | CBM extraction and production, unconventional gas sector | 🟡 BULL_OS_L2 | 35 | 🔄42 | ↑0.998 | ↓21d | — | -11.2% | -57.99/-58.62 | +2.94% | 20% |
| [THERMAX](https://in.tradingview.com/chart/?symbol=NSE:THERMAX)<br><sub>W↑9d · ↓CMF29d</sub> | ✓ SAFE | Boilers, heaters, chillers, power plants, pollution control equipment | 📈 BULL_ANY_MID | 99 | 🔄9 | ↑1.003 | ↑1d | SQ | +1.0% | -29.36/-29.91 | +1.01% | 20% |
| [TBOTEK](https://in.tradingview.com/chart/?symbol=NSE:TBOTEK)<br><sub>↓CMF12d</sub> | ⚠ CAUTION | B2B travel tech platform connecting hotels airlines travel buyers | 📈 BULL_ANY_MID | 99 | 🔄55 | ↑1.004 | ↑1d | SQ | +1.2% | -34.13/-34.96 | +1.16% | 20% |
| [BETA](https://in.tradingview.com/chart/?symbol=NSE:BETA)<br><sub>↓CMF19d · ÷DIV</sub> | ✓ SAFE | Oncology drugs manufacturing domestic and export markets | 📈 BULL_ANY_MID | 94 | 🔄53 | ↑1.015 | ↑1d | SQ | +3.5% | -40.7/-42.7 | +3.49% | 20% |
| [THEJO](https://in.tradingview.com/chart/?symbol=NSE:THEJO)<br><sub>🚀SS · ↓CMF7d</sub> | ⚠ CAUTION | Bulk material handling, mineral processing, corrosion protection engineering | 📈 BULL_ANY_MID | 90 | 🔄63 | ↑1.002 | ↓10d | SQ | -1.8% | -42.53/-44.37 | +1.55% | 20% |
| [SMCGLOBAL](https://in.tradingview.com/chart/?symbol=NSE:SMCGLOBAL)<br><sub>↓CMF30d</sub> | ✓ SAFE | Stock broking insurance financing retail institutional markets | 📈 BULL_ANY_MID | 89 | 🔄76 | ↑1.031 | ↑1d | SQ | +5.0% | -16.92/-20.44 | +5.02% | 20% |
| [TATACAP](https://in.tradingview.com/chart/?symbol=NSE:TATACAP)<br><sub>↑CMF4d</sub> | ⚠ CAUTION | NBFC retail lending corporate advisory Tata Group | 📈 BULL_ANY_MID | 69 | ↑54 | ↑1.003 | ↑1d | SQ | +0.9% | -26.79/-27.66 | +0.95% | 20% |
| [SAIPARENT](https://in.tradingview.com/chart/?symbol=NSE:SAIPARENT)<br><sub>↓CMF30d</sub> | ✓ SAFE | Injectable pharmaceuticals manufacturer serving hospitals and clinics | 📈 BULL_ANY_MID | 69 | ↑50 | ↑1.010 | ↑1d | SQ | +1.2% | -30.59/-38.49 | +1.17% | 20% |
| [SGFIN](https://in.tradingview.com/chart/?symbol=NSE:SGFIN)<br><sub>↓CMF1d</sub> | ✓ SAFE | Supply chain financing NBFC serving logistics and trade | 📈 BULL_ANY_MID | 54 | 🔄84 | ↑1.018 | ↑1d | — | +3.1% | -12.43/-15.34 | +3.11% | 20% |
| [SGMART](https://in.tradingview.com/chart/?symbol=NSE:SGMART)<br><sub>🚀SS · ↓CMF13d · DEL49%(T-1)</sub> | ✓ SAFE | Building materials B2B marketplace connecting manufacturers contractors developers | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.003 | ↓39d | — | +8.1% | -16.62/-16.66 | +2.12% | 20% |
| [GRWRHITECH](https://in.tradingview.com/chart/?symbol=NSE:GRWRHITECH)<br><sub>↓CMF11d · DEL81%(T-1)</sub> | ✓ SAFE | Specialty polyester films for packaging and industrial applications | 📈 BULL_ANY_MID | 40 | 🔄89 | ↑1.004 | ↓32d | — | +4.1% | -36.06/-37.33 | +1.33% | 20% |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄93 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [CCL](https://in.tradingview.com/chart/?symbol=NSE:CCL)<br><sub>W↑9d · ↓CMF17d · ⚠️TRAP</sub> | ⚠ CAUTION | Instant coffee manufacturer, global export, beverage processing | 📈 BULL_ANY_MID | 9 | ↑38 | ↓1.003 | ↑11d | — | +5.4% | 18.85/18.66 | -0.49% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:HONASA,NSE:FERMENTA,NSE:PNBGILTS,NSE:APARINDS,NSE:ASHOKA,NSE:ORIENTELEC,NSE:UNICHEMLAB,NSE:INDOBORAX,NSE:AVTNPL,NSE:CHALET,NSE:INOXINDIA,NSE:INDOMIM,NSE:SBILIFE,NSE:UGROCAP,NSE:ERIS,NSE:IPCALAB,NSE:VADILALIND,NSE:NEPHROPLUS,NSE:GVT&D,NSE:PTCIL,NSE:POWERINDIA,NSE:RUSTOMJEE,NSE:BPLPHARMA,NSE:GREAVESCOT,NSE:PGIL,NSE:MANALIPETC,NSE:CGPOWER,NSE:EMIL,NSE:DIAMONDYD,NSE:CMRGREEN,NSE:ASHAPURMIN,NSE:SFL,NSE:SUMICHEM,NSE:MAPMYINDIA,NSE:MAHLIFE,NSE:GOCLCORP,NSE:PRABHA,NSE:THERMAX,NSE:TBOTEK,NSE:BETA,NSE:THEJO,NSE:SMCGLOBAL,NSE:TATACAP,NSE:SAIPARENT,NSE:SGFIN,NSE:SGMART,NSE:GRWRHITECH,NSE:MOREPENLAB,NSE:CCL
```

---

### 🎯 SQUEEZE BREAKOUT — WT cross inside active BB-KC squeeze (20)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [HONASA](https://in.tradingview.com/chart/?symbol=NSE:HONASA)<br><sub>📶W9 · W↑27d · RVOL14x · ↑CMF24d</sub> | ✓ SAFE | Direct-to-consumer beauty brands targeting millennial Indian consumers | ⚡ BULL_ANY_PPV | 58 | ↑94 | ↑1.039 | ↑2d | SQ·PV | +6.1% | 31.49/29.35 | +4.69% | 20% |
| [FERMENTA](https://in.tradingview.com/chart/?symbol=NSE:FERMENTA)<br><sub>📶W9 · ↓CMF8d · ÷DIV</sub> | ✓ SAFE | Vitamin D3 and enzyme ingredients for pharma nutrition | ⚡ BULL_ANY_PPV | 58 | ↑50 | ↑1.061 | ↑2d | SQ·PV | +10.9% | -10.66/-21.22 | +6.69% | 20% |
| [PNBGILTS](https://in.tradingview.com/chart/?symbol=NSE:PNBGILTS)<br><sub>📶W9 · W↑34d · ↑CMF30d</sub> | ✓ SAFE | Government securities dealer, primary dealer, debt market | ⚡ BULL_ANY_PPV | 55 | ↑65 | ↑1.030 | ↑10d | SQ·PV | +9.2% | 49.08/46.47 | +2.17% | 20% |
| [SBILIFE](https://in.tradingview.com/chart/?symbol=NSE:SBILIFE)<br><sub>📶W9 · W↑33d · ↑CMF30d</sub> | ⚠ CAUTION | Life insurance products for retail and corporate customers | 📈 BULL_ANY_MID | 69 | ↑48 | ↑1.003 | ↑1d | SQ | +0.3% | -1.3/-3.1 | +0.35% | 20% |
| [UGROCAP](https://in.tradingview.com/chart/?symbol=NSE:UGROCAP)<br><sub>📶W9 · W↑24d · ↑CMF20d</sub> | ✓ SAFE | MSME lending platform, data-driven credit underwriting, small business | 📈 BULL_ANY_MID | 62 | ↑14 | ↑1.011 | ↑8d | SQ | +4.7% | 22.18/20.92 | +0.63% | 20% |
| [ERIS](https://in.tradingview.com/chart/?symbol=NSE:ERIS)<br><sub>📶W9 · W↑34d · ↑CMF1d</sub> | ⚠ CAUTION | Pharma manufacturing, cardiology diabetes gastroenterology dermatology chronic therapies | 📈 BULL_ANY_MID | 61 | ↑37 | ↑1.001 | ↓9d | SQ | +0.3% | -17.8/-19.28 | +0.56% | 20% |
| [IPCALAB](https://in.tradingview.com/chart/?symbol=NSE:IPCALAB)<br><sub>📶W9 · 🚀SS · ↓CMF30d</sub> | ⚠ CAUTION | Pharma APIs formulations branded generics domestic focus | 📈 BULL_ANY_MID | 59 | ↑70 | ↑1.042 | ↑1d | SQ | +5.3% | -12.94/-25.21 | +5.28% | 20% |
| [NEPHROPLUS](https://in.tradingview.com/chart/?symbol=NSE:NEPHROPLUS)<br><sub>📶W9 · W↑18d · ↓CMF7d</sub> | ⚠ CAUTION | Dialysis centers network for kidney failure patients India | 📈 BULL_ANY_MID | 57 | ↑50 | ↓1.010 | ↑3d | SQ | +2.2% | 38.9/36.97 | +0.11% | 20% |
| [CGPOWER](https://in.tradingview.com/chart/?symbol=NSE:CGPOWER)<br><sub>W↑4d · 🚀SS · ↓CMF5d</sub> | ✓ SAFE | Electrical transformers switchgear distribution equipment utilities industries | ⚡ BULL_ANY_PPV | 94 | 🔄52 | ↑1.015 | ↑1d | SQ·PV | +2.8% | -15.42/-21.28 | +2.78% | 20% |
| [EMIL](https://in.tradingview.com/chart/?symbol=NSE:EMIL)<br><sub>🚀SS·17x · ↑CMF4d · ÷DIV</sub> | ✓ SAFE | Electronics retail chain selling appliances and consumer durables | ⚡ BULL_ANY_PPV | 89 | 🔄67 | ↑1.053 | ↑1d | SQ·PV | +8.5% | -26.38/-33.82 | +8.47% | 20% |
| [DIAMONDYD](https://in.tradingview.com/chart/?symbol=NSE:DIAMONDYD)<br><sub>W↑4d · ↑CMF2d</sub> | ⚠ CAUTION | Potato chips, namkeen, extruded snacks manufacturer for retail consumers | ⚡ BULL_ANY_PPV | 63 | ↑46 | ↑1.016 | ↑2d | SQ·PV | +3.8% | -14.72/-26.94 | +0.52% | 20% |
| [MAHLIFE](https://in.tradingview.com/chart/?symbol=NSE:MAHLIFE)<br><sub>↓CMF20d · 🎯SLING</sub> | ⚠ CAUTION | Residential and industrial real estate developer for urban India | 🟢 BULL_OVERSOLD | 80 | 🔄13 | ↑1.003 | ↓26d | SQ | -7.3% | -58.46/-60.41 | +2.66% | 20% |
| [THERMAX](https://in.tradingview.com/chart/?symbol=NSE:THERMAX)<br><sub>W↑9d · ↓CMF29d</sub> | ✓ SAFE | Boilers, heaters, chillers, power plants, pollution control equipment | 📈 BULL_ANY_MID | 99 | 🔄9 | ↑1.003 | ↑1d | SQ | +1.0% | -29.36/-29.91 | +1.01% | 20% |
| [TBOTEK](https://in.tradingview.com/chart/?symbol=NSE:TBOTEK)<br><sub>↓CMF12d</sub> | ⚠ CAUTION | B2B travel tech platform connecting hotels airlines travel buyers | 📈 BULL_ANY_MID | 99 | 🔄55 | ↑1.004 | ↑1d | SQ | +1.2% | -34.13/-34.96 | +1.16% | 20% |
| [BETA](https://in.tradingview.com/chart/?symbol=NSE:BETA)<br><sub>↓CMF19d · ÷DIV</sub> | ✓ SAFE | Oncology drugs manufacturing domestic and export markets | 📈 BULL_ANY_MID | 94 | 🔄53 | ↑1.015 | ↑1d | SQ | +3.5% | -40.7/-42.7 | +3.49% | 20% |
| [THEJO](https://in.tradingview.com/chart/?symbol=NSE:THEJO)<br><sub>🚀SS · ↓CMF7d</sub> | ⚠ CAUTION | Bulk material handling, mineral processing, corrosion protection engineering | 📈 BULL_ANY_MID | 90 | 🔄63 | ↑1.002 | ↓10d | SQ | -1.8% | -42.53/-44.37 | +1.55% | 20% |
| [SMCGLOBAL](https://in.tradingview.com/chart/?symbol=NSE:SMCGLOBAL)<br><sub>↓CMF30d</sub> | ✓ SAFE | Stock broking insurance financing retail institutional markets | 📈 BULL_ANY_MID | 89 | 🔄76 | ↑1.031 | ↑1d | SQ | +5.0% | -16.92/-20.44 | +5.02% | 20% |
| [TATACAP](https://in.tradingview.com/chart/?symbol=NSE:TATACAP)<br><sub>↑CMF4d</sub> | ⚠ CAUTION | NBFC retail lending corporate advisory Tata Group | 📈 BULL_ANY_MID | 69 | ↑54 | ↑1.003 | ↑1d | SQ | +0.9% | -26.79/-27.66 | +0.95% | 20% |
| [SAIPARENT](https://in.tradingview.com/chart/?symbol=NSE:SAIPARENT)<br><sub>↓CMF30d</sub> | ✓ SAFE | Injectable pharmaceuticals manufacturer serving hospitals and clinics | 📈 BULL_ANY_MID | 69 | ↑50 | ↑1.010 | ↑1d | SQ | +1.2% | -30.59/-38.49 | +1.17% | 20% |
| [GMRP&UI](https://in.tradingview.com/chart/?symbol=NSE:GMRP&UI)<br><sub>↓CMF30d · ⚠️TRAP</sub> | ✓ SAFE | Power plants, airports, urban infrastructure development, India | 📈 BULL_ANY_MID | 58 | ↓29 | ↓0.999 | ↓2d | SQ | +1.4% | -25.81/-26.73 | -0.23% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:HONASA,NSE:FERMENTA,NSE:PNBGILTS,NSE:SBILIFE,NSE:UGROCAP,NSE:ERIS,NSE:IPCALAB,NSE:NEPHROPLUS,NSE:CGPOWER,NSE:EMIL,NSE:DIAMONDYD,NSE:MAHLIFE,NSE:THERMAX,NSE:TBOTEK,NSE:BETA,NSE:THEJO,NSE:SMCGLOBAL,NSE:TATACAP,NSE:SAIPARENT,NSE:GMRP&UI
```

---

### 🔥 MAJOR — PPV confirmed (15)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [APARINDS](https://in.tradingview.com/chart/?symbol=NSE:APARINDS)<br><sub>📶W9 · 🚀SS · ↑CMF0d</sub> | ✓ SAFE | Electrical cables, transformers oils, specialty chemicals manufacturing | ⚡ BULL_ANY_PPV | 54 | 🔄79 | ↑1.029 | ↑1d | PV | +5.9% | 10.15/10.05 | +5.90% | 20% |
| [ASHOKA](https://in.tradingview.com/chart/?symbol=NSE:ASHOKA)<br><sub>📶W9 · W↑28d · ↑CMF0d</sub> | ✓ SAFE | Road construction EPC and BOT highway operator | ⚡ BULL_ANY_PPV | 54 | 🔄30 | ↑1.022 | ↑1d | PV | +4.2% | -23.06/-24.61 | +4.16% | 20% |
| [ORIENTELEC](https://in.tradingview.com/chart/?symbol=NSE:ORIENTELEC)<br><sub>📶W9 · RVOL310x · ↑CMF0d</sub> | ✓ SAFE | Fans, lighting, appliances, switchgear for Indian households | ⚡ BULL_ANY_PPV | 49 | 🔄67 | ↑1.059 | ↑1d | PV | +11.7% | -38.07/-45.16 | +11.67% | 20% |
| [UNICHEMLAB](https://in.tradingview.com/chart/?symbol=NSE:UNICHEMLAB)<br><sub>📶W9 · W↑4d · 🚀SS·388x · ↑CMF11d</sub> | ✓ SAFE | Pharma generics APIs contract manufacturing formulations | ⚡ BULL_ANY_PPV | 49 | 🔄80 | ↑1.144 | ↑1d | PV | +20.8% | -20.18/-38.14 | +20.81% | 20% |
| [INDOBORAX](https://in.tradingview.com/chart/?symbol=NSE:INDOBORAX)<br><sub>📶W9 · W↑4d · ↑CMF13d · ÷DIV</sub> | ✓ SAFE | Boron lithium chemicals manufacturer serving industrial pharmaceutical sectors | ⚡ BULL_ANY_PPV | 49 | 🔄79 | ↑1.048 | ↑1d | PV | +8.9% | 6.68/6.63 | +8.90% | 20% |
| [AVTNPL](https://in.tradingview.com/chart/?symbol=NSE:AVTNPL)<br><sub>📶W9 · W↑24d · ↓CMF29d</sub> | ✓ SAFE | Plant-based extracts for food beverage nutraceutical industries | ⚡ BULL_ANY_PPV | 49 | 🔄91 | ↑1.040 | ↑1d | PV | +5.4% | 38.57/37.42 | +5.42% | 20% |
| [CHALET](https://in.tradingview.com/chart/?symbol=NSE:CHALET)<br><sub>📶W9 · W↑18d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Luxury hotel owner operator metro India resorts | ⚡ BULL_ANY_PPV | 5 | ↑69 | ↑1.029 | ↑24d | PV | +12.1% | 51.41/49.72 | +3.42% | 20% |
| [INOXINDIA](https://in.tradingview.com/chart/?symbol=NSE:INOXINDIA)<br><sub>📶W9 · W↑18d · RVOL12x · ★ · ↑CMF20d</sub> | ✓ SAFE | Cryogenic equipment manufacturer for LNG and industrial gases | ⚡ BULL_ANY_PPV | 0 | ↑96 | ↑1.107 | ↑22d | PV | +39.2% | 64.67/58.74 | +10.67% | 20% |
| [INDOMIM](https://in.tradingview.com/chart/?symbol=NSE:INDOMIM)<br><sub>📶W9 · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Metal injection molding precision components for automotive | ⚡ BULL_ANY_PPV | 0 | ↑50 | ↑1.075 | ↑20d | PV | +30.6% | 62.19/58.59 | +6.83% | 10% 🟩 |
| [MANALIPETC](https://in.tradingview.com/chart/?symbol=NSE:MANALIPETC)<br><sub>🚀SS·24x · ↑CMF0d · 🎯SLING</sub> | ✓ SAFE | Propylene oxide, glycol, polyols manufacturer for industrial chemicals | 🔥 BULL_OS_PPV | 54 | 🔄64 | ↑1.022 | ↑1d | PV | +9.4% | -59.5/-60.31 | +9.45% | 20% |
| [CMRGREEN](https://in.tradingview.com/chart/?symbol=NSE:CMRGREEN)<br><sub>🚀SS·12x · ↓CMF30d</sub> | ✓ SAFE | Recycled aluminium zinc alloys casting Indian manufacturers | ⚡ BULL_ANY_PPV | 59 | 🔄50 | ↑1.005 | ↑1d | PV | +2.1% | -29.65/-38.34 | +2.08% | 20% |
| [ASHAPURMIN](https://in.tradingview.com/chart/?symbol=NSE:ASHAPURMIN)<br><sub>W↑19d · ↓CMF18d</sub> | ✓ SAFE | Bauxite mining processing distribution industrial minerals global | ⚡ BULL_ANY_PPV | 54 | 🔄4 | ↑1.028 | ↑1d | PV | +7.2% | -40.22/-42.12 | +7.25% | 20% |
| [SFL](https://in.tradingview.com/chart/?symbol=NSE:SFL)<br><sub>RVOL30x · ↓CMF6d</sub> | ✓ SAFE | Polyurethane foam and mattresses for Indian consumers | ⚡ BULL_ANY_PPV | 49 | 🔄32 | ↑1.033 | ↑1d | PV | +6.4% | -40.49/-47.05 | +6.40% | 20% |
| [SUMICHEM](https://in.tradingview.com/chart/?symbol=NSE:SUMICHEM)<br><sub>W↑14d · ↑CMF0d</sub> | ⚠ CAUTION | Agrochemicals pesticides fertilizers crop protection formulations | ⚡ BULL_ANY_PPV | 49 | 🔄16 | ↑1.036 | ↑1d | PV | +5.5% | 14.32/14.19 | +5.54% | 20% |
| [MAPMYINDIA](https://in.tradingview.com/chart/?symbol=NSE:MAPMYINDIA)<br><sub>↑CMF0d · 🎯SLING</sub> | ✓ SAFE | Digital mapping geospatial software location intelligence platform | ⚡ BULL_ANY_PPV | 24 | ↑14 | ↑1.028 | ↑1d | PV | +3.8% | -54.4/-59.91 | +3.76% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:APARINDS,NSE:ASHOKA,NSE:ORIENTELEC,NSE:UNICHEMLAB,NSE:INDOBORAX,NSE:AVTNPL,NSE:CHALET,NSE:INOXINDIA,NSE:INDOMIM,NSE:MANALIPETC,NSE:CMRGREEN,NSE:ASHAPURMIN,NSE:SFL,NSE:SUMICHEM,NSE:MAPMYINDIA
```

### 🟢 OVERSOLD — reversal from −53/−60 (16)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [RAJRATAN](https://in.tradingview.com/chart/?symbol=NSE:RAJRATAN)<br><sub>↓CMF12d · ⚠️TRAP</sub> | ⚠ CAUTION | High-carbon steel bead wire manufacturer for tire industry | 🟢 BULL_OVERSOLD | 13 | ↓34 | ↓0.988 | ↓7d | — | -2.8% | -59.53/-60.81 | -0.51% | 20% |
| [RUBYMILLS](https://in.tradingview.com/chart/?symbol=NSE:RUBYMILLS)<br><sub>↓CMF30d · ⚠️TRAP</sub> | ⚠ CAUTION | Textile manufacturing and real estate development company | 🟢 BULL_OVERSOLD | 12 | ↓88 | ↑0.983 | ↓13d | — | -9.4% | -61.84/-63.23 | -0.13% | 20% |
| [GREENPLY](https://in.tradingview.com/chart/?symbol=NSE:GREENPLY)<br><sub>↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | Plywood MDF doors decorative veneers interior infrastructure | 🟢 BULL_OVERSOLD | 10 | ↓40 | ↑0.989 | ↓15d | — | -7.3% | -69.11/-70.05 | +2.11% | 20% |
| [CHENNPETRO](https://in.tradingview.com/chart/?symbol=NSE:CHENNPETRO)<br><sub>↓CMF19d · 🎯SLING</sub> | ✓ SAFE | Crude oil refining, petroleum products, lubricant additives manufacture | 🟢 BULL_OVERSOLD | 5 | ↓55 | ↑0.963 | ↓39d | — | -21.2% | -68.68/-69.69 | +1.10% | 20% |
| [MEDIASSIST](https://in.tradingview.com/chart/?symbol=NSE:MEDIASSIST)<br><sub>↑CMF6d · 🎯SLING</sub> | ✓ SAFE | Third-party health insurance claims administrator for insurers | 🟢 BULL_OVERSOLD | 5 | ↓4 | ↑0.976 | ↓23d | — | -10.9% | -77.04/-77.96 | +1.48% | 20% |
| [STOVEKRAFT](https://in.tradingview.com/chart/?symbol=NSE:STOVEKRAFT)<br><sub>↓CMF30d · 🎯SLING</sub> | ✓ SAFE | Kitchen appliances cookware manufacturer consumer retail brands | 🟢 BULL_OVERSOLD | 5 | ↓53 | ↑0.978 | ↓32d | — | -15.8% | -70.0/-70.66 | +1.61% | 20% |
| [SEAMECLTD](https://in.tradingview.com/chart/?symbol=NSE:SEAMECLTD)<br><sub>↓CMF9d · 🎯SLING</sub> | ✓ SAFE | Diving support vessels, subsea engineering, offshore oil gas | 🟢 BULL_OVERSOLD | 5 | ↓48 | ↑0.993 | ↓26d | — | -11.3% | -60.32/-61.49 | +2.23% | 20% |
| [ORISSAMINE](https://in.tradingview.com/chart/?symbol=NSE:ORISSAMINE)<br><sub>↓CMF19d · 🎯SLING</sub> | ⚠ CAUTION | Iron ore and manganese ore mining for steel production | 🟢 BULL_OVERSOLD | 5 | ↓8 | ↑0.992 | ↓32d | — | -1.9% | -61.64/-61.93 | +0.94% | 20% |
| [INDOKEM](https://in.tradingview.com/chart/?symbol=NSE:INDOKEM)<br><sub>↓CMF28d · 🎯SLING · ÷DIV</sub> | ⚠ CAUTION | Textile dyes chemicals sizing auxiliaries electrical capacitors manufacturer | 🟢 BULL_OVERSOLD | 5 | ↓50 | ↑0.959 | ↓26d | — | -27.0% | -60.34/-60.38 | +0.50% | 20% 🟦 |
| [GOCLCORP](https://in.tradingview.com/chart/?symbol=NSE:GOCLCORP)<br><sub>↓CMF10d · 🎯SLING</sub> | ⚠ CAUTION | Detonators, explosives, mining services, infrastructure, real estate | 🟡 BULL_OS_L2 | 35 | 🔄28 | ↑0.998 | ↓31d | — | -5.0% | -58.51/-58.98 | +2.41% | 20% |
| [PRABHA](https://in.tradingview.com/chart/?symbol=NSE:PRABHA)<br><sub>↓CMF30d · 🎯SLING</sub> | ⚠ CAUTION | CBM extraction and production, unconventional gas sector | 🟡 BULL_OS_L2 | 35 | 🔄42 | ↑0.998 | ↓21d | — | -11.2% | -57.99/-58.62 | +2.94% | 20% |
| [RRKABEL](https://in.tradingview.com/chart/?symbol=NSE:RRKABEL)<br><sub>↓CMF30d · ⚠️TRAP</sub> | ✓ SAFE | Wires cables power distribution residential commercial industrial | 🟡 BULL_OS_L2 | 17 | ↓25 | ↑0.972 | ↓8d | — | -2.5% | -59.79/-59.8 | -0.23% | 20% |
| [INDOTECH](https://in.tradingview.com/chart/?symbol=NSE:INDOTECH)<br><sub>↓CMF19d · 🎯SLING</sub> | ✓ SAFE | Power distribution transformers utilities industrial renewable | 🟡 BULL_OS_L2 | 11 | ↓51 | ↑0.973 | ↓14d | — | -9.2% | -57.24/-57.61 | +1.18% | 10% 🟩 |
| [REDINGTON](https://in.tradingview.com/chart/?symbol=NSE:REDINGTON)<br><sub>↓CMF12d · ⚠️TRAP</sub> | ✓ SAFE | IT hardware software distributor supply chain solutions | 🟡 BULL_OS_L2 | 5 | ↓56 | ↑0.990 | ↓25d | — | -9.6% | -56.61/-56.7 | +0.32% | 20% |
| [MANINDS](https://in.tradingview.com/chart/?symbol=NSE:MANINDS)<br><sub>↓CMF30d · 🎯SLING</sub> | ✓ SAFE | Large-diameter steel line pipes, oil-gas infrastructure | 🟡 BULL_OS_L2 | 5 | ↓73 | ↑0.982 | ↓26d | — | -17.4% | -57.77/-57.93 | +1.73% | 20% |
| [FDC](https://in.tradingview.com/chart/?symbol=NSE:FDC)<br><sub>↓CMF13d · 🎯SLING</sub> | ⚠ CAUTION | Pharma APIs formulations domestic India generics therapeutic | 🟡 BULL_OS_L2 | 5 | ↓39 | ↑0.995 | ↓24d | — | -6.4% | -52.93/-54.39 | +1.26% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:RAJRATAN,NSE:RUBYMILLS,NSE:GREENPLY,NSE:CHENNPETRO,NSE:MEDIASSIST,NSE:STOVEKRAFT,NSE:SEAMECLTD,NSE:ORISSAMINE,NSE:INDOKEM,NSE:GOCLCORP,NSE:PRABHA,NSE:RRKABEL,NSE:INDOTECH,NSE:REDINGTON,NSE:MANINDS,NSE:FDC
```

### 📈 MID-RANGE — any cross, WT2 > −53, no PPV (20)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [VADILALIND](https://in.tradingview.com/chart/?symbol=NSE:VADILALIND)<br><sub>📶W9 · W↑14d · ↑CMF6d</sub> | ✓ SAFE | Frozen ice cream and processed foods manufacturer India | 📈 BULL_ANY_MID | 59 | 🔄80 | ↑1.006 | ↑1d | — | +1.3% | 3.95/2.87 | +1.34% | 20% |
| [GVT&D](https://in.tradingview.com/chart/?symbol=NSE:GVT&D)<br><sub>📶W9 · W↑27d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Power transformers and switchgear for electrical grid infrastructure | 📈 BULL_ANY_MID | 54 | 🔄63 | ↑1.016 | ↑1d | — | +2.9% | -6.59/-6.74 | +2.88% | 20% |
| [PTCIL](https://in.tradingview.com/chart/?symbol=NSE:PTCIL)<br><sub>📶W9 · ★ · ↑CMF5d</sub> | ✓ SAFE | Precision metal castings for aerospace defense oil gas | 📈 BULL_ANY_MID | 28 | ↑85 | ↑1.010 | ↑2d | — | +2.5% | 14.91/14.85 | +0.63% | 20% |
| [POWERINDIA](https://in.tradingview.com/chart/?symbol=NSE:POWERINDIA)<br><sub>📶W9 · W↑27d · 🚀SS · ↑CMF23d</sub> | ✓ SAFE | Power grid solutions and electrical equipment for utilities | 📈 BULL_ANY_MID | 24 | ↑76 | ↑1.026 | ↑1d | — | +3.4% | 14.97/11.59 | +3.38% | 20% |
| [RUSTOMJEE](https://in.tradingview.com/chart/?symbol=NSE:RUSTOMJEE)<br><sub>📶W9 · W↑34d · ↑CMF11d</sub> | ⚠ CAUTION | Residential real estate developer Mumbai Metropolitan Region | 📈 BULL_ANY_MID | 18 | ↑58 | ↑1.055 | ↑2d | — | +8.2% | 19.48/13.77 | +5.89% | 20% |
| [BPLPHARMA](https://in.tradingview.com/chart/?symbol=NSE:BPLPHARMA)<br><sub>📶W9 · ↑CMF13d</sub> | ✓ SAFE | Injectable drugs manufacturer serving hospitals and clinics | 📈 BULL_ANY_MID | 18 | ↑50 | ↓1.050 | ↑2d | — | +12.7% | 39.69/36.95 | -0.12% | 20% |
| [GREAVESCOT](https://in.tradingview.com/chart/?symbol=NSE:GREAVESCOT)<br><sub>📶W9 · W↑27d · ↑CMF30d · DEL40%(T-1)</sub> | ✓ SAFE | Engines, electric vehicles, agricultural equipment manufacturer | 📈 BULL_ANY_MID | 0 | ↑99 | ↑1.082 | ↑34d | — | +104.0% | 54.7/53.49 | +7.20% | 20% |
| [PGIL](https://in.tradingview.com/chart/?symbol=NSE:PGIL)<br><sub>📶W9 · W↑19d · 🚀SS · ↑CMF30d</sub> | ✓ SAFE | Apparel manufacturing and export, global fashion brands | 📈 BULL_ANY_MID | 0 | ↑78 | ↑1.056 | ↑34d | — | +38.3% | 59.71/57.11 | +4.53% | 20% |
| [SGFIN](https://in.tradingview.com/chart/?symbol=NSE:SGFIN)<br><sub>↓CMF1d</sub> | ✓ SAFE | Supply chain financing NBFC serving logistics and trade | 📈 BULL_ANY_MID | 54 | 🔄84 | ↑1.018 | ↑1d | — | +3.1% | -12.43/-15.34 | +3.11% | 20% |
| [SGMART](https://in.tradingview.com/chart/?symbol=NSE:SGMART)<br><sub>🚀SS · ↓CMF13d · DEL49%(T-1)</sub> | ✓ SAFE | Building materials B2B marketplace connecting manufacturers contractors developers | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.003 | ↓39d | — | +8.1% | -16.62/-16.66 | +2.12% | 20% |
| [GRWRHITECH](https://in.tradingview.com/chart/?symbol=NSE:GRWRHITECH)<br><sub>↓CMF11d · DEL81%(T-1)</sub> | ✓ SAFE | Specialty polyester films for packaging and industrial applications | 📈 BULL_ANY_MID | 40 | 🔄89 | ↑1.004 | ↓32d | — | +4.1% | -36.06/-37.33 | +1.33% | 20% |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄93 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [BERGEPAINT](https://in.tradingview.com/chart/?symbol=NSE:BERGEPAINT)<br><sub>↓CMF16d · ⚠️TRAP</sub> | ✓ SAFE | Decorative and industrial paints manufacturer for construction homeowners | 📈 BULL_ANY_MID | 18 | ↓40 | ↓0.978 | ↓2d | — | +0.5% | -42.56/-43.41 | -3.71% | 20% |
| [POWERICA](https://in.tradingview.com/chart/?symbol=NSE:POWERICA)<br><sub>🚀SS · ↓CMF10d</sub> | ✓ SAFE | Diesel generator manufacturing and wind power generation solutions | 📈 BULL_ANY_MID | 14 | ↓50 | ↑0.996 | ↓11d | — | -4.4% | -45.23/-45.6 | +2.48% | 20% |
| [CCL](https://in.tradingview.com/chart/?symbol=NSE:CCL)<br><sub>W↑9d · ↓CMF17d · ⚠️TRAP</sub> | ⚠ CAUTION | Instant coffee manufacturer, global export, beverage processing | 📈 BULL_ANY_MID | 9 | ↑38 | ↓1.003 | ↑11d | — | +5.4% | 18.85/18.66 | -0.49% | 20% |
| [JAGSNPHARM](https://in.tradingview.com/chart/?symbol=NSE:JAGSNPHARM)<br><sub>↓CMF30d · ⚠️TRAP</sub> | ⚠ CAUTION | Women's health and pain management drugs manufacturer | 📈 BULL_ANY_MID | 9 | ↓44 | ↑0.990 | ↓16d | — | -2.1% | -51.6/-52.93 | -0.04% | 20% |
| [SMARTWORKS](https://in.tradingview.com/chart/?symbol=NSE:SMARTWORKS)<br><sub>↑CMF1d · DEL77%(T-1) · ⚠️TRAP</sub> | ✓ SAFE | Managed coworking spaces for enterprises and global centers | 📈 BULL_ANY_MID | 7 | ↓61 | ↓0.995 | ↓13d | — | -3.3% | -27.16/-27.73 | -1.00% | 20% |
| [AIAENG](https://in.tradingview.com/chart/?symbol=NSE:AIAENG)<br><sub>🚀SS · ↓CMF5d</sub> | ✓ SAFE | High-chrome mill internals for grinding, mining, cement | 📈 BULL_ANY_MID | 5 | ↓11 | ↑0.992 | ↓22d | — | -3.0% | -45.33/-46.21 | +1.27% | 20% |
| [BHARTIHEXA](https://in.tradingview.com/chart/?symbol=NSE:BHARTIHEXA)<br><sub>↓CMF25d · ⚠️TRAP</sub> | ⚠ CAUTION | Mobile telecom, fixed-line, broadband across Rajasthan Northeast | 📈 BULL_ANY_MID | 0 | ↓50 | ↓0.990 | ↓25d | — | -5.8% | -48.77/-48.91 | -0.36% | 20% |
| [SOMANYCERA](https://in.tradingview.com/chart/?symbol=NSE:SOMANYCERA)<br><sub>↓CMF30d · ⚠️TRAP</sub> | ✓ SAFE | Ceramic tiles sanitaryware bath fittings residential commercial | 📈 BULL_ANY_MID | 0 | ↓63 | ↓0.990 | ↓21d | — | -6.2% | -50.85/-51.86 | -0.35% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:VADILALIND,NSE:GVT&D,NSE:PTCIL,NSE:POWERINDIA,NSE:RUSTOMJEE,NSE:BPLPHARMA,NSE:GREAVESCOT,NSE:PGIL,NSE:SGFIN,NSE:SGMART,NSE:GRWRHITECH,NSE:MOREPENLAB,NSE:BERGEPAINT,NSE:POWERICA,NSE:CCL,NSE:JAGSNPHARM,NSE:SMARTWORKS,NSE:AIAENG,NSE:BHARTIHEXA,NSE:SOMANYCERA
```

---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
