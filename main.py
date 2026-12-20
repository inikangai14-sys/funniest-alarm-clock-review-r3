import os

REVIEW = (
    "Return receipt: one snooze test triggered its 6:30 shriek; "
    "clerk refunded me and hired the glowing clock as store security."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 140 and not REVIEW.endswith("\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
