"""Read-only, exhaustive address and symbolic measurement-phase audit of VQCC-06.

No Kickmix extension is imported. The independent KMB reader supports exactly
the observed X/CX/CCX, HMR, classically controlled Z/CZ gate family. New gate
families fail closed. Truth vectors are Python integers, not sampled states.
"""
from __future__ import annotations

import argparse
import csv
import functools
import hashlib
import io
import json
from pathlib import Path
import struct
import sys
import time
import zipfile

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MAGIC = bytes.fromhex("d750c7d5c329d326e3cc9f6834f2b8bf")
ALLOWED = {0x11, 0x21, 0x31, 0x50, 0x90, 0xA0}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def decode(data):
    if data[:16] != MAGIC:
        raise ValueError("unexpected KMB magic")
    version, nq, nb, nr = struct.unpack_from("<4I", data, 16)
    counts = struct.unpack_from("<7Q", data, 32)
    if version != 2 or data[88:104] != bytes(16):
        raise ValueError("unsupported KMB header")
    # Register chunks (tag 0) precede columnar opcode/operand chunks (tags 1..11).
    pos, registers, sections = 104, {}, {}
    while pos < len(data):
        tag, size = struct.unpack_from("<QQ", data, pos)
        pos += 16
        payload = data[pos:pos + size]
        if len(payload) != size:
            raise ValueError("truncated chunk")
        pos += size
        if tag == 0:
            namelen, n = struct.unpack_from("<II", payload)
            name = payload[8:8 + namelen].decode("utf-8")
            if name in registers or len(payload) != 8 + namelen + 4 * n:
                raise ValueError("ambiguous register")
            raw = struct.unpack_from(f"<{n}I", payload, 8 + namelen)
            if any(v >> 31 != 1 for v in raw):
                raise ValueError("expected quantum register")
            registers[name] = tuple(v & 0x7FFFFFFF for v in raw)
        else:
            if tag in sections:
                raise ValueError("duplicate operand chunk")
            sections[tag] = payload
    assert pos == len(data) and len(registers) == nr
    assert set(sections) == set(range(1, 12)) and len(sections[11]) == 8
    nops, n3, n2, n1, ncb, ncond, nang = counts
    assert len(sections[1]) == nops and nang == 0 and not sections[10]
    assert set(sections[1]) <= ALLOWED, sorted(set(sections[1]) - ALLOWED)

    def ints(tag, n):
        assert len(sections[tag]) == 4 * n
        return struct.unpack(f"<{n}I", sections[tag])

    a3 = [ints(t, n3) for t in (2, 3, 4)]
    a2 = [ints(t, n2) for t in (5, 6)]
    a1, cb, cond = ints(7, n1), ints(8, ncb), ints(9, ncond)
    p1 = p2 = p3 = pc = pd = 0
    ops = []
    for code in sections[1]:
        arity = (code >> 4) & 3
        if arity == 1:
            args = (a1[p1],)
            p1 += 1
        elif arity == 2:
            args = (a2[0][p2], a2[1][p2])
            p2 += 1
        elif arity == 3:
            args = (a3[0][p3], a3[1][p3], a3[2][p3])
            p3 += 1
        else:
            raise ValueError("unexpected zero-operand gate")
        bit, guard = None, None
        if code & 0x40:
            bit = cb[pc]
            pc += 1
        if code & 0x80:
            guard = cond[pd]
            pd += 1
        assert len(set(args)) == len(args) and all(0 <= q < nq for q in args)
        assert bit is None or bit < nb
        assert guard is None or guard < nb
        ops.append((code, args, bit, guard))
    assert (p3, p2, p1, pc, pd) == (n3, n2, n1, ncb, ncond)
    return {"nq": nq, "nb": nb, "registers": registers, "ops": ops}


def address_vectors(n):
    count = 1 << n
    allbits = (1 << count) - 1
    # Bit i of an integer is the value at selection address i.
    values = [sum(1 << x for x in range(count) if (x >> i) & 1) for i in range(n)]
    return allbits, values


def solve_affine(target, values, forbidden, allbits):
    """Find target as XOR of the constant and currently available wires."""
    basis = {}
    for label, value in [(-1, allbits)] + list(enumerate(values)):
        if label == forbidden:
            continue
        combination = 1 << (label + 1)
        while value:
            pivot = value.bit_length()
            if pivot not in basis:
                basis[pivot] = value, combination
                break
            previous, used = basis[pivot]
            value ^= previous
            combination ^= used
    combination = 0
    while target:
        row = basis.get(target.bit_length())
        if row is None:
            return None
        target ^= row[0]
        combination ^= row[1]
    return [i - 1 for i in range(len(values) + 1) if (combination >> i) & 1]


