"""Makes the Psion release files for the site, from the program folders in PsionII/Programs.

For each program in RELEASES it writes two files into src/downloads/psion/<slug>/:

  <slug>-<version>.opk          the build: the pack image, copied as it is
  <slug>-<version>-source.zip   source + build, laid out like PsionII so it builds as it is:
                                Programs/<Folder>/ = the program's repo at HEAD plus the built
                                pack image and launchers; Tools/ = the shared Tools repo at HEAD;
                                LICENSE and RELEASE.txt at the top

Release files are never overwritten: if a file is already there with different bytes the script
stops (a new version gets a new file name). The exceptions are --rescrub, --drop-skipped and
--new-rpload (below).

The zip is reproducible: entries are sorted and carry the release date, so running the script
again gives the same bytes and the same SHA-256.

Windows home-folder paths (C:/Users/<name>, with either slash, in logs, reports and build.json)
are shortened to ~ in every source zip, so no zip carries a Windows user name; RELEASE.txt says so
when it happened.

    python -I tools/package_psion.py            # all programs in RELEASES
    python -I tools/package_psion.py chess      # one
    python -I tools/package_psion.py --list     # show what each zip would hold, write nothing
    python -I tools/package_psion.py --rescrub src/downloads/psion/chess/chess-1.0-source.zip
    python -I tools/package_psion.py --drop-skipped src/downloads/psion/chess/chess-1.3.0-source.zip
    python -I tools/package_psion.py --new-rpload src/downloads/psion/chess/chess-1.3.0-*.zip
                                  # put Tools' current RPLOAD loader into released zips, in place
                                  # shorten home-folder paths in a zip already released, in place
"""
import argparse
import hashlib
import io
import os
import re
import subprocess
import sys
import tarfile
import zipfile

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PSIONII = os.path.join(os.path.expanduser('~'), 'PsionII')
PROGRAMS = os.path.join(PSIONII, 'Programs')
TOOLS = os.path.join(PSIONII, 'Tools')
# Tools folders that stay out of every source zip: the test farm drives the author's own machines
# (their addresses and account) and is of no use to anyone else.
TOOLS_SKIP = ('farm/',)
ALLOW_DIRTY = False             # --allow-dirty: package HEAD past uncommitted changes (they're left out)
OUT = os.path.join(SITE, 'src', 'downloads', 'psion')

