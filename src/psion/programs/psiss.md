---
title: PSISS
category: utility
status: working-build
summary: "When the International Space Station will pass over you, where to look, and whether you will see it."
updated: 2026-12-20
pack: 16K
needs: "15,789 bytes: one 16K Datapak serves every model. In an emulator, load the pack image into slot B. On a real Organiser, load the Organiser files zip with RPBOOT. Start with a blank pack."
licence: MIT
models:
  cm:   { state: limited, free: 3940 }
  xp:   { state: works, free: 3940 }
  la:   { state: works, free: 3940 }
  lz:   { state: works, free: 3940 }
  lz64: { state: works, hw: true, free: 3940 }
limited_note: "On the CM, fetching the orbit over the Comms Link is a separate program, PSGET, on the same pack. Everything else is the same."
memory_note: "Free memory as the Organiser's FREE reports it, measured in the emulator: enough for a week's visible passes. Each extra pass takes about 20 bytes. If the memory fills up, PSISS shows the passes it has found so far."
tested_on: "the Jape emulator, on all 29 Organiser ROMs it has. Version 0.12.0 has been run on a real LZ64. Its forecasts line up with other space station apps."
screenshots:
  - { src: /assets/img/psion/psiss/lz64-pass1.png, alt: "Four-line screen: Wed 21 Jan -4.0 +2d, From 17:39:41 10° W, Top 17:43:03 89° N, Dark 17:45:29 17° E", screen: "A pass over London" }
  - { src: /assets/img/psion/psiss/lz64-menu.png, alt: "Four-line screen: the main menu: Passes, Forecast, Elements, Place, Options, Help", screen: "The main menu" }
  - { src: /assets/img/psion/psiss/lz64-elements.png, alt: "Four-line screen: Epoch 19 Jan 2026, 20:27 UTC, +0.0d old, 419 km, 92.9 min, EXE=new ON=menu", screen: "The station's orbit, as entered" }
  - { src: /assets/img/psion/psiss/lz64-before.png, alt: "Four-line screen: London, 7 days, Clock 20:28 UTC+0, UTC 20:28 19 Jan, Elements 0d old", screen: "Ready to forecast" }
  - { src: /assets/img/psion/psiss/lz64-search.png, alt: "Four-line screen: Searching..., Day 2 of 7, Passes found: 2, EXE: see ON: stop", screen: "Searching" }
  - { src: /assets/img/psion/psiss/la-pass1.png, alt: "Two-line screen: We21 17:39-17:45, 89° W>E -4.0", screen: "Two-line: the same pass", lines: 2 }
  - { src: /assets/img/psion/psiss/la-pass1p2.png, alt: "Two-line screen: Top 17:43:03, 89° N -4.0", screen: "Two-line: its highest point", lines: 2 }
  - { src: /assets/img/psion/psiss/la-menu.png, alt: "Two-line screen: the main menu: Passes, Forecast, Elements, Place", screen: "Two-line: the main menu", lines: 2 }
files:
  - { file: psiss-0.13.1-psion.zip, kind: psion, version: "0.13.1", date: 2026-12-20 }
  - { file: psiss-0.13.1.opk, kind: build, version: "0.13.1", date: 2026-12-20 }
  - { file: psiss-0.13.1-source.zip, kind: source, version: "0.13.1", date: 2026-12-20 }
  - { file: psiss-0.13.0-psion.zip, kind: psion, version: "0.13.0", date: 2026-12-17 }
  - { file: psiss-0.13.0.opk, kind: build, version: "0.13.0", date: 2026-12-17 }
  - { file: psiss-0.13.0-source.zip, kind: source, version: "0.13.0", date: 2026-12-17 }
  - { file: psiss-0.12.0-psion.zip, kind: psion, version: "0.12.0", date: 2026-12-16 }
  - { file: psiss-0.12.0.opk, kind: build, version: "0.12.0", date: 2026-12-16 }
  - { file: psiss-0.12.0-source.zip, kind: source, version: "0.12.0", date: 2026-12-16 }
source: false
dated_pack: true
source_without: "its tests and reports"
changelog:
  - { date: 2026-12-20, version: "0.13.1", change: "Typing in an orbit before there was one, pressing EXE alone in every box could stop the forecast with an error. Now EXE alone keeps a number only if it makes sense, and otherwise says which numbers are allowed." }
  - { date: 2026-12-17, version: "0.13.0", change: "A blank 16K pack is now enough on every model. Before, loading it from a CM, XP or LA (XP 32K) needed a 32K pack. It is 508 bytes smaller on the pack, and needs 60 bytes less free memory. It finds the same passes, just as quickly." }
  - { date: 2026-12-16, version: "0.12.0", change: "Working build, the first released: run on a real LZ64, and tested in the emulator on all 29 Organiser ROMs." }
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

