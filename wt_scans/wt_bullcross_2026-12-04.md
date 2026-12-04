> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.
# WaveTrend Bull Cross Scan — 2026-12-04
*Generated 2026-12-04 15:50 IST*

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

**Total bull crosses today: 52** · 20 inside active squeeze

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:TCPLPACK,NSE:INDOCO,NSE:RBLBANK,NSE:KSHINTL,NSE:HCLTECH,NSE:JAGRAN,NSE:TINNARUBR,NSE:IVALUE,NSE:BANKBARODA,NSE:AXISBANK,NSE:CIPLA,NSE:CONSOFINVT,NSE:ALLDIGI,NSE:COFORGE,NSE:SIMPLEXINF,NSE:HAWKINCOOK,NSE:WIPRO,NSE:DRREDDY,NSE:DIACABS,NSE:ASIANPAINT,NSE:KROSS,NSE:CNL,NSE:CORONA,NSE:FSL,NSE:ASTERDM,NSE:VIJAYA,NSE:MAXHEALTH,NSE:APOLLOHOSP,NSE:LGBBROSLTD,NSE:EPACKPEB,NSE:SPMLINFRA,NSE:MOL,NSE:GRMOVER,NSE:TCIEXP,NSE:GKENERGY,NSE:STYRENIX,NSE:KSB,NSE:KALPATARU,NSE:BANARISUG,NSE:WABAG,NSE:ZEEL,NSE:STYLAMIND,NSE:NAVA,NSE:BLUESTONE,NSE:ZYDUSWELL,NSE:LUXIND,NSE:SAMMAANCAP,NSE:PRICOLLTD,NSE:MOREPENLAB,NSE:MATRIMONY,NSE:GPIL,NSE:MANAPPURAM
```

### 📶 WEEKLY RS GATE — RS ≥ Weekly RS EMA9 (rising) vs NIFTY MIDSML 400 (28)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [TCPLPACK](https://in.tradingview.com/chart/?symbol=NSE:TCPLPACK)<br><sub>📶W9 · RVOL12x · ↑CMF0d · DEL68%(T-1)</sub> | ✓ SAFE | Paperboard and flexible packaging converter for FMCG companies | ⚡ BULL_ANY_PPV | 89 | 🔄91 | ↑1.041 | ↑1d | SQ·PV | +6.7% | -3.49/-7.18 | +6.69% | 20% |
| [INDOCO](https://in.tradingview.com/chart/?symbol=NSE:INDOCO)<br><sub>📶W9 · W↑10d · 🚀SS · ↑CMF12d</sub> | ✓ SAFE | Pharma formulations domestic international markets contract manufacturing | ⚡ BULL_ANY_PPV | 87 | 🔄60 | ↑1.052 | ↑3d | SQ·PV | +7.4% | 30.68/21.73 | +6.64% | 20% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>📶W9 · W↑9d · ↑CMF14d</sub> | ✓ SAFE | Private bank retail corporate lending payment services | ⚡ BULL_ANY_PPV | 70 | 🔄74 | ↑1.037 | ↑22d | SQ·PV | +16.8% | 38.7/33.89 | +4.85% | 20% |
| [KSHINTL](https://in.tradingview.com/chart/?symbol=NSE:KSHINTL)<br><sub>📶W9 · W↑14d · 🚀SS·36x · ↓CMF0d</sub> | ✓ SAFE | Magnet winding wires, electrical infrastructure, automotive sectors | ⚡ BULL_ANY_PPV | 58 | ↑50 | ↑1.073 | ↑2d | SQ·PV | +10.4% | 22.9/9.0 | +8.62% | 20% |
| [HCLTECH](https://in.tradingview.com/chart/?symbol=NSE:HCLTECH)<br><sub>📶W9 · W↑38d · 🚀SS · ↓CMF13d</sub> | ✓ SAFE | IT services, digital transformation, cloud infrastructure for enterprises | ⚡ BULL_ANY_PPV | 54 | 🔄65 | ↑1.022 | ↑1d | PV | +4.4% | 10.95/10.54 | +4.37% | 20% |
| [JAGRAN](https://in.tradingview.com/chart/?symbol=NSE:JAGRAN)<br><sub>📶W9 · W↑25d · ↑CMF5d</sub> | ✓ SAFE | Hindi newspapers, radio, digital ads, outdoor media | ⚡ BULL_ANY_PPV | 49 | 🔄62 | ↑1.042 | ↑1d | PV | +6.2% | 4.47/-0.05 | +6.23% | 20% |
| [TINNARUBR](https://in.tradingview.com/chart/?symbol=NSE:TINNARUBR)<br><sub>📶W9 · W↑15d · ↑CMF11d · ÷DIV</sub> | ✓ SAFE | Waste tire recycling crumb rubber steel products circular economy | ⚡ BULL_ANY_PPV | 43 | 🔄61 | ↑1.021 | ↑12d | PV | +10.3% | 24.87/15.9 | +2.45% | 20% |
| [IVALUE](https://in.tradingview.com/chart/?symbol=NSE:IVALUE)<br><sub>📶W9 · W↑15d · 🚀SS·40x · ↓CMF0d</sub> | ✓ SAFE | IT distributor, cloud solutions, enterprise digital transformation | ⚡ BULL_ANY_PPV | 34 | 🔄51 | ↑1.040 | ↑16d | PV | +18.5% | 31.51/22.88 | +5.35% | 20% |
| [BANKBARODA](https://in.tradingview.com/chart/?symbol=NSE:BANKBARODA)<br><sub>📶W9 · W↑33d · ↑CMF19d</sub> | ✓ SAFE | Public sector bank retail corporate wholesale lending deposits | ⚡ BULL_ANY_PPV | 30 | 🔄68 | ↑1.037 | ↑26d | PV | +24.7% | 48.03/47.84 | +4.39% | 20% |
| [AXISBANK](https://in.tradingview.com/chart/?symbol=NSE:AXISBANK)<br><sub>📶W9 · W↑24d · ↑CMF30d</sub> | ⚠ CAUTION | Private bank retail corporate wholesale lending deposits | ⚡ BULL_ANY_PPV | 5 | ↑71 | ↑1.029 | ↑23d | PV | +19.6% | 51.76/50.24 | +2.52% | 20% |
| [CIPLA](https://in.tradingview.com/chart/?symbol=NSE:CIPLA)<br><sub>📶W9 · W↑24d · ↑CMF24d</sub> | ✓ SAFE | Affordable generic drugs, respiratory, global markets | ⚡ BULL_ANY_PPV | 5 | ↑62 | ↑1.018 | ↑29d | PV | +10.9% | 61.25/59.92 | +0.41% | 20% |
| [CONSOFINVT](https://in.tradingview.com/chart/?symbol=NSE:CONSOFINVT)<br><sub>📶W9 · ↓CMF6d</sub> | n/a | NBFC core investment company shares stocks loans | 📈 BULL_ANY_MID | 99 | 🔄90 | ↑1.003 | ↑1d | SQ | +0.4% | 16.49/14.28 | +0.36% | 20% |
| [ALLDIGI](https://in.tradingview.com/chart/?symbol=NSE:ALLDIGI)<br><sub>📶W9 · W↑40d · 🚀SS · ↓CMF24d</sub> | ✓ SAFE | BPO services, customer experience, HR technology outsourcing | 📈 BULL_ANY_MID | 96 | 🔄60 | ↑1.006 | ↑4d | SQ | +0.8% | 24.65/20.92 | +0.64% | 20% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>📶W9 · 🚀SS · ↑CMF26d</sub> | ✓ SAFE | Software services, digital transformation, financial and airline sectors | 📈 BULL_ANY_MID | 94 | 🔄86 | ↑1.022 | ↑1d | SQ | +2.8% | 37.76/32.05 | +2.76% | 20% |
| [SIMPLEXINF](https://in.tradingview.com/chart/?symbol=NSE:SIMPLEXINF)<br><sub>📶W9 · W↑40d · ↑CMF30d</sub> | ✓ SAFE | Construction contractor for infrastructure and civil engineering projects | 📈 BULL_ANY_MID | 93 | 🔄80 | ↑1.023 | ↑2d | SQ | +3.3% | 35.32/32.52 | +3.06% | 20% |
| [HAWKINCOOK](https://in.tradingview.com/chart/?symbol=NSE:HAWKINCOOK)<br><sub>📶W9 · 🚀SS · ↓CMF30d</sub> | ⚠ CAUTION | Pressure cookers and cookware for Indian households | 📈 BULL_ANY_MID | 80 | 🔄50 | ↑1.010 | ↑20d | SQ | +9.2% | 23.74/23.12 | +1.37% | 20% |
| [WIPRO](https://in.tradingview.com/chart/?symbol=NSE:WIPRO)<br><sub>📶W9 · W↑38d · 🚀SS · ↓CMF5d</sub> | ✓ SAFE | IT services, consulting, digital transformation, global enterprise clients | 📈 BULL_ANY_MID | 59 | 🔄55 | ↑1.015 | ↑1d | — | +2.6% | 13.89/11.71 | +2.59% | 20% |
| [DRREDDY](https://in.tradingview.com/chart/?symbol=NSE:DRREDDY)<br><sub>📶W9 · W↑52d · ↓CMF3d</sub> | ⚠ CAUTION | Generic drugs, APIs, biosimilars for global markets | 📈 BULL_ANY_MID | 58 | ↓73 | ↓1.000 | ↓2d | SQ | +1.3% | 25.77/25.62 | -1.52% | 20% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>📶W9 · 🚀SS · ★ · ↓CMF4d</sub> | ✓ SAFE | Power transmission cables and conductor manufacturing for utilities | 📈 BULL_ANY_MID | 58 | ↑98 | ↑1.056 | ↑2d | SQ | +10.2% | -11.04/-22.7 | +4.93% | 20% |
| [ASIANPAINT](https://in.tradingview.com/chart/?symbol=NSE:ASIANPAINT)<br><sub>📶W9 · W↑24d · ↓CMF5d</sub> | ⚠ CAUTION | Paint manufacturer decorative industrial coatings home décor | 📈 BULL_ANY_MID | 55 | ↑53 | ↓1.002 | ↑5d | SQ | +1.7% | 24.38/22.49 | -0.41% | 20% |
| [KROSS](https://in.tradingview.com/chart/?symbol=NSE:KROSS)<br><sub>📶W9 · ↓CMF11d</sub> | ✓ SAFE | Commercial vehicle axles and farm equipment safety components | 📈 BULL_ANY_MID | 54 | 🔄92 | ↑1.020 | ↑1d | — | +2.9% | -18.13/-20.29 | +2.88% | 20% |
| [CNL](https://in.tradingview.com/chart/?symbol=NSE:CNL)<br><sub>📶W9 · ↑CMF26d · DEL84%(T-1)</sub> | ✓ SAFE | Tech distributor for IT imaging lifestyle security products | 📈 BULL_ANY_MID | 54 | 🔄96 | ↑1.026 | ↑1d | — | +4.0% | -4.01/-6.57 | +4.05% | 20% 🟦 |
| [CORONA](https://in.tradingview.com/chart/?symbol=NSE:CORONA)<br><sub>📶W9 · ↓CMF17d</sub> | ✓ SAFE | Pharma formulations: women's health, cardiology, pain management | 📈 BULL_ANY_MID | 49 | 🔄50 | ↑1.037 | ↑1d | — | +5.0% | -10.25/-12.43 | +5.03% | 20% |
| [FSL](https://in.tradingview.com/chart/?symbol=NSE:FSL)<br><sub>📶W9 · ↓CMF10d</sub> | ✓ SAFE | BPO services healthcare banking financial services outsourcing | 📈 BULL_ANY_MID | 23 | ↑70 | ↑1.029 | ↑2d | — | +7.3% | -16.09/-24.11 | +1.60% | 20% |
| [ASTERDM](https://in.tradingview.com/chart/?symbol=NSE:ASTERDM)<br><sub>📶W9 · W↑18d · ↑CMF13d</sub> | ✓ SAFE | Multi-specialty hospitals clinics diagnostics India healthcare services | 📈 BULL_ANY_MID | 18 | ↑64 | ↓1.018 | ↑2d | — | +4.2% | 33.22/32.88 | -0.13% | 20% |
| [VIJAYA](https://in.tradingview.com/chart/?symbol=NSE:VIJAYA)<br><sub>📶W9 · W↑15d · 🚀SS · ★ · ↑CMF30d</sub> | ✓ SAFE | Diagnostic imaging radiology labs southern India healthcare | 📈 BULL_ANY_MID | 5 | ↑87 | ↑1.037 | ↑15d | — | +15.8% | 51.29/47.14 | +2.13% | 20% |
| [MAXHEALTH](https://in.tradingview.com/chart/?symbol=NSE:MAXHEALTH)<br><sub>📶W9 · W↑18d · ↑CMF19d</sub> | ✓ SAFE | Tertiary quaternary hospitals North India Delhi NCR | 📈 BULL_ANY_MID | 0 | ↑63 | ↓1.024 | ↑25d | — | +27.8% | 50.09/48.92 | -2.00% | 20% |
| [APOLLOHOSP](https://in.tradingview.com/chart/?symbol=NSE:APOLLOHOSP)<br><sub>📶W9 · W↑18d · ↑CMF30d</sub> | ✓ SAFE | Private hospital chain, diagnostic centers, pharmacy services | 📈 BULL_ANY_MID | 0 | ↑74 | ↓1.016 | ↑27d | — | +19.1% | 53.47/52.41 | -1.10% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:TCPLPACK,NSE:INDOCO,NSE:RBLBANK,NSE:KSHINTL,NSE:HCLTECH,NSE:JAGRAN,NSE:TINNARUBR,NSE:IVALUE,NSE:BANKBARODA,NSE:AXISBANK,NSE:CIPLA,NSE:CONSOFINVT,NSE:ALLDIGI,NSE:COFORGE,NSE:SIMPLEXINF,NSE:HAWKINCOOK,NSE:WIPRO,NSE:DRREDDY,NSE:DIACABS,NSE:ASIANPAINT,NSE:KROSS,NSE:CNL,NSE:CORONA,NSE:FSL,NSE:ASTERDM,NSE:VIJAYA,NSE:MAXHEALTH,NSE:APOLLOHOSP
```

