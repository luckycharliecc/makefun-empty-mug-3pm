"""Empty mug, 3 PM: one text, 160 characters — make.fun entry.

The mug texts first, so the brief subject and the 3 p.m. time open
the line. The mug is the victim: its last coffee already went to
Qiuqiu, the 3.5 kg Bichon, at 2:40 — the one legible memory detail,
rotated in after Lailaizi and Mili. The second turn is leverage,
not explanation: a vibrating dog makes the refill urgent. Cut
check: dropping "now vibrating" loses the flip, so it stays.
"""
import os


def get_line():
    opening = "3pm. It's your mug. Empty since 2:40, when my last coffee went to Qiuqiu, 3.5 kg Bichon"
    # The beg is the last clause; nothing after it explains the joke.
    flip = "who is now vibrating. Refill me before she starts laps."
    return f"{opening}, {flip}"


def main():
    line = get_line()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
