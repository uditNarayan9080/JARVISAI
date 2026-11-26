import os
import sys
import winreg


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(BASE_DIR, "voice_ai.py")
PYTHONW = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
VALUE = os.path.join(os.path.dirname(sys.executable), "pythonw.exe") + ' "' + SCRIPT + '"'


def enable_startup():
    key = winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        r"Software\Microsoft\Windows\CurrentVersion\Run",
        0,
        winreg.KEY_SET_VALUE,
    )
    winreg.SetValueEx(key, "JARVIS_Voice_Assistant", 0, winreg.REG_SZ, VALUE)
    winreg.CloseKey(key)
    print("JARVIS will start automatically when Windows opens.")


def disable_startup():
    key = winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        r"Software\Microsoft\Windows\CurrentVersion\Run",
        0,
        winreg.KEY_SET_VALUE,
    )
    try:
        winreg.DeleteValue(key, "JARVIS_Voice_Assistant")
        print("Automatic startup disabled.")
    except FileNotFoundError:
        print("JARVIS was not registered for startup.")
    winreg.CloseKey(key)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1].lower() == "off":
        disable_startup()
    else:
        enable_startup()
