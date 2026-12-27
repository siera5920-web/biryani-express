"""The busy evenings of Biryani Express, as orders per minute for every minute of the event.

These are made-up numbers for teaching. A normal evening is about 4 orders per minute.
"""
import math

NORMAL = 4.0


def bump(minute: float, peak_at: float, width: float, height: float) -> float:
    """A smooth hill: 0 far away, `height` at the peak."""
    return height * math.exp(-((minute - peak_at) ** 2) / (2 * width ** 2))


def normal_evening(m):   # 6 pm to 11 pm
    return 1.5 + bump(m, 150, 55, 2.5)


def iftar(m):            # sunset is at minute 90; almost everybody orders in the 40 minutes before it
    return 1.0 + bump(m, 62, 13, 15) * (1 if m < 90 else 0.15)


def eid_eve(m):          # 6 pm to midnight, a long and high plateau
    return 2.0 + 20 / (1 + math.exp(-(m - 95) / 14)) / (1 + math.exp((m - 320) / 18))


def match_final(m):      # innings break at minute 105, last over at minute 205
    return 3.0 + bump(m, 108, 6, 29) + bump(m, 208, 5, 17)


def result_day(m):       # results and the RESULT20 coupon both go live at minute 60
    return 1.5 if m < 60 else 1.5 + 19 * math.exp(-(m - 60) / 35)


def flash_sale(m):       # 500 plates for Rs 99, at minute 30 exactly
    return 4.0 if m < 30 else 4.0 + 120 * math.exp(-(m - 30) / 2.2)


EVENTS = {
    "normal": ("A normal evening", normal_evening, 300),
    "iftar": ("Iftar in Ramadan", iftar, 180),
    "eid-eve": ("The eve of Eid", eid_eve, 360),
    "match-final": ("Cricket final", match_final, 240),
    "result-day": ("Result Day treat", result_day, 240),
    "flash-sale": ("Rs 99 flash sale", flash_sale, 90),
}


def peak(name: str) -> tuple[float, int]:
    """Highest orders per minute of an event, and the minute it happens."""
    _, shape, length = EVENTS[name]
    return max((round(shape(m), 1), m) for m in range(length))


if __name__ == "__main__":
    print(f"{'event':<18}{'peak orders/min':>16}{'times normal':>14}{'orders in total':>17}")
    for key, (title, shape, length) in EVENTS.items():
        top, _ = peak(key)
        print(f"{title:<18}{top:>16.1f}{top / NORMAL:>14.1f}{sum(shape(m) for m in range(length)):>17.0f}")