## Install

1. Download the **Organiser files** zip and unzip it.
2. Serve the folder with Psi2Win and run `RPBOOT` on the Organiser: it copies the program onto a pack. A 16K pack is enough, but it must be blank. If a load stops partway, blank the pack before you try again. [Getting started](/psion/getting-started/) has the steps.
3. On a CM, unplug the Comms Link and press <kbd>ON/CLEAR</kbd> at the main menu, or there won't be enough memory.
4. **Prog**, **Run**, type `B:PSISS` (or the pack you chose) and press <kbd>EXE</kbd>.

In the Jape emulator, use the pack image instead: **Select OPK file**, choose it, **Create**, then **Slot B**, and run `B:PSISS`.

## Getting the orbit

PSISS needs the station's latest orbit: nine numbers. The Organiser files zip has a small Python script, `pc/psiss_send.py`, that fetches them from [CelesTrak](https://celestrak.org/).

- **To type them in:** run `python psiss_send.py --print` on the PC. It shows the nine numbers. On the Organiser, choose **Elements**, then **Type**.
- **To send them:** stop Psi2Win and run `python psiss_send.py`. On the Organiser, choose **Elements**, then **Link**. This needs the `pyserial` package, which `pip install pyserial` adds.
- **To send them to a CM:** a CM has too little memory to run PSISS with the Comms Link fitted, so a small program on the same pack, PSGET, fetches them instead. Run `python psiss_send.py` on the PC and `B:PSGET` on the Organiser. Then switch off, take the Comms Link off and start PSISS: it finds the new numbers and asks about them.

## Using it

The main menu has Passes, Forecast, Elements, Place, Options and Help.

1. **Elements** is the station's orbit: nine numbers, published free by CelesTrak and others. The orbit keeps changing, so get new ones every week or two.
2. **Place** is where you are. London, New York, Paris and Berlin are built in, and you can change any of them to your own place.
3. **Forecast** finds the passes. <kbd>EXE</kbd> shows the ones found so far, and <kbd>ON/CLEAR</kbd> stops.
4. **Passes** shows the last forecast again. <kbd>UP</kbd> and <kbd>DOWN</kbd> move from pass to pass. On a two-line screen, <kbd>LEFT</kbd> and <kbd>RIGHT</kbd> show the rest of a pass.

**Options** sets how many days to look ahead, the lowest height worth listing, and whether to list every pass or only the ones you can see. It also sets how many hours your clock is ahead of UTC; an LZ or LZ64 works that out for itself.

## How good the times are

In 900 forecasts at random places and dates, PSISS found the same 8,517 passes as a slower, plainer search on a PC, and every time was within 1.6 seconds of it.

The forecasts of version 0.12.0 on a real LZ64 also line up with other space station apps.

The station itself can still be early or late. Air drag and engine burns change its orbit, so a forecast from old numbers drifts. PSISS puts a **?** on a pass when the numbers will be more than 10 days old by then, and warns you before a forecast when they are more than 14 days old.

## Where it has got to

Version 0.13.1 is a working build, and everything planned is in. Version 0.12.0 has run on a real LZ64, and its forecasts line up with other space station apps. Still to do: try it on a real two-line model.

## Technical notes

- The first version was written entirely in OPL and took 4 to 5 minutes to search a week. The search and the pass screens are now machine code, and OPL does the rest.
- The search uses 32-bit fixed-point numbers instead of OPL's floating point. Its angles wrap round by themselves, like a clock.
- The sums are written as formulas, and a compiler on the PC turns them into lists of one- and two-byte operations: 1,162 bytes to set up and 1,061 to search. A small interpreter on the Organiser runs the lists, with hand-written 6303 code for the parts that run most.
- For each trip round the Earth it asks the cheapest question first. One angle, between the place and the plane of the orbit, rules out most trips. The closest approach is then worked out directly, with no stepping along the orbit. If only visible passes are wanted, trips in daylight or wholly in shadow are dropped before the full sums.
- The set-up and the search use the same memory, one after the other. The search's code stays on the pack until it is needed, and is then read over the top of the set-up.
- Each pass found is stored in 20 bytes, and the text of its whole screen is made from them in about 30 ms.
- A copy of the search on a PC gives exactly the same answers, to the last bit. On the PC, 8,517 passes at random places and dates were compared with a plain search that looks every 20 seconds: none was missed, none was invented, and the largest error in a time was 1.5 seconds.
- It fits a 16K Datapak, with 595 bytes to spare. Loading from a CM, XP or LA (XP 32K) also puts a list of the files on the pack. The list is deleted at the end, but on a Datapak its 531 bytes stay used, which leaves 64. An LZ or LZ64 keeps the list in `A:` instead.
- A two-line Organiser's clock cannot hold a year after 1999. PSISS takes the true year from the orbit numbers.
