"""Optimistic screening formula, not a compiled or verified replacement."""
import json
import math
from pathlib import Path

here = Path(__file__).resolve().parent
N, bits, address_bits, cap = 1219, 35, 11, 128
rows = []
for block in (1, 2, 4, 8, 16):
    rows.append({"block": block,
                 "data_register_width_lower_bound": address_bits + bits * block,
                 "fits_width_even_before_extra_scratch": address_bits + bits * block <= cap,
                 "relaxed_forward_cost": N / block + bits * (block - 1),
                 "ceiled_forward_estimate": math.ceil(N / block) + bits * (block - 1)})
result = {"source": "Qualtran QROAMClean qroam_cost, commit f559b12af459e7e97e6c6c382434431c03b903c9",
          "N": N, "bits": bits, "cap": cap,
          "source_formula": "N/K + b*(K-1)",
          "continuous_relaxation_minimum": 2 * math.sqrt(N * bits) - bits,
          "minimum_interpretation": "minimum of this generic formula only; not a lower bound for arbitrary table-specific circuits",
          "rows": rows, "compiled": False, "officially_verified": False}
(here / "qroam_screen.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
