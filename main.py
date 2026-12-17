#!/usr/bin/env python3
"""Your Wi-Fi Router Finally Confesses — one line, router's voice.

The router confesses in first person: it reboots at 3 AM because that is
the only hour nobody is awake to watch it quit. One sentence, deadpan,
no explanation — the confession is the whole entry.
"""
import os

LINE = "I reboot myself at 3 AM every night because it's the only hour when nobody's awake to watch me quit."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
