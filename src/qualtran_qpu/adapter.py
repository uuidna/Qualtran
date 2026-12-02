"""Qualtran adapter backed by https://qpu.uuidna.com/api/mcp."""

from __future__ import annotations

from typing import Any
from .mcp_client import call_tool

REPOSITORY = "Qualtran"


def quantumlib_metadata(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("quantumlib", {"repository": REPOSITORY, "documentation": True}, endpoint=endpoint)


def resource_counts(circuit: str = "grover", qubits: int = 2, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("fault-tolerant-design", {"circuit": circuit, "qubits": qubits}, endpoint=endpoint)
