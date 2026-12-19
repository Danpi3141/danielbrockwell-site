---
title: Chess
category: game
status: released
summary: "A chess engine in 6303 machine code for the four-line Organisers: eight levels, about 450 to 1950 Elo against Stockfish."
updated: 2026-12-19
pack: 64K
needs: "About 54K: a 64K pack or larger. In an emulator, load the pack image into slot B of an LZ or LZ64; it shows as a 256K Flashpak that is mostly empty. On a real Organiser, load the Organiser files zip with RPBOOT onto a Rampak or Flashpak of 64K or more in B: or C:."
licence: MIT
animations:
  - { src: /assets/img/psion/chess/play-lz64.gif, alt: "Chess on the four-line screen: after 1.e4 e5 the player types G1F3 and F1C4, the Psion pauses to think and replies Nc6, then Nf6, while the view switches between the two halves of the board", screen: "Four-line: LZ and LZ64" }
models:
  cm:   { state: no }
  xp:   { state: no }
  la:   { state: no }
  lz:   { state: works, free: 15660 }
  lz64: { state: works, hw: true, free: 15660 }
memory_note: "Measured in the emulator on a fresh machine: enough to play and save. Chess remembers positions it has already looked at, and remembers more when more memory is free, up to 18,354 bytes. With 14,218 to 15,659 it plays but cannot save."
tested_on: "the Jape emulator (LZ and LZ64); versions up to 1.2.2 also on a real LZ64."
files:
  - { file: chess-1.3.0-psion.zip, kind: psion, version: "1.3.0", date: 2026-12-19 }
  - { file: chess-1.3.0.opk, kind: build, version: "1.3.0", date: 2026-12-19 }
  - { file: chess-1.3.0-source.zip, kind: source, version: "1.3.0", date: 2026-12-19 }
  - { file: chess-1.2.2-psion.zip, kind: psion, version: "1.2.2", date: 2026-12-17 }
  - { file: chess-1.2.2.opk, kind: build, version: "1.2.2", date: 2026-12-17 }
  - { file: chess-1.2.2-source.zip, kind: source, version: "1.2.2", date: 2026-12-17 }
  - { file: chess-1.2.1-psion.zip, kind: psion, version: "1.2.1", date: 2026-11-24 }
  - { file: chess-1.2.1.opk, kind: build, version: "1.2.1", date: 2026-11-24 }
  - { file: chess-1.2.1-source.zip, kind: source, version: "1.2.1", date: 2026-11-24 }
  - { file: chess-1.2-psion.zip, kind: psion, version: "1.2", date: 2026-11-24 }
  - { file: chess-1.2.opk, kind: build, version: "1.2", date: 2026-11-24 }
  - { file: chess-1.2-source.zip, kind: source, version: "1.2", date: 2026-11-24 }
  - { file: chess-1.1-psion.zip, kind: psion, version: "1.1", date: 2026-11-22 }
  - { file: chess-1.1.opk, kind: build, version: "1.1", date: 2026-11-22 }
  - { file: chess-1.1-source.zip, kind: source, version: "1.1", date: 2026-11-22 }
  - { file: chess-1.0.opk, kind: build, version: "1.0", date: 2026-11-21 }
  - { file: chess-1.0-source.zip, kind: source, version: "1.0", date: 2026-11-21 }
source: false
screenshots:
  - { src: /assets/img/psion/chess/lz64-board.png, alt: "Four-line screen: White's half of the board as letters on the left, with rank numbers, the last move dxc4, and a map of the whole board in custom characters on the right", screen: "Board, White's half" }
  - { src: /assets/img/psion/chess/lz64-other-half.png, alt: "Four-line screen: Black's half of the board, ranks 8 to 5, after pressing MODE", screen: "Board, Black's half (MODE)" }
  - { src: /assets/img/psion/chess/lz64-hint.png, alt: "Four-line screen: the bottom line reads HINT E1G1, suggesting castling", screen: Hint }
changelog:
  - { date: 2026-12-19, version: "1.3.0", change: "Needs 1,230 bytes less free memory, and thinks a little faster; it plays the same moves. Fixed: if the battery was nearly flat while the game was being saved, the saved game could be lost. Now it says BATTERY TOO LOW, switches off, and finishes saving when switched on again. Games saved by 1.2.2 carry on in 1.3.0." }
  - { date: 2026-12-17, version: "1.2.2", change: "Copes better with a nearly flat battery, and with the pack being pulled out while the game reads it. It needs 21 more bytes of memory. The game is the same." }
  - { date: 2026-11-24, version: "1.2.1", change: "Fixes the TRAP crash with Chess on two packs: a version now only uses its own game files, whatever is on the other pack." }
  - { date: 2026-11-24, version: "1.2", change: "Needs 1,556 bytes less free memory and 6.7K less of the pack, thinks about 5% faster and starts in about 2 seconds instead of 3. Fixed: an alarm ringing during a game left the board blank until a key was pressed." }
  - { date: 2026-11-22, version: "1.1", change: "A game can now always be saved. 1.0 sometimes filled the memory and then said CANNOT SAVE: NO ROOM." }
  - { date: 2026-11-21, version: "1.0", change: "First release." }
---

## About

A full chess game for the LZ and LZ64. The engine is machine code. A copy of it on a PC plays in exactly the same way, so every change could be tested there first. Eight levels run from about 450 to about 1950 Elo; level 7, at 30 seconds a move, plays at about 1700. These are estimates from matches against Stockfish at limited strength, not ratings from games against people (see the technical notes).

