# Trooper MicroSquirt Tune Review, Rev E (Dec 18, 2026)

## What the Dec 18 files show

Both of the files you sent (`Trooper_2026-12-17_RevD.msq` and `CurrentTune.msq`) are identical. They have the Rev D comment, but the **fuel (VE) table in them is not Rev D's.** It is the scrambled table that was in the ECU on Dec 17, plus about 14 cells you edited live. 169 of the 256 cells differ from Rev D.

Rev D's other changes did reach the ECU (AE time 0.4 s, taper 0.3 s). The VE table did not. TunerStudio then saved the ECU's table back into the file.

The scrambled table explains everything you noticed:

| Area of the table | Scrambled ECU vs correct table | What you feel |
|---|---|---|
| 30 kPa, 1300–2050 rpm (light cruise, decel) | +23 to +34% rich | Decel AFR below 10, poor economy |
| 18 kPa, 1300–2800 rpm (closed throttle, coasting) | +12 to +14% rich | Rich decel |
| 45–66 kPa, 800–2050 rpm (tip-in area) | up to +23% rich | AE stumble that changes with how you hit the pedal |
| 71–96 kPa, 1750–2800 rpm | +4 to +12% rich | Rich under load |
| 4000–5500 rpm below 66 kPa | -13 to -24% **lean** | **Risk.** Keep it under about 3,500 rpm until the new table is loaded |
| Warm idle | slightly rich | 13.1–13.3 instead of 14 |

## Rev E changes

Rev E starts from your current file, so it keeps all your live edits.

1. **VE table:** Rev D's rebuilt table, with the warm-idle cells (18 and 30 kPa, 750–1100 rpm) leaned about 3% more. Re-running the Dec 17 warm-idle data through the new table predicts about **13.9 AFR** at idle, inside your 13.8–14.2 window.
2. **veTable1dozen alias:** written as the first 144 values of the table, 12 per line, so it matches the main table exactly.
3. **Kept as you set them:** TPS AE bins 1.5 / 3.7 / 4.5 / 6, cold AE multiplier 140%, Decel Fuel Amount 41%, AE time 0.4 s, taper 0.3 s.

Only `veTable1` and `veTable1dozen` differ from your current file. Line endings and array formats were checked.

## Getting the VE table into the ECU (important)

Use either method, but **check the cells below before you save or drive.**

Method A (load the tune):
1. With the ECU connected, use File > Open/Load Tune and pick `Trooper_2026-12-18_RevE.msq`.
2. If a "differences" window appears, make sure the VE table is selected to be written to the controller.
3. Open VE Table 1 and check the cells below. Then Burn.

Method B (paste, the most reliable):
1. Open VE Table 1 in TunerStudio.
2. Open `Trooper_VE_RevE_paste.txt` in a text editor, select all, and copy.
3. Click the top-left cell of the table (101 kPa, 600 rpm) and press Ctrl+V.
4. Check the cells below, then Burn.

The paste file has 101 kPa as the top row, the way TunerStudio normally displays it. If your table shows 18 kPa at the top, tell me and I'll flip the file.

### Check cells (Rev E values)

| MAP | RPM | Should read |
|---|---|---|
| 101 kPa | 5500 | 98 |
| 18 kPa | 600 | 51 |
| 30 kPa | 800 | 47 |
| 30 kPa | 2050 | 48 |
| 45 kPa | 2800 | 60 |
| 66 kPa | 4000 | 79 |

If any of these are wrong after loading, don't save. Use Method B instead.

## Your questions

**AE stumble that varies with pedal speed and travel.** Right now the ECU starts each tip-in from cells that are up to 34% rich and lands in cells that are rich at low rpm but lean at high rpm. The AE amount gets added on top of that, so the result changes with every pedal motion. Don't retune AE until the correct table is in. After that, a log with some tip-ins will show whether each type of stumble is rich or lean.

**Decel Fuel Amount.** This is the percentage of fuel delivered when the throttle closes quickly (100% means no reduction). Lowering it from 50 to 41 cuts more fuel on lift. That helped, but most of the sub-10 decel AFR came from the rich 18 and 30 kPa rows of the scrambled table. With Rev E those rows are 12–30% leaner. If lifting off ever feels lean, or you hear popping or a small hesitation, raise it back toward 50–60.

**Idle.** Rev E targets about 14.0 warm. If it comes in a little off, change the 30 kPa cells at 800 and 1000 rpm by 1 each. 1 VE point is about 2% fuel, or about 0.3 AFR.

**Mixture at speed.** The next log will cover it.

## Next log

After loading Rev E and checking the cells:
- Warm idle for 1–2 minutes.
- Steady cruise at 35–45 mph and at 55–60 mph, 30 seconds each.
- A few tip-ins of each type: gentle, medium, and quick/deep, from about 1500 and 2000 rpm.
- A few lifts off the throttle from cruise.
- Stay under about 3,500 rpm.

Later, once the table is close, we can turn on wideband EGO correction (small authority, warm engine only) to trim idle and cruise automatically.
