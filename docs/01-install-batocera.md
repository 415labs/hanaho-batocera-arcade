# 1 · Installing Batocera on the computer

The table runs off an x86_64 laptop. Batocera is a complete operating system that boots straight into a game menu, so it can either run from a USB drive or be installed onto the laptop's internal disk.

> Batocera's own guide is the reference for anything below: <https://wiki.batocera.org/install_batocera>

## What you need

- The laptop that goes inside the cabinet
- A USB drive of 16 GB or more. 32 GB or more is better, because automatic updates need the extra space.
- A second computer to write the USB drive from
- A flashing tool: **balenaEtcher**, or Rufus on Windows

## A. Write Batocera to a USB drive

1. Go to <https://batocera.org/download> and download the **x86_64** image (`batocera-x86_64-…img.gz`).
2. Open balenaEtcher, choose the `.img.gz` file, choose the USB drive and click **Flash**.
   ⚠️ This erases everything on the USB drive, so double-check you picked the right one.

## B. Boot the laptop from the USB drive

1. Plug the USB drive into the laptop and turn it on.
2. Open the boot menu. On most PCs it's **F10**, **F11** or **F12**, and on Asus laptops it's usually **Esc** or **F8**. Choose the USB drive, picking the UEFI entry if there is one.
3. If it refuses to boot, go into the BIOS/UEFI setup and **turn off Secure Boot**.
4. Batocera starts up in the EmulationStation game menu.

## C. Optional: install onto the internal disk

Running from USB works fine. If you'd rather the laptop boot from its internal disk with no USB drive:

1. In Batocera, open the **Main Menu → SYSTEM SETTINGS → INSTALL BATOCERA ON A NEW DISK**.
2. Choose the internal disk as the target. **Never choose the USB drive you're currently running from.**
3. ⚠️ Everything on the internal disk is erased, including Windows.

## D. Basic setup

- **Network:** go to Main Menu → NETWORK SETTINGS. Use Wi-Fi or Ethernet.
- **SSH / file share:** from another PC you can reach
  - SSH: `ssh root@batocera.local`. The default password is `linux`, so change it.
  - The file share at `\\BATOCERA\share` (Windows) or `smb://batocera.local/share` (Mac). This maps to `/userdata`.
- **Local terminal:** on the laptop's keyboard, press **F1** to open the file manager, then open a terminal from there.
- **Screen:** in a cocktail table the monitor faces up. Set the rotation for vertical games per system, or per game, in the advanced settings.

## E. Add games

Copy ROMs into the right system folder under `\\BATOCERA\share\roms\`. MAME games go in `roms/mame/` and must match the MAME version Batocera ships with. Only use ROMs you're legally entitled to.

**Next:** [2 · Identify the controls](02-controls.md)
