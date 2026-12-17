---
title: Psion Spins
category: game
status: released
summary: "A five-reel Christmas slot machine for play-money credits, with Santa, carols in two parts, and an advent calendar."
updated: 2026-12-17
pack: 32K
needs: "27,557 bytes: one 32K Datapak serves every model. In an emulator, load the pack image into slot B. On a real Organiser, load the Organiser files zip with RPBOOT."
licence: MIT
animations:
  - { src: /assets/img/psion/spins/play-lz64.gif, alt: "Psion Spins on the four-line screen: one spin of the five reels, Santa walks across saying HO HO HO!, then the winning lines add up to 84 credits", screen: "Four-line: LZ and LZ64" }
  - { src: /assets/img/psion/spins/play-cm.gif, alt: "Psion Spins on the two-line screen: two spins of the reels, with Santa walking across during the second", screen: "Two-line: CM, XP and LA (XP 32K)", lines: 2 }
models:
  cm:   { state: works, free: 5460 }
  xp:   { state: works, free: 5460 }
  la:   { state: works, free: 5460 }
  lz:   { state: works, free: 5458 }
  lz64: { state: works, free: 5458 }
memory_note: "Free memory as the Organiser's FREE reports it on a fresh machine, measured in the emulator: enough to play a game and save it."
tested_on: "a real Organiser, and the Jape emulator: CM, XP, LA (XP 32K), LZ and LZ64, and a spin with Santa on all 29 Organiser ROMs it has."
files:
  - { file: spins-1.0.2-psion.zip, kind: psion, version: "1.0.2", date: 2026-12-17 }
  - { file: spins-1.0.2.opk, kind: build, version: "1.0.2", date: 2026-12-17 }
  - { file: spins-1.0.2-source.zip, kind: source, version: "1.0.2", date: 2026-12-17 }
  - { file: spins-1.0.1-psion.zip, kind: psion, version: "1.0.1", date: 2026-12-16 }
  - { file: spins-1.0.1.opk, kind: build, version: "1.0.1", date: 2026-12-16 }
  - { file: spins-1.0.1-source.zip, kind: source, version: "1.0.1", date: 2026-12-16 }
  - { file: spins-1.0.opk, kind: build, version: "1.0", date: 2026-12-16 }
  - { file: spins-1.0-source.zip, kind: source, version: "1.0", date: 2026-12-16 }
  - { file: spins-0.9.5-psion.zip, kind: psion, version: "0.9.5", date: 2026-11-25 }
  - { file: spins-0.9.5.opk, kind: build, version: "0.9.5", date: 2026-11-25 }
  - { file: spins-0.9.5-source.zip, kind: source, version: "0.9.5", date: 2026-11-25 }
  - { file: spins-0.9.4-psion.zip, kind: psion, version: "0.9.4", date: 2026-11-24 }
  - { file: spins-0.9.4.opk, kind: build, version: "0.9.4", date: 2026-11-24 }
  - { file: spins-0.9.4-source.zip, kind: source, version: "0.9.4", date: 2026-11-24 }
  - { file: spins-0.9.3-psion.zip, kind: psion, version: "0.9.3", date: 2026-11-23 }
  - { file: spins-0.9.3.opk, kind: build, version: "0.9.3", date: 2026-11-23 }
  - { file: spins-0.9.3-source.zip, kind: source, version: "0.9.3", date: 2026-11-23 }
  - { file: spins-0.9.2-psion.zip, kind: psion, version: "0.9.2", date: 2026-11-23 }
  - { file: spins-0.9.2.opk, kind: build, version: "0.9.2", date: 2026-11-23 }
  - { file: spins-0.9.2-source.zip, kind: source, version: "0.9.2", date: 2026-11-23 }
  - { file: spins-0.9.1-psion.zip, kind: psion, version: "0.9.1", date: 2026-11-22 }
  - { file: spins-0.9.1.opk, kind: build, version: "0.9.1", date: 2026-11-22 }
  - { file: spins-0.9.1-source.zip, kind: source, version: "0.9.1", date: 2026-11-22 }
  - { file: spins-0.9-psion.zip, kind: psion, version: "0.9", date: 2026-11-21 }
  - { file: spins-0.9.opk, kind: build, version: "0.9", date: 2026-11-21 }
  - { file: spins-0.9-source.zip, kind: source, version: "0.9", date: 2026-11-21 }
source: false
screenshots:
  - { src: /assets/img/psion/spins/lz64-reels.png, alt: "Four-line screen: five reels of card symbols, bells and presents, 1000 credits, bet 20, EXE=SPIN", screen: "Four-line: LZ and LZ64" }
  - { src: /assets/img/psion/spins/lz64-santa.png, alt: "Four-line screen: Santa walking across the reels, credits 980, bet 20", screen: "Santa's walk" }
  - { src: /assets/img/psion/spins/cm-reels.png, alt: "Two-line screen: five reels by two rows, 1000 credits, bet 20", screen: "Two-line: CM, XP and LA (XP 32K)", lines: 2 }
