# Draft notes — morning-lie-dec27
# Task: one single sentence, at most 240 characters, the small lie
# told every morning to get through the day; no explanation allowed.
# Judge brief rewards a line a stranger recognizes from their own
# life, specific remembered detail and a human voice over slogans.
# Rejected: "Today I will be productive" — a poster, not a morning.
# Rejected: "Just five more minutes and I will feel rested" — true
# for everyone, so it belongs to no one; too smooth to be remembered.
# Rejected: the early-bedtime promise — that lie is told at night
# as much as in the morning, so it misses the brief's first hour.
# Kept: the nine-minute snooze, because that odd number is real;
# nobody invents nine, every phone alarm quietly imposes it.
# Kept: scrolling in the dark, the modern half-awake ritual that
# lets us feel started without ever actually standing up.
# Voice: "I mumble" puts the reader in bed, not at a desk; the
# closing "like that counts as waking up" is the self-deception
# named plainly, with a shrug instead of a moral at the end.
# Gate check: UTF-8, one sentence, well under 240 characters,
# not only whitespace; output path honors MAKEFUN_OUTPUT_DIR.
import os

ENTRY = (
    "I'll get up when this alarm goes off again, I mumble, "
    "hitting snooze for nine more minutes and scrolling my "
    "phone in the dark like that counts as waking up."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
