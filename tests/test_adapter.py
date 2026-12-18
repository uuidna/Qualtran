import unittest
from qualtran_qpu.mcp_client import call_tool
from qualtran_qpu import quantumlib_metadata, resource_counts


class QualtranAdapterTests(unittest.TestCase):
    def test_qualtran_resources(self) -> None:
        repo = quantumlib_metadata()["structuredContent"]["repositories"][0]
        self.assertEqual(repo["name"], "Qualtran")
        self.assertTrue(repo["sealed"])
        grover = resource_counts("grover", 2)["structuredContent"]
        self.assertEqual(grover["circuits"][0]["name"], "grover")
        self.assertGreater(grover["circuits"][0]["count"]["operations"], 0)
        qft = resource_counts("qft", 3)["structuredContent"]
        self.assertEqual(qft["circuits"][0]["count"]["qubits"], 3)


    def test_full_use_cases(self) -> None:
        from qualtran_qpu.mcp_client import assert_proof_receipt
        shor = resource_counts("shor", 3)
        assert_proof_receipt(shor)
        self.assertIn("shor", shor["structuredContent"])
        with self.assertRaises(RuntimeError):
            resource_counts("grover", 0)


if __name__ == "__main__":
    unittest.main()
