---
title: PSIWEB
category: utility
status: in-development
summary: "A web browser for the Organiser II: a PC fetches the pages over the Comms Link, and the Psion reads them line by line."
updated: 2026-12-03
pack: 32K
models:
  cm:   { state: no }
  xp:   { state: works, free: 9294 }
  la:   { state: works, free: 9294 }
  lz:   { state: works, free: 9294 }
  lz64: { state: works, free: 9294 }
memory_note: "The free memory it needs with the Comms Link fitted. An XP then has about 10,200 bytes free, so it can keep only about 0.9K of other files on A:. An LA or LZ has about 22,000. A CM has about 2,500, too little for the browser's 8,230 resident bytes, and says PSIWEB NEEDS AN XP, LA OR LZ."
tested_on: "the Jape emulator, with a serial port added for the Comms Link: the XP, LA (XP 32K), LZ and LZ64 ROMs it can boot with a Comms Link, and every Comms Link version from 2.2 to 4.2, with the real gateway connected in emulated time. Not yet on a real Organiser."
screenshots:
  - { src: /assets/img/psion/psiweb/lz64-page.png, alt: "Four-line screen: a page's heading in capitals, PSIWEB TEST SITE, then This site holds pages made for", screen: "A page" }
  - { src: /assets/img/psion/psiweb/lz64-link.png, alt: "Four-line screen: the text This site holds pages made for testing the browser. It has a long page, with the cursor on the link arrow before a long page", screen: "RIGHT: the next link" }
  - { src: /assets/img/psion/psiweb/lz64-home.png, alt: "Four-line screen: the home menu: PSIWEB, Go, Search, Wiki, News, Weather, Marks, Saved, FromPC, Setup, Help", screen: "The home menu" }
  - { src: /assets/img/psion/psiweb/lz64-pmenu.png, alt: "Four-line screen: the page menu for PSIWEB test site: Top, End, Find, Mark, Save, Full, Fresh, Info, Home", screen: "MODE: the page menu" }
  - { src: /assets/img/psion/psiweb/lz64-form.png, alt: "Four-line screen: a form: a field Words with psion typed into it, and a list field where, each in square brackets", screen: "A form" }
  - { src: /assets/img/psion/psiweb/lz64-picture.png, alt: "Four-line screen: a picture of a red kite, 20 by 16 dots drawn in the eight definable characters, with its caption a red kite", screen: "A picture" }
  - { src: /assets/img/psion/psiweb/lz64-offer.png, alt: "Four-line screen: HELLO 0.1K to A:? Y/N, offering a Psion file found on a page", screen: "Fetching a Psion file" }
  - { src: /assets/img/psion/psiweb/lz64-frompc.png, alt: "Four-line screen: the home menu with From PC: Story 9 on its top line, a page sent from the PC waiting", screen: "A page sent from the PC" }
  - { src: /assets/img/psion/psiweb/xp-home.png, alt: "Two-line screen: PSIWEB, and the home menu's first row: Go, Search, Wiki", screen: "Two-line: the home menu", lines: 2 }
  - { src: /assets/img/psion/psiweb/xp-page.png, alt: "Two-line screen: two links, Form and Files, each with the link arrow, the cursor on the first", screen: "Two-line: links", lines: 2 }
changelog: []
---

## About

PSIWEB is a web browser for the Organiser II. The Organiser asks and a program on the PC, the gateway, answers over the Comms Link, with a Bluetooth adapter in place of the cable if you have one. The gateway fetches the page and keeps the words and links. It cuts the page into blocks of at most 250 bytes and sends each block only when the Psion asks for it.