It knows 4,887 opening positions, and recognises them even when the moves come in a different order. It plays king and pawn against king perfectly. The game has clocks, take back, hints, a move list, game review with analysis, set-up, a real-board mode, two-player mode, and PGN export and import.

It runs on a 32K LZ, and uses the extra memory of an LZ64 to remember more positions as it thinks.

## Install

1. Download the **Organiser files** zip and unzip it.
2. Serve the folder with Psi2Win and run `RPBOOT` on the Organiser: it copies the program onto a pack. [Getting started](/psion/getting-started/) has the steps.
3. **Prog**, **Run**, type `B:CHESS` (or the pack you chose) and press <kbd>EXE</kbd>.

In the Jape emulator, use the pack image instead: **Select OPK file**, choose it, **Create**, then **Slot B**, and run `B:CHESS`.

If there is too little RAM, CHESS says how many bytes are missing.

## Manual

| Key | Action |
|---|---|
| <kbd>A</kbd>–<kbd>H</kbd> then <kbd>1</kbd>–<kbd>8</kbd> | Type a move, such as E2E4. No SHIFT: the keys U V W O P Q I J are 1 to 8. Castle by moving the king (E1G1) |
| Arrows, <kbd>EXE</kbd> | Point: the arrows move a cursor, <kbd>EXE</kbd> picks the piece up, then the arrows step through its legal squares and <kbd>EXE</kbd> puts it down |
| <kbd>DEL</kbd> | Rub out a typed square; with nothing typed, take back your move and the reply |
| <kbd>MODE</kbd> | Show the other half of the board |
| <kbd>SPACE</kbd> | Hint: a 2-second look |
| <kbd>ON/CLEAR</kbd> | Clear what you typed, or open the menu |

While it thinks, any key makes it move now. The menu has new game, level, take back, hint, flip, move list, game review, export PGN, import game, set up, settings, offer a draw, resign, and save and leave. The game is saved after every move and resumes where it was.

**Levels:** 1 to 8, or Auto. They take 1, 1, 2, 3, 3, 10, 30 and 255 seconds a move and measure at about 450, 650, 950, 1200, 1450, 1550, 1700 and 1950.

**Game review** (<kbd>G</kbd> in the menu): <kbd>RIGHT</kbd> or <kbd>EXE</kbd> for the next move, <kbd>LEFT</kbd> or <kbd>DEL</kbd> for the one before, <kbd>DOWN</kbd> and <kbd>UP</kbd> for ten plies, <kbd>SPACE</kbd> to analyse, <kbd>P</kbd> to play on from that position.

## Known bugs

- **1.0 to 1.2.2 with a nearly flat battery:** if the battery runs low just as the game is being saved, the saved game can be lost (it may come back with the wrong position, or the game may say CANNOT SAVE: NO ROOM). 1.3.0 fixes it: it says BATTERY TOO LOW and finishes saving once the Organiser is switched on again.
- **1.2 with an older version on another pack:** don't have Chess 1.2 on one pack and 1.0 or 1.1 on another pack in the Organiser at the same time. Starting Chess can then stop the Organiser with `TRAP 0007 7E80`, because the launcher may load the other version's game files. Take the other pack out, or use 1.2.1, which fixes it: 1.2.1 can share the Organiser with any other version.

## Technical notes

- The engine is written in 6303 assembler and matched node for node against a JavaScript reference engine. Its opening book recognises transpositions, and king and pawn against king comes from a compressed distance table on the pack.
- The engine searches about 70 to 120 positions a second on the Organiser.
- The game takes 16,523 bytes of RAM with its full 512-entry transposition table; with room for the save file it needs 18,354 bytes free for that table (16,908 once the save file exists), 16,562 for 256 entries and 15,660 for 128, the smallest. 1.3.0 took 1,277 bytes out (an outside review's suggestions: evaluation tables worked out as arithmetic, shared drawing and loading code, more temporaries in zero page) and spent 47 on saving safely with a low battery. Part of it lives in memory the Organiser is not using while the game runs: zero page, the menu-text buffer, and the launcher's own code once it has run. What the Organiser needs back is restored on leaving.
- The program takes about 54K, so a 64K pack holds it. It was designed within a 256K budget, which leaves room to grow: small extra endgame tables are a possibility, though tests so far suggest they add little strength.
- **How the levels were measured.** On a PC, the reference engine, which searches the same way as the Organiser's, played 484-game matches against Stockfish set to a limited strength (its UCI_Elo setting, 1320 to 2000). It used the same book and endgame table, and each level's position budget: about 69 positions for each second of thinking time. Levels 1 to 3 are weaker than Stockfish's lowest setting, so they were measured against level 4 instead. The results are approximate benchmarks on Stockfish's own scale, with margins of about 20 to 35 points at levels 4 to 8. They are not ratings earned in rated play, and Stockfish's scale does not line up exactly with FIDE or online ratings.
- Bishop and knight mates succeed in about 80% of random starts.
- **Testing.** Before each release the game runs 75 tests in the emulator, on the LZ and LZ64: the engine against its reference move by move, every screen, alarms ringing at awkward moments, packs pulled out, a battery running low, and 26 odd positions (218 legal moves, many queens, every en passant and castling trap, positions already over), each set up on the screen and played. The low battery while saving was found this way.