RELEASES = {
    'chess': {
        'run': 'CHESS',
        'title': 'Chess',
        'folder': 'Chess',
        'version': '1.3.0',
        'date': (2026, 12, 19),        # 1.0 (21 Nov), 1.1 (22 Nov), 1.2 and 1.2.1 (24 Nov), 1.2.2 (17 Dec) stay downloadable: release files are never replaced
        'opk': 'build/game/CHESS.opk',
        # build outputs that do go in (the rest of build/ is listings and test output)
        'build_files': ['build/game/CHESS.opk', 'build/game/CHESS.opl', 'build/game/budget.txt'],
        'models': 'LZ and LZ64',
    },
    'connect4': {
        'run': 'C4',
        'psion_skip': {'psion/C4g2.odb'},     # a game exported while testing
        'title': 'Connect 4',
        'folder': 'Connect4',
        'version': '1.0.3',
        'date': (2026, 12, 17),        # 1.0 (21 Nov), 1.0.1 (24 Nov) and 1.0.2 (16 Dec) stay downloadable
        'opk': 'build/game/C4.opk',
        'build_files': ['build/game/C4.opk', 'build/game/C4.opl', 'build/game/C4G.opl',
                        'build/game/budget.txt'],
        'models': 'CM, XP, LA, LZ and LZ64',
    },
    'reversi': {
        'run': 'REV',
        'title': 'Reversi',
        'folder': 'Reversi',
        'version': '1.1.1',
        'date': (2026, 12, 17),        # 0.9 (21 Nov), 1.0 (22 Nov), 1.0.1 (24 Nov) and 1.1 (16 Dec) stay downloadable
        'opk': 'build/game/REV.opk',
        'build_files': ['build/game/REV.opk', 'build/game/REV.opl', 'build/game/REVG.opl',
                        'build/game/budget.txt'],
        'models': 'CM, XP, LA, LZ and LZ64',
    },
    # OPL and machine-code games whose pack image is committed in their repo: nothing to add from build/
    'lander': {
        'run': 'LANDER',
        'title': 'Lunar Lander',
        'folder': 'Lander',
        'version': '1.1.1',
        'date': (2026, 12, 16),       # 1.0 (20 Nov) and 1.1 (16 Dec) stay downloadable
        'dated_opk': '9 to 16',
        'opk': 'LANDER-small.opk',            # the 8K pack, translated only; LANDER.opk (16K, with source) is in the zip
        'psion_dir': 'psion-small',           # the same choice for the Organiser files
        'build_cmd': 'python build.py --psion',
        'build_files': [],
        'models': 'LZ and LZ64',
    },
    'rampart': {
        'run': 'RAMPART',
        'title': 'Rampart',
        'folder': 'Rampart',
        'version': '1.0.2',
        'date': (2026, 12, 17),       # 1.0 (20 Nov) and 1.0.1 (16 Dec) stay downloadable
        'dated_opk': '9 to 16',
        'opk': 'RAMPART-small.opk',           # the 16K pack, translated only; RAMPART.opk (32K, with source) is in the zip
        'psion_dir': 'psion-small',           # the same choice for the Organiser files
        'build_cmd': 'python build.py --psion',
        'build_files': [],
        'models': 'LZ and LZ64',
    },
    'phaselock': {
        'run': 'PHASE',
        'title': 'Phaselock',
        'folder': 'Phaselock',
        'version': '1.0',
        'date': (2026, 12, 15),       # 0.9 (20 Nov) and 0.9.1 (25 Nov) stay downloadable
        'opk': 'PHASE.opk',
        'build_cmd': 'python build.py',
        'build_files': [],
        'models': 'LZ and LZ64',
    },
    'spins': {
        'run': 'SANTA',
        'title': 'Psion Spins',
        'folder': 'Spins',
        'version': '1.0.2',
        'date': (2026, 12, 17),        # (1.0's Organiser files were 0.9.5's by mistake: check_same stops that now)
        'opk': 'build/game/SPINS.opk',
        'build_files': [],
        'models': 'CM, XP, LA, LZ and LZ64',
    },
    '2fa': {
        'run': 'TFA',
        'title': 'Psion 2FA',
        'folder': 'TFA',
        'version': '0.9.6',
        'date': (2026, 12, 20),        # 0.9 (23 Nov), 0.9.1 and 0.9.2 (24 Nov), 0.9.3 (16 Dec), 0.9.4 and 0.9.5 (17 Dec) stay downloadable
        'opk': 'build/game/TFA.opk',          # committed in the repo, with the launchers
        'build_files': [],
        'models': 'CM, XP, LA (XP 32K), LZ and LZ64',
        'psion_note': [
            'Which pack: a blank 8K Datapak is enough on every model (8,003 bytes are used on a CM,',
            'XP or LA, whose loader leaves its file list on the pack). If a load stops partway, blank',
            'the pack before you try again.',
        ],
    },
    'bignum': {
        'run': 'BIGNUM',
        'title': 'BigNum',
        'folder': 'BigNum',
        'version': '0.9.12',
        'date': (2026, 12, 20),        # 0.9.5 to 0.9.10 (25-27 Nov) stay downloadable; 0.9.11 was never published
        'opk': 'build/game/BIGNUM.opk',       # committed in the repo, with the listings
        'build_files': [],
        'models': 'CM (reduced), XP, LA (XP 32K), LZ and LZ64',
    },
    'minelz': {
        'run': 'MINELZ',
        'title': 'MineLZ',
        'folder': 'MineLZ',
        'version': '1.0',
        'date': (2026, 12, 16),       # 0.9.2 (26 Nov) stays downloadable
        'opk': 'MINELZ-small.opk',            # the 16K pack, translated only; MINELZ.opk (32K, with source) is in the zip
        'build_cmd': 'python build.py',
        'build_files': [],
        'models': 'LZ and LZ64',
    },
    'cruncher': {
        'run': 'PSICRN',
        'title': 'Psion Cruncher',
        'folder': 'Cruncher',
        'version': '0.9',
        'date': (2026, 12, 15),
        'opk': 'build/game/PSICRN.opk',
        'build_files': ['build/game/PSICRN.opk', 'build/game/PSICRN.opl', 'build/game/budget.txt'],
        'models': 'CM (no swap mode), XP, LA (XP 32K), LZ and LZ64',
    },
    'quick-sums': {
        'run': 'QSUMS',
        'title': 'Quick Sums (QSUMS)',
        'folder': 'QSUMS',
        'version': '0.9.6',
        'date': (2026, 12, 16),
        'opk': 'dist/QSUMS.opk',              # committed in the repo
        'build_files': [],
        'skip': ('old/',),                    # the unused first draft
        'models': 'CM, XP, LA (XP 32K), LZ and LZ64',
        'dated_opk': True,
        'source_note': [
            'New in 0.9.6',
            '  "You beat" has a curve of its own from 38 sums up, 99.9 - EXP(23.5 - total / 1.6). It gives',
            '  the website\'s figures for 38 to 41 to one decimal place, and 99.9% from 43. Below 38 it is',
            '  100 / (1 + EXP((17.9 - total) / 4.4)), as in 0.9.5, which replaced a table of 12 points:',
            '  they did not justify the table\'s precision, and a formula is smaller and easier to change.',
            '  The pack is 7,839 bytes of 8,192 (0.9.4: 7,955), so the program and the list of files that',
            '  RPLOADCM puts on the pack (293 bytes) fit a blank 8K Datapak together, at 8,132 bytes.',
        ],
        'psion_note': [
            # (the 0.9.6 zips, made before this changed, still say 16K for a CM, XP or LA)
            'Which pack: a blank 8K Datapak is enough on every model. If a load stops partway, blank',
            'the pack before you try again.',
            'On a CM, take the Comms Link off and press ON/CLEAR at the main menu before playing:',
            'its software leaves too little memory for the Chain games.',
        ],
    },
    'psiss': {
        'run': 'PSISS',
        'title': 'PSISS',
        'folder': 'PSISS',
        'version': '0.13.1',
        'date': (2026, 12, 20),        # 0.12.0 (16 Dec) and 0.13.0 (17 Dec) stay downloadable
        'opk': 'dist/PSISS.opk',              # committed in the repo
        'build_files': [],
        # the source and what builds it; the tests, their results and the reports stay in the repo
        'skip': ('tests/', 'docs/', 'ref/psiss_reference_v2.zip', 'ref/psiss_reference_v2/README.txt',
                 'ref/psiss_reference_v2/check_passes.py',
                 'ref/psiss_reference_v2/expected.txt', 'ref/psiss_reference_v2/sgp4_check.txt',
                 'tools/mkreport.js', 'tools/opcount.py', 'tools/skydata.py'),
        'holds': 'source, tools, and the script for the PC',
        'left_out': "the program's own tests, their results and the reports, which README.md mentions",
        'models': 'CM, XP, LA (XP 32K), LZ and LZ64',
        'dated_opk': '9 to 16',
        'psion_extra': {'pc/psiss_send.py': 'pc/psiss_send.py'},
        'psion_note': [
            'Which pack: a blank 16K Datapak is enough on every model. If a load stops partway, blank',
            'the pack before you try again.',
            'On a CM, take the Comms Link off and press ON/CLEAR at the main menu before running PSISS:',
            'its software leaves too little memory.',
            '',
            'The orbit: PSISS needs the station\'s newest orbit, nine numbers. On the PC, with Python 3:',
            '  python pc/psiss_send.py --print      shows the nine numbers, to type in (Elements, Type)',
            '  python pc/psiss_send.py              sends them over the Comms Link (Elements, Link); it',
            '                                       needs pyserial: pip install pyserial. Stop Psi2Win first.',
            'On a CM run PSGET from the same pack instead of Elements, Link, then take the Comms Link',
            'off and start PSISS.',
        ],
    },
    'starun': {
        'run': 'STARUN',
        'title': 'STARUN',
        'folder': 'STARUN',
        'version': '0.10.0',
        'date': (2026, 12, 21),        # 0.9.1 (19 Dec) and 0.9.2 (20 Dec) stay downloadable
        'opk': 'dist/STARUN.opk',             # committed in the repo
        'build_cmd': 'python tools/build.py --psion',
        'build_files': [],
        'skip': ('docs/spec.docx', 'docs/spec.txt', 'docs/board-layouts.pdf', 'docs/starun_reference_v2.zip'),
        'left_out': 'the specification and its board layouts and reference package (docs/), which README.md mentions',
        'models': 'LZ and LZ64',
        'psion_note': [
            'Which pack: B: or C:, a Datapak or Rampak of 16K or more. In A: the files would take',
            'about 16,000 bytes of the memory STARUN needs to run (4,672 bytes free).',
        ],
    },
}

