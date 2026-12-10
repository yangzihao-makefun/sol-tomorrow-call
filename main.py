import os

# SOL tomorrow: spot is near $62 after a sharp bounce off $59.
# BTC reclaiming $50k pulls beta money back into large caps.
# The $63.30 intraday high is the shelf late shorts defend.
# Call: a squeeze through that shelf, closing at $65.40.
# Revised: same level, sharper catalyst wording.
LINE = (
    "SOL closes tomorrow at $65.40: breaking the $63.30 shelf traps "
    "late shorts, and spot buyers chasing BTC's $50k reclaim squeeze "
    "it through the week-old supply overhead."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
