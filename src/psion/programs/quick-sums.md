---
title: Quick Sums
category: game
status: working-build
summary: "Mental arithmetic for every Organiser II: 30 seconds of quick sums, and nine-step chains against a stopwatch."
updated: 2026-12-16
pack: 8K
needs: "7,839 bytes: one 8K Datapak serves every model. In an emulator, load the pack image into slot B. On a real Organiser, load the Organiser files zip with RPBOOT. Start with a blank pack."
licence: MIT
animations:
  - { src: /assets/img/psion/quick-sums/play-lz64.gif, alt: "A run of Sums on the four-line screen: each sum goes as soon as its answer is typed, the time counts down from 30, and the report says Total 20, new best, You beat 61.7%, slowest sum 5 + 6 = 11, 3.2 seconds", caption: "Sums, four-line: LZ and LZ64 (2× speed)" }
  - { src: /assets/img/psion/quick-sums/play-cm.gif, alt: "A Beginner chain on the two-line screen: start with 5, then nine steps such as +13, HALVE and x3, each running total typed, finished in 18.1 seconds: Beat 30! New best!", caption: "Chain, two-line: CM, XP and LA (XP 32K) (2× speed)", lines: 2 }
models:
  cm:   { state: works, free: 2647 }
  xp:   { state: works, free: 2647 }
  la:   { state: works, free: 2647 }
  lz:   { state: works, free: 2647 }
  lz64: { state: works, free: 2647 }
memory_note: "Free memory as the Organiser's FREE reports it on a fresh machine, measured in the emulator: enough to play every game and keep the best scores."
tested_on: "the Jape emulator: 541 checks across all 29 Organiser ROMs it has, all passed. An earlier version, 0.9.1, has been run on a real LZ64. The two-line models have not been tried on real hardware yet."
screenshots:
  - { src: /assets/img/psion/quick-sums/lz64-play.png, alt: "Four-line screen: Time 21, Sums 8, and the sum 32 ÷ 4 =", screen: "Sums: eight done, 21 seconds left" }
  - { src: /assets/img/psion/quick-sums/lz64-report.png, alt: "Four-line screen: Total 37, NEW BEST, You beat 98.7%, Slowest sum: 10 ÷ 2 = 5, 5.3s", screen: "The report" }
  - { src: /assets/img/psion/quick-sums/lz64-step.png, alt: "Four-line screen: Intermed 4/9, 7s, then the steps 2 +45, 3 x3/5, 4 -16, and =2 typed so far", screen: "Chain: the fourth step" }
  - { src: /assets/img/psion/quick-sums/lz64-dreport.png, alt: "Four-line screen: Beginner daily, Time 11.2s, Beat 30!, New best!, Daily streak 1 day", screen: "The daily chain done" }
  - { src: /assets/img/psion/quick-sums/lz64-round.png, alt: "Four-line screen: P1 15.3, P2 9.9, P2 wins 0-1", screen: "Two players: a round" }
  - { src: /assets/img/psion/quick-sums/lz64-menu.png, alt: "Four-line screen: the menu: Sums, Chain, Daily, Two, Options, Help", screen: "Menu" }
  - { src: /assets/img/psion/quick-sums/cm-play.png, alt: "Two-line screen: 32 ÷ 4 =, Time 21, Sums 8", screen: "Two-line: Sums", lines: 2 }
  - { src: /assets/img/psion/quick-sums/cm-report.png, alt: "Two-line screen: 38, Beat 99.1%, Slow 72÷8 5.2s", screen: "Two-line: the report", lines: 2 }
  - { src: /assets/img/psion/quick-sums/cm-step.png, alt: "Two-line screen: 4/9 -16, 7s, and =2 typed so far", screen: "Two-line: a step of a chain", lines: 2 }
