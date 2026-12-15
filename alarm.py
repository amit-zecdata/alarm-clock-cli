import re
import sys
import time
from datetime import datetime, timedelta

if sys.platform == "win32":
    import winsound


def read_alarm_time():
    while True:
        value = input("Set alarm (HH:MM): ").strip()
        if re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", value):
            return value
        print("Invalid time. Enter HH:MM from 00:00 to 23:59.")


def next_alarm(value, now):
    hour, minute = map(int, value.split(":"))
    target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if target < now.replace(second=0, microsecond=0):
        target += timedelta(days=1)
    return target


def ring():
    print("ALARM! Press Enter to stop.", flush=True)
    if sys.platform != "win32":
        input("\a")
        return

    flags = winsound.SND_ALIAS | winsound.SND_ASYNC | winsound.SND_LOOP
    try:
        winsound.PlaySound("SystemExclamation", flags)
    except RuntimeError:
        input("\a")
        return
    try:
        input()
    finally:
        winsound.PlaySound(None, 0)


def main():
    value = read_alarm_time()
    target = next_alarm(value, datetime.now())
    print(f"Alarm set for {target:%Y-%m-%d %H:%M}. Press Ctrl+C to cancel.")
    while datetime.now() < target:
        time.sleep(0.5)
    ring()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAlarm cancelled.")
