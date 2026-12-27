# -*- mode: python ; coding: utf-8 -*-
# PyInstaller: builds lexer(.exe), the console menu. Run by ../empaquetar.py

import sys

a = Analysis(
    ['lexer.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['tkinter'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='lexer',
    debug=False,
    bootloader_ignore_signals=False,
    strip=sys.platform == 'linux',  # the Python of GitHub Actions has 25 MB of debugging symbols
    upx=False,
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    icon=['turing.ico'],
)
