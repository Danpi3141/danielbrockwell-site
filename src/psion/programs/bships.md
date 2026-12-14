---
title: BSHIPS
category: game
status: in-development
summary: "Battleships for two Organiser IIs joined by their Comms Links, two players on one, or the computer at three levels."
updated: 2026-12-14
pack: 16K
free_label: "Free for Solo or Pass"
free2_label: "Free for a link game"
models:
  cm:   { state: works, free: 2731, free2: 3365 }
  xp:   { state: works, free: 2731, free2: 3365 }
  la:   { state: works, free: 2731, free2: 3365 }
  lz:   { state: works, free: 3075, free2: 3709 }
  lz64: { state: works, free: 3075, free2: 3709 }
memory_note: "Measured in the emulator. BSHIPS starts with the Solo or Pass figure free. A link game needs 634 bytes more, for the link's code, which is read in when Link is first chosen; if there is not room then, Link says how many more bytes it needs and the other games still play. On a CM or XP the Comms Link's own code counts as free: when there is not room otherwise, BSHIPS takes it out of memory while it runs and puts it back on leaving."
tested_on: "the Jape emulator, with a serial port added for the Comms Link: solo games on all 29 Organiser ROMs it has, and link games between every model with every Comms Link version from 1.1 to 4.2. Not yet on real Organisers."
screenshots:
  - { src: /assets/img/psion/bships/lz64-play-a.png, alt: "Four-line screen: the columns A to L across the top, the enemy sea below with misses as dashes and a sunk ship as blocks, and at the right ENEMY, Aim A3, the ships still afloat 4 3 3, and FIRE", screen: "Aiming at their sea" }
  - { src: /assets/img/psion/bships/lz64-menu.png, alt: "Four-line screen: the menu: Link, Solo, Pass, Level, Record, Setup, Help", screen: "The menu" }
  - { src: /assets/img/psion/bships/lz64-ready.png, alt: "Four-line screen: FLEET, all four ships placed on the sea, and RDY? at the right", screen: "The fleet placed" }
  - { src: /assets/img/psion/bships/lz64-their.png, alt: "Four-line screen: your fleet, and at the right They fired K4 HIT!", screen: "Their shot" }
  - { src: /assets/img/psion/bships/lz64-reveal.png, alt: "Four-line screen: the enemy sea at the end with every ship found, Aim L6 and WIN!", screen: "WIN!" }
  - { src: /assets/img/psion/bships/lz64-pass.png, alt: "Four-line screen: Pass to player 2, then press EXE, with no sea shown", screen: "Pass: handing over" }
  - { src: /assets/img/psion/bships/lz64-link-look.png, alt: "Four-line screen: Looking for the other Organiser", screen: "Link: looking for the other Organiser" }
  - { src: /assets/img/psion/bships/lz64-link-chance.png, alt: "Four-line screen: You fire first (by chance)", screen: "Both chose First: chance decides" }
  - { src: /assets/img/psion/bships/lz64-link-lost.png, alt: "Four-line screen: the enemy sea, Aim A1, ships 4 3 3 2, and LINK at the right: the cable has been pulled", screen: "The cable pulled: LINK, and the game waits" }
  - { src: /assets/img/psion/bships/lz64-record.png, alt: "Four-line screen: the record: Link W0 L0, Easy W0 L0, Med. W0 L0, Hard W1 L0", screen: "Record" }
  - { src: /assets/img/psion/bships/la-sunk.png, alt: "Two-line screen: the enemy sea, three rows of it in each character, and at the right EF2 and SUNK", screen: "Two-line: a ship sunk", lines: 2 }
  - { src: /assets/img/psion/bships/la-ready.png, alt: "Two-line screen: the fleet placed across the sea, M and RDY? at the right", screen: "Two-line: the fleet placed", lines: 2 }
changelog: []
---

## About

Battleships for two Organiser IIs joined by their Comms Links, each player with a hidden fleet on their own screen. A two-line machine and a four-line machine can play each other. Two players can also share one Organiser, passing it between turns, or the computer plays, at three levels.

The sea is 6 rows by 12 columns on every model, and the fleet is four ships, of 4, 3, 3 and 2 cells. Each turn is one shot, and ships may touch.

It is all in 6303 machine code, on a 16K pack, for every model from the CM to the LZ64.

## Playing

The menu has Link, Solo (against the computer), Pass (two players on one Organiser), Level (Easy, Medium, Hard), Record, Setup (Sound, and how fast misses blink) and Help.

