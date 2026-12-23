"""JSON command line: python -m qualtran_qpu metadata | python -m qualtran_qpu resource_counts <circuit> <qubits>."""

from __future__ import annotations

import json
import sys

from .adapter import quantumlib_metadata, resource_counts


def main(argv: list[str]) -> int:
    if argv[:1] == ["metadata"]:
        result = quantumlib_metadata()
    elif argv[:1] == ["resource_counts"] and len(argv) == 3:
        try:
            result = resource_counts(argv[1], int(argv[2]))
        except ValueError as error:
            print(json.dumps({"error": str(error)}))
            return 2
    else:
        print(json.dumps({"error": "usage: metadata | resource_counts <circuit> <qubits>"}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
