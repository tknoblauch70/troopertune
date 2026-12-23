# Trooper MicroSquirt Tune Review, Rev F (Dec 19, 2026)

Dec 19 log: 33 minutes, coolant 44 °F to 189 °F, max 3,444 rpm.

## What the log shows

### 1. The paste mostly worked, but the 30 kPa row didn't
15 of the 16 rows match Rev E. The **30 kPa row** (second from the bottom) is still the old scrambled row: 58 / 63 / 64 at 1300–2050 rpm, where it should be 47 / 47 / 48. That is 23–34% rich right at idle, light cruise and coast. That row alone accounts for much of today's rich idle and decel. Rev F rewrites the whole table.

### 2. Cold stumbles: two things working against each other
- **Too much warmup fuel at 60–110 °F.** In steady driving the AFR was 11.3–12.6 at 55–100 °F. Normalized against the warm data, the engine needed about 10–15% less warmup fuel than the table gave it.
- **Lean flash on every tip-in.** Even with 5 ms of AE, the AFR pegs at 15.9 for 0.2–0.6 s after almost every cold tip-in, then swings rich. Cold fuel sticks to the manifold walls, so the AE doesn't arrive in time.
- **Pull-away and lugging cells are lean.** Below 1300 rpm at 66–101 kPa (letting the clutch out, lugging in gear), the warm AFR read pegged lean 56–86% of the time. The worst stumble in the log (t ≈ 171 s, 82 °F) was a pull-away. MAP went to 90 kPa, rpm fell to about 350, and the AFR stayed pegged at 15.9 for about 1.5 s.
- **Full-load AFR target was 14.2.** The table has "include AFR target" on, so the target changes the fuel delivered. 14.2 at full load is too lean for power and for pulling away.

### 3. Wavering AFR at 60 mph
In the 2,900–3,000 rpm cruise segments:
- **The cruise target was 14.9.** Readings of 15.0–15.6 were the engine doing what it was told.
- **Small pedal changes trigger AE.** The MAP-based AE threshold was 20 kPa/s, and small pedal moves on the highway cross it. Each time, about 30% extra fuel goes in for a moment and the AFR dips to about 13.
- **Small lifts trigger the decel cut.** The same 20 kPa/s threshold fires the decel fuel cut on small lifts. The injector pulse drops to about half for an instant, which shows up as a lean blip. This happened 118 times in the log, 26 of them during steady cruise.

### 4. Steady-state fuel table is close
Away from the broken row, nearly every warm cell with data is within ±3% of what the log says it should be. Exceptions:
- **Idle (18/30 kPa, 800–1100 rpm):** needs 3–5% less.
- **Coasting (18 kPa, 2050–2800 rpm):** needs 9–21% less. This is the rich decel you see.

## Rev F changes (from your CurrentTune of Dec 19)

| Setting | Was | Rev F | Why |
|---|---|---|---|
| VE table | Rev E + bad 30 kPa row | Whole table rewritten | Fixes the 30 kPa row; idle -2 to -4%; coast row -4 to -12%; 600–1300 rpm at ≥66 kPa +7 to +9%; 1750 rpm at ≥66 kPa +4% |
| AFR target, 80–100 kPa, up to 3600 rpm | 14.2 | 13.2 | Power enrichment and pull-away |
| AFR target, 75 kPa | 13.9–14.2 | 13.6 | Blend |
| AFR target, 70 kPa | 14.1–14.9 | 14.0 | Blend |
| AFR target, cruise cells at 14.7–14.9 | 14.7–14.9 | 14.6 | Steadier cruise, less lean surge |
| Warmup (WUE) at 65.4 / 83.7 / 100 °F | 128 / 120 / 112 | 123 / 114 / 105 | Was 10–15% rich in steady driving |
| Cold AE multiplier (taeColdM) | 140% | 170% | Cold tip-in lean flash |
| MAP AE / decel threshold (mapThresh) | 20 kPa/s | 40 kPa/s | Stops AE and decel cuts from small pedal moves at cruise. Real tip-ins in the log ran 90–240 kPa/s, so they still trigger. |

Unchanged: TPS AE curve and threshold, AE time 0.4 s and taper 0.3 s, your Decel Fuel Amount of 36%, your iacpostest of 30, idle and spark settings.

Expected results:
- Warm idle about 14.0.
- Light cruise 14.2–14.6 and steadier.
- About 13.2 under heavy load.
- Cold steady driving about 12.8–13.2 instead of 11–12.

## Loading it

1. Load `Trooper_2026-12-19_RevF.msq`, or paste `Trooper_VE_RevF_paste.txt` into VE Table 1 (top-left cell = 101 kPa / 600 rpm). If you paste, also paste `Trooper_AFR_Target_RevF_paste.txt` into AFR Table 1 (top-left = 100 kPa / 600 rpm) and set the four single values from the table above by hand.
2. **Check these VE cells before burning,** especially the 30 kPa row:

| MAP | RPM | Should read |
|---|---|---|
| 30 kPa | 800 | 46 |
| 30 kPa | 1300 | 46 |
| 30 kPa | 2050 | 48 |
| 18 kPa | 2800 | 42 |
| 66 kPa | 1000 | 70 |
| 45 kPa | 2800 | 61 |
| 101 kPa | 600 | 80 |
| 101 kPa | 5500 | 98 |

3. Burn.

## Decel Fuel Amount

You've taken it from 50 to 41 to 36. Lower values cut more fuel on throttle lift, which also dries the manifold walls, so the tip-in after a shift goes leaner. Rev F leans the coast row itself, so the very rich decel should mostly go away on its own. If you feel a hesitation right after shifts, raise it back toward 50.

## Next log

- A cold start, the same as today.
- Some pull-aways from a stop.
- A few minutes of 60 mph cruise.
- Stay under about 3,500 rpm until the high-rpm cells have data.

Questions to answer from that log:
- Do the cold tip-ins still go lean? If so, raise taeColdM again, or add cold AE time.
- Is the cold steady AFR now about 13?
- Is the 60 mph AFR steady?
