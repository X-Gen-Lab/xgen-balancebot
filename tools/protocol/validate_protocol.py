#!/usr/bin/env python3
"""Validate the BalanceBot-X protocol contract without third-party packages."""

from __future__ import annotations

import json
import sys
from pathlib import Path


REQUIRED_MESSAGE_KEYS = {
    "id",
    "name",
    "direction",
    "category",
    "safety_level",
    "description",
    "fields",
}

REQUIRED_FIELD_KEYS = {"name", "type", "description"}


def fail(message: str) -> None:
    print(f"protocol validation failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate(path: Path) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    directions = set(data.get("directions", []))
    safety_levels = set(data.get("safety_levels", []))
    messages = data.get("messages")

    if not isinstance(messages, list) or not messages:
        fail("messages must be a non-empty list")

    seen_ids: set[int] = set()
    seen_names: set[str] = set()

    for message in messages:
        missing = REQUIRED_MESSAGE_KEYS - set(message)
        if missing:
            fail(f"message {message.get('name', '<unknown>')} missing keys: {sorted(missing)}")

        message_id = message["id"]
        if not isinstance(message_id, int) or message_id <= 0:
            fail(f"message {message.get('name')} has invalid id {message_id!r}")
        if message_id in seen_ids:
            fail(f"duplicate message id {message_id}")
        seen_ids.add(message_id)

        name = message["name"]
        if not isinstance(name, str) or not name.replace("_", "").isalnum():
            fail(f"invalid message name {name!r}")
        if name in seen_names:
            fail(f"duplicate message name {name}")
        seen_names.add(name)

        if message["direction"] not in directions:
            fail(f"{name} has unknown direction {message['direction']!r}")
        if message["safety_level"] not in safety_levels:
            fail(f"{name} has unknown safety level {message['safety_level']!r}")

        fields = message["fields"]
        if not isinstance(fields, list):
            fail(f"{name} fields must be a list")

        field_names: set[str] = set()
        for field in fields:
            missing = REQUIRED_FIELD_KEYS - set(field)
            if missing:
                fail(f"{name} field missing keys: {sorted(missing)}")
            field_name = field["name"]
            if field_name in field_names:
                fail(f"{name} has duplicate field {field_name}")
            field_names.add(field_name)
            if field["type"] == "enum" and not field.get("values"):
                fail(f"{name}.{field_name} enum field must define values")

    print(f"validated {len(messages)} protocol messages from {path}")


def main() -> None:
    if len(sys.argv) != 2:
        fail("usage: validate_protocol.py <balancebot_messages.json>")
    validate(Path(sys.argv[1]))


if __name__ == "__main__":
    main()