files:
  - { file: quick-sums-0.9.6-psion.zip, kind: psion, version: "0.9.6", date: 2026-12-16 }
  - { file: quick-sums-0.9.6.opk, kind: build, version: "0.9.6", date: 2026-12-16 }
  - { file: quick-sums-0.9.6-source.zip, kind: source, version: "0.9.6", date: 2026-12-16 }
  - { file: quick-sums-0.9.5-psion.zip, kind: psion, version: "0.9.5", date: 2026-12-16 }
  - { file: quick-sums-0.9.5.opk, kind: build, version: "0.9.5", date: 2026-12-16 }
  - { file: quick-sums-0.9.5-source.zip, kind: source, version: "0.9.5", date: 2026-12-16 }
  - { file: quick-sums-0.9.4-psion.zip, kind: psion, version: "0.9.4", date: 2026-12-16 }
  - { file: quick-sums-0.9.4.opk, kind: build, version: "0.9.4", date: 2026-12-16 }
  - { file: quick-sums-0.9.4-source.zip, kind: source, version: "0.9.4", date: 2026-12-16 }
  - { file: quick-sums-0.9.3-psion.zip, kind: psion, version: "0.9.3", date: 2026-12-15 }
  - { file: quick-sums-0.9.3.opk, kind: build, version: "0.9.3", date: 2026-12-15 }
  - { file: quick-sums-0.9.3-source.zip, kind: source, version: "0.9.3", date: 2026-12-15 }
  - { file: quick-sums-0.9.2-psion.zip, kind: psion, version: "0.9.2", date: 2026-12-15 }
  - { file: quick-sums-0.9.2.opk, kind: build, version: "0.9.2", date: 2026-12-15 }
  - { file: quick-sums-0.9.2-source.zip, kind: source, version: "0.9.2", date: 2026-12-15 }
  - { file: quick-sums-0.9.1-psion.zip, kind: psion, version: "0.9.1", date: 2026-12-15 }
  - { file: quick-sums-0.9.1.opk, kind: build, version: "0.9.1", date: 2026-12-15 }
  - { file: quick-sums-0.9.1-source.zip, kind: source, version: "0.9.1", date: 2026-12-15 }
source: false
dated_pack: true
changelog:
  - { date: 2026-12-16, version: "0.9.6", change: "The \"You beat\" percentage is closer to the Speedsums website for very good scores: 40 sums now says 99.7%, not 99.3%." }
  - { date: 2026-12-16, version: "0.9.5", change: "The \"You beat\" percentage is worked out in a simpler way, so yours may differ from before by about two points at most. It is 149 bytes smaller on the pack." }
  - { date: 2026-12-16, version: "0.9.4", change: "Needs about 500 bytes less free memory: 2,647, not 3,144. It is 192 bytes smaller on the pack too. It plays the same, though the menu takes a moment longer to come back after a game." }
  - { date: 2026-12-15, version: "0.9.3", change: "Six bugs fixed. You could see the answer to the daily chain before starting it, and a new best score in Sums could be lost when memory was nearly full. The other four were small and rarely seen." }
  - { date: 2026-12-15, version: "0.9.2", change: "Needs about 1,000 bytes less free memory: 3,144, not 4,151. It looks and plays the same, and is 122 bytes smaller on the pack." }
  - { date: 2026-12-15, version: "0.9.1", change: "Working build, the first released: run on a real LZ64, and tested in the emulator on all 29 Organiser ROMs." }
---

## About

Two mental arithmetic games in one program, called QSUMS on the Organiser.

**Sums** gives you 30 seconds to answer as many small sums as you can: adding, taking away, multiplying and dividing with numbers up to 12. An answer is taken the moment it is right, with no <kbd>EXE</kbd>. The report gives your total, your slowest sum, and the percentage of players you beat.

**Chain** gives a start number and nine steps to follow in your head (+17, x3/4, HALVE, x15%), against a stopwatch with a target of 30 seconds. There are three levels, a daily chain that is the same on every Organiser, and a mode for two players.