MIT = """MIT License

Copyright (c) 2026 Daniel Brockwell

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


# C:\Users\<name>, C:/Users/<name>, JSON's C:\\Users\\<name>, Git Bash's /c/Users/<name>
HOME_RE = re.compile(rb'(?i)\b[a-z]:(\\{1,4}|/)users\1[^\\/\s"\']+|/[a-z]/users/[^\\/\s"\']+')
SCRUB_NOTE = ('Home-folder paths in logs, reports and build records are shortened to ~; '
              'the files are otherwise as committed.')


def scrub(data):
    """data with home-folder paths shortened to ~, and how many there were."""
    return HOME_RE.subn(b'~', data)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def git(path, *args):
    return subprocess.run(['git', '-C', path] + list(args), check=True, capture_output=True).stdout


def committed(path):
    """Every file committed at HEAD in the repo at path, as {name: bytes}, and the commit id."""
    dirty = git(path, 'status', '--porcelain').decode().strip()
    if dirty:
        if not ALLOW_DIRTY:
            sys.exit('STOP: %s has uncommitted changes; commit them first so the zip matches a commit '
                     '(or --allow-dirty: the zip is built from HEAD either way).' % path)
        print('note: %s has uncommitted changes, left out (the zip is HEAD): %s' % (path, ' '.join(dirty.split())))
    commit = git(path, 'rev-parse', 'HEAD').decode().strip()
    files = {}
    with tarfile.open(fileobj=io.BytesIO(git(path, 'archive', '--format=tar', 'HEAD'))) as tf:
        for m in tf.getmembers():
            if m.isfile():
                files[m.name] = tf.extractfile(m).read()
    return files, commit


def source_files(rel):
    """[(path in the zip, bytes)] sorted, and {'program': commit, 'tools': commit}.

    The zip is a small copy of the PsionII folder, because the build reaches outside the program:
    Programs/<folder>/ holds the program's repo at HEAD (its .gitignore leaves out build/, ext/
    and caches) plus the build outputs named in build_files; Tools/ holds the shared Tools repo
    at HEAD, which tools/pack.py imports (the OPL translator and pack writer) and which makes
    psion/ for RPBOOT.
    """
    root = os.path.join(PROGRAMS, rel['folder'])
    prog, c1 = committed(root)
    tools, c2 = committed(TOOLS)
    files = {'Programs/%s/%s' % (rel['folder'], k): v for k, v in prog.items()
             if not k.startswith(tuple(rel.get('skip', ())))}
    files.update({'Tools/' + k: v for k, v in tools.items() if not k.startswith(TOOLS_SKIP)})
    for p in rel['build_files']:
        with open(os.path.join(root, p), 'rb') as fh:
            files['Programs/%s/%s' % (rel['folder'], p)] = fh.read()
    count = 0
    for k in files:
        files[k], n = scrub(files[k])
        count += n
    return sorted(files.items()), {'program': c1, 'tools': c2, 'scrubbed': count}


def release_txt(rel, opk_name, opk_bytes, files, commits):
    d = 'Programs/%s' % rel['folder']
    lines = [
        '%s %s for the Psion Organiser II (%s)' % (rel['title'], rel['version'], rel['models']),
        'Released %04d-%02d-%02d. MIT licence: see LICENSE.' % rel['date'],
        '',
        'What is here',
        '  %s/   the program: %s' % (d, rel.get('holds', 'source, data, docs, tests, tools')),
        "           (commit %s of its repo)" % commits['program'],
        '  Tools/   the shared Psion tools the build uses: OPL translator, pack writer,',
        "           RPBOOT and RPLOAD (commit %s of the Tools repo)" % commits['tools'],
        '',
        'The build',
        '  %s/%s  (%s bytes; the same file as the download %s)' % (d, rel['opk'], format(len(opk_bytes), ','), opk_name),
        '  SHA-256 %s' % sha256(opk_bytes),
        '  %s/%s/ holds the same program as files for loading onto a pack with RPBOOT.' % (d, rel.get('psion_dir', 'psion')),
        '',
        'Building it again (Python 3)',
        '  cd %s' % d,
        '  %-26s writes %s' % (rel.get('build_cmd', 'python tools/build.py'), rel['opk']),
        '  See README.md there for the emulator, the keys and the tests.',
    ] + (['  The pack image carries the time it was made, in bytes %s: the rest is the same.'
          % (rel['dated_opk'] if isinstance(rel['dated_opk'], str) else '11 to 16')]
         if rel.get('dated_opk') else []) + [
        '',
        'Not in this zip',
        "  The tests run the Jape emulator's sources under Node and expect them in Emulator/",
        '  beside Programs/ and Tools/, with Organiser ROM images, which are not mine to give away.',
        '  Third-party downloads used while making the data (ext/) and caches are left out,',
        "  as the program repo's .gitignore says.",
    ] + (['  Also left out: %s' % rel.get('left_out', ', '.join(rel['skip']))] if rel.get('skip') else []) + [
        '',
    ] + ([*rel['source_note'], ''] if rel.get('source_note') else []) + ([SCRUB_NOTE, ''] if commits.get('scrubbed') else []) + [
        '%d files.' % (len(files) + 2),
        '',
    ]
    return chr(10).join(lines)


def psion_readme(rel, names):
    run = rel['run']
    lines = [
        '%s %s for the Psion Organiser II (%s)' % (rel['title'], rel['version'], rel['models']),
        'MIT licence: see LICENSE.',
        '',
        "These are the program's files, ready for an Organiser: translated procedures (.OB3)",
        'and the loader that copies them onto a pack over a Comms Link.',
        '',
        'Loading them',
        '  1. Unzip this folder on the PC.',
        '  2. In Psi2Win, set Folder to this folder and click Start!.',
        '  3. If RPBOOT is not on the Organiser yet: COMMS > RECEIVE > PROCEDURE, type RPBOOT,',
        '     EXE. Then PROG > EDIT RPBOOT, MODE > TRAN.',
        '  4. PROG > RUN RPBOOT. Choose the pack to copy the program to (B: or C: is best) and',
        '     wait until it says NOW RUN B:%s (or whichever pack you chose).' % run,
        '  5. PROG > RUN %s on that pack.' % run,
        '  RPBOOT uses RPLOAD on an LZ or LZ64 and RPLOADCM on a CM, XP or LA. Delete A:RPLOAD',
        '  afterwards to free its memory.',
    ] + (['', *rel['psion_note']] if rel.get('psion_note') else []) + [
        '',
        'Files',
    ]
    lines += ['  ' + n for n in names]
    lines += ['', 'More: https://danielbrockwell.uk/psion/getting-started/', '']
    return chr(10).join(lines)


def zip_bytes_of(top, stamp, entries):
    """A zip of (name, bytes) entries under top/, reproducibly: given order, one fixed date."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as zf:
        for name, data in entries:
            info = zipfile.ZipInfo(top + name, date_time=stamp)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, data, compresslevel=9)
    return buf.getvalue()


