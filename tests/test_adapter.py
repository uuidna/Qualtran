import unittest

from qualtran_qpu import quantumlib_metadata, resource_counts


class QualtranAdapterTests(unittest.TestCase):
    def test_metadata_names_upstream_package(self) -> None:
        meta = quantumlib_metadata()
        self.assertEqual(meta["repository"], "Qualtran")
        self.assertEqual(meta["package"], "qualtran")
        self.assertIn("grover", meta["circuits"])

    def test_toffoli_counts_one_toffoli(self) -> None:
        r = resource_counts("toffoli", 3)
        self.assertEqual(r["gateCounts"]["toffoli"], 1)
        self.assertEqual(r["qubitCount"], 3)

    def test_qft_on_three_qubits(self) -> None:
        r = resource_counts("qft", 3)
        self.assertGreaterEqual(r["qubitCount"], 3)
        self.assertGreater(r["tCount"], 0)

    def test_grover_diffusion_scales_with_qubits(self) -> None:
        self.assertEqual(resource_counts("grover", 2)["tCount"], 0)
        self.assertGreater(resource_counts("grover", 3)["tCount"], 0)

    def test_shor_mod_exp_fifteen(self) -> None:
        r = resource_counts("shor", 3)
        self.assertIn("ModExp", r["bloq"])
        self.assertGreater(r["tCount"], resource_counts("qft", 3)["tCount"])

    def test_rejects_bad_input(self) -> None:
        with self.assertRaises(ValueError):
            resource_counts("grover", 0)
        with self.assertRaises(ValueError):
            resource_counts("teleport", 2)

    def test_no_network_client_remains(self) -> None:
        import importlib.util

        self.assertIsNone(importlib.util.find_spec("qualtran_qpu.mcp_client"))


if __name__ == "__main__":
    unittest.main()
