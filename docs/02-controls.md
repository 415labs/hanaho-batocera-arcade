# 2 · Identifying the controls

![Control map](../images/hanaho_control_map.png)

## Naming convention

| Code | Station |
|---|---|
| **ML** | Main panel, left station: stick, B1–B6, X1 (lone, lower-left), X2/X3 (pair above the buttons) |
| **MR** | Main panel, right station: stick, B1–B6, X1 (lone, lower-left) |
| **E1 / E2** | End panels: stick, B1 (left), B2 (right) and **ST** (Start, below the stick). E1 is the end on your **left** when you face the main panel. |
| **START-1 / START-2** | The 1P and 2P buttons on the front of the cabinet |
| **TB** | Trackball |

"Left" and "right" on each panel are from the point of view of the player standing at it. Directions are written as UP, DN, LT and RT.

## How the encoder is connected

The Hanaho encoder outputs PS/2, so it connects to the laptop through a PS/2-to-USB adapter. The adapter shows up as several input devices (see [reference/proc-bus-input-devices.txt](../reference/proc-bus-input-devices.txt)):

| Device name | Node | Used for |
|---|---|---|
| `PS2toUSB PS2toUSB Adapter` | event4 | All keys: sticks, buttons, starts |
| `PS2toUSB PS2toUSB Adapter Mouse` | event5 | Trackball, and the **top pair #12/#13**, which are wired as the left and right mouse buttons |
| `…System Control` / `…Consumer Control` | event6/7 | Unused |

Event numbers **do** change between boots (the keyboard device has been seen as both event4 and event5), so `custom.sh` finds the devices **by name**.

## How the keys were captured

Every control was pressed in numbered order (1 → 38) while this was running. #39/#40 (the end-panel Start buttons) were added later; see [6 · End-panel Start buttons](06-wiring-end-start-buttons.md).

```bash
evsieve --input /dev/input/event4 --print     # keys
evsieve --input /dev/input/event5 --print     # mouse buttons (#12/#13)
```

## Results

| # | ID | Key | | # | ID | Key |
|---|---|---|---|---|---|---|
| 1 | ML-UP | `kp8` | | 20 | MR-UP | `r` |
| 2 | ML-DN | `kp2` | | 21 | MR-DN | `f` |
| 3 | ML-LT | `kp4` | | 22 | MR-LT | `d` |
| 4 | ML-RT | `kp6` | | 23 | MR-RT | `g` |
| 5 | ML-B1 | `leftctrl` | | 24 | MR-B1 | `a` |
| 6 | ML-B2 | `leftalt` | | 25 | MR-B2 | `s` |
| 7 | ML-B3 | `space` | | 26 | MR-B3 | `q` |
| 8 | ML-B4 | `leftshift` | | 27 | MR-B4 | `w` |
| 9 | ML-B5 | `z` | | 28 | MR-B5 | `e` |
| 10 | ML-B6 | `x` | | 29 | MR-B6 | `leftbrace` |
| 11 | ML-X1 | `c` | | 30 | MR-X1 | `rightbrace` |
| 12 | ML-X2 | mouse `btn:left` | | 31 | START-1 | `1` |
| 13 | ML-X3 | mouse `btn:right` | | 32 | START-2 | `2` |
| 14–17 | E1 stick | same as ML (`kp8/2/4/6`) | | 33–36 | E2 stick | same as MR (`r/f/d/g`) |
| 18–19 | E1-B1/B2 | same as ML-B1/B2 | | 37–38 | E2-B1/B2 | same as MR-B1/B2 |
| 39 | E1-ST | `3` | | 40 | E2-ST | `4` |

What this shows:

- **These are MAME's default keys.** For example, P1 Button 1 is Left Ctrl and P2 Button 1 is A, which is how Hanaho set up the encoder.
- **The end panels share keys with the main stations.** They are wired in parallel on the encoder, so E1 always acts as Player 1 and E2 always acts as Player 2.
- The stick sends numpad keys (`kp8` and so on). Linux reports the same codes whether NumLock is on or off.

## Final assignment

| Physical | Pad button | MAME (Default layout) |
|---|---|---|
| Stick | D-pad (hat) | Joystick |
| B1 / B2 / B3 | south / east / west | Button 1 / 2 / 3 |
| B4 / B5 / B6 | north / L1 / R1 | Button 4 / 5 / 6 |
| X1 (#11, #30) | select | Coin |
| #12 | P1 select (**Hotkey**) | Coin |
| #13, START-1, E1-ST | P1 start | P1 Start |
| START-2, E2-ST | P2 start | P2 Start |

E1-ST/E2-ST send MAME's P3/P4 Start keys (`3`/`4`); `custom.sh` turns them into P1/P2 Start.

**Next:** [3 · Set up the two gamepads](03-pad-setup.md)
