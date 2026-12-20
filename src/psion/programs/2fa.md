---
title: Psion 2FA
lcd_name: Psion 2FA
category: utility
status: experimental
summary: "A two-factor authenticator: the six-digit sign-in codes (TOTP) that phone apps show, on any Organiser II."
updated: 2026-12-20
pack: 8K
needs: "7,878 bytes: one blank 8K Datapak serves every model, loaded from the Organiser files or the pack image. Keep your account keys in A: or on another pack if you can: the 8K pack has room beside the program for only a few. In an emulator, load the pack image into slot B. On a real Organiser, load the Organiser files zip with RPBOOT."
licence: MIT
download_warning:
  title: "Important: experimental software"
  paras:
    - "Psion 2FA has been tested extensively in the emulator and a little on real Organisers, but its reliability over a long time is not yet known."
    - "Keep your phone authenticator alongside the Organiser, and a paper copy of your recovery codes somewhere safe."
    - "Never rely on the Organiser as your only authenticator. Read the <a href=\"#security\">Security</a> section before adding a real account."
animations:
  - { src: /assets/img/psion/2fa/play-lz64.gif, alt: "Psion 2FA on the four-line screen: adding an account with the published test key, the Same as phone? check, then the code screen's bar running down until the code changes", screen: "Four-line: LZ and LZ64" }
  - { src: /assets/img/psion/2fa/play-cm.gif, alt: "Psion 2FA on the two-line screen: the code screen counting down to the changeover, with the next code shown", screen: "Two-line: CM, XP and LA (XP 32K)", lines: 2 }
models:
  cm:   { state: works, free: 3890 }
  xp:   { state: works, free: 3890 }
  la:   { state: works, free: 3890 }
  lz:   { state: works, free: 3890 }
  lz64: { state: works, free: 3890, hw: true }
memory_note: "Free memory as the Organiser's FREE reports it on a fresh machine, measured in the emulator: enough to add an account, show its codes and save. It keeps 320 bytes spare so it can always start again."
tested_on: "the Jape emulator: CM, XP, LA (XP 32K), LZ and LZ64, and all 29 Organiser ROMs it has; every code checked against an independent RFC 6238 calculation on a PC. On real hardware, an LZ64 and a CM so far, briefly."
screenshots:
  - { src: /assets/img/psion/2fa/lz64-codes.png, alt: "Four-line screen: three accounts, GITHUB, GOOGLE and AMAZON, each with its six-digit code, and the countdown bar about half full", screen: "Four-line: LZ and LZ64" }
  - { src: /assets/img/psion/2fa/cm-codes.png, alt: "Two-line screen: GITHUB 598 204, and the next code 004 877 in 20 seconds", screen: "Two-line: CM, XP and LA (XP 32K)", lines: 2 }
  - { src: /assets/img/psion/2fa/lz64-key.png, alt: "Four-line screen: adding an account named GITHUB, its 16-character key typed in groups of four", screen: "Adding an account" }
  - { src: /assets/img/psion/2fa/lz64-check.png, alt: "Four-line screen: the current and next codes for GITHUB, and the question Same as phone? Y/N", screen: "Checking against a phone" }
files:
  - { file: 2fa-0.9.6-psion.zip, kind: psion, version: "0.9.6", date: 2026-12-20 }
  - { file: 2fa-0.9.6.opk, kind: build, version: "0.9.6", date: 2026-12-20 }
  - { file: 2fa-0.9.6-source.zip, kind: source, version: "0.9.6", date: 2026-12-20 }
  - { file: 2fa-0.9.5-psion.zip, kind: psion, version: "0.9.5", date: 2026-12-17 }
  - { file: 2fa-0.9.5.opk, kind: build, version: "0.9.5", date: 2026-12-17 }
  - { file: 2fa-0.9.5-source.zip, kind: source, version: "0.9.5", date: 2026-12-17 }
  - { file: 2fa-0.9.4-psion.zip, kind: psion, version: "0.9.4", date: 2026-12-17 }
  - { file: 2fa-0.9.4.opk, kind: build, version: "0.9.4", date: 2026-12-17 }
  - { file: 2fa-0.9.4-source.zip, kind: source, version: "0.9.4", date: 2026-12-17 }
  - { file: 2fa-0.9.3-psion.zip, kind: psion, version: "0.9.3", date: 2026-12-16 }
  - { file: 2fa-0.9.3.opk, kind: build, version: "0.9.3", date: 2026-12-16 }
  - { file: 2fa-0.9.3-source.zip, kind: source, version: "0.9.3", date: 2026-12-16 }
  - { file: 2fa-0.9.2-psion.zip, kind: psion, version: "0.9.2", date: 2026-11-24 }
  - { file: 2fa-0.9.2.opk, kind: build, version: "0.9.2", date: 2026-11-24 }
  - { file: 2fa-0.9.2-source.zip, kind: source, version: "0.9.2", date: 2026-11-24 }
  - { file: 2fa-0.9.1-psion.zip, kind: psion, version: "0.9.1", date: 2026-11-24 }
  - { file: 2fa-0.9.1.opk, kind: build, version: "0.9.1", date: 2026-11-24 }
  - { file: 2fa-0.9.1-source.zip, kind: source, version: "0.9.1", date: 2026-11-24 }
  - { file: 2fa-0.9-psion.zip, kind: psion, version: "0.9", date: 2026-11-23 }
  - { file: 2fa-0.9.opk, kind: build, version: "0.9", date: 2026-11-23 }
  - { file: 2fa-0.9-source.zip, kind: source, version: "0.9", date: 2026-11-23 }
