---
title: ORBIT
category: utility
status: in-development
summary: "An asteroid's path through the Solar System from JPL's data, and every close pass: when, how near, and if it hits."
updated: 2026-12-14
pack: 64K
models:
  cm:   { state: no }
  xp:   { state: no }
  la:   { state: works }
  lz:   { state: works }
  lz64: { state: works }
memory_note: "A run needs about 19K free: Run checks for 10,355 bytes free beyond ORBIT's own main menu before it starts. A 16K XP has about 14K free and falls about 5,200 bytes short, so Run says how many more bytes it needs and goes back to the menu. A CM says ORBIT NEEDS AN XP, LA OR LZ."
tested_on: "the Jape emulator: 49 whole runs on all 21 LA, LZ and LZ64 ROMs it has (2008 TC3 at both step sizes on every one, Apophis on 4, 2023 BU on 2), each showing the PC's answers; the 16K XPs and the CMs checked to refuse. Not yet on a real Organiser."
screenshots:
  - { src: /assets/img/psion/orbit/lz64-status.png, alt: "Four-line screen: TC3 (s) 17 Jan 2008, Day 16.5 of 285, Earth 2.14901 AU, Step 11, left 2h05", screen: "Running: the status" }
  - { src: /assets/img/psion/orbit/lz64-pass.png, alt: "Four-line screen: EARTH 7 Oct 2008, 02:46:36 TDB IMPACT, 6478 km 1.02 Re, 0.017 LD 12.80 km/s", screen: "Results: 2008 TC3 hits Earth" }
  - { src: /assets/img/psion/orbit/lz64-map.png, alt: "Four-line screen: at the left a map of the inner planets as dots seen from above; at the right 20 Jan 2008, Sun 1.589AU, Earth 2.132AU, Day 19.5", screen: "MODE: the map" }
  - { src: /assets/img/psion/orbit/lz64-fine.png, alt: "Four-line screen: TC3 (s) 18 Sep 2008, Day 261.0 of 285, Earth 0.07279 AU, FINE, left 0h11", screen: "Fine steps near Earth" }
  - { src: /assets/img/psion/orbit/lz64-chart.png, alt: "Four-line screen: a bar chart filling the screen, the bars falling to the right as the asteroid nears Earth", screen: "Chart: the distance from Earth" }
  - { src: /assets/img/psion/orbit/lz64-run.png, alt: "Four-line screen: TC3S10: TC3 (s), From 1 Jan 2008 TDB, Days 285 Normal, EXE run MODE change", screen: "Ready to run" }
  - { src: /assets/img/psion/orbit/lz64-startup.png, alt: "Four-line screen: Starting up..., Short step 1 of 54, ON/CLEAR=pause", screen: "Starting up" }
  - { src: /assets/img/psion/orbit/lz64-choose.png, alt: "Four-line screen: a menu of asteroids: Tc3s10, Apoph01, 2023b05, Near93", screen: "Choosing an asteroid" }
  - { src: /assets/img/psion/orbit/la-status.png, alt: "Two-line screen: 17Jan08 2.1490AU, 11/190, 2h05", screen: "Two-line: the status", lines: 2 }
  - { src: /assets/img/psion/orbit/la-pass.png, alt: "Two-line screen: 7Oct08 02:46:36, 6478km IMPACT", screen: "Two-line: the impact", lines: 2 }
changelog: []
---

## About

ORBIT works out the path of one asteroid through the Solar System. It starts from positions fetched from JPL Horizons, and follows the asteroid under the pull of the Sun, the eight planets and the Moon, with general relativity and the push of sunlight. It finds every pass within 0.1 AU of the bodies it watches: the date and time, the distance, the speed, and whether it hits.

It follows one path, the asteroid's best-known orbit. It does not give the chance of a hit, as a full risk study would.

It is written in OPL, on a 64K pack, for the LA (XP 32K), LZ and LZ64.

## Using it

The main menu has Run, Data, Results, Map, Chart, Setup and Help.

- **Data** chooses an asteroid from the data file, checking its numbers as it loads. New ones come from the PC over the Comms Link, or can be typed in from a printed sheet, each line with a check value.
- **Run** takes the number of days, up to ten years. While it runs, MODE switches between the status, a map of the inner planets, and a blank screen. ON/CLEAR pauses, with Resume or Abandon.
- **Results** gives each pass: the body, the date and time, the distance in km and Earth radii, the speed, and MISS or IMPACT.
- **Map** shows the Sun, Mercury, Venus, Earth, Mars and the asteroid from above. **Chart** shows the distance from Earth through the run, on a log scale.
- **Setup** chooses the step (Normal, or Fine at about four times as long), which bodies to watch, and whether to stop after the first close pass.

On the PC, a Python program fetches a date's planet positions and any asteroid's starting data from JPL, and writes the file to send to the Organiser.

## How it works

The planets and the asteroid move together under a tenth-order multistep formula (Störmer–Cowell). Normal takes 36-hour steps, with shorter ones of their own for Mercury and the Moon. Near a watched body the asteroid switches to fine steps sized to its distance and speed, and each closest approach is found by refining the time. Coming within 100 km of Earth's surface ends the run as an impact.

All the arithmetic is the Organiser's own 12-digit decimal.

## How close it gets

- **Apophis**, at its 2029 flyby: 38,011.5 km from Earth's centre at 21:46:13 TDB on 13 April 2029 with Fine steps, and 38,011.8 km with Normal. JPL gives 38,011.5 km at 21:46:13.
- **2008 TC3**, the asteroid that fell in Sudan: ORBIT brings it down on 7 October 2008 at 02:46:36 TDB.
- **2023 BU**, which passed within 10,000 km of Earth's centre: 9,968 km from the centre at 00:28:36 TDB on 27 January 2023, after three distant passes in 2021 and 2022.
- On the PC, ORBIT's own OPL, run line for line in 12-digit decimal with the Organiser's own rounding, matches the frozen reference model in all 146 test runs, 118 of them to the last digit at every step.

## How long a run takes

2008 TC3's 285 days take about 4 hours at Normal and 9½ at Fine; Apophis's 836 days about 9 hours at Normal and a day at Fine. The status screen shows the time left. A square root costs as much as fourteen multiplications, and one round of forces takes about half a minute, so most of the time goes there.

## Where it has got to

Version 0.9.0 (14 December) is finished in the emulator. Every whole run there, on every LA, LZ and LZ64 ROM, shows the same passes as the PC, to the second and the kilometre.

Still to do:

- Run it on a real Organiser, against the expected answers in the test plan.
- Rewrite the force calculation in machine code. It is most of the run time.
- Fit the 16K XP, which is about 5K short.

## Technical notes

- 66 OPL procedures, 48.4K of object code. Only the deepest chain of calls needs to be in memory at once, so the large procedures are split into drivers and parts.
- The Organiser would switch itself off during the 46-minute start-up, so ORBIT keeps it on while a run goes. It still switches off as usual at the menus.
- On the LZ it switches to four lines itself, and back on leaving.
- Every record in the data file carries a check value, checked when it is read in, typed or chosen.
