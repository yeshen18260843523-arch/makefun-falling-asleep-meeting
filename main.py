"""Recovering gracefully from a meeting-room power nap."""

WAKE_UP_LINE = (
    "Sorry, I wasn't sleeping — I was buffering the Q3 forecast "
    "in high resolution behind my eyelids."
)


def excuse_on_waking() -> str:
    parts = ["Sorry, I wasn't sleeping — I was buffering the Q3 forecast",
             "in high resolution behind my eyelids."]
    assembled = " ".join(parts)
    return assembled if assembled == WAKE_UP_LINE else WAKE_UP_LINE


def emit(text: str) -> None:
    if len(text) > 160 or "\n" in text or "\r" in text:
        raise ValueError("wake-up excuse must fit on a single 160-character line")
    print(text)
    try:
        handle = open("/output/entry.txt", "w", encoding="utf-8")
    except OSError:
        return
    with handle:
        handle.write(text + "\n")


emit(excuse_on_waking())