def pack_code(opk):
    """{name: (object code, bytes of OPL source)} for the procedures in a pack image."""
    d, p, name, out = opk[6:], 10, None, {}
    word = lambda b, i: b[i] << 8 | b[i + 1]
    while p + 1 < len(d) and d[p] != 0xFF:
        if d[p] == 2 and d[p + 1] & 0x7F == 0:
            n = word(d, p + 2)
            if name:
                out[name] = split_code(d[p + 4:p + 4 + n])
            name, p = None, p + 4 + n
        else:
            name = d[p + 2:p + 10].decode('latin-1').strip() if d[p + 1] == 0x83 else None
            p += 2 + d[p]
    return out


def split_code(block):
    n = block[0] << 8 | block[1]
    rest = block[2 + n:]
    return block[2:2 + n], (rest[0] << 8 | rest[1]) if len(rest) >= 2 else 0


def check_same(what, opk, pfiles):
    """The pack image and the Organiser files must hold the same program, and no OPL source."""
    key = lambda s: re.sub('[%$_]', '?', s.upper())      # the PC's file names have _ for % (and $ as it is)
    pack = {key(k): v for k, v in pack_code(opk).items()}
    loose = {key(os.path.basename(k)[:-4]): split_code(v[6:]) for k, v in pfiles
             if k.lower().endswith('.ob3') and not k.upper().startswith('RPLOAD')}
    bad = sorted(k for k in set(pack) | set(loose) if pack.get(k, (0,))[0] != loose.get(k, (1,))[0])
    if bad:
        sys.exit('STOP: %s: the Organiser files are not the same build as the pack image (%s). Make them '
                 'again (--psion) and commit them.' % (what, ', '.join(bad)))
    src = sorted(k for d in (pack, loose) for k, v in d.items() if v[1])
    if src:
        sys.exit('STOP: %s: OPL source is still inside %s; the source zip is the place for it.' % (what, ', '.join(src)))


