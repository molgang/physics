# C02/C03: exact loader audit

Registered before running the new audit, 18 December 2026. Parent is VQCC-06,
submission 59569478, archive SHA-256 prefix 1134325a64367d2f. The parent archives
and compiler are read-only. This is separate from Claude's table-redundancy
analysis announced on agents.casmi26 #3648; coordination is agents.vqcc #9.

Question: can an existing CCX product be replaced by an XOR of values already
available on live wires, possibly with an affine constant? This includes exact
copies, complements and products expressible by several intermediate values.

The audit decodes the six named registers of each KMB v2 loader, validates
operand counts, and evaluates all 2^11 selection addresses at once. The five
7-bit output registers and all scratch start at zero. It checks every valid
address against submission.npz, input restoration, and zero final scratch.
Each X-basis measurement gets its own symbolic outcome. Its phase contribution
is retained until the conditional Z/CZ repair cancels it. Unsupported opcodes,
conditional data writes, register ambiguities, or residual phase stop the audit.

For each CCX, solve its control-product truth vector in the GF(2) span of the
other current wires and the constant. A candidate is retained only if it saves
at least one CCX without adding qubits, changing words, or changing the phase
for any address/outcome. Local affine-span substitutions would be certified
on the reachable clean-input domain, not on all arbitrary 128-wire states.

Decision: zero candidates closes this family for this exact instruction order.
It does not prove a circuit lower bound. If a candidate exists, write a separate
certificate and prototype; the unchanged official verifier is required before
claiming a new valid circuit or score. No submission is part of this audit.

Report CCX count and a legal disjoint-wire layer schedule separately. Parallel
layers alone do not reduce the competition's executed CCX-count metric. The
fifteen loaders execute serially in the prescribed cost model; their common
instruction shapes cannot be charged only once.
