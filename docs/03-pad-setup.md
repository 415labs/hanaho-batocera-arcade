# 3 · Setting up the two gamepads

Out of the box, Batocera treats the encoder as a **keyboard**, and a keyboard can only ever be one player. [`scripts/custom.sh`](../scripts/custom.sh) fixes this. At boot it starts **evsieve**, which Batocera already includes. evsieve:

1. finds the encoder's keyboard and mouse devices by name,
2. *grabs* them, meaning it takes them over so no other program sees their raw input,
3. creates two virtual gamepads, **`Hanaho P1`** and **`Hanaho P2`**, and turns each key into the matching gamepad button,
4. adds a udev rule so Batocera recognises the two new devices as joysticks only.

### Why not Batocera's built-in `keyboardToPads`?

Batocera v41 and later include `keyboardToPads`, which does the same job, but it doesn't fit this cabinet:

- It only starts automatically for a fixed list of encoders (Ultimarc I-PAC, X-Arcade, JammASD and a few others). A generic PS/2-to-USB adapter isn't on the list, so `keyboardToPads --search` comes back empty.
- It reads only **one** input device. Buttons #12/#13 arrive on the adapter's *mouse* device, so they couldn't be included.

`custom.sh` builds the same kind of evsieve command that `keyboardToPads` would, and also reads the mouse device. It even uses the same virtual device ID (`ba10:ce8a`).

## Install

1. Copy [`scripts/custom.sh`](../scripts/custom.sh) to **`/userdata/system/custom.sh`**. From a PC, that's `\\BATOCERA\share\system\custom.sh`.
2. On the Batocera terminal (F1 then Terminal, or SSH):
   ```bash
   sed -i 's/\r$//' /userdata/system/custom.sh   # strip Windows line endings, if any
   chmod +x /userdata/system/custom.sh
   /userdata/system/custom.sh start              # start it now (it also runs at every boot)
   ```
3. **Reboot.** Leave the sticks centred and don't press any buttons while it boots.

> If you tried the `keyboardToPads` approach earlier, delete any `.yml` in `/userdata/system/configs/keyboardToPads/inputs/`. It isn't needed.

## Check it's running

```bash
pgrep -af evsieve                 # should show a long line containing "Hanaho P1"
cat /var/log/hanaho-pads.log      # "starting: kbd=/dev/input/eventX mouse=/dev/input/eventY"
```

Then test:

| Test | Expected |
|---|---|
| Controller & Bluetooth Settings, player list | P1 = *Hanaho P1*, P2 = *Hanaho P2*. Change them here if they're swapped. |
| Navigate the game list from ML, then from E1 | Both work |
| In a game, **#12 + #13** | Exits back to the game list |
| MAME game, press **Tab** on the laptop keyboard, open *Input (this game)* | B1–B6 on each side are Buttons 1–6 |
| **#32** and **#30** | P2 Start and P2 Coin |

**If everything passes, you're done.** Batocera usually recognises the virtual pads by itself, so you don't need to map them.

## Controller mapping (only if a test fails)

Use the laptop keyboard (arrow keys and Enter) until Pad 1 works.

1. Open **Main Menu → CONTROLLER & BLUETOOTH SETTINGS → CONTROLLER MAPPING**.
2. When it says *hold a button on the device*, hold **#5** to map Pad 1, or **#24** to map Pad 2.
3. Answer each prompt by matching **the name shown on screen**, because the order can vary:

| On-screen name | Pad 1 | Pad 2 |
|---|---|---|
| UP / DOWN / LEFT / RIGHT | #1 / #2 / #3 / #4 | #20 / #21 / #22 / #23 |
| START | #13 | #32 |
| SELECT | #12 | #30 |
| B (south) | #5 | #24 |
| A (east) | #6 | #25 |
| Y (west) | #7 | #26 |
| X (north) | #8 | #27 |
| PAGE UP / L1 | #9 | #28 |
| PAGE DOWN / R1 | #10 | #29 |
| L2, R2, L3, R3, any ANALOG | **skip** by holding any button | **skip** |
| HOTKEY | #12 | #30 |

4. Confirm with **OK**. Then, in the same menu, set **P1 = Hanaho P1** and **P2 = Hanaho P2**.

Hotkey is the same button as Select. Batocera recommends this when there's no Home or Guide button. **Never** set Hotkey to START: the game would quit as soon as you try to pause.

## Hotkeys

| Combo | Action |
|---|---|
| #12 + #13 | Exit the game |
| #12 + B1 | Open the in-game menu |

## Notes

- **The trackball doesn't work while the script runs**, because the mouse device is grabbed to get #12/#13. If you want the trackball back later, the script can be changed to pass its movement through.
- If you **unplug and replug the adapter**, run `/userdata/system/custom.sh restart`, or reboot.
- To stop the virtual pads temporarily, run `/userdata/system/custom.sh stop`. The encoder then acts as a normal keyboard again.

**Next:** [4 · Cocktail mode and MAME settings](04-cocktail-mode.md)
