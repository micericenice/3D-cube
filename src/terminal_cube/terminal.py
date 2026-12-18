import msvcrt

def clear_screen():
    print("\033[2J\033[H", end="", flush=True)

def read_key():
    if msvcrt.kbhit():
        return msvcrt.getch().decode("utf-8", errors="ignore").lower()

    return None