Pages are read a line at a time with the arrow keys. Links, form fields, buttons, pictures (20 by 16 dots) and Psion files (fetched with the Comms Link's own file receiver) can all be chosen. Pages can be saved to read with no PC, and bookmarked.

It runs on the XP, LA (XP 32K), LZ and LZ64, with two-line and four-line screens, in 6303 machine code; OPL only starts it.

## What it needs

- An XP, LA (XP 32K), LZ or LZ64. A CM has too little memory once the Comms Link is fitted.
- A Comms Link, version 2.0 or later (1.x has no link routines, and PSIWEB says so). A Bluetooth Comms Link, which has a Bluetooth module in place of the cable, works the same way.
- A PC running the gateway, `psiweb.py` (Python 3.10 or later), on the Comms Link's port, with PSI2Win closed.
- A 32K Datapak: the program takes about 19.7K.

## Where it has got to

Version 0.9.0 (3 December) is complete in the emulator. It has the whole design: the home menu, reading, the page menu (Top, End, Find, Mark, Save, Full or Reader view, Fresh, Info), forms, pictures, Psion files, saved pages, bookmarks, the last ten addresses typed, pages sent from the PC, Setup and Help. First came a prototype of the whole browser in OPL, to settle every design question; then the machine code, which draws every screen exactly as the prototype does and passes the same tests.

Tested in the emulator:

- **Every ROM the emulator can boot with a Comms Link:** all 23 XP, LA, LZ and LZ64 ROMs pass every feature check and every screen comparison, and the four CM ROMs show their message. The two 2.4 ROMs, the first CM and XP, could not be tested: the emulator cannot boot any Comms Link on them.
- **Every Comms Link from 2.2 to 4.2**, the real Comms Link software in the emulator's top slot. Of the 67 runs (8,342 checks), 65 pass; the two that fail are the open case below.
- **One case is still open:** with Comms Link 4.0, and in some runs 2.2 to 2.5 on an XP, ON/CLEAR pressed while the Comms Link waits for a reply can leave it sending nothing more. Whether it happens depends on timing. With 4.1 and 4.2 the next page always comes. It may come from the emulator's serial port, so it is on the hardware list.

Still to do on a real Organiser: the Bluetooth link's speed and reliability, the real Comms Link with a real adapter, and how it feels to use. The program carries a probe, `PWPROBE`, which measures the free memory and the link's speed first.

## Keys

| Key | Reading a page |
|---|---|
| <kbd>DOWN</kbd>, <kbd>UP</kbd> | A line; with <kbd>SHIFT</kbd>, a screen less one line |
| <kbd>RIGHT</kbd>, <kbd>LEFT</kbd> | The next or previous link, field, button, picture or file |
| <kbd>EXE</kbd> | Follow it, type into the field, flip the tick box, choose from the list, send the form, show the picture, fetch the file |
| <kbd>DEL</kbd> | Back to the page before, where it was left (12 pages) |
| <kbd>MODE</kbd> | The page menu |
| <kbd>ON/CLEAR</kbd> | The home menu; while waiting for the gateway, stop |

The home menu has Page, Go, Search, Wiki, News, Weather, Marks, Saved, FromPC, Setup and Help. On Go, <kbd>UP</kbd> and <kbd>DOWN</kbd> offer the last ten addresses typed. Paste an address into the gateway's window on the PC, and within 5 seconds the home menu's top line shows `From PC:` and the page's title.

## The gateway

The gateway fetches a page (15 seconds and 5 MB at most, and never a password page or a local address). It finds the main text, with a full view when the reader view finds too little. Links, form fields, buttons, pictures and Psion files become marks in the text. It translates the characters for the model, so letters the LZ has are shown and other alphabets become a note such as `[Greek]`. It keeps 200 pages, so links travel as numbers. Its window logs every request.

Search uses DuckDuckGo's Instant Answer API together with Wikipedia's search, with no key needed: DuckDuckGo's ordinary pages refuse programs. A Brave Search API key gives results from the whole web.

## Credits

The link is built on **[Jaap Scherphuis](https://www.jaapsch.net/psion/)**'s technical notes: the Comms Link's packet protocol, and how machine code calls the Comms Link's own routines. Thank you, Jaap.

## Technical notes

- Everything goes in the Comms Link's own packets (CRC-16, reflected, low byte first). The machine code calls the Comms Link's routines directly to connect, send, receive and disconnect, so the Psion has no serial code of its own. Downloads use the Comms Link's receiver, XTRECV: PSIWEB leaves for a moment, the launcher runs it, and PSIWEB starts again on the same page.
- 8,230 bytes stay in memory: the link, a cache of blocks, the layout engine and the reading screen. Everything else is one of 13 overlays read from the pack when needed. The memory left over becomes the block cache: 32 blocks on an LA or LZ, 5 on an XP.
- One block takes 0.35 s at 9600 baud, the Comms Link's fastest, as the design estimated. In the emulator, with a gateway that answers at once, the first screen of a new page comes 0.6 to 0.7 s after <kbd>EXE</kbd>, plus the web site's own time. Bluetooth will add to that.
- The tests run with no Organiser: a headless Organiser built on Jape's emulator code with the 6303's serial port added, the real Comms Link software, and the real gateway connected through the emulated serial line in emulated time, serving a test web site offline.
