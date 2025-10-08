import sys, termios, tty

menu_items = ["Menu Item 1", "Menu Item 2", "Menu Item 3"]
selected_item = 0

def print_menu():
    sys.stdout.write("\033[H\033[J")  # 画面クリア
    for i, item in enumerate(menu_items):
        prefix = "> " if i == selected_item else "  "
        sys.stdout.write(f"{prefix}{item}\n")
    sys.stdout.flush()

def get_key():
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
        if ch == '\x1b':  # escape sequence
            ch += sys.stdin.read(2)
        return ch
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)

print_menu()
while True:
    key = get_key()
    if key == '\n':
        print(f"\nYou selected {menu_items[selected_item]}")
        break
    elif key == '\x1b[A':
        selected_item = (selected_item - 1) % len(menu_items)
    elif key == '\x1b[B':
        selected_item = (selected_item + 1) % len(menu_items)
    print_menu()
