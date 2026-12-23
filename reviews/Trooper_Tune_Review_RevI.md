# Trooper MicroSquirt Tune Review, Rev I (Dec 20, 2026 cold-start drive)

Log `2026-12-20_10.05.36`: 31 minutes. Cold start at 56 °F coolant (intake air 62–74 °F), warming to 180 °F.

Rev H was in the ECU, plus two changes of yours made before the drive:
- Cold ASE cycles raised to 1000.
- ASE 45% / 36% at 102 / 114 °F.

You made two more edits during the drive, and Rev I keeps both:
- Decel fuel (`tdePct`) 35 → 33.
- VE at 18 kPa / 1300 rpm 44 → 47.

## Findings

### 1. Cold start: good

It fired immediately. The first 90 s of idle were steady (±10–20 rpm) at 10.8–13.6 AFR, with the idle valve at its 78% maximum. No changes there.

### 2. Cold idle wavering (73–100 °F, about 1.5–3.5 min): a fuel loop with about a 7 s cycle

| Phase | RPM | MAP | AFR | Timing |
|---|---|---|---|---|
| High | 1340–1375 | 30 kPa | 12.6–13.1 (rich) | 17° |
| Sagging | 1100 → 900 | 35 → 43 kPa | 14.5 → 15.9 (lean) | 12° |

When rpm sags, the manifold fills and the mixture goes lean. The timing also drops, because the spark table has a dip at 1100 rpm (11.7°). Both cut torque, so rpm sags further, until it recovers and overshoots into the rich 30 kPa area.

The idle valve barely moved through this (±2–4%). The idle-timing correction, which normally damps exactly this kind of swing, is set to work only above 140 °F.

### 3. Mid-warmup stalls (122 °F, 129 °F, 164 °F): coasting down to idle

All three looked the same:
1. You coast down off the throttle. The idle valve steps from 9% to about 30%, which is its normal warm idle position plus only about 2% extra.
2. Rpm keeps falling at 300–500 rpm/s straight through the idle target.
3. As rpm drops below 1000, MAP climbs to 35–60 kPa and the AFR goes to 15–15.9.
4. Timing sits near 12°. The idle-timing correction only kicks in after a 2 s delay, which is too late.

There were also about 15 near-stalls (dips to 340–700 rpm) on returns to idle. The Dec 19 late-morning log had almost none, with the same idle-area VE. The cooler intake air today and the warm-restart fuel behavior seen before may be making it worse.

### 4. Fuel shape around idle (measured AFR ÷ target, steady samples)

| Cell | Cold (75–110 °F) | Mid (110–140 °F) | Hot (>145 °F) |
|---|---|---|---|
| 30 kPa / 1100 rpm | 0.95 | 0.82 | 0.82 |
| 30 kPa / 1300 rpm | 0.92 | 0.74 | — |
| 35 kPa / 800–1000 rpm | 1.05 | — | 1.06 |
| 40 kPa / 1000 rpm | 1.09 | — | — |

Below 1.0 is rich, above 1.0 is lean. The table is rich at light load just above idle rpm and lean once MAP climbs at low rpm. That shape drives both the wavering and the stalls.

### 5. Tip-in lean to 15:1: mostly on upshifts

On almost every shift, coasting at 18 kPa reads rich (about 10–11). Then, 0.6–1.0 s after you get back on the throttle (MAP 65–80 kPa), the AFR jumps to 15.2–15.9 for about 0.3 s before settling at 12.5–13.

That's the point where the acceleration fuel has passed its full-strength period (0.5 s) and is tapering off. The high-vacuum coast also dries the port walls, so the fuel film needs more fuel to rebuild after the shift.

## Rev I changes

| Setting | Was | Rev I | Why |
|---|---|---|---|
| VE 30 kPa, 1100 / 1300 rpm | 49 / 49 | 45 / 45 | rich side of the loop |
| VE 35 kPa, 600 / 750 / 800 / 1000 rpm | 51 / 52 / 52 / 53 | 54 / 55 / 55 / 56 | lean side of the loop and the stall zone |
| VE 40 kPa, 600 / 750 / 800 / 1000 rpm | 55 / 56 / 56 / 56 | 58 / 59 / 59 / 59 | same |
| VE 45 kPa, 600 / 750 / 800 / 1000 rpm | 56 / 57 / 57 / 58 | 58 / 59 / 59 / 60 | same |
| Spark table, 1100 rpm column, 25 / 31 / 38 kPa rows | 11.7° | 14.0° | removes the timing dip that drops torque as rpm sags |
| Idle advance active above CLT | 140 °F | 60 °F | lets the rpm-error timing correction (+8° at −300 rpm) damp cold idle |
| Idle advance delay | 2 s | 1 s | reacts before the engine falls through idle |
| Idle advance active below rpm | 1400 | 1500 | cold idle runs up to about 1380 |
| Idle valve dashpot adder | 1.96% | 7.84% | about 38% valve on throttle close instead of 31%, decaying back |
| AE full-strength time (`taeTime`) | 0.5 s | 0.8 s | covers the lean point 0.6–1.0 s after tip-in |
| AE taper time | 1.0 s | 1.2 s | softer fade-out |

Unchanged:
- Your 18 kPa / 1300 = 47 and `tdePct` 33.
- ASE, WUE and cold start.
- The AE amounts.
- The AFR targets.

## Check before burning

| Setting | Should read |
|---|---|
| VE 30 kPa / 1300 rpm | 45 |
| VE 40 kPa / 800 rpm | 59 |
| Spark 31 kPa / 1100 rpm | 14.0 |
| Idle advance CLT | 60 °F |
| Dashpot adder | 7.8% |
| `taeTime` | 0.8 s |

The VE paste file (Rev I) has 101 kPa as its top row.

## What to watch on the next drive

- **Coast-down to idle:** rpm should bottom out above about 750. If it still sags hard, raise the dashpot adder to about 10% before touching anything else.
- **Hot idle rpm** may come up slightly from the extra timing. The idle valve should pull back on its own.
- **Upshifts:** look for the 15–15.9 spike after the shift. If it's gone but the first 0.3 s reads below 10.5, cut `taeTime` back to 0.7.
- **Overrun fuel cut** is still Off. The rich 18 kPa coast (10–11 AFR) is where it would pay off in economy. Leave it until the stalls are fixed.
