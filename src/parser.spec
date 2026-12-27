# -*- mode: python ; coding: utf-8 -*-
# PyInstaller: builds parser(.exe), the graphical interface, without a console. Run by ../empaquetar.py

a = Analysis(
    ['parser.py'],
    pathex=[],
    binaries=[],
    datas=[('Chomsky.ico', '.'), ('Chomsky.png', '.')],
    hiddenimports=['interfaz'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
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
    name='parser',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    icon=['Chomsky.ico'],
)
