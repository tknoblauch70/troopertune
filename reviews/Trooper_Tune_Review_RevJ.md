# Trooper Rev J review, December 23, 2026

Base: your current tune saved at 3:11 PM (Rev I plus your edits). Log: 2026-12-23_15.03.16, 29.3 minutes, 61 to 186°F.

## What the log showed

| | Dec 20 (Rev H) | Dec 23 (Rev I) |
|---|---|---|
| Stalls | 3 | 2 |
| Other dips below 750 rpm | 14 | 9 |
| Tip-ins reaching 15+ AFR | 24 of 25 | 14 of 15 |
| Warm idle AFR | 13.6 | 13.5 |
| Warm idle rpm | 936 | 885 |

- Coast-down stalls: rpm falls, manifold pressure climbs to 35-60 kPa and AFR drifts to 15-15.9. In the dip at 1,615 s the idle valve held about 35% throughout, so extra air alone did not catch it. A misfire can also read lean, so the cause is likely, not proven.
- Tip-in: lean for about 0.2-0.7 s right after the throttle opens, then 11-12 AFR while the enrichment tail continues. It needs more fuel early and less late.

## Changes

| Setting | Was | Rev J |
|---|---|---|
| TPS accel fuel (ms) | 1.5 / 3.7 / 4.5 / 6.0 | 1.5 / 4.6 / 6.2 / 7.5 |
| MAP accel fuel (ms) | 3.0 / 6.0 / 9.0 / 12.0 | 3.5 / 7.5 / 10.5 / 13.0 |
| Accel time (s) | 0.8 | 0.6 |
| Accel taper time (s) | 1.2 | 1.0 |
| Dashpot decay factor | 2 | 1 |
| VE, 18 kPa, 800-1,100 rpm | 49 | 46 |
| VE, 35-60 kPa, 600-1,000 rpm | see below | up 2-6 points |

VE at 600 / 750 / 800 / 1,000 rpm:

| kPa | Was | Rev J |
|---|---|---|
| 35 | 54 / 55 / 55 / 56 | 59 / 61 / 61 / 60 |
| 40 | 58 / 59 / 59 / 59 | 64 / 65 / 65 / 63 |
| 45 | 58 / 59 / 59 / 60 | 64 / 65 / 65 / 64 |
| 50 | 58 / 59 / 59 / 60 | 64 / 65 / 65 / 64 |
| 55 | 60 / 60 / 60 / 61 | 65 / 65 / 65 / 65 |
| 60 | 63 / 64 / 64 / 66 | 66 / 67 / 67 / 68 |

## Left alone on purpose

- Closed-throttle coast is rich (about 12 AFR). Leaning it now could worsen the lean tip-in that follows, so it waits.
- Overrun fuel cut stays off until the stalls are gone.
- Fuel at 40-60 kPa cruise is mostly within about 2% of target. Spark and warm-up enrichment are unchanged.

## Watch next drive

- Idle: expect roughly 13.8 AFR (estimate).
- If rpm hangs between shifts, return dashpot decay to 2.
- If tip-in bogs and AFR reads below about 11, the added accel fuel is too much.
- Sources for dashpot decay: https://www.msextra.com/doc/pdf/Megasquirt2_TunerStudio_MS_Lite_Reference-3.3.pdf and https://www.msextra.com/forums/viewtopic.php?t=52216 (the second says newer firmware dropped the feature, so it may do nothing on 3.4.4).