---

### 📶 RS-CONFIRMED — RS strong (↑) or transitioning (🔄) vs NIFTY MIDSML 400 (42)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [TCPLPACK](https://in.tradingview.com/chart/?symbol=NSE:TCPLPACK)<br><sub>📶W9 · RVOL12x · ↑CMF0d · DEL68%(T-1)</sub> | ✓ SAFE | Paperboard and flexible packaging converter for FMCG companies | ⚡ BULL_ANY_PPV | 89 | 🔄91 | ↑1.041 | ↑1d | SQ·PV | +6.7% | -3.49/-7.18 | +6.69% | 20% |
| [INDOCO](https://in.tradingview.com/chart/?symbol=NSE:INDOCO)<br><sub>📶W9 · W↑10d · 🚀SS · ↑CMF12d</sub> | ✓ SAFE | Pharma formulations domestic international markets contract manufacturing | ⚡ BULL_ANY_PPV | 87 | 🔄60 | ↑1.052 | ↑3d | SQ·PV | +7.4% | 30.68/21.73 | +6.64% | 20% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>📶W9 · W↑9d · ↑CMF14d</sub> | ✓ SAFE | Private bank retail corporate lending payment services | ⚡ BULL_ANY_PPV | 70 | 🔄74 | ↑1.037 | ↑22d | SQ·PV | +16.8% | 38.7/33.89 | +4.85% | 20% |
| [KSHINTL](https://in.tradingview.com/chart/?symbol=NSE:KSHINTL)<br><sub>📶W9 · W↑14d · 🚀SS·36x · ↓CMF0d</sub> | ✓ SAFE | Magnet winding wires, electrical infrastructure, automotive sectors | ⚡ BULL_ANY_PPV | 58 | ↑50 | ↑1.073 | ↑2d | SQ·PV | +10.4% | 22.9/9.0 | +8.62% | 20% |
| [HCLTECH](https://in.tradingview.com/chart/?symbol=NSE:HCLTECH)<br><sub>📶W9 · W↑38d · 🚀SS · ↓CMF13d</sub> | ✓ SAFE | IT services, digital transformation, cloud infrastructure for enterprises | ⚡ BULL_ANY_PPV | 54 | 🔄65 | ↑1.022 | ↑1d | PV | +4.4% | 10.95/10.54 | +4.37% | 20% |
| [JAGRAN](https://in.tradingview.com/chart/?symbol=NSE:JAGRAN)<br><sub>📶W9 · W↑25d · ↑CMF5d</sub> | ✓ SAFE | Hindi newspapers, radio, digital ads, outdoor media | ⚡ BULL_ANY_PPV | 49 | 🔄62 | ↑1.042 | ↑1d | PV | +6.2% | 4.47/-0.05 | +6.23% | 20% |
| [TINNARUBR](https://in.tradingview.com/chart/?symbol=NSE:TINNARUBR)<br><sub>📶W9 · W↑15d · ↑CMF11d · ÷DIV</sub> | ✓ SAFE | Waste tire recycling crumb rubber steel products circular economy | ⚡ BULL_ANY_PPV | 43 | 🔄61 | ↑1.021 | ↑12d | PV | +10.3% | 24.87/15.9 | +2.45% | 20% |
| [IVALUE](https://in.tradingview.com/chart/?symbol=NSE:IVALUE)<br><sub>📶W9 · W↑15d · 🚀SS·40x · ↓CMF0d</sub> | ✓ SAFE | IT distributor, cloud solutions, enterprise digital transformation | ⚡ BULL_ANY_PPV | 34 | 🔄51 | ↑1.040 | ↑16d | PV | +18.5% | 31.51/22.88 | +5.35% | 20% |
| [BANKBARODA](https://in.tradingview.com/chart/?symbol=NSE:BANKBARODA)<br><sub>📶W9 · W↑33d · ↑CMF19d</sub> | ✓ SAFE | Public sector bank retail corporate wholesale lending deposits | ⚡ BULL_ANY_PPV | 30 | 🔄68 | ↑1.037 | ↑26d | PV | +24.7% | 48.03/47.84 | +4.39% | 20% |
| [AXISBANK](https://in.tradingview.com/chart/?symbol=NSE:AXISBANK)<br><sub>📶W9 · W↑24d · ↑CMF30d</sub> | ⚠ CAUTION | Private bank retail corporate wholesale lending deposits | ⚡ BULL_ANY_PPV | 5 | ↑71 | ↑1.029 | ↑23d | PV | +19.6% | 51.76/50.24 | +2.52% | 20% |
| [CIPLA](https://in.tradingview.com/chart/?symbol=NSE:CIPLA)<br><sub>📶W9 · W↑24d · ↑CMF24d</sub> | ✓ SAFE | Affordable generic drugs, respiratory, global markets | ⚡ BULL_ANY_PPV | 5 | ↑62 | ↑1.018 | ↑29d | PV | +10.9% | 61.25/59.92 | +0.41% | 20% |
| [CONSOFINVT](https://in.tradingview.com/chart/?symbol=NSE:CONSOFINVT)<br><sub>📶W9 · ↓CMF6d</sub> | n/a | NBFC core investment company shares stocks loans | 📈 BULL_ANY_MID | 99 | 🔄90 | ↑1.003 | ↑1d | SQ | +0.4% | 16.49/14.28 | +0.36% | 20% |
| [ALLDIGI](https://in.tradingview.com/chart/?symbol=NSE:ALLDIGI)<br><sub>📶W9 · W↑40d · 🚀SS · ↓CMF24d</sub> | ✓ SAFE | BPO services, customer experience, HR technology outsourcing | 📈 BULL_ANY_MID | 96 | 🔄60 | ↑1.006 | ↑4d | SQ | +0.8% | 24.65/20.92 | +0.64% | 20% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>📶W9 · 🚀SS · ↑CMF26d</sub> | ✓ SAFE | Software services, digital transformation, financial and airline sectors | 📈 BULL_ANY_MID | 94 | 🔄86 | ↑1.022 | ↑1d | SQ | +2.8% | 37.76/32.05 | +2.76% | 20% |
| [SIMPLEXINF](https://in.tradingview.com/chart/?symbol=NSE:SIMPLEXINF)<br><sub>📶W9 · W↑40d · ↑CMF30d</sub> | ✓ SAFE | Construction contractor for infrastructure and civil engineering projects | 📈 BULL_ANY_MID | 93 | 🔄80 | ↑1.023 | ↑2d | SQ | +3.3% | 35.32/32.52 | +3.06% | 20% |
| [HAWKINCOOK](https://in.tradingview.com/chart/?symbol=NSE:HAWKINCOOK)<br><sub>📶W9 · 🚀SS · ↓CMF30d</sub> | ⚠ CAUTION | Pressure cookers and cookware for Indian households | 📈 BULL_ANY_MID | 80 | 🔄50 | ↑1.010 | ↑20d | SQ | +9.2% | 23.74/23.12 | +1.37% | 20% |
| [WIPRO](https://in.tradingview.com/chart/?symbol=NSE:WIPRO)<br><sub>📶W9 · W↑38d · 🚀SS · ↓CMF5d</sub> | ✓ SAFE | IT services, consulting, digital transformation, global enterprise clients | 📈 BULL_ANY_MID | 59 | 🔄55 | ↑1.015 | ↑1d | — | +2.6% | 13.89/11.71 | +2.59% | 20% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>📶W9 · 🚀SS · ★ · ↓CMF4d</sub> | ✓ SAFE | Power transmission cables and conductor manufacturing for utilities | 📈 BULL_ANY_MID | 58 | ↑98 | ↑1.056 | ↑2d | SQ | +10.2% | -11.04/-22.7 | +4.93% | 20% |
| [ASIANPAINT](https://in.tradingview.com/chart/?symbol=NSE:ASIANPAINT)<br><sub>📶W9 · W↑24d · ↓CMF5d</sub> | ⚠ CAUTION | Paint manufacturer decorative industrial coatings home décor | 📈 BULL_ANY_MID | 55 | ↑53 | ↓1.002 | ↑5d | SQ | +1.7% | 24.38/22.49 | -0.41% | 20% |
| [KROSS](https://in.tradingview.com/chart/?symbol=NSE:KROSS)<br><sub>📶W9 · ↓CMF11d</sub> | ✓ SAFE | Commercial vehicle axles and farm equipment safety components | 📈 BULL_ANY_MID | 54 | 🔄92 | ↑1.020 | ↑1d | — | +2.9% | -18.13/-20.29 | +2.88% | 20% |
| [CNL](https://in.tradingview.com/chart/?symbol=NSE:CNL)<br><sub>📶W9 · ↑CMF26d · DEL84%(T-1)</sub> | ✓ SAFE | Tech distributor for IT imaging lifestyle security products | 📈 BULL_ANY_MID | 54 | 🔄96 | ↑1.026 | ↑1d | — | +4.0% | -4.01/-6.57 | +4.05% | 20% 🟦 |
| [CORONA](https://in.tradingview.com/chart/?symbol=NSE:CORONA)<br><sub>📶W9 · ↓CMF17d</sub> | ✓ SAFE | Pharma formulations: women's health, cardiology, pain management | 📈 BULL_ANY_MID | 49 | 🔄50 | ↑1.037 | ↑1d | — | +5.0% | -10.25/-12.43 | +5.03% | 20% |
| [FSL](https://in.tradingview.com/chart/?symbol=NSE:FSL)<br><sub>📶W9 · ↓CMF10d</sub> | ✓ SAFE | BPO services healthcare banking financial services outsourcing | 📈 BULL_ANY_MID | 23 | ↑70 | ↑1.029 | ↑2d | — | +7.3% | -16.09/-24.11 | +1.60% | 20% |
| [ASTERDM](https://in.tradingview.com/chart/?symbol=NSE:ASTERDM)<br><sub>📶W9 · W↑18d · ↑CMF13d</sub> | ✓ SAFE | Multi-specialty hospitals clinics diagnostics India healthcare services | 📈 BULL_ANY_MID | 18 | ↑64 | ↓1.018 | ↑2d | — | +4.2% | 33.22/32.88 | -0.13% | 20% |
| [VIJAYA](https://in.tradingview.com/chart/?symbol=NSE:VIJAYA)<br><sub>📶W9 · W↑15d · 🚀SS · ★ · ↑CMF30d</sub> | ✓ SAFE | Diagnostic imaging radiology labs southern India healthcare | 📈 BULL_ANY_MID | 5 | ↑87 | ↑1.037 | ↑15d | — | +15.8% | 51.29/47.14 | +2.13% | 20% |
| [MAXHEALTH](https://in.tradingview.com/chart/?symbol=NSE:MAXHEALTH)<br><sub>📶W9 · W↑18d · ↑CMF19d</sub> | ✓ SAFE | Tertiary quaternary hospitals North India Delhi NCR | 📈 BULL_ANY_MID | 0 | ↑63 | ↓1.024 | ↑25d | — | +27.8% | 50.09/48.92 | -2.00% | 20% |
| [APOLLOHOSP](https://in.tradingview.com/chart/?symbol=NSE:APOLLOHOSP)<br><sub>📶W9 · W↑18d · ↑CMF30d</sub> | ✓ SAFE | Private hospital chain, diagnostic centers, pharmacy services | 📈 BULL_ANY_MID | 0 | ↑74 | ↓1.016 | ↑27d | — | +19.1% | 53.47/52.41 | -1.10% | 20% |
| [EPACKPEB](https://in.tradingview.com/chart/?symbol=NSE:EPACKPEB)<br><sub>RVOL177x · ↓CMF0d</sub> | ✓ SAFE | Steel prefab buildings manufacturing industrial construction solutions | ⚡ BULL_ANY_PPV | 89 | 🔄44 | ↑1.047 | ↑1d | SQ·PV | +8.2% | -32.84/-43.62 | +8.16% | 20% |
| [SPMLINFRA](https://in.tradingview.com/chart/?symbol=NSE:SPMLINFRA)<br><sub>W↑19d · ↑CMF18d</sub> | ✓ SAFE | Water sewage power infrastructure EPC contractor India | ⚡ BULL_ANY_PPV | 54 | 🔄10 | ↑1.028 | ↑1d | PV | +6.4% | -30.7/-32.08 | +6.43% | 20% |
| [MOL](https://in.tradingview.com/chart/?symbol=NSE:MOL)<br><sub>RVOL137x · ↑CMF0d · ÷DIV</sub> | ✓ SAFE | Agrochemicals, pigments, dyes for farmers and industry | ⚡ BULL_ANY_PPV | 49 | 🔄39 | ↑1.058 | ↑1d | PV | +9.9% | -37.26/-49.38 | +9.88% | 20% |
| [KSB](https://in.tradingview.com/chart/?symbol=NSE:KSB)<br><sub>↓CMF30d</sub> | ✓ SAFE | Pumps valves industrial agriculture water energy sectors | 📈 BULL_ANY_MID | 99 | 🔄17 | ↑1.007 | ↑1d | SQ | +1.1% | -34.21/-37.68 | +1.09% | 20% |
| [KALPATARU](https://in.tradingview.com/chart/?symbol=NSE:KALPATARU)<br><sub>W↑15d · ↓CMF30d</sub> | ⚠ CAUTION | Luxury residential developer Mumbai metro region MMR | 📈 BULL_ANY_MID | 94 | 🔄15 | ↑1.018 | ↑1d | SQ | +3.4% | -34.44/-40.25 | +3.37% | 20% |
| [WABAG](https://in.tradingview.com/chart/?symbol=NSE:WABAG)<br><sub>↓CMF0d</sub> | ✓ SAFE | Water treatment plants, waste management, infrastructure utilities | 📈 BULL_ANY_MID | 59 | 🔄75 | ↑1.008 | ↑1d | — | +2.4% | -27.23/-27.8 | +2.37% | 20% |
| [ZEEL](https://in.tradingview.com/chart/?symbol=NSE:ZEEL)<br><sub>W↑15d · ↑CMF0d</sub> | ✓ SAFE | Hindi films TV channels digital streaming content production | 📈 BULL_ANY_MID | 59 | 🔄5 | ↑1.011 | ↑1d | — | +2.2% | -19.97/-21.56 | +2.21% | 20% |
| [STYLAMIND](https://in.tradingview.com/chart/?symbol=NSE:STYLAMIND)<br><sub>W↑15d · ↑CMF7d</sub> | ✓ SAFE | Decorative laminates solid surfaces residential commercial | 📈 BULL_ANY_MID | 58 | ↑80 | ↓1.006 | ↑2d | SQ | +2.0% | 11.06/8.02 | -0.64% | 20% |
| [NAVA](https://in.tradingview.com/chart/?symbol=NSE:NAVA)<br><sub>W↑19d · ↑CMF11d</sub> | ✓ SAFE | Ferroalloys, power generation, mining, metals manufacturer | 📈 BULL_ANY_MID | 57 | ↑47 | ↓1.002 | ↑3d | SQ | +2.9% | -4.77/-5.03 | -0.05% | 20% |
| [BLUESTONE](https://in.tradingview.com/chart/?symbol=NSE:BLUESTONE)<br><sub>↑CMF5d · ÷DIV</sub> | ✓ SAFE | Design jewellery retail omnichannel diamonds gold platinu | 📈 BULL_ANY_MID | 55 | 🔄72 | ↑1.001 | ↓5d | — | -1.4% | -35.32/-37.06 | +0.21% | 20% |
| [SAMMAANCAP](https://in.tradingview.com/chart/?symbol=NSE:SAMMAANCAP)<br><sub>🚀SS · ↓CMF6d</sub> | ✓ SAFE | Housing finance NBFC, home loans, property collateral | 📈 BULL_ANY_MID | 40 | 🔄10 | ↑1.003 | ↓23d | — | +2.1% | -34.11/-34.5 | +2.77% | 20% |
| [PRICOLLTD](https://in.tradingview.com/chart/?symbol=NSE:PRICOLLTD)<br><sub>↓CMF14d</sub> | ✓ SAFE | Automotive instrument clusters and precision components for OEMs | 📈 BULL_ANY_MID | 40 | 🔄43 | ↑1.002 | ↓25d | — | -3.5% | -25.33/-26.44 | +0.60% | 20% |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [MATRIMONY](https://in.tradingview.com/chart/?symbol=NSE:MATRIMONY)<br><sub>↓CMF17d</sub> | ✓ SAFE | Online matrimonial matchmaking services for Indian marriage market | 📈 BULL_ANY_MID | 40 | 🔄73 | ↑1.005 | ↓28d | — | +2.7% | -15.21/-17.53 | +1.55% | 20% |
| [GPIL](https://in.tradingview.com/chart/?symbol=NSE:GPIL)<br><sub>W↑19d · ↑CMF14d</sub> | ✓ SAFE | Steel and sponge iron maker from iron ore mining operations | 📈 BULL_ANY_MID | 23 | ↑26 | ↑1.015 | ↑2d | — | +5.0% | -4.17/-7.01 | +0.52% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:TCPLPACK,NSE:INDOCO,NSE:RBLBANK,NSE:KSHINTL,NSE:HCLTECH,NSE:JAGRAN,NSE:TINNARUBR,NSE:IVALUE,NSE:BANKBARODA,NSE:AXISBANK,NSE:CIPLA,NSE:CONSOFINVT,NSE:ALLDIGI,NSE:COFORGE,NSE:SIMPLEXINF,NSE:HAWKINCOOK,NSE:WIPRO,NSE:DIACABS,NSE:ASIANPAINT,NSE:KROSS,NSE:CNL,NSE:CORONA,NSE:FSL,NSE:ASTERDM,NSE:VIJAYA,NSE:MAXHEALTH,NSE:APOLLOHOSP,NSE:EPACKPEB,NSE:SPMLINFRA,NSE:MOL,NSE:KSB,NSE:KALPATARU,NSE:WABAG,NSE:ZEEL,NSE:STYLAMIND,NSE:NAVA,NSE:BLUESTONE,NSE:SAMMAANCAP,NSE:PRICOLLTD,NSE:MOREPENLAB,NSE:MATRIMONY,NSE:GPIL
```

---

### 🎯 SQUEEZE BREAKOUT — WT cross inside active BB-KC squeeze (20)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [TCPLPACK](https://in.tradingview.com/chart/?symbol=NSE:TCPLPACK)<br><sub>📶W9 · RVOL12x · ↑CMF0d · DEL68%(T-1)</sub> | ✓ SAFE | Paperboard and flexible packaging converter for FMCG companies | ⚡ BULL_ANY_PPV | 89 | 🔄91 | ↑1.041 | ↑1d | SQ·PV | +6.7% | -3.49/-7.18 | +6.69% | 20% |
| [INDOCO](https://in.tradingview.com/chart/?symbol=NSE:INDOCO)<br><sub>📶W9 · W↑10d · 🚀SS · ↑CMF12d</sub> | ✓ SAFE | Pharma formulations domestic international markets contract manufacturing | ⚡ BULL_ANY_PPV | 87 | 🔄60 | ↑1.052 | ↑3d | SQ·PV | +7.4% | 30.68/21.73 | +6.64% | 20% |
| [RBLBANK](https://in.tradingview.com/chart/?symbol=NSE:RBLBANK)<br><sub>📶W9 · W↑9d · ↑CMF14d</sub> | ✓ SAFE | Private bank retail corporate lending payment services | ⚡ BULL_ANY_PPV | 70 | 🔄74 | ↑1.037 | ↑22d | SQ·PV | +16.8% | 38.7/33.89 | +4.85% | 20% |
| [KSHINTL](https://in.tradingview.com/chart/?symbol=NSE:KSHINTL)<br><sub>📶W9 · W↑14d · 🚀SS·36x · ↓CMF0d</sub> | ✓ SAFE | Magnet winding wires, electrical infrastructure, automotive sectors | ⚡ BULL_ANY_PPV | 58 | ↑50 | ↑1.073 | ↑2d | SQ·PV | +10.4% | 22.9/9.0 | +8.62% | 20% |
| [CONSOFINVT](https://in.tradingview.com/chart/?symbol=NSE:CONSOFINVT)<br><sub>📶W9 · ↓CMF6d</sub> | n/a | NBFC core investment company shares stocks loans | 📈 BULL_ANY_MID | 99 | 🔄90 | ↑1.003 | ↑1d | SQ | +0.4% | 16.49/14.28 | +0.36% | 20% |
| [ALLDIGI](https://in.tradingview.com/chart/?symbol=NSE:ALLDIGI)<br><sub>📶W9 · W↑40d · 🚀SS · ↓CMF24d</sub> | ✓ SAFE | BPO services, customer experience, HR technology outsourcing | 📈 BULL_ANY_MID | 96 | 🔄60 | ↑1.006 | ↑4d | SQ | +0.8% | 24.65/20.92 | +0.64% | 20% |
| [COFORGE](https://in.tradingview.com/chart/?symbol=NSE:COFORGE)<br><sub>📶W9 · 🚀SS · ↑CMF26d</sub> | ✓ SAFE | Software services, digital transformation, financial and airline sectors | 📈 BULL_ANY_MID | 94 | 🔄86 | ↑1.022 | ↑1d | SQ | +2.8% | 37.76/32.05 | +2.76% | 20% |
| [SIMPLEXINF](https://in.tradingview.com/chart/?symbol=NSE:SIMPLEXINF)<br><sub>📶W9 · W↑40d · ↑CMF30d</sub> | ✓ SAFE | Construction contractor for infrastructure and civil engineering projects | 📈 BULL_ANY_MID | 93 | 🔄80 | ↑1.023 | ↑2d | SQ | +3.3% | 35.32/32.52 | +3.06% | 20% |
| [HAWKINCOOK](https://in.tradingview.com/chart/?symbol=NSE:HAWKINCOOK)<br><sub>📶W9 · 🚀SS · ↓CMF30d</sub> | ⚠ CAUTION | Pressure cookers and cookware for Indian households | 📈 BULL_ANY_MID | 80 | 🔄50 | ↑1.010 | ↑20d | SQ | +9.2% | 23.74/23.12 | +1.37% | 20% |
| [DRREDDY](https://in.tradingview.com/chart/?symbol=NSE:DRREDDY)<br><sub>📶W9 · W↑52d · ↓CMF3d</sub> | ⚠ CAUTION | Generic drugs, APIs, biosimilars for global markets | 📈 BULL_ANY_MID | 58 | ↓73 | ↓1.000 | ↓2d | SQ | +1.3% | 25.77/25.62 | -1.52% | 20% |
| [DIACABS](https://in.tradingview.com/chart/?symbol=NSE:DIACABS)<br><sub>📶W9 · 🚀SS · ★ · ↓CMF4d</sub> | ✓ SAFE | Power transmission cables and conductor manufacturing for utilities | 📈 BULL_ANY_MID | 58 | ↑98 | ↑1.056 | ↑2d | SQ | +10.2% | -11.04/-22.7 | +4.93% | 20% |
| [ASIANPAINT](https://in.tradingview.com/chart/?symbol=NSE:ASIANPAINT)<br><sub>📶W9 · W↑24d · ↓CMF5d</sub> | ⚠ CAUTION | Paint manufacturer decorative industrial coatings home décor | 📈 BULL_ANY_MID | 55 | ↑53 | ↓1.002 | ↑5d | SQ | +1.7% | 24.38/22.49 | -0.41% | 20% |
| [EPACKPEB](https://in.tradingview.com/chart/?symbol=NSE:EPACKPEB)<br><sub>RVOL177x · ↓CMF0d</sub> | ✓ SAFE | Steel prefab buildings manufacturing industrial construction solutions | ⚡ BULL_ANY_PPV | 89 | 🔄44 | ↑1.047 | ↑1d | SQ·PV | +8.2% | -32.84/-43.62 | +8.16% | 20% |
| [KSB](https://in.tradingview.com/chart/?symbol=NSE:KSB)<br><sub>↓CMF30d</sub> | ✓ SAFE | Pumps valves industrial agriculture water energy sectors | 📈 BULL_ANY_MID | 99 | 🔄17 | ↑1.007 | ↑1d | SQ | +1.1% | -34.21/-37.68 | +1.09% | 20% |
| [KALPATARU](https://in.tradingview.com/chart/?symbol=NSE:KALPATARU)<br><sub>W↑15d · ↓CMF30d</sub> | ⚠ CAUTION | Luxury residential developer Mumbai metro region MMR | 📈 BULL_ANY_MID | 94 | 🔄15 | ↑1.018 | ↑1d | SQ | +3.4% | -34.44/-40.25 | +3.37% | 20% |
| [BANARISUG](https://in.tradingview.com/chart/?symbol=NSE:BANARISUG)<br><sub>🚀SS · ↓CMF4d</sub> | ⚠ CAUTION | Sugar mills, ethanol distilleries, cogeneration plants Tamil Nadu Karnataka | 📈 BULL_ANY_MID | 69 | ↓22 | ↑1.000 | ↑1d | SQ | +0.1% | -22.61/-26.63 | +0.14% | 20% |
| [STYLAMIND](https://in.tradingview.com/chart/?symbol=NSE:STYLAMIND)<br><sub>W↑15d · ↑CMF7d</sub> | ✓ SAFE | Decorative laminates solid surfaces residential commercial | 📈 BULL_ANY_MID | 58 | ↑80 | ↓1.006 | ↑2d | SQ | +2.0% | 11.06/8.02 | -0.64% | 20% |
| [NAVA](https://in.tradingview.com/chart/?symbol=NSE:NAVA)<br><sub>W↑19d · ↑CMF11d</sub> | ✓ SAFE | Ferroalloys, power generation, mining, metals manufacturer | 📈 BULL_ANY_MID | 57 | ↑47 | ↓1.002 | ↑3d | SQ | +2.9% | -4.77/-5.03 | -0.05% | 20% |
| [ZYDUSWELL](https://in.tradingview.com/chart/?symbol=NSE:ZYDUSWELL)<br><sub>↓CMF23d</sub> | ⚠ CAUTION | Sugar substitutes, glucose powders, health FMCG consumer brands | 📈 BULL_ANY_MID | 55 | ↓47 | ↑0.999 | ↓10d | SQ | +1.6% | -46.66/-49.03 | +0.18% | 20% |
| [LUXIND](https://in.tradingview.com/chart/?symbol=NSE:LUXIND)<br><sub>W↑25d · 🚀SS · ↓CMF25d</sub> | ⚠ CAUTION | Innerwear hosiery manufacturer mid-segment men's thermal clothing | 📈 BULL_ANY_MID | 52 | ↓55 | ↓1.000 | ↓8d | SQ | +0.1% | -18.52/-19.47 | +0.00% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:TCPLPACK,NSE:INDOCO,NSE:RBLBANK,NSE:KSHINTL,NSE:CONSOFINVT,NSE:ALLDIGI,NSE:COFORGE,NSE:SIMPLEXINF,NSE:HAWKINCOOK,NSE:DRREDDY,NSE:DIACABS,NSE:ASIANPAINT,NSE:EPACKPEB,NSE:KSB,NSE:KALPATARU,NSE:BANARISUG,NSE:STYLAMIND,NSE:NAVA,NSE:ZYDUSWELL,NSE:LUXIND
```

---

### 🔥 MAJOR — PPV confirmed (10)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [HCLTECH](https://in.tradingview.com/chart/?symbol=NSE:HCLTECH)<br><sub>📶W9 · W↑38d · 🚀SS · ↓CMF13d</sub> | ✓ SAFE | IT services, digital transformation, cloud infrastructure for enterprises | ⚡ BULL_ANY_PPV | 54 | 🔄65 | ↑1.022 | ↑1d | PV | +4.4% | 10.95/10.54 | +4.37% | 20% |
| [JAGRAN](https://in.tradingview.com/chart/?symbol=NSE:JAGRAN)<br><sub>📶W9 · W↑25d · ↑CMF5d</sub> | ✓ SAFE | Hindi newspapers, radio, digital ads, outdoor media | ⚡ BULL_ANY_PPV | 49 | 🔄62 | ↑1.042 | ↑1d | PV | +6.2% | 4.47/-0.05 | +6.23% | 20% |
| [TINNARUBR](https://in.tradingview.com/chart/?symbol=NSE:TINNARUBR)<br><sub>📶W9 · W↑15d · ↑CMF11d · ÷DIV</sub> | ✓ SAFE | Waste tire recycling crumb rubber steel products circular economy | ⚡ BULL_ANY_PPV | 43 | 🔄61 | ↑1.021 | ↑12d | PV | +10.3% | 24.87/15.9 | +2.45% | 20% |
| [IVALUE](https://in.tradingview.com/chart/?symbol=NSE:IVALUE)<br><sub>📶W9 · W↑15d · 🚀SS·40x · ↓CMF0d</sub> | ✓ SAFE | IT distributor, cloud solutions, enterprise digital transformation | ⚡ BULL_ANY_PPV | 34 | 🔄51 | ↑1.040 | ↑16d | PV | +18.5% | 31.51/22.88 | +5.35% | 20% |
| [BANKBARODA](https://in.tradingview.com/chart/?symbol=NSE:BANKBARODA)<br><sub>📶W9 · W↑33d · ↑CMF19d</sub> | ✓ SAFE | Public sector bank retail corporate wholesale lending deposits | ⚡ BULL_ANY_PPV | 30 | 🔄68 | ↑1.037 | ↑26d | PV | +24.7% | 48.03/47.84 | +4.39% | 20% |
| [AXISBANK](https://in.tradingview.com/chart/?symbol=NSE:AXISBANK)<br><sub>📶W9 · W↑24d · ↑CMF30d</sub> | ⚠ CAUTION | Private bank retail corporate wholesale lending deposits | ⚡ BULL_ANY_PPV | 5 | ↑71 | ↑1.029 | ↑23d | PV | +19.6% | 51.76/50.24 | +2.52% | 20% |
| [CIPLA](https://in.tradingview.com/chart/?symbol=NSE:CIPLA)<br><sub>📶W9 · W↑24d · ↑CMF24d</sub> | ✓ SAFE | Affordable generic drugs, respiratory, global markets | ⚡ BULL_ANY_PPV | 5 | ↑62 | ↑1.018 | ↑29d | PV | +10.9% | 61.25/59.92 | +0.41% | 20% |
| [LGBBROSLTD](https://in.tradingview.com/chart/?symbol=NSE:LGBBROSLTD)<br><sub>↓CMF30d · 🎯SLING · ÷DIV</sub> | ⚠ CAUTION | Transmission chains sprockets metal parts automotive industrial | 🔥 BULL_OS_PPV | 19 | ↓30 | ↑0.985 | ↓6d | PV | +0.5% | -61.04/-61.1 | +0.13% | 20% |
| [SPMLINFRA](https://in.tradingview.com/chart/?symbol=NSE:SPMLINFRA)<br><sub>W↑19d · ↑CMF18d</sub> | ✓ SAFE | Water sewage power infrastructure EPC contractor India | ⚡ BULL_ANY_PPV | 54 | 🔄10 | ↑1.028 | ↑1d | PV | +6.4% | -30.7/-32.08 | +6.43% | 20% |
| [MOL](https://in.tradingview.com/chart/?symbol=NSE:MOL)<br><sub>RVOL137x · ↑CMF0d · ÷DIV</sub> | ✓ SAFE | Agrochemicals, pigments, dyes for farmers and industry | ⚡ BULL_ANY_PPV | 49 | 🔄39 | ↑1.058 | ↑1d | PV | +9.9% | -37.26/-49.38 | +9.88% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:HCLTECH,NSE:JAGRAN,NSE:TINNARUBR,NSE:IVALUE,NSE:BANKBARODA,NSE:AXISBANK,NSE:CIPLA,NSE:LGBBROSLTD,NSE:SPMLINFRA,NSE:MOL
```

### 🟢 OVERSOLD — reversal from −53/−60 (4)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [GRMOVER](https://in.tradingview.com/chart/?symbol=NSE:GRMOVER)<br><sub>↓CMF19d · ⚠️TRAP</sub> | ✓ SAFE | Basmati rice milling processing domestic export markets | 🟢 BULL_OVERSOLD | 5 | ↓2 | ↑0.960 | ↓27d | — | -15.4% | -60.14/-61.57 | -0.85% | 20% |
| [TCIEXP](https://in.tradingview.com/chart/?symbol=NSE:TCIEXP)<br><sub>↓CMF30d · ⚠️TRAP</sub> | ✓ SAFE | Express cargo logistics, multiple transport modes, B2B | 🟡 BULL_OS_L2 | 15 | ↓4 | ↑0.947 | ↓10d | — | -18.5% | -58.05/-58.47 | -0.23% | 20% |
| [GKENERGY](https://in.tradingview.com/chart/?symbol=NSE:GKENERGY)<br><sub>↓CMF30d · ⚠️TRAP</sub> | ✓ SAFE | Solar pump EPC services for Indian agricultural sector | 🟡 BULL_OS_L2 | 14 | ↓4 | ↓0.998 | ↓6d | — | -1.0% | -49.91/-54.11 | -0.29% | 20% |
| [STYRENIX](https://in.tradingview.com/chart/?symbol=NSE:STYRENIX)<br><sub>↓CMF0d · 🎯SLING</sub> | ⚠ CAUTION | ABS SAN polystyrene producer automotive consumer appliances | 🟡 BULL_OS_L2 | 8 | ↓23 | ↑0.986 | ↓17d | — | -7.0% | -56.38/-56.39 | +0.47% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:GRMOVER,NSE:TCIEXP,NSE:GKENERGY,NSE:STYRENIX
```

### 📈 MID-RANGE — any cross, WT2 > −53, no PPV (18)
| Symbol | Trap | Label | Signal | Erly | RS | C/AvgC | ZL | Flags | ZL Chg% | WT | Day Chg | Circuit |
|--------|:----:|-------|--------|-----:|:--:|-------:|:--:|:-----:|--------:|:--:|--------:|:-------:|
| [WIPRO](https://in.tradingview.com/chart/?symbol=NSE:WIPRO)<br><sub>📶W9 · W↑38d · 🚀SS · ↓CMF5d</sub> | ✓ SAFE | IT services, consulting, digital transformation, global enterprise clients | 📈 BULL_ANY_MID | 59 | 🔄55 | ↑1.015 | ↑1d | — | +2.6% | 13.89/11.71 | +2.59% | 20% |
| [KROSS](https://in.tradingview.com/chart/?symbol=NSE:KROSS)<br><sub>📶W9 · ↓CMF11d</sub> | ✓ SAFE | Commercial vehicle axles and farm equipment safety components | 📈 BULL_ANY_MID | 54 | 🔄92 | ↑1.020 | ↑1d | — | +2.9% | -18.13/-20.29 | +2.88% | 20% |
| [CNL](https://in.tradingview.com/chart/?symbol=NSE:CNL)<br><sub>📶W9 · ↑CMF26d · DEL84%(T-1)</sub> | ✓ SAFE | Tech distributor for IT imaging lifestyle security products | 📈 BULL_ANY_MID | 54 | 🔄96 | ↑1.026 | ↑1d | — | +4.0% | -4.01/-6.57 | +4.05% | 20% 🟦 |
| [CORONA](https://in.tradingview.com/chart/?symbol=NSE:CORONA)<br><sub>📶W9 · ↓CMF17d</sub> | ✓ SAFE | Pharma formulations: women's health, cardiology, pain management | 📈 BULL_ANY_MID | 49 | 🔄50 | ↑1.037 | ↑1d | — | +5.0% | -10.25/-12.43 | +5.03% | 20% |
| [FSL](https://in.tradingview.com/chart/?symbol=NSE:FSL)<br><sub>📶W9 · ↓CMF10d</sub> | ✓ SAFE | BPO services healthcare banking financial services outsourcing | 📈 BULL_ANY_MID | 23 | ↑70 | ↑1.029 | ↑2d | — | +7.3% | -16.09/-24.11 | +1.60% | 20% |
| [ASTERDM](https://in.tradingview.com/chart/?symbol=NSE:ASTERDM)<br><sub>📶W9 · W↑18d · ↑CMF13d</sub> | ✓ SAFE | Multi-specialty hospitals clinics diagnostics India healthcare services | 📈 BULL_ANY_MID | 18 | ↑64 | ↓1.018 | ↑2d | — | +4.2% | 33.22/32.88 | -0.13% | 20% |
| [VIJAYA](https://in.tradingview.com/chart/?symbol=NSE:VIJAYA)<br><sub>📶W9 · W↑15d · 🚀SS · ★ · ↑CMF30d</sub> | ✓ SAFE | Diagnostic imaging radiology labs southern India healthcare | 📈 BULL_ANY_MID | 5 | ↑87 | ↑1.037 | ↑15d | — | +15.8% | 51.29/47.14 | +2.13% | 20% |
| [MAXHEALTH](https://in.tradingview.com/chart/?symbol=NSE:MAXHEALTH)<br><sub>📶W9 · W↑18d · ↑CMF19d</sub> | ✓ SAFE | Tertiary quaternary hospitals North India Delhi NCR | 📈 BULL_ANY_MID | 0 | ↑63 | ↓1.024 | ↑25d | — | +27.8% | 50.09/48.92 | -2.00% | 20% |
| [APOLLOHOSP](https://in.tradingview.com/chart/?symbol=NSE:APOLLOHOSP)<br><sub>📶W9 · W↑18d · ↑CMF30d</sub> | ✓ SAFE | Private hospital chain, diagnostic centers, pharmacy services | 📈 BULL_ANY_MID | 0 | ↑74 | ↓1.016 | ↑27d | — | +19.1% | 53.47/52.41 | -1.10% | 20% |
| [WABAG](https://in.tradingview.com/chart/?symbol=NSE:WABAG)<br><sub>↓CMF0d</sub> | ✓ SAFE | Water treatment plants, waste management, infrastructure utilities | 📈 BULL_ANY_MID | 59 | 🔄75 | ↑1.008 | ↑1d | — | +2.4% | -27.23/-27.8 | +2.37% | 20% |
| [ZEEL](https://in.tradingview.com/chart/?symbol=NSE:ZEEL)<br><sub>W↑15d · ↑CMF0d</sub> | ✓ SAFE | Hindi films TV channels digital streaming content production | 📈 BULL_ANY_MID | 59 | 🔄5 | ↑1.011 | ↑1d | — | +2.2% | -19.97/-21.56 | +2.21% | 20% |
| [BLUESTONE](https://in.tradingview.com/chart/?symbol=NSE:BLUESTONE)<br><sub>↑CMF5d · ÷DIV</sub> | ✓ SAFE | Design jewellery retail omnichannel diamonds gold platinu | 📈 BULL_ANY_MID | 55 | 🔄72 | ↑1.001 | ↓5d | — | -1.4% | -35.32/-37.06 | +0.21% | 20% |
| [SAMMAANCAP](https://in.tradingview.com/chart/?symbol=NSE:SAMMAANCAP)<br><sub>🚀SS · ↓CMF6d</sub> | ✓ SAFE | Housing finance NBFC, home loans, property collateral | 📈 BULL_ANY_MID | 40 | 🔄10 | ↑1.003 | ↓23d | — | +2.1% | -34.11/-34.5 | +2.77% | 20% |
| [PRICOLLTD](https://in.tradingview.com/chart/?symbol=NSE:PRICOLLTD)<br><sub>↓CMF14d</sub> | ✓ SAFE | Automotive instrument clusters and precision components for OEMs | 📈 BULL_ANY_MID | 40 | 🔄43 | ↑1.002 | ↓25d | — | -3.5% | -25.33/-26.44 | +0.60% | 20% |
| [MOREPENLAB](https://in.tradingview.com/chart/?symbol=NSE:MOREPENLAB)<br><sub>↓CMF21d</sub> | ✓ SAFE | APIs, generics, home diagnostics for patients | 📈 BULL_ANY_MID | 40 | 🔄94 | ↑1.015 | ↓26d | — | -28.7% | -49.74/-52.85 | +4.99% | 5% 🟥 |
| [MATRIMONY](https://in.tradingview.com/chart/?symbol=NSE:MATRIMONY)<br><sub>↓CMF17d</sub> | ✓ SAFE | Online matrimonial matchmaking services for Indian marriage market | 📈 BULL_ANY_MID | 40 | 🔄73 | ↑1.005 | ↓28d | — | +2.7% | -15.21/-17.53 | +1.55% | 20% |
| [GPIL](https://in.tradingview.com/chart/?symbol=NSE:GPIL)<br><sub>W↑19d · ↑CMF14d</sub> | ✓ SAFE | Steel and sponge iron maker from iron ore mining operations | 📈 BULL_ANY_MID | 23 | ↑26 | ↑1.015 | ↑2d | — | +5.0% | -4.17/-7.01 | +0.52% | 20% |
| [MANAPPURAM](https://in.tradingview.com/chart/?symbol=NSE:MANAPPURAM)<br><sub>↓CMF15d</sub> | ✓ SAFE | Gold loan NBFC serving retail unbanked borrowers | 📈 BULL_ANY_MID | 5 | ↓25 | ↑0.986 | ↓24d | — | -10.7% | -44.83/-45.24 | +0.70% | 20% |

```
###INDICES,NSE:NIFTYSMLCAP250,NSE:NIFTYMIDSML400,###COMMODITIES,MCX:GOLDM1!,MCX:SILVERM1!,MCX:COPPER1!,MCX:ALUMINIUM1!,###WATCHLIST,NSE:WIPRO,NSE:KROSS,NSE:CNL,NSE:CORONA,NSE:FSL,NSE:ASTERDM,NSE:VIJAYA,NSE:MAXHEALTH,NSE:APOLLOHOSP,NSE:WABAG,NSE:ZEEL,NSE:BLUESTONE,NSE:SAMMAANCAP,NSE:PRICOLLTD,NSE:MOREPENLAB,NSE:MATRIMONY,NSE:GPIL,NSE:MANAPPURAM
```

---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