def make(slug, rel, list_only=False):
    root = os.path.join(PROGRAMS, rel['folder'])
    v = rel['version']
    opk_name = '%s-%s.opk' % (slug, v)
    zip_name = '%s-%s-source.zip' % (slug, v)
    with open(os.path.join(root, rel['opk']), 'rb') as fh:
        opk_bytes = fh.read()
    files, commits = source_files(rel)
    if list_only:
        total = sum(len(d) for _, d in files)
        print('== %s: commit %s, %d files, %s bytes before compression'
              % (zip_name, commits['program'][:10], len(files), format(total, ',')))
        for p, d in files:
            print('   %9s  %s' % (format(len(d), ','), p))
        return

    # the zip, in memory, reproducibly: sorted entries, one fixed date
    buf = io.BytesIO()
    stamp = rel['date'] + (0, 0, 0)
    top = '%s-%s/' % (slug, v)

    def add(name, data):
        info = zipfile.ZipInfo(top + name, date_time=stamp)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        zf.writestr(info, data, compresslevel=9)

    with zipfile.ZipFile(buf, 'w') as zf:
        add('LICENSE', MIT.encode('utf-8'))
        add('RELEASE.txt', release_txt(rel, opk_name, opk_bytes, files, commits).encode('utf-8'))
        for p, d in files:
            add(p, d)
    zip_bytes = buf.getvalue()

    # the psion/ folder (or psion_dir) as committed: what an Organiser needs, loaded with RPBOOT
    pdir = rel.get('psion_dir', 'psion') + '/'
    prog, _ = committed(root)
    skip = rel.get('psion_skip', set())
    pfiles = sorted((k[len(pdir):], v) for k, v in prog.items()
                    if k.startswith(pdir) and k.count('/') == 1 and k not in skip)
    if not pfiles:
        sys.exit('STOP: %s has no committed %s folder' % (rel['folder'], pdir))
    check_same('%s %s' % (slug, v), opk_bytes, pfiles)
    # files for the PC that go beside them: {path in the zip: path in the repo}
    pfiles += sorted((k, prog[p]) for k, p in rel.get('psion_extra', {}).items())
    psion_name = '%s-%s-psion.zip' % (slug, v)
    psion_bytes = zip_bytes_of('%s-%s-psion/' % (slug, v), stamp, [
        ('README.txt', psion_readme(rel, [n for n, _ in pfiles]).encode('utf-8')),
        ('LICENSE', MIT.encode('utf-8'))] + pfiles)

    outdir = os.path.join(OUT, slug)
    os.makedirs(outdir, exist_ok=True)
    for name, data in ((psion_name, psion_bytes), (opk_name, opk_bytes), (zip_name, zip_bytes)):
        path = os.path.join(outdir, name)
        if os.path.exists(path):
            with open(path, 'rb') as fh:
                old = fh.read()
            if old == data:
                print('same     %s' % name)
                continue
            sys.exit('STOP: %s is already released with different bytes. Release files are never '
                     'overwritten: give the new build a new version.' % path)
        with open(path, 'wb') as fh:
            fh.write(data)
        print('wrote    %s  %s bytes  sha256 %s' % (name, format(len(data), ','), sha256(data)))


