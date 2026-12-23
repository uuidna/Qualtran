import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

export const REPOSITORY = "Qualtran";

const SRC = fileURLToPath(new URL(".", import.meta.url));

export interface ResourceCounts {
  repository: string;
  circuit: string;
  qubits: number;
  bloq: string;
  qubitCount: number;
  tCount: number;
  gateCounts: Record<string, number>;
  qualtran: string;
}

export interface QuantumlibMetadata {
  repository: string;
  upstream: string;
  package: string;
  version: string;
  circuits: string[];
}

function runPython<T>(args: string[]): T {
  const python = process.env.PYTHON ?? "python3";
  const run = spawnSync(python, ["-m", "qualtran_qpu", ...args], {
    encoding: "utf8",
    env: { ...process.env, PYTHONPATH: [SRC, process.env.PYTHONPATH].filter(Boolean).join(":") },
  });
  if (run.error) throw run.error;
  const out = JSON.parse(run.stdout || "{}");
  if (run.status !== 0) throw new Error(out.error ?? run.stderr);
  return out as T;
}

export function quantumlibMetadata(): QuantumlibMetadata {
  return runPython<QuantumlibMetadata>(["metadata"]);
}

export function resourceCounts(circuit = "grover", qubits = 2): ResourceCounts {
  return runPython<ResourceCounts>(["resource_counts", circuit, String(qubits)]);
}
