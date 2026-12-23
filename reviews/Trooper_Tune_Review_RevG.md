# Trooper MicroSquirt Tune Review, Rev G (Dec 19, 2026, second drive)

Log `2026-12-19_10.37.21`: 29 minutes. Warm restart at 117 °F coolant (intake air 86 °F, heat-soaked), warming to 187 °F, max 3,144 rpm.

Rev G starts from your CurrentTune, so it keeps your edits: the smoothed 18/30 kPa rows, WUE 106/102 at 100/135 °F, and Decel Fuel Amount 35%.

## 1. Idle hunting after a warm restart

For the first 45 seconds the idle ran in a roughly 10-second cycle:
1. With the injector pulse steady at about 3.6–3.8%, the AFR drifted from about 12 to the 15.9 limit over 5–6 s.
2. As it went lean, rpm sagged from about 1,000 to as low as 336–490, and MAP climbed to 70–78 kPa (near stall).
3. The idle valve opened to 55–58% and rpm flared to about 1,500.
4. The mixture went rich (about 11.5) and the cycle repeated.

The mixture changes while the fuel command stays the same. That points to heat-soak fuel loss after a warm restart (hot fuel and hot ports), not to the idle valve or PID. The idle valve is reacting to the stumble, not causing it. By 130 °F the idle had settled to 958 ± 49 rpm, and after that it held within ±25–55 rpm.

After-start enrichment (ASE) is the right tool for this. It only acts right after a start. Your ASE at warm temperatures was very small and very short: about 6–17% for about 140–180 cycles at 100–135 °F, which is gone within seconds.

| ASE bin (°F) | 83.7 | 100 | 135 | 160 |
|---|---|---|---|---|
| ASE % (was → Rev G) | 27 → 30 | 17 → 25 | 6 → 20 | 0 → 12 |
| ASE cycles (was → Rev G) | 222 → 400 | 181 → 400 | 140 → 400 | 101 → 300 |

Cold-start bins (≤65 °F) are unchanged, so tomorrow's cold start won't be affected. If a warm restart is still lean, raise the 135 °F and 160 °F bins in steps of 5%. If it's rich (below about 12.5), lower them.

## 2. Stumble on tip-in from a stop

There were 11 tip-ins from idle while warm. The AFR pegged lean in 9 of them. Every one followed the same pattern:
- The acceleration fuel lasted its full 0.4 s, then tapered out by about 0.7 s.
- At 0.5–1.2 s after the pedal moved, the AFR pegged at 15.9 and stayed lean for 0.8–1.7 s.
- This happened at 1,100–1,800 rpm and 55–95 kPa, which matches the stumble and catch you felt.

Most of these cells are correct in steady driving (within ±3%), so this isn't the base table. At low rpm the fuel film on the manifold walls takes longer to build than the acceleration fuel lasts. The fix is to hold the acceleration fuel longer:

| Setting | Was | Rev G |
|---|---|---|
| Accel time (taeTime) | 0.4 s | 0.5 s |
| Accel taper time (aeTaperTime) | 0.3 s | 1.0 s |

The peak amount is unchanged. It now fades over about 1.5 s instead of ending at 0.7 s. If quick tip-ins at higher rpm now show a rich dip below about 11.5, shorten the taper to 0.7 s.

## 3. Fuel table

From steady warm driving (coolant above 150 °F, at least 2 s after any acceleration fuel):

| Area | What the log showed | Rev G change vs your current table |
|---|---|---|
| 18 kPa row, 1100–2800 rpm (coasting) | 11–22% rich | -11 to -13% |
| 30 kPa row, 1100–2800 rpm (light load, lift-off) | 10–15% rich | -9 to -12% |
| 18/30 kPa at 800–1000 rpm (warm idle) | 5–7% rich (idle 13.0–13.3) | -6% |
| 2050–2400 rpm, 40–66 kPa (light cruise) | Average right, but pegged lean 20–46% of the time | +2 to +9% |
| ≤1300 rpm, ≥71 kPa (pull-away, lugging) | Still pegged lean right after the acceleration fuel ends | +4% |
| Everything else with data | Within ±3% | Small trims only |

Your smoothed rows made the bottom of the table 10–22% rich compared with what the engine wants. That's why lift-off and warm idle read 12–13. Rev G pulls those rows back to where the data says they should be.

## Loading

Load `Trooper_2026-12-19_RevG.msq`, or paste `Trooper_VE_RevG_paste.txt` into VE Table 1 (top-left cell = 101 kPa / 600 rpm). If you paste, set accel time, taper time and the ASE % and cycle tables by hand from the tables above.

Check these cells before burning:

| MAP | RPM | Should read |
|---|---|---|
| 30 kPa | 800 | 47 |
| 30 kPa | 1300 | 45 |
| 18 kPa | 2050 | 47 |
| 40 kPa | 2050 | 58 |
| 96 kPa | 1000 | 83 |
| 101 kPa | 5500 | 98 |

## Tomorrow's cold-start log

Please capture these if you can:
1. Start the log before cranking so the after-start period is recorded.
2. A cold start, then 1–2 minutes of idle.
3. Some pull-aways from a stop, both cool and warm.
4. Later, a warm restart after the truck has sat for 15–30 minutes, which is the condition you described.
