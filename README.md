# CLI Alarm Clock

Set one local-time alarm per run. Requires Python 3.8 or newer and uses
only the standard library.

## Set, cancel, or stop an alarm

1. Open a terminal in the folder containing `alarm.py`.
2. Run `python alarm.py` (or `python3 alarm.py` on macOS or Linux).
3. Enter a 24-hour time such as `07:30` and press Enter. Keep the terminal
   open and the computer awake.
4. To remove a pending alarm, press **Ctrl+C**. To change the time, cancel
   the alarm and run the program again.
5. When the alarm rings, press **Enter** to stop it and exit.

The current minute rings immediately. An earlier time schedules the alarm
for tomorrow. Closing the program removes the alarm.

## Example

```text
$ python alarm.py
Set alarm (HH:MM): 7:30
Invalid time. Enter HH:MM from 00:00 to 23:59.
Set alarm (HH:MM): 07:30
Alarm set for 2026-12-16 07:30. Press Ctrl+C to cancel.
ALARM! Press Enter to stop.
```

## Sound

Windows repeats a system sound until you stop it. If playback fails, or
on macOS and Linux, the program sends one terminal bell. Some terminals
mute the bell or flash the screen instead. Check your sound settings by
setting an alarm for the current minute.
