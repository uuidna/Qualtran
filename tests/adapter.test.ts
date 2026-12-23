import test from "node:test";
import assert from "node:assert/strict";
import { quantumlibMetadata, REPOSITORY, resourceCounts } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter computes locally through upstream Qualtran`, () => {
  assert.equal(quantumlibMetadata().package, "qualtran");
  assert.equal(resourceCounts("toffoli", 3).gateCounts.toffoli, 1);
  assert.ok(resourceCounts("qft", 3).tCount > 0);
  assert.match(resourceCounts("shor", 3).bloq, /ModExp/);
  assert.throws(() => resourceCounts("grover", 0), /at least 1/);
});
