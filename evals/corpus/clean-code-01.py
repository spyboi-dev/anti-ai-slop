"""Order dispatcher: thin entrypoint, one handler per command."""


def cmd_list(argv):
    print("listing")
    return 0


def cmd_add(argv):
    if len(argv) <= 2:
        print("missing id")
        return 1
    if not argv[2].isdigit():
        print("bad id")
        return 1
    print("adding")
    return 0


def cmd_export(argv):
    fmt = argv[2] if len(argv) > 2 else "csv"
    handlers = {"csv": "csv", "json": "json", "xml": "xml"}
    if fmt not in handlers:
        print("unknown format")
        return 1
    print(handlers[fmt])
    return 0


COMMANDS = {"list": cmd_list, "add": cmd_add, "export": cmd_export}


def main(argv):
    mode = argv[1] if len(argv) > 1 else "list"
    handler = COMMANDS.get(mode)
    if handler is None:
        print("unknown mode")
        return 1
    return handler(argv)
