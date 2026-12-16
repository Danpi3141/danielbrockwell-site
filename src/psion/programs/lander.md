---
title: Lunar Lander
category: game
status: released
summary: "Land on the pad with a four-step throttle and side thrusters before the fuel runs out, one pixel at a time."
updated: 2026-12-16
pack: 8K
needs: "3,734 bytes: an 8K Datapak or larger. In an emulator, load the pack image into slot B of an LZ or LZ64. On a real Organiser, load the Organiser files zip with RPBOOT."
licence: MIT
animations:
  - { src: /assets/img/psion/lander/play-lz64.gif, alt: "Lunar Lander: the lander crosses the terrain, brakes over the pad with the throttle and side bursts, lands, plants its flag, and the LEVEL 2 card shows score 320", screen: "Four-line: LZ and LZ64" }
models:
  cm:   { state: no }
  xp:   { state: no }
  la:   { state: no }
  lz:   { state: works, free: 1396 }
  lz64: { state: works, hw: true, free: 1396 }
memory_note: "Free memory as the Organiser's FREE reports it on a fresh machine, measured in the emulator: enough to play a game and save it."
tested_on: "a real LZ64 (version 1.1, the same game), and the Jape emulator on all 14 LZ and LZ64 ROMs it has, with the game's rules checked against a model of them on a PC."
files:
  - { file: lander-1.1.1-psion.zip, kind: psion, version: "1.1.1", date: 2026-12-16 }
  - { file: lander-1.1.1.opk, kind: build, version: "1.1.1", date: 2026-12-16 }
  - { file: lander-1.1.1-source.zip, kind: source, version: "1.1.1", date: 2026-12-16 }
  - { file: lander-1.1-psion.zip, kind: psion, version: "1.1", date: 2026-12-16 }
  - { file: lander-1.1.opk, kind: build, version: "1.1", date: 2026-12-16 }
  - { file: lander-1.1-source.zip, kind: source, version: "1.1", date: 2026-12-16 }
  - { file: lander-1.0-psion.zip, kind: psion, version: "1.0", date: 2026-11-20 }
  - { file: lander-1.0.opk, kind: build, version: "1.0", date: 2026-11-20 }
  - { file: lander-1.0-source.zip, kind: source, version: "1.0", date: 2026-11-20 }
source: false
dated_pack: true
screenshots:
  - { src: /assets/img/psion/lander/lz64-title.png, alt: "Four-line screen: LUNAR LANDER title with the best score and the keys for sound, help, play and quit", screen: Title }
  - { src: /assets/img/psion/lander/lz64-descent.png, alt: "Four-line screen: the lander falling over jagged terrain towards a flat pad, with fuel 482, vertical speed 19, horizontal speed 0 and throttle 1 OK on the right", screen: "Descent, with the HUD" }
changelog:
  - { date: 2026-12-16, version: "1.1.1", change: "Now fits an 8K pack. The game is the same; its source is no longer on the pack, and is in the source + build zip instead." }
  - { date: 2026-12-16, version: "1.1", change: "The same game in half the memory: it needs 1,396 bytes free, not 2,834, and 2.5K less of the pack. The best score that 1.0 saved is kept." }
  - { date: 2026-11-20, version: "1.0", change: "First release." }
---

## About

A Lunar Lander that fits on one screen. The lander moves down one pixel at a time across a sky 75 pixels wide and 32 high. Land gently on the pad with a four-step throttle and side thrusters before the fuel runs out.

Each level has less fuel, a narrower pad and more starting drift. You have three ships, and the best score is kept between games.

## Install

1. Download the **Organiser files** zip and unzip it.
2. Serve the folder with Psi2Win and run `RPBOOT` on the Organiser: it copies the program onto a pack. [Getting started](/psion/getting-started/) has the steps.
3. **Prog**, **Run**, type `B:LANDER` (or the pack you chose) and press <kbd>EXE</kbd>.

In the Jape emulator, use the pack image instead: **Select OPK file**, choose it, **Create**, then **Slot B**, and run `B:LANDER`.

## Manual

| Key | Action |
|---|---|
| <kbd>UP</kbd> / <kbd>DOWN</kbd> | Throttle up or down one step (0 to 3). It stays where you leave it |
| <kbd>LEFT</kbd> / <kbd>RIGHT</kbd> | One side burst: sideways speed changes by 16, costs 2 fuel |
| <kbd>ON/CLEAR</kbd> | Pause. <kbd>Q</kbd> quits the game (the score still counts), any other key carries on |

On the title screen: <kbd>EXE</kbd> or <kbd>SPACE</kbd> plays, <kbd>S</kbd> switches the engine sound on and off, <kbd>H</kbd> shows the keys, <kbd>ON/CLEAR</kbd> quits.

**The HUD:** F is fuel, V the vertical speed (v falling, ^ rising), H the horizontal speed, T the throttle, and OK means it is safe to land now.

**Rules:**

- Gravity adds 2 to the downward speed every tick (5 ticks a second). Throttle 1 burns 1 fuel and gives 1 thrust, 2 gives 2 (holds your speed), 3 burns 4 and gives 4.
- Land on the pad with a downward speed of 24 or less and a sideways speed of 8 or less. Anything else is a crash.
- Each landing scores the fuel left plus 25 × the level. A crash replays the level with new terrain.
- Fuel starts at 500 and drops by 25 a level, never below 275. The pad narrows from 3 wide to 1.

## Technical notes

- The game is nine OPL procedures and 183 bytes of 6303 machine code, which draw the ship.
- The Organiser can only print whole characters, so the ship is two user-defined characters (UDGs), rebuilt five times a second with the ship and its flame drawn over whatever terrain is behind it. That is how it moves down one pixel at a time. A draw takes 8 ms; the two long OPL `UDG` lines it replaced took 22 ms.
- What is behind the ship comes from the operating system's own copy of the screen, 80 bytes at `$262C`. It is at that address in all 14 LZ and LZ64 ROMs tested, so the game needs no copy of its own.
- The shapes are kept as ordinary text. The display uses only the low 5 bits of each byte, so `@` is an empty row of pixels and `_` a full one.
- The physics is all whole numbers, five ticks a second. Gravity adds 2 to the downward speed each tick, and throttle settings 0 to 3 take off 0, 1, 2 or 4, so setting 2 holds your speed. A safe landing is 24 or less downwards and 8 or less sideways.
- OPL keeps the whole of a running procedure in memory. So the main procedure, which is always there, is only 203 bytes, and anything a flight needs just once is done in another procedure before it starts.
- The rules were also written in Python on a PC, and flights in the emulator were compared with that tick by tick. The ship's drawing was checked pixel for pixel in 4,680 different pictures on each model.
- The pack holds the translated program only, 3.6K of it. To read and change the game on the Organiser, use the version with its source (about 9.2K, so a 16K pack): it is in the source + build zip, as `LANDER.opk` and the `psion` folder.
- The best score is kept in the file `A:LANDER`.
