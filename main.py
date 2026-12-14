import os
line = "At 6 a.m. dream-me hit snooze and filed it in triplicate; real-me woke up still waiting for approval."; os.makedirs("/output", exist_ok=True); open("/output/entry.txt", "w", encoding="utf-8").write(line)