| Key | Placing the fleet | Playing |
|---|---|---|
| Arrows | Move the ship | Move the cursor |
| <kbd>A</kbd> to <kbd>L</kbd>, <kbd>1</kbd> to <kbd>6</kbd> | | The column, then the row: K then 4 aims at K4 |
| <kbd>MODE</kbd> | Turn it | Flip between their sea and your fleet |
| <kbd>EXE</kbd> | Set it down | Fire (a cell already tried says DONE, and no turn is lost) |
| <kbd>DEL</kbd> | Take back the last one | |
| <kbd>R</kbd> | All four at random (again for another layout) | |
| <kbd>L</kbd> | The last layout you made by hand | |
| <kbd>ON/CLEAR</kbd> | The pause menu | The pause menu: Resume, Resign, Quit |

Then Ready?, and First or Second. In a link game, if both players choose the same, chance decides.

On a four-line screen a header names the columns and each character shows two cells: a dash for a miss, a block for a hit. A panel at the right gives the aim, the ships still afloat and what happened. On a two-line screen each character shows three rows of the sea; hits are solid and misses blink, and four characters at the right give the cell and the status. When the other side fires, the screen flips to your fleet for a moment with their shot flashing and named.

Record keeps the games won and lost, over the link and at each level, in `A:BSHREC` with the settings.

## Pass: two players, one Organiser

Player 1 places their fleet, then `Pass to player 2, then press EXE` shows no sea while the Organiser changes hands. Player 2 places theirs and hands it back, and player 1 fires first. After each shot it is handed over again, and the next player sees their own fleet first, with the shot just fired at it flashing and named, then aims as usual. The end names the winner. Pass games are not counted in the record, and only player 1's hand-made layout is kept for L, so player 2 never sees it.

## Playing over the link

Each Organiser needs a Comms Link, any version from 1.1 to 4.2, and the two cables are joined by a null modem. BSHIPS drives the serial port and the cable itself, so the Comms Link's own software is not used.

The two machines talk in short lines at 9600 baud. Every message that matters is sent again until it is answered, so a lost line costs only time. With the cable pulled, both machines show LINK after 10 seconds and carry on when it is back. Quit tells the other player `They left` and isn't counted; Resign counts as a loss.

For testing with one Organiser, a Python program on a PC, `fakeship.py`, plays the other side over a serial port. It can also misbehave on purpose: it loses, spoils, repeats or delays lines, goes silent, or quits.

## The computer

- **Easy** fires at random; after a hit, at random among the cells next to its hits.
- **Medium** fires at every other cell in a chequer pattern, since no ship is shorter than 2; after a hit, along the line of hits.
- **Hard** fires at the cell that the most possible ship positions pass through, given everything it knows.

It learns only what a player would: miss, hit, or sunk and the length. Over 3,000 games each, Easy takes 43.9 shots on average to sink a fleet, Medium 36.7 and Hard 32.0, close to the design's 44, 37 and 32.

## Where it has got to

Version 0.9.0 (13 December) is complete in the emulator: solo games on every model and all 29 Organiser ROMs, and link games between models with every Comms Link version.

Since then, a newer build has its own serial driver. A CM with a Comms Link fitted has only about 2,200 to 2,400 bytes free, too little for a link game. So when there is not room, BSHIPS takes the Comms Link's code out of memory while it runs and boots it again on leaving, which brings link games to the CM, and to Comms Link 1.x too. Two memory rounds then cut what Solo needs by about 900 bytes on each screen size: the link's code is now read in only for a link game. Pass, two players on one Organiser, came in between.

Still to do on real Organisers: that the cable is powered and selected by BSHIPS's own driver, which the emulator cannot show; real Comms Links and cables between two machines; the buzzer's sound; and the screen's real contrast and blink.

## Technical notes

- In memory at once: 2,675 bytes on a two-line model and 3,019 on a four-line one for Solo and Pass, and 3,309 or 3,653 in a link game, against the design's estimate of 3,050. The rest is in overlays read from the pack when needed: the menus, linking, placing, who fires first, play against the computer (Hard has its own), play over the link and on one Organiser, the end of a game, Help, and the link's code. The pack holds about 13.6K.
- The busiest 45 variables are in zero page. Others live in the launcher's own translated OPL once it has run, so the kernel itself holds little more than the two seas.
- Each kind of line is checked for its length as well as its check letter. An answer sent again goes in lower case, and it is never answered again, so two machines can never answer each other's repeats for ever.
- While two machines are linked, the Organiser's own switch-off is held off, so BSHIPS switches the machine off itself after the usual time with no key. Switched on again, the game carries on.
- The tests run with no Organiser: a headless Organiser built on Jape's emulator code with the 6303's serial port added, and two of them joined by an emulated cable. The machine code's computer player is checked shot for shot against a model of it in JavaScript.