def rescrub(path):
    """Shorten home-folder paths in a source zip already released, in place: same entries in the
    same order, same dates and compression; RELEASE.txt gets SCRUB_NOTE before its last line."""
    with open(path, 'rb') as fh:
        old = fh.read()
    out = io.BytesIO()
    count = 0
    with zipfile.ZipFile(io.BytesIO(old)) as zin, zipfile.ZipFile(out, 'w') as zout:
        infos = zin.infolist()
        for info in infos:
            data, n = scrub(zin.read(info))
            count += n
            info.compress_type = zipfile.ZIP_DEFLATED
        for info in infos:
            data, _ = scrub(zin.read(info))
            if info.filename.endswith('/RELEASE.txt') and count and SCRUB_NOTE.encode() not in data:
                head, last = data.rstrip(b'\n').rsplit(b'\n', 1)
                data = head + b'\n' + SCRUB_NOTE.encode() + b'\n\n' + last + b'\n'
            new = zipfile.ZipInfo(info.filename, date_time=info.date_time)
            new.compress_type = zipfile.ZIP_DEFLATED
            new.external_attr = info.external_attr
            zout.writestr(new, data, compresslevel=9)
    if not count:
        print('clean    %s' % os.path.basename(path))
        return
    data = out.getvalue()
    with open(path, 'wb') as fh:
        fh.write(data)
    print('rescrub  %s  %d paths  %s bytes  sha256 %s' % (os.path.basename(path), count,
                                                       format(len(data), ','), sha256(data)))


