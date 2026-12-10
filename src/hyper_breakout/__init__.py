from .main import main

# Badgeware launches apps by importing this file, but its launch process
# means `__name__ == "/system/apps/hyper_breakout"` in this file, so the
# usual `if __name__ == "__main__"` doesn't work.  I don't like relying
# on the weird `__name__` like this, it feels like a MicroPython bug that
# might get fixed and break us, but idk a better way to inhibit re-entry.
if __name__ != "hyper_breakout":
    main()
