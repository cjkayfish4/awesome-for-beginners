from __future__ import annotations

from typing import Any, Callable

Migration = Callable[[dict[str, Any]], dict[str, Any]]

MIGRATIONS: dict[int, Migration] = {}


def register_migration(from_version: int) -> Callable[[Migration], Migration]:
    def decorator(func: Migration) -> Migration:
        MIGRATIONS[from_version] = func
        return func

    return decorator


@register_migration(1)
def migrate_v1_to_v2(data: dict[str, Any]) -> dict[str, Any]:
    """Example migration hook for future schema bumps."""
    migrated = dict(data)
    migrated["version"] = 2
    return migrated


def migrate_to_latest(data: dict[str, Any], target_version: int = 1) -> dict[str, Any]:
    current = int(data.get("version", 1))
    payload = dict(data)

    while current < target_version:
        migration = MIGRATIONS.get(current)
        if migration is None:
            raise ValueError(f"No migration defined from version {current}")
        payload = migration(payload)
        current = int(payload.get("version", current + 1))

    return payload