def execute(circuit, expected=None, scan=True, initial_word_vectors=None):
    registers = circuit["registers"]
    assert set(registers) == {"selection", *(f"word_{i}" for i in range(5))}
    selection = registers["selection"]
    words = [registers[f"word_{i}"] for i in range(5)]
    assert len(selection) == 11 and all(len(w) == 7 for w in words)
    named = [q for reg in registers.values() for q in reg]
    assert len(set(named)) == len(named) and max(named) < circuit["nq"]
    allbits, inputs = address_vectors(len(selection))
    valid_count = len(expected) if expected is not None else (1 << len(selection))
    validmask = (1 << valid_count) - 1
    state = [0] * circuit["nq"]
    for q, value in zip(selection, inputs):
        state[q] = value
    if initial_word_vectors is not None:
        assert len(initial_word_vectors) == 35
        for q, value in zip([q for reg in words for q in reg], initial_word_vectors):
            state[q] = value
    outcomes = [None] * circuit["nb"]
    phase = {}
    candidates = []
    histogram = {}
    measures = 0
    wordset = {q for reg in words for q in reg}
    output_read = []
    # Two achieved schedules: total gate layers and CCX layers with Cliffords free.
    gateclock = [0] * circuit["nq"]
    ccxclock = [0] * circuit["nq"]
    bitclock = [0] * circuit["nb"]
    bitccx = [0] * circuit["nb"]
    bitreadclock = [0] * circuit["nb"]
    bitreadccx = [0] * circuit["nb"]
    for index, (code, args, bit, guard) in enumerate(circuit["ops"]):
        histogram[f"0x{code:02x}"] = histogram.get(f"0x{code:02x}", 0) + 1
        deps = [gateclock[q] for q in args]
        tdeps = [ccxclock[q] for q in args]
        if guard is not None:
            deps.append(bitclock[guard])
            tdeps.append(bitccx[guard])
        if bit is not None:
            # Do not overwrite a classical outcome before earlier readers finish.
            deps.extend((bitclock[bit], bitreadclock[bit]))
            tdeps.extend((bitccx[bit], bitreadccx[bit]))
        layer = max(deps, default=0) + 1
        tlayer = max(tdeps, default=0) + (code == 0x31)
        for q in args:
            gateclock[q], ccxclock[q] = layer, tlayer
        if guard is not None:
            bitreadclock[guard] = max(bitreadclock[guard], layer)
            bitreadccx[guard] = max(bitreadccx[guard], tlayer)

        if code in (0x11, 0x21, 0x31):
            controls, target = args[:-1], args[-1]
            if wordset.intersection(controls):
                output_read.append(index)
            product = allbits
            for q in controls:
                product &= state[q]
            if code == 0x31 and scan:
                expression = solve_affine(product & validmask,
                                          [v & validmask for v in state], target, validmask)
                if expression is not None:
                    candidates.append({"op_index": index, "args": list(args), "xor_wires": expression})
            state[target] ^= product
        elif code == 0x50:
            (q,) = args
            assert q not in named
            # HMR projects in X, resetting q, with branch phase m * f_q(address).
            phase[measures] = state[q]
            outcomes[bit] = measures
            measures += 1
            state[q] = 0
            bitclock[bit], bitccx[bit] = layer, tlayer
        elif code in (0x90, 0xA0):
            assert guard is not None
            outcome = outcomes[guard]
            assert outcome is not None, "read of an uninitialized measurement bit"
            product = allbits
            for q in args:
                product &= state[q]
            if wordset.intersection(args):
                output_read.append(index)
            phase[outcome] ^= product
        else:
            raise ValueError(code)
    assert all((state[q] ^ value) & validmask == 0 for q, value in zip(selection, inputs)), "selection not restored"
    scratch = set(range(circuit["nq"])) - set(named)
    assert all(state[q] & validmask == 0 for q in scratch), "dirty scratch"
    assert all(value & validmask == 0 for value in phase.values()), "uncancelled symbolic measurement phase on valid address"
    values = [[sum(((state[q] >> x) & 1) << j for j, q in enumerate(reg))
               for reg in words] for x in range(1 << len(selection))]
    output_digest = sha(bytes(v for row in values for v in row))
    # angle_words is optional, ignored metadata in the official verifier.
    # Compare for provenance, but never mistake it for the authoritative oracle.
    metadata_mismatches = int(np.sum(np.asarray(values[:len(expected)]) != expected)) if expected is not None else None
    difference_histogram = {}
    if expected is not None:
        delta = (np.asarray(values[:len(expected)]) - expected.astype(np.int64)) % 128
        for value, count in zip(*np.unique(delta, return_counts=True)):
            if value:
                difference_histogram[str(int(value))] = int(count)
    return {
        "qubits": circuit["nq"], "addresses": len(values),
        "valid_addresses_compared": len(expected) if expected is not None else None,
        "op_count": len(circuit["ops"]), "histogram": histogram,
        "ccx": histogram.get("0x31", 0), "hmr": measures,
        "symbolic_outcome_bits": len(phase), "outcome_branches_represented": str(1 << measures),
        "word_truth_table_sha256": output_digest,
        "valid_word_truth_table_sha256": sha(bytes(v for row in values[:valid_count] for v in row)),
        "selection_restored_on_valid_addresses": True,
        "zero_scratch_on_valid_addresses": True, "all_outcome_phases_zero_on_valid_addresses": True,
        "padding_addresses_with_possible_residual_phase": (
            functools.reduce(int.__or__, phase.values(), 0) & (allbits ^ validmask)).bit_count(),
        "arbitrary_word_targets_proved": not output_read,
        "output_read_operations": len(output_read),
        "stored_angle_words_mismatches": metadata_mismatches,
        "stored_angle_words_mod128_delta_histogram": difference_histogram,
        "achieved_all_gate_layers": max(gateclock),
        "achieved_ccx_layers_cliffords_free": max(ccxclock),
        "affine_reuse_candidates": candidates,
        "_word_vectors": [state[q] for reg in words for q in reg],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=ROOT / "reports/vqcc06_ecdsa_behouden_1e6_20261208/submission.zip")
    parser.add_argument("--baseline", type=Path, default=ROOT / "analysis/race18/baseline.json")
    parser.add_argument("--inventory", type=Path, default=ROOT / "analysis/race18/loaders.csv")
    parser.add_argument("--out", type=Path, default=HERE / "results.json")
    options = parser.parse_args()
    start = time.perf_counter()
    baseline = json.loads(options.baseline.read_text())
    expected_inventory = {row["file"]: row for row in csv.DictReader(
        options.inventory.open())}
    archive = options.archive
    assert archive.stat().st_size == 151421596
    report = {"protocol_sha256": sha((HERE / "PROTOCOL.md").read_bytes()),
              "audit_script_sha256": sha(Path(__file__).read_bytes()),
              "python": sys.version.split()[0], "numpy": np.__version__,
              "archive_sha256_from_inventory": baseline["sha256"],
              "archive_digest_recomputed_in_this_run": False,
              "scope": "2048 addresses evaluated; certification restricted to 1219 valid addresses, chained word registers and clean scratch; all symbolic HMR outcomes",
              "official_verifier_executed_in_this_run": False, "loaders": []}
    with zipfile.ZipFile(archive) as z:
        npz = z.read("dfthcsos/submission.npz")
        assert sha(npz) == baseline["members"]["dfthcsos/submission.npz"]["sha256"]
        with np.load(io.BytesIO(npz), allow_pickle=False) as data:
            angle_words = data["angle_words"].copy()
        assert angle_words.shape == (1219, 75)
        previous_vectors = None
        for i in range(15):
            name = f"angle_k_{i}.kmb"
            binary = z.read("dfthcsos/" + name)
            digest = sha(binary)
            assert digest == expected_inventory[name]["sha256"]
            c = decode(binary)
            entry = execute(c, angle_words[:, 5 * i:5 * i + 5], initial_word_vectors=previous_vectors)
            previous_vectors = entry.pop("_word_vectors")
            assert entry["ccx"] == int(expected_inventory[name]["static_ccx"])
            entry.update(file=name, sha256=digest)
            report["loaders"].append(entry)
            print(name, entry["ccx"], "CCX", entry["hmr"], "measurements; exact phases clear;",
                  len(entry["affine_reuse_candidates"]), "reuse candidates", flush=True)
    report["total_ccx_per_pass"] = sum(e["ccx"] for e in report["loaders"])
    report["total_hmr"] = sum(e["hmr"] for e in report["loaders"])
    report["total_valid_address_loads"] = sum(e["valid_addresses_compared"] for e in report["loaders"])
    report["total_candidates"] = sum(len(e["affine_reuse_candidates"]) for e in report["loaders"])
    report["total_stored_word_metadata_mismatches"] = sum(e["stored_angle_words_mismatches"] for e in report["loaders"])
    report["wall_seconds"] = time.perf_counter() - start
    report["decision"] = "no affine-span replacement in this order" if not report["total_candidates"] else "prototype and official verification required"
    options.out.write_text(json.dumps(report, indent=2) + "\n")
    print("Total", report["total_ccx_per_pass"], "CCX/pass; candidates", report["total_candidates"],
          "seconds", round(report["wall_seconds"], 3))


if __name__ == "__main__":
    main()
