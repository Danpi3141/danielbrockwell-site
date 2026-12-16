---
title: PSISS
category: utility
status: in-development
summary: "When the International Space Station will pass over you, where to look, and whether you will see it."
updated: 2026-12-16
pack: 16K
models:
  cm:   { state: works }
  xp:   { state: works }
  la:   { state: works }
  lz:   { state: works }
  lz64: { state: works }
memory_note: "A forecast needs about 2.5K free in the PSISS menu. An otherwise empty CM has enough. With less, PSISS says how many bytes to free and keeps your last forecast."
tested_on: "the Jape emulator, on all 29 Organiser ROMs it has, and run on a real Organiser. Not yet compared with the real sky."
screenshots:
  - { src: /assets/img/psion/psiss/lz64-pass1.png, alt: "Four-line screen: Wed 21 Jan -4.0 +2d, From 17:39:41 10° W, Top 17:43:03 89° N, Dark 17:45:29 17° E", screen: "A pass over London" }
  - { src: /assets/img/psion/psiss/lz64-menu.png, alt: "Four-line screen: the main menu: Passes, Forecast, Elements, Place, Options, Help", screen: "The main menu" }
  - { src: /assets/img/psion/psiss/lz64-elements.png, alt: "Four-line screen: Epoch 19 Jan 2026, 20:27 UTC, +0.0d old, 419 km, 92.9 min, EXE=new ON=menu", screen: "The station's orbit, as entered" }
  - { src: /assets/img/psion/psiss/lz64-before.png, alt: "Four-line screen: London, 7 days, Clock 20:28 UTC+0, UTC 20:28 19 Jan, Elements 0d old", screen: "Ready to forecast" }
  - { src: /assets/img/psion/psiss/lz64-search.png, alt: "Four-line screen: Searching..., Day 2 of 7, Passes found: 2, EXE: see ON: stop", screen: "Searching" }
  - { src: /assets/img/psion/psiss/la-pass1.png, alt: "Two-line screen: We21 17:39-17:45, 89° W>E -4.0", screen: "Two-line: the same pass", lines: 2 }
  - { src: /assets/img/psion/psiss/la-pass1p2.png, alt: "Two-line screen: Top 17:43:03, 89° N -4.0", screen: "Two-line: its highest point", lines: 2 }
  - { src: /assets/img/psion/psiss/la-menu.png, alt: "Two-line screen: the main menu: Passes, Forecast, Elements, Place", screen: "Two-line: the main menu", lines: 2 }
changelog: []
---

## About

The International Space Station looks like a bright star crossing the sky in a few minutes. PSISS works out when it will next pass over you, where to look, and whether you will be able to see it.

It looks from 1 to 14 days ahead. A week takes between 2 and 5 seconds.

## Reading a pass

The first screenshot is a pass over London on Wednesday 21 January 2026:

- **From 17:39:41, 10° W:** it rises in the west. 10° is about the width of your fist held at arm's length.
- **Top 17:43:03, 89° N:** it is at its highest, almost straight overhead.
- **Dark 17:45:29, 17° E:** it fades out low in the east, as it goes into the Earth's shadow.
- **−4.0** is how bright it gets. The lower the number, the brighter: −4 is about as bright as Venus.
- **+2d** says the orbit numbers will be two days old by then.

Other passes start with **Lit** in place of From: the station comes out of the Earth's shadow part of the way across.

## Using it

The main menu has Passes, Forecast, Elements, Place, Options and Help.

1. **Elements** is the station's orbit: nine numbers, published free by CelesTrak and others. Type them in, or fetch them from a PC over the Comms Link. The orbit keeps changing, so get new ones every week or two.
2. **Place** is where you are. London, New York, Paris and Berlin are built in, and you can change any of them to your own place.
3. **Forecast** finds the passes. <kbd>EXE</kbd> shows the ones found so far, and <kbd>ON/CLEAR</kbd> stops.
4. **Passes** shows the last forecast again. <kbd>UP</kbd> and <kbd>DOWN</kbd> move from pass to pass. On a two-line screen, <kbd>LEFT</kbd> and <kbd>RIGHT</kbd> show the rest of a pass.

**Options** sets how many days to look ahead, the lowest height worth listing, and whether to list every pass or only the ones you can see. It also sets how many hours your clock is ahead of UTC; an LZ or LZ64 works that out for itself.

A CM has too little memory to run PSISS with the Comms Link fitted. There, a small program on the same pack, PSGET, fetches the orbit first. Then take the Comms Link off and start PSISS.

## How good the times are

In 630 forecasts at random places and dates, PSISS found the same 6,030 passes as a slower, plainer search on a PC, and every time was within 1.4 seconds of it.

That shows the sums are right, not that the station will be on time. Air drag and engine burns change its orbit, so a forecast from old numbers drifts. PSISS puts a **?** on a pass when the numbers will be more than 10 days old by then, and warns you before a forecast when they are more than 14 days old.

## Where it has got to

Version 0.12.0 (15 December) has everything that was planned, and works on every model in the emulator. It has now run on a real Organiser too. Still to do: go outside and check a forecast against the real station.

## Technical notes

- The first version was written entirely in OPL and took 4 to 5 minutes to search a week. The search and the pass screens are now machine code, and OPL does the rest.
- The search uses 32-bit fixed-point numbers instead of OPL's floating point. Its angles wrap round by themselves, like a clock.
- The sums are written as formulas, and a compiler on the PC turns them into lists of one- and two-byte operations: 1,165 bytes to set up and 1,089 to search. A small interpreter on the Organiser runs the lists, with hand-written 6303 code for the parts that run most.
- For each trip round the Earth it asks the cheapest question first. One angle, between the place and the plane of the orbit, rules out most trips. The closest approach is then worked out directly, with no stepping along the orbit. If only visible passes are wanted, trips in daylight or wholly in shadow are dropped before the full sums.
- The set-up and the search use the same memory, one after the other. The search's code stays on the pack until it is needed, and is then read over the top of the set-up.
- Each pass found is stored in 20 bytes, and the text of its whole screen is made from them in about 30 ms.
- A copy of the search on a PC gives exactly the same answers, to the last bit. On the PC, 6,030 passes at random places and dates were compared with a plain search that looks every 20 seconds: none was missed, none was invented, and the largest error in a time was 1.4 seconds.
- It fits a 16K Datapak, with about 100 bytes to spare.
- A two-line Organiser's clock cannot hold a year after 1999. PSISS takes the true year from the orbit numbers.