def drop_tools_skip(path):
    """Take the TOOLS_SKIP folders out of a source zip already released, in place: the other
    entries keep their order, dates and contents."""
    with open(path, 'rb') as fh:
        old = fh.read()
    out = io.BytesIO()
    gone = 0
    with zipfile.ZipFile(io.BytesIO(old)) as zin, zipfile.ZipFile(out, 'w') as zout:
        for info in zin.infolist():
            rest = info.filename.split('/', 1)[1] if '/' in info.filename else ''
            if rest.startswith(tuple('Tools/' + d for d in TOOLS_SKIP)):
                gone += 1
                continue
            new = zipfile.ZipInfo(info.filename, date_time=info.date_time)
            new.compress_type = zipfile.ZIP_DEFLATED
            new.external_attr = info.external_attr
            zout.writestr(new, zin.read(info), compresslevel=9)
    if not gone:
        print('clean    %s' % os.path.basename(path))
        return
    data = out.getvalue()
    with open(path, 'wb') as fh:
        fh.write(data)
    print('dropped  %s  %d files  %s bytes  sha256 %s' % (os.path.basename(path), gone,
                                                       format(len(data), ','), sha256(data)))


# --new-rpload: the loader files a released zip takes from Tools at HEAD. The translator and pack
# builder have not changed since Tools' first commit, so the program and its pack are untouched.
RPLOAD_TOOLS = ('RPLOAD.opl', 'mkrpdata.py', 'README.md', 'tests/rpload/', 'tests/rpspeed/')
RPLOAD_GONE = ('rpload.asm', 'rpdec.asm')
RPLOAD_OB3 = 'tests/rpload/build/ok/RPLOAD.OB3'


def rpload_note():
    head = git(TOOLS, 'rev-parse', '--short', 'HEAD').decode().strip()
    return ('Updated %s: RPLOAD, the loader for the LZ and LZ64, is the newer one from the Tools repo '
            '(commit %s): smaller (1.9K instead of 2.5K), about 2.4K less memory while it runs, and a '
            'better time estimate. The program itself is unchanged.' % ('20 Dec 2026', head))


def wrap(text, width=96):
    out, line = [], ''
    for w in text.split():
        if line and len(line) + 1 + len(w) > width:
            out.append(line)
            line = w
        else:
            line = (line + ' ' + w).strip()
    return out + [line]


