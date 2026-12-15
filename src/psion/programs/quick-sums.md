---
title: Quick Sums
category: game
status: working-build
summary: "Mental arithmetic for every Organiser II: 30 seconds of quick sums, and nine-step chains against a stopwatch."
updated: 2026-12-15
pack: 8K
needs: "8,147 bytes: one 8K Datapak serves every model. In an emulator, load the pack image into slot B. On a real Organiser, load the Organiser files zip with RPBOOT: from a CM, XP or LA (XP 32K) that takes a 16K pack or larger, because the loader puts its list of files on the pack as well."
licence: MIT
animations:
  - { src: /assets/img/psion/quick-sums/play-lz64.gif, alt: "A run of Sums on the four-line screen: each sum goes as soon as its answer is typed, the time counts down from 30, and the report says Total 20, new best, You beat 61.8%, slowest sum 5 + 6 = 11, 3.2 seconds", caption: "Sums, four-line: LZ and LZ64 (2× speed)" }
  - { src: /assets/img/psion/quick-sums/play-cm.gif, alt: "A Beginner chain on the two-line screen: start with 5, then nine steps such as +13, HALVE and x3, each running total typed, finished in 18.1 seconds: Beat 30! New best!", caption: "Chain, two-line: CM, XP and LA (XP 32K) (2× speed)", lines: 2 }
models:
  cm:   { state: works, free: 3144 }
  xp:   { state: works, free: 3144 }
  la:   { state: works, free: 3144 }
  lz:   { state: works, free: 3144 }
  lz64: { state: works, free: 3144 }
memory_note: "Free memory as the Organiser's FREE reports it on a fresh machine, measured in the emulator: enough to play every game and keep the best scores."
tested_on: "the Jape emulator: 516 checks across all 29 Organiser ROMs it has, all passed. An earlier version, 0.9.1, has been run on a real LZ64. The two-line models have not been tried on real hardware yet."
screenshots:
  - { src: /assets/img/psion/quick-sums/lz64-play.png, alt: "Four-line screen: Time 21, Sums 8, and the sum 32 ÷ 4 =", screen: "Sums: eight done, 21 seconds left" }
  - { src: /assets/img/psion/quick-sums/lz64-report.png, alt: "Four-line screen: Total 37, NEW BEST, You beat 98.7%, Slowest sum: 10 ÷ 2 = 5, 5.3s", screen: "The report" }
  - { src: /assets/img/psion/quick-sums/lz64-step.png, alt: "Four-line screen: Intermed 4/9, 7s, then the steps 2 +45, 3 x3/5, 4 -16, and =2 typed so far", screen: "Chain: the fourth step" }
  - { src: /assets/img/psion/quick-sums/lz64-dreport.png, alt: "Four-line screen: Beginner daily, Time 11.2s, Beat 30!, New best!, Daily streak 1 day", screen: "The daily chain done" }
  - { src: /assets/img/psion/quick-sums/lz64-round.png, alt: "Four-line screen: P1 15.3, P2 9.9, P2 wins 0-1", screen: "Two players: a round" }
  - { src: /assets/img/psion/quick-sums/lz64-menu.png, alt: "Four-line screen: the menu: Sums, Chain, Daily, Two, Options, Help", screen: "Menu" }
  - { src: /assets/img/psion/quick-sums/cm-play.png, alt: "Two-line screen: 32 ÷ 4 =, Time 21, Sums 8", screen: "Two-line: Sums", lines: 2 }
  - { src: /assets/img/psion/quick-sums/cm-report.png, alt: "Two-line screen: 38, Beat 99.13%, Slow 10÷2 5.2s", screen: "Two-line: the report", lines: 2 }
  - { src: /assets/img/psion/quick-sums/cm-step.png, alt: "Two-line screen: 4/9 -16, 7s, and =2 typed so far", screen: "Two-line: a step of a chain", lines: 2 }
files:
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
changelog:
  - { date: 2026-12-15, version: "0.9.3", change: "Six faults found by a stress test are fixed. ON/CLEAR on a daily chain's start screen showed its answer before the one attempt had begun. With A: nearly full, a new best in Sums could go unsaved without a word: a save that fails is now made again on leaving. Practice with no best time yet said Best 0.0s, a streak of 100 days scrolled the four-line report, the stopwatch showed *** from 1,000 seconds, and a damaged setting in A:QSBEST stopped Options with an error." }
  - { date: 2026-12-15, version: "0.9.2", change: "Needs about 1,000 bytes less free memory: 3,144, not 4,151. It looks and plays the same, and is 122 bytes smaller on the pack." }
  - { date: 2026-12-15, version: "0.9.1", change: "Working build, the first released: run on a real LZ64, and tested in the emulator on all 29 Organiser ROMs." }
---

## About

Two mental arithmetic games in one program, called QSUMS on the Organiser.

