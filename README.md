# Qualtran · QPU Adapter

Qᴜᴀʟᴛʀᴀɴ is a Python library for expressing and analyzing Fault Tolerant Quantum algorithms.

- **Upstream model**: <https://github.com/quantumlib/Qualtran>
- **Primary language**: Python
- **Computed by**: the upstream `qualtran` package, locally (`resource_counts`: toffoli, qft, grover, shor); no network call

## Test

```bash
npm run test:native   # PYTHONPATH=src ${PYTHON:-python3} -m unittest discover -s tests -v (Python ≥ 3.10 with qualtran installed)
npm test              # node --test tests/adapter.test.ts
```
