# 4 · Cocktail mode and MAME settings

## Keep "button N = MAME Button N"

The pads are set up so that, with MAME's **Default** controller layout, each physical button B*n* is MAME **Button *n***. That's also what makes the end panels' two buttons work as Button 1 and Button 2.

Batocera can automatically remap some games, such as the Capcom 6-button and Mortal Kombat layouts. On this cabinet that would move buttons around, so:

- In **Main Menu → GAME SETTINGS → PER SYSTEM ADVANCED CONFIGURATION → MAME** (and the same for **FBNeo** if you use it), set the **controller layout** option to **Default Only**.

Reference: <https://wiki.batocera.org/automatic_controller_layouts>

## Turn on cocktail mode in a game

Many classic games (Pac-Man, Galaga, Donkey Kong and others) have a *cocktail* setting. In that mode they flip the screen on Player 2's turn and read Player 2's controls, which are the E2 end panel.

1. Start the game.
2. Press **Tab** on the laptop keyboard to open the MAME menu.
3. Go to **DIP Switches** (or **Machine Configuration** in some games), find **Cabinet**, and change it from **Upright** to **Cocktail**.
4. Exit the menu. MAME saves the setting for that game.

The players' seats then work like this:

| Seat | Controls | Player |
|---|---|---|
| Main panel, left | ML | P1 |
| End 1 | E1 (same keys as ML) | P1 |
| Main panel, right | MR | P2 |
| End 2 | E2 (same keys as MR) | P2 |

End-panel players have their own **Start** button (**E1-ST**, **E2-ST**), so they can join without leaving their seat. Coins are on the main panel: **#12** or **#11** for P1, and **#30** for P2.

## Screen orientation

In a cocktail table the monitor faces up, and most cocktail games are vertical (portrait). If games show up sideways, set the rotation in **GAME SETTINGS → PER SYSTEM ADVANCED CONFIGURATION → MAME → ROTATION**, or per game from the game's options menu.

## Per-game remaps

If one game needs different buttons: press **Tab**, open **Input (this game)**, select the input, and press the new button. Per-game settings are saved in the MAME `cfg` folder. Deleting that game's `.cfg` file resets it. See [5 · Troubleshooting](05-troubleshooting.md).
