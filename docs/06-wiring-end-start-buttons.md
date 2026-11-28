# 6 · Wiring the extra Start buttons on the end panels

Each end panel (E1 and E2) has a third button, **ST**, that wasn't connected. It is wired **in parallel with the matching Start button on the cabinet front**:

| New button | Wired in parallel with | Key sent | Result |
|---|---|---|---|
| **E1-ST (#39)** | START-1, the 1P button on the front (#31) | `1` | P1 Start |
| **E2-ST (#40)** | START-2, the 2P button on the front (#32) | `2` | P2 Start |

The encoder can't tell which of the two parallel buttons was pressed, so it sends a key it already sends. **No software change is needed.** `custom.sh` already maps `1` and `2` to P1/P2 Start.

> **Which end is which?** E1 is the end whose stick controls **Player 1**, meaning it moves in the same way as the main panel's left stick (ML). If you aren't sure, run the `evsieve` test below. E1's stick sends `kp8/kp2/kp4/kp6`, and E2's sends `r/f/d/g`.

## What you need

- About 2 × 2 m of hook-up wire per end, 22–24 AWG (two colours helps: one for signal, one for ground)
- **4.8 mm (.187") female spade connectors**, which fit standard arcade micro-switches. Piggyback spades are the easiest option for tapping into an existing button.
- Crimping tool, or a soldering iron and heat-shrink
- Cable ties

## How an arcade button is wired

Each button's micro-switch has three terminals:

- **COM** (common): goes to **ground**. On a cabinet like this, all the buttons share a ground wire that's daisy-chained from one button to the next.
- **NO** (normally open): goes to the **encoder input**. This is the signal wire.
- **NC** (normally closed): **not used**. If you connect this one, the button will act as if it's always held down.

## Steps (repeat for each end)

1. **Turn everything off and unplug it.** That includes the laptop and the power to the cabinet.
2. **Open the cabinet front** and find the back of the **1P** start button (for E1), or **2P** (for E2). You'll see two wires:
   - the **ground** wire, which runs on to the other buttons, and
   - the **signal** wire, which goes back to the encoder.
3. **Signal:** attach a new wire to the Start button's **NO** terminal, next to the existing signal wire. Use a piggyback spade, or crimp two wires into one connector.
4. **Ground:** attach a second new wire to the Start button's **COM** terminal, or to any ground terminal on the shared chain.
5. **Run both wires to the end panel** along the existing wiring, and tie them down with cable ties so nothing rubs or catches on the hinge.
6. **At the ST button:** connect the signal wire to **NO** and the ground wire to **COM**. Leave NC empty.
7. Close everything up, power on, and test.

## Test

```bash
/userdata/system/custom.sh stop                # release the encoder so you can see the raw keys
evsieve --input /dev/input/event4 --print       # event number: see reference/proc-bus-input-devices.txt
```

- Press **E1-ST**: you should see `key:1`.
- Press **E2-ST**: you should see `key:2`.
- Press **Ctrl+C**, then start the pads again:

```bash
/userdata/system/custom.sh start
```

| What you see | Problem | Fix |
|---|---|---|
| Nothing | Bad connection, or wired to NC | Check the crimps, and that you used **NO** and **COM** |
| Start is "held" all the time | Wired to NC | Move the wire from NC to **NO** |
| E1-ST gives `2` | Wired to the wrong Start button | Swap the two ends over at the cabinet front |
| A different key | Tapped the wrong button's wire | Re-check that you're on the 1P/2P button's NO terminal |

## In games

Players at the end panels can now start and join games without leaving their seat. Pressing the end-panel Start button is exactly the same as pressing 1P or 2P on the cabinet front.
