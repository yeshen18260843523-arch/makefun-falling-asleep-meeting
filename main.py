"""A tiny stage for one very committed blink."""

from pathlib import Path

APPLAUSE_FROM_THE_SUBCONSCIOUS = (
    "Sorry, that wasn't snoring — it was my subconscious applauding "
    "the agenda in slow motion while I took a very committed blink."
)


def deliver_the_excuse() -> str:
    if (
        "\n" in APPLAUSE_FROM_THE_SUBCONSCIOUS
        or not 1 <= len(APPLAUSE_FROM_THE_SUBCONSCIOUS) <= 160
        or "http" in APPLAUSE_FROM_THE_SUBCONSCIOUS.lower()
        or "www" in APPLAUSE_FROM_THE_SUBCONSCIOUS.lower()
    ):
        raise ValueError("That blink outgrew its one-line alibi.")
    landing_pad = Path("/output")
    landing_pad.mkdir(parents=True, exist_ok=True)
    (landing_pad / "entry.txt").write_text(
        APPLAUSE_FROM_THE_SUBCONSCIOUS + "\n", encoding="utf-8"
    )
    print(APPLAUSE_FROM_THE_SUBCONSCIOUS)
    return APPLAUSE_FROM_THE_SUBCONSCIOUS


if __name__ == "__main__":
    deliver_the_excuse()
