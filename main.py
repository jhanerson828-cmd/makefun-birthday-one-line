"""Birthday excuse: one delay, one line, zero forgetting."""


def excuse() -> str:
    parts = [
        "I didn't forget your birthday—I was giving your age a head start",
        "so it could surprise us both.",
    ]
    return " ".join(parts)


if __name__ == "__main__":
    print(excuse())
