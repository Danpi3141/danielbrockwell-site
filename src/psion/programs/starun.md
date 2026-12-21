---
title: STARUN
category: game
status: working-build
summary: "A race against two computer runners: each round is one of twelve mini games, and the stars you win add to your roll."
updated: 2026-12-21
pack: 16K
needs: "16,087 bytes: a 16K Datapak or Rampak. In an emulator, load the pack image into slot B of an LZ or LZ64. On a real Organiser, load the Organiser files zip with RPBOOT onto B: or C:, not A:."
licence: MIT
animations:
  - { src: /assets/img/psion/starun/play-lz64.gif, alt: "A first round of STARUN: the menu, the race set-up with Start race, the round card drawing Pairs, then a game of Pairs played from memory, with some wrong guesses, finding the last pair at turn 14; the three runners' stars (two for you), a move card for each runner, the board, then DOWN for the Squares screen and back", caption: "Four-line: LZ and LZ64" }
models:
  cm:   { state: no }
  xp:   { state: no }
  la:   { state: no }
  lz:   { state: works, free: 4988 }
  lz64: { state: works, free: 4988, hw: true }
memory_note: "Free memory as the Organiser's FREE reports it on a fresh machine, measured in the emulator: enough to run a race, play every game and keep the records. STARUN gives all of it back when you leave."
tested_on: "a real LZ64, and the Jape emulator on all 14 LZ and LZ64 ROMs it has."
screenshots:
  - { src: /assets/img/psion/starun/lz64-menu.png, alt: "Four-line screen: STARUN's menu: the title STARUN, then Race with the pointer, Games and Records", screen: "The menu" }
  - { src: /assets/img/psion/starun/lz64-round.png, alt: "Four-line screen: Round 1, Level 2, This round's game: Pairs, EXE: play", screen: "The round's game" }
  - { src: /assets/img/psion/starun/lz64-g4.png, alt: "Four-line screen: Pairs, turn 9: two rows of eight cards, some face up and the rest face down, Found 4 of 8", screen: "Pairs, one of the twelve games" }
  - { src: /assets/img/psion/starun/lz64-move-you.png, alt: "Four-line screen: You, three stars won; Die 3, Bonus 2, Moves 5, from square 1 to 6; Shortcut +3 to square 9", screen: "Your move: the die and the bonus" }
  - { src: /assets/img/psion/starun/lz64-board.png, alt: "Four-line screen: the board, squares 1 to 16 along the top row and 17 to 32 along the third, with the squares' symbols, the runners' letters under their squares, R 1 and 1st", screen: "The board" }
  - { src: /assets/img/psion/starun/lz64-over.png, alt: "Four-line screen: You win! Round 7: 1 You 33, 14 stars; 2 Bix 26, 10 stars; 3 Ada 16, 3 stars", screen: "The end of a race" }
files:
  - { file: starun-0.10.0-psion.zip, kind: psion, version: "0.10.0", date: 2026-12-21 }
  - { file: starun-0.10.0.opk, kind: build, version: "0.10.0", date: 2026-12-21 }
  - { file: starun-0.10.0-source.zip, kind: source, version: "0.10.0", date: 2026-12-21 }
  - { file: starun-0.9.2-psion.zip, kind: psion, version: "0.9.2", date: 2026-12-20 }
  - { file: starun-0.9.2.opk, kind: build, version: "0.9.2", date: 2026-12-20 }
  - { file: starun-0.9.2-source.zip, kind: source, version: "0.9.2", date: 2026-12-20 }
  - { file: starun-0.9.1-psion.zip, kind: psion, version: "0.9.1", date: 2026-12-19 }
  - { file: starun-0.9.1.opk, kind: build, version: "0.9.1", date: 2026-12-19 }
  - { file: starun-0.9.1-source.zip, kind: source, version: "0.9.1", date: 2026-12-19 }
  - { file: starun-0.9.1-guide.pdf, kind: guide, version: "0.9.1", date: 2026-12-20 }
source: false
changelog:
  - { date: 2026-12-21, version: "0.10.0", change: "A new look for the menus, the same in every program from now on. The menu is a list: Race, Games, Records, Sound, Help and Quit, with the pointer moving up and down and a letter jumping to its item. A new race starts with Start race, and the settings are below it. Help has a page for the keys, and switching off follows the Organiser's own setting. It needs 4,988 bytes free, 350 more than before." }
  - { date: 2026-12-20, version: "0.9.2", change: "A fix, found on a real LZ64: after a race, choosing Games from the menu showed the result of a game you had not played and then stopped with a TRAP error, and Records opened at its second page. Both now work as they should." }
  - { date: 2026-12-19, version: "0.9.1", change: "Working build: the whole game, tested in the emulator on all 14 LZ and LZ64 ROMs and played on a real LZ64. It needs 4,638 bytes free, about half what the first build needed." }
---

## About

A board game for one, on the LZ and LZ64. You race Ada and Bix, two computer runners, over 32 squares. Each round all three of you play the same mini game. You win 0 to 3 stars, and your stars become a bonus die added to your roll. The rivals' stars are drawn by chance, more often good the harder you set them. The first past square 32 wins.

There are twelve mini games, and each one can be played on its own from the Games list:

- **Quick hands:** Catch, Quick Paw, Jump
- **Memory and sound:** Echo, Pairs, Cups
- **Luck:** High-Low, Which Paw, Rock Paper Scissors
- **Puzzles:** Slide, Lamps, Twos

