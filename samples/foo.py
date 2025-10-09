import blessed

from pythonclibase import errmsg

t = blessed.Terminal()

flag_active = True

while flag_active:
    k = ""
    try:
        with t.cbreak():
            k = t.inkey()

    except KeyboardInterrupt as _e:
        msg = errmsg(_e)
        print(msg)
        break

    except Exception as _e:
        msg = errmsg(_e)
        print(msg)

    if not k:
        continue

    if k == "\x04":
        break

    print(f"{k!r}")