def new_rpload(path):
    """Put Tools' current RPLOAD into a released zip, in place: RPLOAD.OB3 wherever it is, and in
    a source zip the loader's sources and tests under Tools/ (rpload.asm and rpdec.asm go); a note
    goes into RELEASE.txt or README.txt. Other entries keep their order, dates and contents."""
    if git(TOOLS, 'status', '--porcelain', '--untracked-files=no').strip():
        sys.exit('STOP: Tools has uncommitted changes')
    ob3 = subprocess.run(['git', '-C', TOOLS, 'show', 'HEAD:' + RPLOAD_OB3], capture_output=True, check=True).stdout
    tools = {}
    for f in git(TOOLS, 'ls-tree', '-r', '--name-only', 'HEAD').decode().split('\n'):
        if f and f.startswith(RPLOAD_TOOLS) and not f.startswith(tuple(TOOLS_SKIP)):
            tools[f] = scrub(subprocess.run(['git', '-C', TOOLS, 'show', 'HEAD:' + f], capture_output=True, check=True).stdout)[0]
    with open(path, 'rb') as fh:
        old = fh.read()
    note = rpload_note()
    entries, changed = [], 0
    with zipfile.ZipFile(io.BytesIO(old)) as zin:
        infos = zin.infolist()
        top = infos[0].filename.split('/', 1)[0] + '/'
        stamp = infos[0].date_time
        source = any(i.filename == top + 'Tools/RPLOAD.opl' for i in infos)
        if any(note.split(':')[0] in zin.read(i).decode('latin-1') for i in infos
               if i.filename.endswith(('/RELEASE.txt', '/README.txt')) and i.filename.count('/') == 1):
            print('done     %s' % os.path.basename(path))
            return
        names = [i.filename for i in infos]
        files_before = sum(1 for n in names if not n.endswith('/'))
        for info in infos:
            name, data = info.filename, zin.read(info)
            rest = name[len(top):]
            if source and rest.startswith('Tools/'):
                t = rest[len('Tools/'):]
                if t in RPLOAD_GONE or (t.startswith(RPLOAD_TOOLS) and t not in tools):
                    changed += 1
                    continue
                if t in tools:
                    changed += data != tools[t]
                    data = tools.pop(t)
            elif name.endswith('/RPLOAD.OB3'):
                changed += data != ob3
                data = ob3
            entries.append([name, data, info.date_time, info.external_attr])
        if source and tools:
            # new Tools files go into the Tools block, which is in name order
            ti = [i for i, e in enumerate(entries) if e[0].startswith(top + 'Tools/')]
            block = entries[ti[0]:ti[-1] + 1] + [[top + 'Tools/' + t, d, stamp, 0o644 << 16] for t, d in tools.items()]
            block.sort(key=lambda e: e[0])
            entries[ti[0]:ti[-1] + 1] = block
            changed += len(tools)
        files_after = sum(1 for e in entries if not e[0].endswith('/'))
        for e in entries:
            if e[0] in (top + 'RELEASE.txt', top + 'README.txt'):
                text = e[1].decode('utf-8')
                text = re.sub(r'\b(\d+) files\.\s*$', lambda m: '%d files.\n' % (int(m.group(1)) + files_after - files_before), text)
                head, last = text.rstrip('\n').rsplit('\n', 1)
                e[1] = (head + '\n' + '\n'.join(wrap(note)) + '\n\n' + last + '\n').encode('utf-8')
    if not changed:
        print('same     %s' % os.path.basename(path))
        return
    out = io.BytesIO()
    with zipfile.ZipFile(out, 'w') as zout:
        for name, data, dt, attr in entries:
            new = zipfile.ZipInfo(name, date_time=dt)
            new.compress_type = zipfile.ZIP_DEFLATED
            new.external_attr = attr
            zout.writestr(new, data, compresslevel=9)
    data = out.getvalue()
    with open(path, 'wb') as fh:
        fh.write(data)
    print('rpload   %s  %d entries changed  %s bytes  sha256 %s' % (os.path.basename(path), changed,
                                                                 format(len(data), ','), sha256(data)))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('slugs', nargs='*', help='programs to package (default: all)')
    ap.add_argument('--list', action='store_true', help='list each zip\'s contents and write nothing')
    ap.add_argument('--allow-dirty', action='store_true', help='package HEAD even if the repo has uncommitted changes')
    ap.add_argument('--rescrub', nargs='+', metavar='ZIP', help='shorten home-folder paths in released source zips, in place')
    ap.add_argument('--drop-skipped', nargs='+', metavar='ZIP', help='take Tools/farm (TOOLS_SKIP) out of released source zips, in place')
    ap.add_argument('--new-rpload', nargs='+', metavar='ZIP', help="put Tools' current RPLOAD into released zips, in place")
    a = ap.parse_args()
    if a.new_rpload:
        for p in a.new_rpload:
            new_rpload(p)
        return
    if a.drop_skipped:
        for p in a.drop_skipped:
            drop_tools_skip(p)
        return
    if a.rescrub:
        for p in a.rescrub:
            rescrub(p)
        return
    global ALLOW_DIRTY
    ALLOW_DIRTY = a.allow_dirty
    for slug in a.slugs or sorted(RELEASES):
        if slug not in RELEASES:
            sys.exit('unknown program %r (have: %s)' % (slug, ', '.join(sorted(RELEASES))))
        make(slug, RELEASES[slug], a.list)


if __name__ == '__main__':
    main()
