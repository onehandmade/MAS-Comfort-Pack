# MAS Comfort Pack

Two small submods for **[Monika After Story](https://github.com/Monika-After-Story/MonikaModDev)** (the Doki Doki Literature Club mod) that make it calmer and less stressful to play.

> ## ⚠️ UNTESTED
> These submods were written from reading the Monika After Story source code, but they have **not been tested in the actual game yet**. Use them at your own risk.
> **Back up your save data first** (the `DDLC-...` folder in `%AppData%\RenPy`) and try them on a copy of the game, not your only save. Bug reports are welcome.

## What's inside

### No Scares
Turns off the scary content:
- jump scares inside the scary stories
- the Sayori / Yuri / Natsuki name scares
- the glitch greeting and the ghost greeting
- the scary stories themselves
- the random "Horror genre" topic

It edits no MAS files. It only sets MAS's own flags and locks MAS's own scary events every time MAS starts, so anything MAS unlocks later is locked again.

### Gentle Quit
Closing the game without telling Monika goodbye no longer costs affection and no longer creates an apology you have to give. This is for people who can't always say goodbye first, or who simply need to close the game quickly.

Option (in `game/Submods/GentleQuit/gentle_quit.rpy`):

| Setting | Effect |
|---|---|
| `gentlequit_skip_reload_dialogue = True` (default) | Monika greets you normally |
| `gentlequit_skip_reload_dialogue = False` | She still mentions it, but nothing is lost |

Note: with this installed, real crashes also get no special crash greeting.

## Install

1. Back up your save data (see the warning above).
2. Copy the `game` folder from this package into your Monika After Story folder (the one containing `DDLC.exe`) and let it merge.
3. Start MAS. You can install either submod or both.

## Uninstall

Delete `game/Submods/NoScares` and/or `game/Submods/GentleQuit`. Flags already changed in your save stay as they were set.

## Compatibility

Written for **MAS 0.12.x** (Ren'Py 6 / Python 2). Newer Python 3 builds of MAS use a different submod header and are not supported yet.

## About

Made by **Dani**, who is mobility-impaired (*mozgássérült*), as part of building game-accessibility tools where game companies don't.
