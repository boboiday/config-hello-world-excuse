"""Emit the agent's excuse: maximum rollback machinery, minimum greeting."""

from pathlib import Path

EXCUSE = (
    "I put greeting.legacy.enabled: false in a 400-line config with full "
    "rollback, so if hello world breaks we can blame the version nobody shipped."
)
DESTINATION = Path("/output/entry.txt")


def deliver() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    deliver()
