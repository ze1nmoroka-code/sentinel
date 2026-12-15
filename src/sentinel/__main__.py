import os
import sys
from pathlib import Path

from sentinel.cli import app


def setup_path(remove):
    import ctypes
    import winreg

    directory = str(Path(os.environ["LOCALAPPDATA"]) / "Programs" / "Sentinel")
    if Path(sys.executable).parent != Path(directory):
        raise SystemExit(2)
    with winreg.CreateKeyEx(
        winreg.HKEY_CURRENT_USER, "Environment", 0, winreg.KEY_READ | winreg.KEY_WRITE
    ) as key:
        try:
            value, kind = winreg.QueryValueEx(key, "Path")
        except FileNotFoundError:
            value, kind = "", winreg.REG_EXPAND_SZ
        if kind not in (winreg.REG_SZ, winreg.REG_EXPAND_SZ):
            raise SystemExit(2)
        entries = (
            [part for part in value.split(";") if part.casefold() != directory.casefold()] if value else []
        )
        if not remove:
            entries.insert(0, directory)
        winreg.SetValueEx(key, "Path", 0, kind, ";".join(entries))
    ctypes.windll.user32.SendMessageTimeoutW(0xFFFF, 0x1A, 0, "Environment", 2, 2000, None)


if (
    os.name == "nt"
    and getattr(sys, "frozen", False)
    and sys.argv[1:] in (["--install-path"], ["--remove-path"])
):
    setup_path(sys.argv[1] == "--remove-path")
else:
    app()
