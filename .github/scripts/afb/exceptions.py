from __future__ import annotations


class AfbError(Exception):
    """Base error for awesome-for-beginners tooling."""


class ValidationFailed(AfbError):
    """Raised when data.json fails validation."""

    def __init__(self, messages: list[str]) -> None:
        self.messages = messages
        summary = f"{len(messages)} validation error(s)"
        super().__init__(summary)


class SchemaLoadError(AfbError):
    """Raised when schema/data.schema.json cannot be read or parsed."""
