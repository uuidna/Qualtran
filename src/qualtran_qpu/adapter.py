"""Qualtran resource counts computed locally with the upstream qualtran package."""

from __future__ import annotations

from importlib.metadata import version
from typing import Any

REPOSITORY = "Qualtran"
UPSTREAM = "https://github.com/quantumlib/Qualtran"
CIRCUITS = ("toffoli", "qft", "grover", "shor")


def _bloq(circuit: str, qubits: int) -> Any:
    if qubits < 1:
        raise ValueError(f"qubits must be at least 1, got {qubits}")
    if circuit == "toffoli":
        from qualtran.bloqs.basic_gates import Toffoli

        return Toffoli()
    if circuit == "qft":
        from qualtran.bloqs.qft import QFTTextBook

        return QFTTextBook(qubits)
    if circuit == "grover":
        if qubits == 1:
            from qualtran.bloqs.basic_gates import ZGate

            return ZGate()
        from qualtran.bloqs.mcmt import MultiControlZ

        return MultiControlZ(cvs=(1,) * (qubits - 1))
    if circuit == "shor":
        from qualtran.bloqs.cryptography.rsa import ModExp

        return ModExp(base=7, mod=15, exp_bitsize=qubits, x_bitsize=4)
    raise ValueError(f"unknown circuit {circuit!r}; expected one of {', '.join(CIRCUITS)}")


def resource_counts(circuit: str = "grover", qubits: int = 2) -> dict[str, Any]:
    from qualtran.resource_counting import QECGatesCost, QubitCount, get_cost_value

    bloq = _bloq(circuit, qubits)
    gates = get_cost_value(bloq, QECGatesCost())
    return {
        "repository": REPOSITORY,
        "circuit": circuit,
        "qubits": qubits,
        "bloq": str(bloq),
        "qubitCount": int(get_cost_value(bloq, QubitCount())),
        "tCount": int(gates.total_t_count()),
        "gateCounts": {name: int(count) for name, count in gates.asdict().items()},
        "qualtran": version("qualtran"),
    }


def quantumlib_metadata() -> dict[str, Any]:
    return {
        "repository": REPOSITORY,
        "upstream": UPSTREAM,
        "package": "qualtran",
        "version": version("qualtran"),
        "circuits": list(CIRCUITS),
    }
