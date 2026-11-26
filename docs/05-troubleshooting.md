# 5 · Troubleshooting and resets

## The pads don't show up

```bash
pgrep -af evsieve                    # is it running?
cat /var/log/hanaho-pads.log         # what did it log?
cat /proc/bus/input/devices | grep -A5 PS2toUSB   # is the adapter detected?
```

- **`encoder ... not found`:** the adapter's name is different. Find the real name with `cat /proc/bus/input/devices` and update `KBD_NAME` / `MOUSE_NAME` at the top of `custom.sh`.
- **evsieve shows an error:** run the script in the foreground to see the full message:
  `bash -x /userdata/system/custom.sh start`
- **The script doesn't run at boot:** make sure the file is executable (`chmod +x`) and has Unix line endings (`sed -i 's/\r$//' …`).

## Check what a button sends

Stop the virtual pads first. Otherwise the raw devices are grabbed and nothing shows up.

```bash
/userdata/system/custom.sh stop
evsieve --input /dev/input/event4 --print     # keys (event number may differ)
evsieve --input /dev/input/event5 --print     # mouse buttons
/userdata/system/custom.sh start
```

## Inputs drop when several buttons are held

Some PS/2-to-USB adapters only report about 6 keys held at once. If inputs drop when two players are both pressing several buttons, use a better adapter or replace the encoder with a USB one.

## Resetting the controls

| What to reset | How |
|---|---|
| All controller mappings in EmulationStation | Delete `/userdata/system/configs/emulationstation/es_input.cfg`, then reboot |
| A MAME game's remaps and DIP switches | Delete that game's `.cfg` in the MAME `cfg` folder under `/userdata/saves/mame/` |
| A RetroArch game | In the game, open the Quick Menu (Hotkey + B1), go to **Controls**, and reset or delete the remap file |
| The virtual pads | Delete `/userdata/system/custom.sh` and reboot. The encoder becomes a plain keyboard again. |

## Useful links

- Batocera DIY arcade controls (keyboardToPads, hotkeygen): <https://wiki.batocera.org/diy-arcade-controls>
- Remapping controls per emulator: <https://wiki.batocera.org/remapping_controls_per_emulator>
- Automatic controller layouts (MAME): <https://wiki.batocera.org/automatic_controller_layouts>
- keyboardToPads source, which `custom.sh` is modelled on: <https://github.com/batocera-linux/batocera.linux/tree/master/package/batocera/controllers/pads/keyboardtopads>
