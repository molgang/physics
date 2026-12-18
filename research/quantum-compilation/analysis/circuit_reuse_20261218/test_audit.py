"""Fault-injection controls for the independent loader checker."""
import unittest

import numpy as np

from audit import address_vectors, decode, execute, solve_affine


def fixture():
    registers = {"selection": tuple(range(11))}
    registers.update({f"word_{i}": tuple(range(11 + 7 * i, 18 + 7 * i)) for i in range(5)})
    return {"nq": 48, "nb": 1, "registers": registers, "ops": [
        (0x31, (0, 1, 46), None, None),
        (0x21, (46, 11), None, None),
        (0x50, (46,), 0, None),
        (0xA0, (0, 1), None, 0),
    ]}


class AuditControls(unittest.TestCase):
    def test_known_coherent_oracle(self):
        expected = np.zeros((1219, 5), dtype=np.int64)
        expected[:, 0] = [(a & 3) == 3 for a in range(1219)]
        result = execute(fixture(), expected)
        self.assertEqual(result["stored_angle_words_mismatches"], 0)
        self.assertTrue(result["all_outcome_phases_zero_on_valid_addresses"])

    def test_missing_phase_repair_is_detected(self):
        circuit = fixture()
        circuit["ops"].pop()
        with self.assertRaisesRegex(AssertionError, "phase"):
            execute(circuit)

    def test_reused_classical_bit_keeps_outcomes_independent(self):
        circuit = fixture()
        circuit["ops"] = [
            (0x31, (0, 1, 46), None, None),
            (0x50, (46,), 0, None),  # Deliberately omit the first repair.
            (0x31, (0, 1, 47), None, None),
            (0x50, (47,), 0, None),
            (0xA0, (0, 1), None, 0),
            (0xA0, (0, 1), None, 0),  # Repairing outcome 2 twice cannot repair 1.
        ]
        with self.assertRaisesRegex(AssertionError, "phase"):
            execute(circuit)

    def test_dirty_scratch_is_detected(self):
        circuit = fixture()
        circuit["ops"] = circuit["ops"][:2]
        with self.assertRaisesRegex(AssertionError, "scratch"):
            execute(circuit)

    def test_duplicate_product_is_found(self):
        circuit = fixture()
        circuit["ops"] = [
            (0x31, (0, 1, 46), None, None),
            (0x31, (0, 1, 47), None, None),
            (0x50, (47,), 0, None),
            (0xA0, (0, 1), None, 0),
            (0x50, (46,), 0, None),
            (0xA0, (0, 1), None, 0),
        ]
        result = execute(circuit)
        self.assertEqual(result["affine_reuse_candidates"], [
            {"op_index": 1, "args": [0, 1, 47], "xor_wires": [46]}])

    def test_complement_is_found(self):
        allbits, inputs = address_vectors(3)
        product = inputs[0] & inputs[1]
        self.assertEqual(solve_affine(product, [product ^ allbits, 0], 1, allbits), [-1, 0])

    def test_chained_words_are_preserved(self):
        result = execute(fixture())
        second = execute(fixture(), initial_word_vectors=result["_word_vectors"])
        self.assertTrue(all(v == 0 for v in second["_word_vectors"]))

    def test_unsupported_format_rejected(self):
        with self.assertRaisesRegex(ValueError, "magic"):
            decode(bytes(120))

    def test_unsupported_gate_is_rejected(self):
        circuit = fixture()
        circuit["ops"].append((0x10, (0,), None, None))
        with self.assertRaises(ValueError):
            execute(circuit)

    def test_dense_statevector_checks_both_measurement_branches(self):
        # Independent 4-qubit amplitude simulation: a,b,word,scratch.
        initial = np.zeros(16, dtype=np.complex128)
        initial[:4] = np.asarray([1, 2j, -3, 4j]) / np.sqrt(30)

        def controlled_x(state, controls, target):
            output = np.zeros_like(state)
            for index, amp in enumerate(state):
                dest = index ^ (1 << target) if all((index >> q) & 1 for q in controls) else index
                output[dest] += amp
            return output

        expected = controlled_x(initial, (0, 1), 2)
        state = controlled_x(initial, (0, 1), 3)
        state = controlled_x(state, (3,), 2)
        hadamard = np.zeros_like(state)
        for index, amp in enumerate(state):
            hadamard[index & ~8] += amp / np.sqrt(2)
            hadamard[index | 8] += (-1 if index & 8 else 1) * amp / np.sqrt(2)
        for outcome in (0, 1):
            branch = hadamard.copy()
            for index in range(16):
                if ((index >> 3) & 1) != outcome:
                    branch[index] = 0
            self.assertAlmostEqual(float(np.vdot(branch, branch).real), 0.5)
            branch *= np.sqrt(2)
            if outcome:
                branch = controlled_x(branch, (), 3)
                for index in range(16):
                    if (index & 3) == 3:
                        branch[index] *= -1
            np.testing.assert_allclose(branch, expected, atol=1e-14)


if __name__ == "__main__":
    unittest.main()