source: false
changelog:
  - { date: 2026-12-20, version: "0.9.6", change: "Safer if the pack holding your keys is pulled out at the wrong moment. In 0.9.4 and 0.9.5, pulling it out just as a new account was being saved could erase every key. Three smaller faults of the same kind are fixed too: a PIN change could leave every code wrong, putting the pack back and pressing SPACE did not always help, and a move to another pack cut short could leave a hidden copy of the keys behind. It needs 4 bytes more memory, and a blank 8K pack is still enough." }
  - { date: 2026-12-17, version: "0.9.5", change: "Smaller and quicker: the pack is 7,855 bytes and it needs about 320 bytes less memory. Loaded with RPBOOT onto a CM, XP or LA, 0.9.4 needed more than an 8K pack (it stopped with PACK FULL); 0.9.5 fits, with room left over. It starts sooner when there is no PIN, and a key of 32 characters or fewer is scrambled in one pass instead of two. Moving the keys to another pack checks more before it writes. Keys and settings from earlier versions work as before." }
  - { date: 2026-12-17, version: "0.9.4", change: "Now fits an 8K Datapak, and needs about 400 bytes less memory. Changing the PIN is safe if the battery gives out or the pack comes out part-way: before, some accounts could be left showing wrong codes for good. The same goes for moving the keys to another pack, and for a pack pulled out while a screen is being read from it. A key only half saved when the battery or the pack goes is cleared away, instead of staying as an account with wrong codes. An Organiser that was nearly full could run it once and then not again: fixed." }
  - { date: 2026-12-16, version: "0.9.3", change: "The last of the OPL source is off the pack, which makes it 570 bytes smaller. The program is the same." }
  - { date: 2026-11-24, version: "0.9.2", change: "Two versions can share the Organiser, one on each pack: TFA only uses its own files. Before, with 0.9 on one pack and 0.9.1 on another, it could stop with TFA ERROR 3." }
  - { date: 2026-11-24, version: "0.9.1", change: "Leaving with ON/CLEAR goes straight back to the Organiser's menu. Before, holding the key for more than about a quarter of a second left a blank screen (a pattern on the LZ) until another key was pressed. It needs 4 more bytes of memory." }
  - { date: 2026-11-23, version: "0.9", change: "Working build: the whole first version, tested in the emulator on every model and all 29 Organiser ROMs. Real hardware still to come." }
---

## About

An authenticator that shows time-based one-time passwords (TOTP): the six-digit codes many sites ask for at sign-in, which phone apps such as Google Authenticator show. Add an account by typing its key; the Organiser then shows the current code with a bar counting down the 30 seconds, and the next code.

It runs on every Organiser II model from one 8K pack, in 6303 machine code, with SHA-1 and HMAC written for the 6303. Codes depend on the Organiser's clock, so adding an account ends with a check against your phone.

## Install

1. Download the **Organiser files** zip and unzip it.
2. Serve the folder with Psi2Win and run `RPBOOT` on the Organiser: it copies the program onto a pack. [Getting started](/psion/getting-started/) has the steps.
3. **Prog**, **Run**, type `B:TFA` (or the pack you chose) and press <kbd>EXE</kbd>.

In the Jape emulator, use the pack image instead: **Select OPK file**, choose it, **Create**, then **Slot B**, and run `B:TFA`.

If there is too little memory, TFA says how many more bytes it needs. On a two-line model, `B:CLOCK` opens straight on its clock screen, with a year 2000 fix built in (see Credits).

## Manual

| Key on the code screen | Two-line screen | Four-line screen |
|---|---|---|
| <kbd>MODE</kbd>, <kbd>EXE</kbd> | The name menu | The name menu |
| <kbd>UP</kbd> / <kbd>DOWN</kbd> | The previous or next account | The three accounts shown move by one |
| <kbd>RIGHT</kbd> | | The next codes (any key goes back) |
| <kbd>ON/CLEAR</kbd> | Leave (the account is remembered) | Leave |

