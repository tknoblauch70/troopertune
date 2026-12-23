# Trooper MicroSquirt Tune Review, Rev H (Dec 19, 2026, afternoon restart)

Log `2026-12-19_16.31.07`: 11.5 minutes. Restart at 102 °F coolant (intake air 87 °F), warming to 167 °F. The log started before cranking.

Rev H starts from your CurrentTune and keeps your edits:
- WUE 110 at 100 °F.
- 18 and 30 kPa cells at 800–1300 rpm set to 49 (hot idle).
- The top ASE temperature bin moved to 170 °F.

## Correction to Rev G

ASE uses its own temperature axis (`temp_table_p5`): 6.2 / 34.9 / 59.6 / 78.8 / 93.3 / 102.6 / 113.7 / 125.6 / 140.7 / 170 °F. It does not use the warmup axis. Rev G's ASE changes therefore landed on the 113.7–170 °F bins.

Also, the ASE cycle counts in your ECU are still the old values (263 / 222 / 181 / 140 / 101), not Rev G's 400s. Either they didn't load or they were set back.

## What the restart showed

1. **ASE ended almost immediately.** At 102 °F, warmup correction started at 144% and fell to the plain WUE value (106%) within about 8 s of starting (263 cycles; at idle about 33 cycles per second).
2. **About 40 s of lean idle after that.** The AFR sat at 15.9. The idle valve went to its 78% maximum trying to hold rpm, and rpm sagged to about 360 once (t ≈ 59 s).
3. **Rich-then-lean drift.** After each small fuel bump, the AFR dropped to about 11.3 and then drifted back to 15–15.5 over about 8 s while the injector command and MAP stayed nearly flat. You saw the same pattern on the warm restart this morning.
4. **Your WUE bump at about 44 s helped.** Idle settled to about 14.6–15.4 at 105–118 °F, still a bit lean.
5. **Hot idle at the end:** 13.6 at about 910 rpm with your 49 cells. Good.

Item 3 is worth watching. The mixture changes while the commanded fuel doesn't, which is often a fuel-delivery effect on a heat-soaked restart: hot fuel or vapor in the rail, or pressure that sags until cool fuel arrives. A fuel pressure gauge on a warm restart would confirm or rule it out. The tune can cover it with more ASE and warmup fuel, but if pressure is dropping, that's the real cause.

## Decel richness and the 600 rpm column

Almost no decel time is spent at 600 rpm. In both of today's warm logs, decel ran at 1,300–3,200 rpm with MAP below 20 kPa, which uses the 18 kPa row:

| Warm decel | 1300–1600 rpm | 1600–2000 | 2000–2500 | 2500–3200 |
|---|---|---|---|---|
| AFR, late-morning log | 11.3 | 11.3 | 11.5 | 11.3 |
| AFR, this log | 11.9 | 11.6 | 12.1 | — |

The 600 column is only used below about 750 rpm, so changing it won't affect decel. Rev H leans the 18 kPa row where decel actually happens:

| 18 kPa row | 1300 | 1750 | 2050 | 2400 | 2800 |
|---|---|---|---|---|---|
| Your current | 49 | 46 | 47 | 48 | 50 |
| Rev H | 44 | 41 | 41 | 42 | 44 |

Your idle cells at 800–1100 rpm (49) are unchanged.

## Rev H changes

| Setting | Was | Rev H |
|---|---|---|
| 18 kPa VE, 1300–2800 rpm | 49 / 46 / 47 / 48 / 50 | 44 / 41 / 41 / 42 / 44 |
| ASE % at 113.7 / 125.6 / 140.7 °F | 30 / 25 / 20 | 35 / 30 / 25 |
| ASE cycles at 78.8–140.7 °F | 345 / 304 / 263 / 222 / 181 / 140 | 1000 each (about 30 s at idle) |
| ASE cycles at 170 °F | 101 | 600 |
| WUE at 100 °F | 110 (your edit) | 114 |
| WUE at 135 °F | 102 | 105 |

Unchanged:
- Cold ASE bins (≤59.6 °F).
- Cold WUE.
- AE settings (tip-in is close).
- Everything else.

The cold ASE bins are still 550 / 499 / 400 cycles, shorter than the new mid-temperature 1000. If tomorrow's cold start goes lean after the first 15–20 s, those are the next to lengthen.

If TunerStudio won't accept 1000 cycles, use the largest value it allows and tell me what that is.

## Trade-off to watch

The engine wants more fuel at idle at 100–120 °F than in light driving at the same temperature, and WUE applies to both. Rev H adds a little WUE (about +3–4% at 100–120 °F) and leans on the longer ASE for the first half minute. If light cruise at 100–130 °F goes below about 13, pull the 100 °F WUE back toward 110.

## Optional: overrun fuel cut

Fuel cut is still Off. You turned it off after stalls on resume at about 1300 rpm, but that was with the scrambled table. With the corrected table and longer AE taper, it could be tried with Resume RPM (`fc_rpm_lower`) at 1500 and Cut RPM (`fc_rpm`) at 1800. It would remove decel fuel entirely above those rpm and help economy. Leave it for later if you'd rather change one thing at a time.

## Check before burning

| Setting | Should read |
|---|---|
| VE 18 kPa / 2050 rpm | 41 |
| VE 18 kPa / 1000 rpm | 49 |
| ASE cycles, 102.6 °F bin | 1000 |
| WUE at 100 °F | 114 |