Some squares move you on or back, and one lets you pick the next game. On a Duel square you play a quick game against the nearest runner, and the winner moves on two squares.

## Install

1. Download the **Organiser files** zip and unzip it.
2. Serve the folder with Psi2Win and run `RPBOOT` on the Organiser: it copies the program onto a pack. Choose B: or C:, not A:, because in A: the files would use up the memory STARUN needs. [Getting started](/psion/getting-started/) has the steps.
3. **Prog**, **Run**, type `B:STARUN` (or the pack you chose) and press <kbd>EXE</kbd>.

In the Jape emulator, use the pack image instead: **Select OPK file**, choose it, **Create**, then **Slot B**, and run `B:STARUN`.

If there is too little memory, STARUN says how many more bytes it needs. On a CM, XP or LA it says `STARUN NEEDS` / `AN LZ OR LZ64` and goes back to the menu.

## Manual

The **[how-to-play guide](/downloads/psion/starun/starun-0.9.1-guide.pdf)** (PDF, 17 pages) has everything below in more detail: every square, the rivals' odds, and each of the twelve mini games with its screen, its keys, the stars it gives at each level and a tip. It was written for 0.9.1, so its menu pages show the old menu; the menu now works as described below.

**The menu:** Race, Games, Records, Sound, Help and Quit. <kbd>UP</kbd> and <kbd>DOWN</kbd> move the pointer, a letter jumps to the item starting with it, <kbd>EXE</kbd> picks, and <kbd>ON/CLEAR</kbd> goes back. <kbd>EXE</kbd> on Sound switches it on or off.

**A race:** first set the game level (1 to 3) and how hard Ada and Bix are (Easy, Medium or Hard): <kbd>EXE</kbd> or <kbd>RIGHT</kbd> changes a setting, <kbd>LEFT</kbd> changes it back, and <kbd>EXE</kbd> on Start race begins. Each round shows the game drawn for it, the game itself, everyone's stars, a move card for each runner, and then the board. <kbd>EXE</kbd> starts the next round. The race is saved at the start of every round, so you can leave with <kbd>ON/CLEAR</kbd> or switch off and carry on later.

| Square | What it does |
|---|---|
| Boost | Your next game's stars +1 |
| Shortcut | On 3 squares |
| Slip | Back 3 squares |
| Choice | The runner who lands there picks the next game |
| Duel | A quick game against the nearest runner: the winner goes on 2, the loser back 2 |
| Swap | Change places with the runner just ahead |

**The board** shows squares 1 to 16 on the top row and 17 to 32 below, with each runner's letter under its square. <kbd>DOWN</kbd> shows the square each runner is on, and <kbd>UP</kbd> goes back to the board.

**In the games:** most use the arrow keys and <kbd>EXE</kbd>. Cups takes <kbd>1</kbd>, <kbd>2</kbd> and <kbd>3</kbd>, and Rock Paper Scissors takes <kbd>R</kbd>, <kbd>P</kbd> and <kbd>S</kbd>. <kbd>ON/CLEAR</kbd> asks whether to leave the game: <kbd>Y</kbd> leaves, <kbd>N</kbd> carries on. In a race, a game left early wins no stars.

**Records:** your wins at each game level against each pair of rival levels, the fastest win, and your average stars in each game. The Games list shows your best stars in each game.

Left alone outside a game, the Organiser switches itself off after its usual time (five minutes unless you have changed it). <kbd>ON</kbd> brings back the same screen.

## Where it has got to

Version 0.10.0 is the whole game, played on a real LZ64. It is the first program in the new shared look for menus, Help and messages. In the emulator it has been tested on all 14 LZ and LZ64 ROMs: races checked screen for screen against a separate model of the rules, computer players playing every game at every level, and checks for leaving, switching off and pulling out the pack. So far it has been tried on one real Organiser. To save memory, most screens are read from the pack as they are needed.

## Technical notes

- Written in 6303 machine code. The OPL launcher `STARUN` checks the model (`PEEKB($FFE8) AND 8`) and `FREE`, then calls a bootstrap. The bootstrap moves OPL's stack down, reads the core (`STARK`, 2,974 bytes) into the space it freed, and fixes up its addresses. Leaving puts everything back, so `FREE` reads the same afterwards.
- `STARG` is one indexed file of 27 units: the twelve games and fifteen overlays (the menus, Records, Help, the round, stars, move and Duel screens, and the board). Each unit is loaded into one 769-byte slot when it is needed and fixed up there. An overlay that is already in the slot is not read again. Games are always read fresh, because they change their own bytes while they run. Only the race rules, saving, the keys and the routines the games share stay in memory. In the emulator, an overlay takes 30 to 130 ms to load.
- In total STARUN takes 4,056 bytes while it runs, and the launcher asks for 4,672 (600 of which stay free for the OS). The first build, 0.9.0, needed 9,184 and was never published.
- The menus and lists all use one shared list routine (`src/house/list.inc`), kept with the core. A small table for each list says how many items there are, where they go on the screen, and which routines draw an item and give its first letter. Putting a copy in each overlay instead would have overflowed the 16K pack.
- Every race is checked against a Python model of the rules (`tools/model.py`), screen for screen, and that model is checked against the specification's reference races. The tests run on Jape's own sources under Node. While they run, a guard fails any test that writes into an overlay's code while it is kept in the slot.
- The race, the settings and the records are kept in one record of 208 characters in `A:STARSV`.
