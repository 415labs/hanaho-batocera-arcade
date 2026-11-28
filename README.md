# Hanaho ArcadePC Mega Cocktail × Batocera

This repo has everything needed to turn a **Hanaho Games ArcadePC Mega Cocktail** table into a Batocera arcade machine. It covers installing Batocera on the computer inside the table, getting the original Hanaho controls working as **two proper gamepads**, and playing MAME games in **cocktail mode**.

![Control map](images/hanaho_control_map.png)

## The hardware

| Part | Details |
|---|---|
| Cabinet | Hanaho ArcadePC Mega Cocktail table ([photos](images/photos/)) |
| Computer | x86_64 laptop (Asus) running Batocera |
| Encoder | Hanaho's original keyboard-style encoder. It has a PS/2 output, which goes through a PS/2-to-USB adapter (`PS2toUSB PS2toUSB Adapter`, USB `0e8f:0020`). |
| Main panel | Two stations. **ML** (left) has a stick, 6 buttons, a lone button X1 and a top pair X2/X3. **MR** (right) has a stick, 6 buttons and a lone button X1. A trackball sits between them. |
| End panels | **E1** and **E2**: each has 1 stick, 2 buttons and a **Start** button (ST), for cocktail-mode players |
| Cabinet front | **1P** and **2P** start buttons |

## How it works

```
 encoder ──PS/2──► PS2toUSB adapter ──USB──► laptop
                     ├─ "…Adapter"        (keys: sticks, buttons, starts)
                     └─ "…Adapter Mouse"  (trackball + top-pair buttons #12/#13)
                                   │
                  scripts/custom.sh (evsieve, runs at boot)
                                   │
                 ┌─────────────────┴─────────────────┐
           "Hanaho P1" gamepad                 "Hanaho P2" gamepad
           ML + E1 + #12/#13 + 1P + E1-ST      MR + E2 + 2P + E2-ST
```

- On the encoder, the **end panels are wired in parallel** with the main stations: E1 sends the same keys as ML, and E2 the same keys as MR. So each pad works from either the main panel or its end panel, with nothing to switch.
- The encoder sends **MAME's default keys**. The script maps them so that **physical button N becomes MAME Button N**.
- The raw keyboard and mouse devices are *grabbed* (taken over exclusively), so emulators only see the two clean gamepads.

## Step-by-step guide

1. [Install Batocera on the computer](docs/01-install-batocera.md)
2. [Identify the controls](docs/02-controls.md): the button IDs, the key each one sends, and how they were captured
3. [Set up the two gamepads](docs/03-pad-setup.md): install `custom.sh`, check it works, and map controllers if needed
4. [Cocktail mode and MAME settings](docs/04-cocktail-mode.md)
5. [Troubleshooting and resets](docs/05-troubleshooting.md)
6. [Wiring the extra Start buttons on the end panels](docs/06-wiring-end-start-buttons.md)

## Quick start (if Batocera is already installed)

```bash
# Copy scripts/custom.sh to /userdata/system/custom.sh
# (\\BATOCERA\share\system\ from a PC), then on the Batocera terminal (F1 or SSH):
sed -i 's/\r$//' /userdata/system/custom.sh
chmod +x /userdata/system/custom.sh
reboot
```

After rebooting, test the controls. Pressing **#12 + #13** in a game should exit it.

## Hotkeys (Pad 1)

| Combo | Action |
|---|---|
| **#12 + #13** | Exit the game |
| **#12 + B1** | Open the in-game menu |

## Repo layout

```
scripts/custom.sh                    boot script that creates the two virtual gamepads
docs/                                step-by-step guides
images/hanaho_control_map.png        numbered control map and key table
images/photos/                       photos of the cabinet
tools/make_schematic.py              regenerates the control map (needs rsvg-convert)
reference/proc-bus-input-devices.txt the laptop's input device list, for reference
```