Sums is modelled on the website [Speedsums](https://speedsums.com/), and Chain on the newspaper puzzle known as the 30 second challenge. The "You beat" percentage is an estimate from Speedsums results collected in December 2026, so it compares you with people on phones and full keyboards. Quick Sums is not connected with Speedsums.

## Install

1. Download the **Organiser files** zip and unzip it.
2. Serve the folder with Psi2Win and run `RPBOOT` on the Organiser: it copies the program onto a pack. An 8K pack is enough, but it must be blank. If a load stops partway, blank the pack before you try again. [Getting started](/psion/getting-started/) has the steps.
3. On a CM, unplug the Comms Link and press <kbd>ON/CLEAR</kbd> at the main menu before playing, or Chain won't have enough memory.
4. **Prog**, **Run**, type `B:QSUMS` (or the pack you chose) and press <kbd>EXE</kbd>.

In the Jape emulator, use the pack image instead: **Select OPK file**, choose it, **Create**, then **Slot B**, and run `B:QSUMS`.

Moving up from an earlier version? Start with an empty pack, and keep `A:QSBEST`: it holds your best scores, and every version reads it. If you put 0.9.1 in `A:`, also erase `QSRUN`, `QSFILE`, `QCHAIN`, `QCGEN`, `QCRUN%`, `QCT$` and `QC2P`, as most of the procedures now have shorter names. If you put 0.9.2 or 0.9.3 there, erase `QSX`.

## Manual

Type answers on the letter keys that carry the digits. There is no need for <kbd>SHIFT</kbd> or number lock, though both work. <kbd>DEL</kbd> takes back a digit, and <kbd>ON/CLEAR</kbd> clears what you've typed. Press it with nothing typed to end the game.

| Menu | |
|---|---|
| Sums | The clock waits on the first sum, and starts when you answer it |
| Chain | A random chain for one player |
| Daily | Today's chain at each level. You get one try, which starts when you press <kbd>RIGHT</kbd>. Finish one every day to build a streak. You can replay it for practice |
| Two | Two players take turns at different random chains, and the faster wins the round |
| Options | Choose whether the game checks your running totals |
| Help | The version and credit |

In a chain, <kbd>RIGHT</kbd> starts the stopwatch and shows the next step, and <kbd>LEFT</kbd> goes back. You can do it all in your head and type only the last answer, or type the running total at each step: when it is right, the next step comes up by itself. If checking is off, the totals you type are just notes for you. Giving up a chain shows its answer. The stopwatch stops at 999 seconds.

| | Beginner | Intermediate | Advanced |
|---|---|---|---|
| Add and take away | 1 to 20 | 1 to 50 | 1 to 99 |
| Multiply and divide by | 3 to 10 | 3 to 12 | 2 to 12 |
| Double and halve | Yes | Yes | No |
| Squares | No | Yes | Yes |
| Cubes and square roots | No | No | Yes |
| Fractions | None | Such as x2/3, x3/4 or x4/5 | Harder ones, such as x5/8 or x2 1/3 |
| Percentages | None | 10, 20, 25, 50 and 75 | Every 5 from 5 to 150, except 100 |

The best scores, the daily results, the streak and the setting are kept in `A:QSBEST`.

## Where it has got to

Version 0.9.6 is a working build. Everything planned is in. Version 0.9.1 was run on a real LZ64; 0.9.6 has only been run in the emulator so far. Still to do on hardware: the two-line models, and the timing against a stopwatch.

## Technical notes

- Written entirely in OPL, the Organiser's own language. It fits an 8K pack, with 353 bytes to spare.
- Loading from a CM, XP or LA (XP 32K) also puts a list of the files on the pack. The list is deleted at the end, but on a Datapak its 293 bytes stay used, which leaves 60. An LZ or LZ64 keeps the list in `A:` instead.
- One program runs on every model, and uses all four lines on an LZ or LZ64.
- Only what is needed is in memory at any moment. The menu leaves when a game starts, and a Sums run and its report are separate procedures, loaded in turn. The most OPL's stack holds is 2,551 bytes, while an Advanced chain is built for two players (0.9.3: 3,046).
- "You beat" is two curves fitted to 13 results from Speedsums. Up to 37 sums it is logistic, 100 / (1 + EXP((17.9 - total) / 4.4)), where 17.9 is the score that beats half the players. From 38 it is 99.9 - EXP(23.5 - total / 1.6), which gives the website's own figures for 38 to 41 to one decimal place, and 99.9% from 43. Up to 0.9.4 it was a table with straight lines between the points; the curves are never more than 2.1 points from it, and are 116 bytes smaller. EXP is slow on an Organiser, so the report appears 0.17 seconds later.
- A 30-second game is timed to within 0.15 seconds.
- Everyone gets the same daily chain, even on an older Organiser whose clock has been set back 28 years to get round its year 2000 problem.
- All 692,043 possible chains were checked on a PC.
- The clock is the operating system's frame counter, one byte at `$20CC` that goes up 20 times a second. Counting loops between changes of `SECOND` was tried first, but loops take longer when a key is pressed: it made a 5.4-second sum 6.3 seconds.
- A chain is made from its number, the seed. Each random number is the last one times 3,125, keeping the remainder after dividing by 999,983, so the same seed gives the same chain everywhere.
- Multiplying is quicker than dividing on the Organiser, 8 ms against 25 ms. So the game multiplies by 1/999,983, rounded to the Organiser's 12 digits. A PC program tried every possible value and found the rounding never changes a chain.
- An Advanced chain takes about 4 seconds to build, about 60 ms for each random number. The start number is shown at once, and the steps are built while you read it.
- The procedures have shorter names on the Organiser than in the source, because every call and every use of a shared value stores the name.