changelog:
  - { date: 2026-12-17, version: "1.0.2", change: "Fixes a crash with a nearly flat battery. The game could crash or leave a blank screen as it read the pack. It now says BATTERY TOO LOW, switches off, and carries on when you switch it on again. It needs 28 more bytes of memory. The game is the same, and a saved game carries on." }
  - { date: 2026-12-16, version: "1.0.1", change: "Corrects the Organiser files zip. The one for version 1.0 held version 0.9.5 by mistake, so if you loaded 1.0 over a Comms Link, load this one. The 1.0 pack image was right. The pack is also 429 bytes smaller, without its OPL source. The game is the same as 1.0." }
  - { date: 2026-12-16, version: "1.0", change: "Released, after play on a real Organiser and a fresh review of all the code with new tests. Credits: after New player, G no longer gambles the last player's win; replaying the advent scene no longer gives free spins. Keys: the key that skips a scene no longer starts a spin as well; any key stops autoplay; Until Xmas ends with the Xmas Spins; ON backs out of the gamble. Screen: the advent day reads right, and the win counts up on two lines. Sound: footsteps are heard, Soft is in tune, and O Christmas Tree plays to its end. New player keeps the settings. Pulling the pack out while it is being read no longer crashes the Organiser. Spins start sooner. It needs 65 more bytes of memory; a game saved by an earlier version carries on." }
  - { date: 2026-11-25, version: "0.9.5", change: "After an alarm rings, the game puts its own screen back within a second or so. Before, the screen stayed blank or garbled. It needs 7 more bytes of memory." }
  - { date: 2026-11-24, version: "0.9.4", change: "Two versions can share the Organiser, one on each pack: the game only uses its own files. Before, it could load the other version's files." }
  - { date: 2026-11-23, version: "0.9.3", change: "December works with the game left running. Before, the date was only looked at when the game started, so a game left in the Organiser overnight opened no advent door and gave no Christmas Day gift until it was started again. Now the first key on a new day plays that day's event: the advent door and its three free spins, the Christmas Day gift, or New Year." }
  - { date: 2026-11-23, version: "0.9.2", change: "The Xmas Spins start with their stars flashing to a chime, then Santa climbs onto the chimney and drops in, to the whole first line of Deck the Halls (before, 2.2 s cut the tune off). Autoplay plays at the Animation setting's pace, so a feature in autoplay gets its build-up too." }
  - { date: 2026-11-22, version: "0.9.1", change: "The bottom-right symbol lands in one frame, like the others. Before, its top row stayed cut off for a fifth of a second or more after every spin." }
  - { date: 2026-11-21, version: "0.9", change: "Working build: the whole core spec and its stretch goals, tested in the emulator on every model." }
---

## About

A five-reel Christmas slot machine in 6303 machine code, for every Organiser II from the 8K CM to the LZ64. The credits are play money: they have no value, and nothing can be bought, sold or cashed.

One 32K Datapak serves every model. The start-up code reads the model and loads the two-line or four-line screen driver; the game, its pay table and its return (95.7%, counted exactly from the reel strips) are the same on both.

Santa walks across the reels in several styles, the carols play in two parts (melody and bass, from one buzzer), and there is an advent calendar, a gamble on wins, an elf helper, New Year, settling snow and a jukebox.

## Install

1. Download the **Organiser files** zip and unzip it.
2. Serve the folder with Psi2Win and run `RPBOOT` on the Organiser: it copies the program onto a pack. [Getting started](/psion/getting-started/) has the steps.
3. **Prog**, **Run**, type `B:SANTA` (or the pack you chose) and press <kbd>EXE</kbd>.

In the Jape emulator, use the pack image instead: **Select OPK file**, choose it, **Create**, then **Slot B**, and run `B:SANTA`.

If there is too little memory, SANTA says how many more bytes it needs.

## Manual

| Key | Action |
|---|---|
| <kbd>EXE</kbd> | Spin. During a spin, stops every reel at once; during an animation, skips it |
| <kbd>UP</kbd> / <kbd>DOWN</kbd> | The line bet: 1, 2, 5 or 10 (a spin is 20 line bets) |
| <kbd>A</kbd> | Autoplay: 10, 25 or 50 spins, or until the Xmas Spins |
| <kbd>P</kbd> <kbd>L</kbd> <kbd>S</kbd> | Pay table, line viewer, statistics |
| <kbd>G</kbd> | After a win: gamble it. <kbd>LEFT</kbd> or <kbd>RIGHT</kbd> chooses Santa's hand, <kbd>ON/CLEAR</kbd> backs out |
| <kbd>MODE</kbd> | The menu: Spin, Bet, Autoplay, Pay table, Lines, Statistics, Settings, Jukebox, Scenes, Help, New player, Quit |
| <kbd>ON/CLEAR</kbd> | Stops autoplay (any key does); otherwise asks "Leave?" |

**Settings:** animation (Full, Quick, Off), Santa's styles, sound (On, Soft, Off), music, glass speed (8 to 15 frames a second), how wins are shown, when autoplay stops, and idle scenes. Everything is saved in `A:SANSAV` after every spin.

## Technical notes

- The game matches a JavaScript reference engine spin for spin: 100,000 spins on each grid with no difference.
- A 4,990-byte RAM array holds the kernel, the screen driver and one shared region for overlays, scene data and the playing tune. Some variables live in the launchers' own code once it has run.
- The sound engine plays 45 notes from E4 to C8 within 0.7% of pitch, with pulse width, slides, arpeggios and vibrato, and keeps tunes in time while the reels animate.
