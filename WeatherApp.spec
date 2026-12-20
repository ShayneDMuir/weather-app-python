# -*- mode: python ; coding: utf-8 -*-
# PyInstaller build spec for WeatherApp.exe (one-file, no console window).
# Used both locally (`pyinstaller WeatherApp.spec`) and by the release
# workflow in .github/workflows/release.yml.
import os
import sys

# Explicitly bundle the Python DLL (e.g. python314.dll). Without this some
# builds failed on users' machines with a "missing DLL" error.
py_dll = os.path.join(
    sys.base_prefix,
    f"python{sys.version_info.major}{sys.version_info.minor}.dll",
)
binaries = [(py_dll, ".")] if os.path.exists(py_dll) else []

a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=binaries,
    datas=[("animated", "animated")],
    hiddenimports=["ssl", "_ssl"],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="WeatherApp",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    runtime_tmpdir=None,
    console=False,
)
