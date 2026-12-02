"""Basic JSONL validation for DPO training — Phase 3."""


def validate_record(record: dict) -> list[str]:
    errors: list[str] = []
    for key in ("prompt", "chosen", "rejected"):
        if not record.get(key):
            errors.append(f"missing {key}")
    return errors