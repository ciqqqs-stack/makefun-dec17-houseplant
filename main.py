"""Houseplant complaint one-liner entry.

Voice choice: dating the message like a log entry makes seven dry
days feel documented rather than vague. Naming the dust, drafting a
will, and recruiting the cactus as a judgmental witness escalate the
grievance in three beats, and the sign-off hands the owner a move
they can no longer pretend not to see. The assert below keeps the
complaint within its 160-character limit on every run.
"""

import os
from pathlib import Path

PLANT_COMPLAINT = (
    "Day 7, no water: I've named the dust, written a will, "
    "and the cactus won't stop judging you. Your move."
)
PLANT_CHARACTER_LIMIT = 160


def file_plant_complaint() -> Path:
    """Record the houseplant's complaint in the output directory."""
    assert len(PLANT_COMPLAINT) <= PLANT_CHARACTER_LIMIT, (
        f"plant complaint reaches {len(PLANT_COMPLAINT)} chars, "
        f"exceeding the {PLANT_CHARACTER_LIMIT}-char ceiling"
    )
    complaint_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    complaint_dir.mkdir(parents=True, exist_ok=True)
    complaint_file = complaint_dir / "entry.txt"
    complaint_file.write_text(PLANT_COMPLAINT, encoding="utf-8")
    return complaint_file


if __name__ == "__main__":
    file_plant_complaint()
