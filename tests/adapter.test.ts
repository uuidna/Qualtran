import test from "node:test";
import assert from "node:assert/strict";
import { assertProofReceipt, callQpuTool, callQpuToolExpectError, getQuantumlibEntry, listQpuTools, REPOSITORY, runModelProbe } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter connects cleanly and tests all mapped tools`, async () => {
  const { tools } = await listQpuTools();
  assert.ok(tools.some((t) => t.name === "fault-tolerant-design"));
  const meta = await getQuantumlibEntry();
  assert.equal(meta.structuredContent.repositories[0].sealed, true);
  assertProofReceipt(meta);

  for (const circuit of ["grover", "qft"]) {
    const r = await callQpuTool("fault-tolerant-design", { circuit, qubits: 3 });
    assertProofReceipt(r);
    assert.ok((r.structuredContent.circuits as { name: string }[])[0].name.startsWith(circuit));
  }
  const shor = await callQpuTool("fault-tolerant-design", { circuit: "shor", qubits: 3 });
  assertProofReceipt(shor);
  assert.ok("shor" in shor.structuredContent);
  await callQpuToolExpectError("fault-tolerant-design", { circuit: "grover", qubits: 0 });
});
