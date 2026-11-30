# -*- mode: python ; coding: utf-8 -*-
# PyInstaller: builds parser.exe (graphical interface, no console). Run from src/:  pyinstaller parser.spec

a = Analysis(
    ['parser.py'],
    pathex=[],
    binaries=[],
    datas=[('Chomsky.ico', '.')],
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
