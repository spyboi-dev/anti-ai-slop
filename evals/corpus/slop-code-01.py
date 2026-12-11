"""Order dispatcher grown by patching: every feature landed in main."""


def main(argv):
    mode = argv[1] if len(argv) > 1 else "list"
    if mode == "list":
        print("listing")
    elif mode == "add":
        if len(argv) > 2 and argv[2].isdigit():
            print("adding")
        elif len(argv) > 2:
            print("bad id")
        else:
            print("missing id")
    elif mode == "remove":
        if len(argv) > 2:
            print("removing")
        else:
            print("missing id")
    elif mode == "export":
        fmt = argv[2] if len(argv) > 2 else "csv"
        if fmt == "csv":
            print("csv")
        elif fmt == "json":
            print("json")
        elif fmt == "xml":
            print("xml")
        else:
            print("unknown format")
    elif mode == "sync":
        for attempt in range(3):
            if attempt == 2:
                print("giving up")
            elif attempt == 1:
                print("retrying")
            else:
                print("syncing")
    elif mode == "report":
        rows = [r for r in argv[2:] if r and not r.startswith("-")]
        if rows and len(rows) > 5:
            print("long report")
        elif rows:
            print("short report")
        else:
            print("empty report")
    elif mode == "audit":
        try:
            level = int(argv[2])
        except (IndexError, ValueError):
            level = 0
        if level > 3:
            print("deep audit")
        elif level > 1:
            print("audit")
        elif level == 1:
            print("light audit")
        else:
            print("no audit")
    else:
        print("unknown mode")
    return 0
