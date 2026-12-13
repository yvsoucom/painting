# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Validated registry for discoverable Layer 3 capability contracts."""
from __future__ import annotations

from typing import Any


class CapabilityRegistryError(ValueError):
    """Base error for invalid or unavailable Layer 3 capabilities."""


class CapabilityNotFoundError(CapabilityRegistryError):
    """No registered capability satisfies a requested output."""


class CapabilityCompatibilityError(CapabilityRegistryError):
    """A capability exists but cannot consume the supplied notation instance."""


class CapabilityRegistry:
    """In-memory registry with deterministic, contract-based capability selection."""

    REQUIRED_FIELDS = {
        "capability_id", "version", "input_notation", "input_versions",
        "output_media_type", "supported_primitives",
    }

    def __init__(self, interpreters: list[Any] | None = None):
        self._entries: dict[str, tuple[Any, dict[str, Any]]] = {}
        for interpreter in interpreters or []:
            self.register(interpreter)

    def register(self, interpreter: Any) -> dict[str, Any]:
        describe = getattr(interpreter, "describe_capability", None)
        execute = getattr(interpreter, "interpret", None)
        if not callable(describe) or not callable(execute):
            raise CapabilityRegistryError("interpreter must expose describe_capability() and interpret()")
        contract = describe()
        if not isinstance(contract, dict) or not self.REQUIRED_FIELDS.issubset(contract):
            raise CapabilityRegistryError("capability contract is missing required fields")
        if not isinstance(contract["capability_id"], str) or not contract["capability_id"].strip():
            raise CapabilityRegistryError("capability_id must be a non-empty string")
        if contract["capability_id"] in self._entries:
            raise CapabilityRegistryError(f"duplicate capability_id: {contract['capability_id']}")
        if not isinstance(contract["input_versions"], list) or not all(isinstance(v, str) for v in contract["input_versions"]):
            raise CapabilityRegistryError("input_versions must be an array of strings")
        if not isinstance(contract["supported_primitives"], list) or not all(isinstance(v, str) for v in contract["supported_primitives"]):
            raise CapabilityRegistryError("supported_primitives must be an array of strings")
        self._entries[contract["capability_id"]] = (interpreter, dict(contract))
        return dict(contract)

    def describe(self) -> list[dict[str, Any]]:
        return [dict(contract) for _, contract in self._entries.values()]

    def select(self, *, notation: str, notation_version: str,
               output_media_type: str, required_primitives: set[str]) -> Any:
        candidates = []
        for interpreter, contract in self._entries.values():
            if (contract["input_notation"] == notation
                    and notation_version in contract["input_versions"]
                    and contract["output_media_type"] == output_media_type):
                candidates.append((interpreter, contract))
        if not candidates:
            raise CapabilityNotFoundError(
                f"no capability provides {output_media_type} for {notation} {notation_version}"
            )
        for interpreter, contract in candidates:
            unsupported = required_primitives - set(contract["supported_primitives"])
            if not unsupported:
                return interpreter
        available = sorted(set().union(*(set(c["supported_primitives"]) for _, c in candidates)))
        missing = sorted(required_primitives - set(available))
        raise CapabilityCompatibilityError(
            "registered output capability cannot support required primitives: "
            + ", ".join(missing or sorted(required_primitives))
        )
