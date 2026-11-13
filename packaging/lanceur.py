"""Point d'entrée de ADRemedy.exe (PyInstaller) : voir adremedy/bureau.py."""
import sys

from adremedy.bureau import main

if __name__ == "__main__":
    sys.exit(main())
