# 6 · End-panel Start buttons (E1-ST, E2-ST)

Each end panel (E1 and E2) also has a **Start** button, **ST**, which sits **below the stick**. They are #39 and #40 on the control map, and they are meant to work as:

| Button | Function |
|---|---|
| **E1-ST (#39)** | P1 Start |
| **E2-ST (#40)** | P2 Start |

## Step 1: find out what they send

```bash
/userdata/system/custom.sh stop                # release the encoder so you can see the raw keys
evsieve --input /dev/input/event4 --print       # event number: see reference/proc-bus-input-devices.txt
```

Press #39, then #40, then **Ctrl+C**, and run `/userdata/system/custom.sh start` again.

| Result | What to do |
|---|---|
| #39 sends `key:1`, #40 sends `key:2` | Nothing. They already act as the 1P/2P Start buttons. |
| They send some other key | Add that key to `P1_BTN` / `P2_BTN` in `scripts/custom.sh`, mapped to `start`. |
| Nothing appears | The buttons aren't connected to the encoder. Wire them in parallel with the 1P/2P buttons, as described below. |

> **Which end is which?** E1 is the end whose stick controls **Player 1**: its stick sends `kp8/kp2/kp4/kp6`. E2's stick sends `r/f/d/g`.

## Step 2 (only if they send nothing): wire them in parallel with 1P/2P

Wiring E1-ST in parallel with the 1P button (and E2-ST with 2P) makes the encoder send `1` / `2`, keys that `custom.sh` already maps to Start. No software change is needed.

### What you need

- About 2 × 2 m of hook-up wire per end, 22–24 AWG (two colours helps: one for signal, one for ground)
- **4.8 mm (.187") female spade connectors**, which fit standard arcade micro-switches. Piggyback spades are the easiest option for tapping into an existing button.
- Crimping tool, or a soldering iron and heat-shrink
- Cable ties

### How an arcade button is wired

Each button's micro-switch has three terminals:

- **COM** (common): goes to **ground**. On a cabinet like this, all the buttons share a ground wire that's daisy-chained from one button to the next.
- **NO** (normally open): goes to the **encoder input**. This is the signal wire.
- **NC** (normally closed): **not used**. If you connect this one, the button will act as if it's always held down.

### Steps (repeat for each end)

1. **Turn everything off and unplug it.** That includes the laptop and the power to the cabinet.
2. **Open the cabinet front** and find the back of the **1P** start button (for E1), or **2P** (for E2). You'll see two wires:
   - the **ground** wire, which runs on to the other buttons, and
   - the **signal** wire, which goes back to the encoder.
3. **Signal:** attach a new wire to the Start button's **NO** terminal, next to the existing signal wire. Use a piggyback spade, or crimp two wires into one connector.
4. **Ground:** attach a second new wire to the Start button's **COM** terminal, or to any ground terminal on the shared chain.
5. **Run both wires to the end panel** along the existing wiring, and tie them down with cable ties so nothing rubs or catches on the hinge.
6. **At the ST button:** connect the signal wire to **NO** and the ground wire to **COM**. Leave NC empty.
7. Close everything up, power on, and test.

### Test after wiring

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
