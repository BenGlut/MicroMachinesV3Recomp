#!/usr/bin/env python3
"""Exclude upstream runtime test data from reproducible player setup kits."""
import hashlib
from pathlib import Path
import subprocess
import sys
import zipfile

TEST_ROOTS = ('psxrecomp/runtime/tests/', 'psxrecomp/recompiler/tests/',
              'psxrecomp/tools/tests/', 'psxrecomp/tests/')
CARD_SUFFIXES = ('.mcd', '.mcr', '.psxstate')


def forbidden(name):
    return name.startswith(TEST_ROOTS) or name.lower().endswith(CARD_SUFFIXES)


def inventory(path):
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)):
            raise RuntimeError('Duplicate setup member names')
        bad = archive.testzip()
        if bad:
            raise RuntimeError('Damaged setup member: ' + bad)
        return {entry.filename: hashlib.sha256(archive.read(entry)).hexdigest()
                for entry in archive.infolist() if not entry.is_dir()}


def clean(path):
    before = inventory(path)
    remove = [name for name in before if forbidden(name)]
    if remove:
        patterns = [root + '*' for root in TEST_ROOTS if any(n.startswith(root) for n in remove)]
        patterns += [n for n in remove if not n.startswith(TEST_ROOTS)]
        subprocess.run(['zip', '-q', '-d', str(path)] + patterns, check=True)
    after = inventory(path)
    with zipfile.ZipFile(path) as archive:
        remaining = archive.namelist()
    if any(forbidden(name) for name in remaining):
        raise RuntimeError('Runtime test data or memory cards remain in setup kit')
    expected = {name: digest for name, digest in before.items() if not forbidden(name)}
    if after != expected:
        raise RuntimeError('Setup production files changed while removing test data')
    print('Setup payload verified: {} test/data files removed; {} production files unchanged'.format(len(remove), len(after)))


if __name__ == '__main__':
    clean(Path(sys.argv[1]))