**The name menu** lists the accounts in the order they were added, then **Tools**: Add, Rename, Delete, Setup and Help. With many accounts it comes in pages: **More** goes to the next.

**Adding an account:** a name of 1 to 8 characters, then the key the site gives you, in the program's own editor: A to Z and 2 to 7, 16 to 64 characters, shown in groups of four. Then it shows the first code and the seconds left. Compare it with your phone: <kbd>Y</kbd> saves the account, <kbd>N</kbd> goes back to the key.

**Setup:** Device (whether the keys are kept on A:, B: or C:), PIN, and Zone (how far the Organiser's clock is from UTC: codes are made from UTC). Two-line models also have Summer and Clock.

**PIN:** 4 to 8 digits, asked at the start and whenever the Organiser switches on inside the program. It switches off after two minutes idle. Help has a self-test.

**Changing the PIN** scrambles every key again, which takes a second or so for each account. If a low battery switches the Organiser off part-way, change the battery in the usual way and switch on: it carries on from where it was.

**If a site rejects a code,** check the Organiser's date and time, and Setup's Zone (and Summer on a two-line model). The codes are made from the time, so even a small error in the clock can make a site turn a code down. How much error a site allows varies from site to site.

<h2 id="security">Security</h2>

An Organiser has no built-in network or radio, so without a communications accessory it is offline by nature. But anyone who has the Organiser in their hands, or a copy of its pack, may be able to recover the secret keys stored on it.

The PIN is there to deter casual snooping. It is not the equal of the security in a modern authenticator.

- **The PIN stops a casual look, not a theft.** It also scrambles the stored keys, but anyone with the pack who has seen one code, and when it was shown, can try every PIN on a PC in under a second. Eight digits are better than four; neither is strong.
- **Deleted keys stay on a Datapak** until the whole pack is wiped under ultraviolet light. Keep the keys in A: or on a Rampak if deleting them matters.
- **Your phone and the Organiser can share an account.** Any number of authenticators can hold the same secret key, and they all show the same codes, so there is no need to remove an account from your phone when you add it to the Organiser. If you set an account up again to get its key, put the new key on both the phone and the Organiser before you finish.
- **Keep a paper copy of each site's recovery codes** somewhere safe, wherever a site gives them. That is the minimum. A flat battery, clock drift, a corrupted pack, an account deleted by mistake, a hardware fault or a bug in the program could each stop the Organiser making codes that work. Never rely on the Organiser alone to reach your accounts.
- **Start with test accounts, or accounts that matter little.** Keeping the keys of particularly sensitive accounts on the Organiser is not recommended for now. A long run without trouble shows it is reliable, but does nothing about the limits of the hardware or of how the keys are stored.

## Where it has got to

Version 0.9.6 is an experimental working build: the whole first version works, but it is young. How far it has been tested:

- **In the emulator, extensively:** all five models and all 29 Organiser ROMs it has, including alongside Jaap Scherphuis's Y2000FIX clock patch, and with the pack holding the keys pulled out at moment after moment of every kind of change.
- **On real hardware, a little:** an LZ64, which signed in to a real site with a code typed from it, and a CM, loaded with RPBOOT onto an 8K Datapak. The XP, LA (XP 32K) and LZ have not been tried on real hardware.
- **The codes:** every code it showed was checked against an independent RFC 6238 calculation on a PC, and they all matched.
- **Still to do:** long-term reliability on real hardware: how far the clock drifts against a phone over weeks, pack read times, and switching off and on.
- **No independent security audit** has been done.

## Credits

The year 2000 handling comes from **Y2000FIX by [Jaap Scherphuis](https://www.jaapsch.net/psion/)**. A two-line Organiser cannot hold a year after 1999, so Y2000FIX keeps the clock 84 years behind and adds them back when the time is shown: 84 years is three blocks of 28, so the days of the week and the leap years stay right. Psion 2FA uses the same idea for its clock screen and CLOCK, reads a clock set through Y2000FIX correctly, and was tested against the real Y2000FIX in the emulator. Thank you, Jaap.

## Technical notes

- Changing the PIN rewrites every key, so everything it needs is read into memory first, and a write that fails is tried again. If a low battery switches the Organiser off part-way, it carries on when it is switched on again, then asks for the new PIN.
- Account keys are kept in `TFAKEY` (on A:, B: or C:, as Setup's Device says), settings in `A:TFASET`.
- A pack pulled out in the middle of a read or write gives the Organiser's own message; with the pack back, SPACE tries again from the start of that step. A record count taken while the pack may have been out is never trusted: after a pull the Organiser can report a count with no error that is really a pack address. Before 0.9.6 that could erase every key.
- It keeps 320 bytes free so that it can always start again; below that, saving a new account says OUT OF MEMORY.