**Sums** gives you 30 seconds to answer as many small sums as you can: adding, taking away, multiplying and dividing with numbers up to 12. An answer is taken the moment it is right, with no <kbd>EXE</kbd>. The report gives your total, your slowest sum, and the share of players the total would beat.

**Chain** gives a start number and nine steps to follow in your head (+17, x3/4, HALVE, x15%), against a stopwatch with a target of 30 seconds. There are three levels, a daily chain that is the same on every Organiser, and a mode for two players.

Sums is modelled on the website [Speedsums](https://speedsums.com/), and Chain on the newspaper puzzle known as the 30 second challenge. The "You beat" percentages come from Speedsums results collected on 14 December 2026, so they compare you with people on phones and full keyboards. Quick Sums is not connected with Speedsums.

## Install

1. Download the **Organiser files** zip and unzip it.
2. Serve the folder with Psi2Win and run `RPBOOT` on the Organiser: it copies the program onto a pack. From an LZ or LZ64 an 8K pack is enough; from a CM, XP or LA (XP 32K), use 16K or larger. [Getting started](/psion/getting-started/) has the steps.
3. On a CM, take the Comms Link off and press <kbd>ON/CLEAR</kbd> at the main menu: its software leaves too little memory for Chain.
4. **Prog**, **Run**, type `B:QSUMS` (or the pack you chose) and press <kbd>EXE</kbd>.

In the Jape emulator, use the pack image instead: **Select OPK file**, choose it, **Create**, then **Slot B**, and run `B:QSUMS`.

Moving up from an earlier version? Start with an empty pack, and keep `A:QSBEST`: it holds your best scores, and every version reads it. If you put 0.9.1 in `A:`, also erase `QSRUN`, `QSFILE`, `QCHAIN`, `QCGEN`, `QCRUN%`, `QCT$` and `QC2P`, as most of the procedures now have shorter names.

## Manual

Type answers on the letter keys that carry the digits. There is no need for <kbd>SHIFT</kbd> or number lock, though both work. <kbd>DEL</kbd> takes back a digit, and <kbd>ON/CLEAR</kbd> empties the entry; with nothing typed, it gives up the game.

| Menu | |
|---|---|
| Sums | The clock waits on the first sum, and starts when you answer it |
| Chain | A random chain for one player |
| Daily | Today's chain at each level: one attempt, which begins with the first <kbd>RIGHT</kbd>, and a streak for finishing it day after day. After that you can play it again for practice |
| Two | Two players take turns at different random chains, and the faster wins the round |
| Options | Whether running totals are checked as you type them |
| Help | The version and credit |

In a chain, <kbd>RIGHT</kbd> starts the stopwatch and shows the next step, and <kbd>LEFT</kbd> goes back. You can do it all in your head and type only the last answer, or type the running total at each step: when it is right, the next step comes up by itself. With checking turned off, those totals are only a notepad. Giving up a chain shows its answer. The stopwatch stops at 999 seconds.

| | Beginner | Intermediate | Advanced |
|---|---|---|---|
| Add and take away | 1 to 20 | 1 to 50 | 1 to 99 |
| Multiply and divide by | 3 to 10 | 3 to 12 | 2 to 12 |
| Double and halve | Yes | Yes | No |
| Squares | No | Yes | Yes |
| Cubes and square roots | No | No | Yes |
| Fractions | None | Thirds, quarters and fifths | Thirds to ninths, up to just under 3 |
| Percentages | None | 10, 20, 25, 50 and 75 | Every 5 from 5 to 150, except 100 |

The best scores, the daily results, the streak and the setting are kept in `A:QSBEST`.

## Where it has got to

Version 0.9.3 is a working build with everything in the design. Version 0.9.1 was run on a real LZ64; 0.9.3 has only been run in the emulator so far. Still to do on hardware: the two-line models, and the timing against a stopwatch.

## Technical notes

- It is all OPL: ten procedures, 8,036 bytes of object code, which leave 45 bytes of the 8K pack. One set of procedures serves every model, and switches an LZ or LZ64 to its four-line screen.
- At its deepest point, building a chain for two players, it uses 3,046 bytes. As little as possible stays in memory while a chain is built: the report, Options and Help are loaded only when they are wanted.
- The build shortens the names of procedures and shared variables, as every call carries the name. The source keeps the readable ones, and the README has a table of both.
- The timing comes from the Organiser's own frame counter, 20 to the second, so a run lasts 30 seconds to within 0.15.
- A chain is made from a single number by a small generator of its own, not OPL's `RND`, so a seed gives the same chain on every ROM and on a PC. All 692,043 chains the game can draw were checked against a separate model. The Organiser's 12-digit arithmetic was shown to give the same draws as whole numbers for every seed.
- The daily seed is taken from the day's place in the 28-year calendar cycle, so a two-line Organiser whose clock is set back 28 years for its year 2000 problem still gets the right chain.
- The stress test plays at random against a separate model of the rules, comparing every screen, and mashes the keys without waiting.
- An Advanced chain takes about 4 seconds to build. The start number shows at once, to give you something to think about.
