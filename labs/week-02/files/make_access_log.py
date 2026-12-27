"""Writes Friday evening's visitor log: always the same 2,000 lines, so every group gets the same answers."""
import random
import sys

random.seed(429)
AREAS = ["E-11", "F-10", "F-7", "G-9", "G-11", "I-8", "DHA-2", "Bahria"]
PATHS = ["/menu", "/menu", "/menu", "/order", "/order", "/track"]
with open(sys.argv[1], "w") as file:
    second = 18 * 3600
    for _ in range(2000):
        second += random.choice([2, 3, 3, 4, 4, 5, 6])
        broken = second >= 20 * 3600 + 2 * 60
        # first the app itself fails (500); once it has stopped, the web server in front of it answers 502
        code = (500 if second < 20 * 3600 + 2 * 60 + 10 else 502) if broken else random.choice([200] * 40 + [404])
        file.write(f"{second // 3600:02d}:{second // 60 % 60:02d}:{second % 60:02d} {random.choice(AREAS)} {random.choice(PATHS)} {code}\n")
