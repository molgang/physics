"""Exact CCX-pair fusion through an intervening affine circuit.

Unlike a commutation-only pass, the intervening CNOTs may change controls.
The middle circuit must consist of X/CX gates and must not touch the common
target. The two conjugated quadratic products are then factored together.
"""
from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "analysis/circuit_reuse_20261218"))
from audit import decode


def multiply(left, right):
    """ANF polynomial; bit 0 of affine masks is constant, others are variables."""
    terms = set()
    while left:
        a = left & -left
        left ^= a
        rest = right
        while rest:
            b = rest & -rest
            rest ^= b
            # Monomial 0 = constant. xi squared = xi in Boolean ANF.
            term = (0 if a == 1 else a >> 1) | (0 if b == 1 else b >> 1)
            terms.symmetric_difference_update((term,))
    return terms


def variables(mask):
    while mask:
        bit = mask & -mask
        mask ^= bit
        yield bit.bit_length() - 1


def factor_quadratic(terms):
    edges = [m for m in terms if m.bit_count() == 2]
    assert all(m.bit_count() <= 2 for m in terms)
    if not edges:
        return 0, 0, set(terms)
    i, j = list(variables(edges[0]))
    neighbours_i = neighbours_j = 0
    for edge in edges:
        if edge & (1 << i):
            neighbours_i ^= edge ^ (1 << i)
        if edge & (1 << j):
            neighbours_j ^= edge ^ (1 << j)
    product = multiply(neighbours_i << 1, neighbours_j << 1)
    residual = terms ^ product
    if any(m.bit_count() > 1 for m in residual):
        return None
    return neighbours_i, neighbours_j, residual


def emit_product(left, right, target):
    """Compute independent parities in place, CCX, then restore both parities."""
    assert left and right and left != right
    assert not (left | right) & (1 << target)
    i = next(variables(left))
    before = [("CX", q, i) for q in variables(left ^ (1 << i))]
    transformed_right = right ^ (left ^ (1 << i)) if right & (1 << i) else right
    j = next(variables(transformed_right & ~(1 << i)))
    before += [("CX", q, j) for q in variables(transformed_right ^ (1 << j))]
    return before + [("CCX", i, j, target)] + list(reversed(before))


def fuse(first, middle, last):
    if first[0] != "CCX" or last[0] != "CCX" or first[3] != last[3]:
        return None
    target = first[3]
    if any(g[0] not in ("X", "CX") or target in g[1:] for g in middle):
        return None
    n = 1 + max(q for g in [first, *middle, last] for q in g[1:])
    inverse = [1 << (i + 1) for i in range(n)]
    for g in reversed(middle):
        if g[0] == "X":
            inverse[g[1]] ^= 1
        else:
            inverse[g[2]] ^= inverse[g[1]]
    terms = multiply(inverse[first[1]], inverse[first[2]])
    terms ^= multiply(1 << (last[1] + 1), 1 << (last[2] + 1))
    factored = factor_quadratic(terms)
    if factored is None:
        return None
    left, right, residual = factored
    gates = list(middle)
    if left:
        assert terms == (multiply(left << 1, right << 1) ^ residual)
        gates.extend(emit_product(left, right, target))
    for term in sorted(residual):
        assert term == 0 or term.bit_count() == 1
        gates.append(("X", target) if not term else ("CX", term.bit_length() - 1, target))
    return gates


def scan(circuit):
    previous, middle, previous_index = None, [], None
    histogram = Counter()
    certificates = []
    for index, (code, args, _, _) in enumerate(circuit["ops"]):
        if code in (0x11, 0x21):
            if previous is not None:
                middle.append(("X" if code == 0x11 else "CX", *args))
        elif code == 0x31:
            current = ("CCX", *args)
            if previous is not None:
                histogram["consecutive_ccx_pairs"] += 1
                if previous[3] == current[3]:
                    histogram["same_target"] += 1
                    if all(previous[3] not in g[1:] for g in middle):
                        histogram["affine_cone_eligible"] += 1
                        replacement = fuse(previous, middle, current)
                        if replacement is not None:
                            saved = 2 - sum(g[0] == "CCX" for g in replacement)
                            assert saved > 0
                            certificates.append({"start": previous_index, "end": index,
                                                 "saved_ccx": saved, "middle_gates": len(middle),
                                                 "replacement": replacement})
            previous, middle, previous_index = current, [], index
        else:
            previous, middle, previous_index = None, [], None
    return {"counts": dict(histogram), "certificates": certificates}


def main():
    archive = ROOT / "reports/vqcc06_ecdsa_behouden_1e6_20261208/submission.zip"
    report = {"family": "pairs separated by affine gates; common target not touched in the middle",
              "scope": "global Boolean permutation identity; measurement and phase gates are barriers",
              "applied": False, "loaders": {}}
    with zipfile.ZipFile(archive) as z:
        for i in range(15):
            name = f"angle_k_{i}.kmb"
            result = scan(decode(z.read("dfthcsos/" + name)))
            report["loaders"][name] = result
    report["candidates"] = sum(len(x["certificates"]) for x in report["loaders"].values())
    print(json.dumps({"candidates": report["candidates"], "counts": dict(sum((Counter(x["counts"]) for x in report["loaders"].values()), Counter()))}, indent=2))
    (Path(__file__).parent / "affine_cone_report.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
