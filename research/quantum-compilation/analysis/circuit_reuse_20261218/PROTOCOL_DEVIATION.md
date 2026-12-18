# Domain correction after the first decoder check

The first audit stopped at loader 0 before reporting candidates. HMR phase
coefficients vanish on all 1,219 valid addresses but do not vanish on all 829
padding addresses. The first failing addresses were 1,224 and higher. The word
registers are also used internally as controls, so the proposed simple
arbitrary-target-XOR argument cannot be used.

The competition paper, section IV.C.4, explicitly restricts selection to
`a < N + R*B`, here `76 + 9*127 = 1219`. The corrected audit therefore evaluates
all 2,048 addresses, but certifies words, phases, restored selection and scratch
only on the valid-address subspace with initially zero word registers and
scratch. The reuse scan uses that same subspace. Padding phase defects are
reported, not silently discarded. No claim is made for arbitrary word inputs,
the reverse circuit, or the complete 128-qubit Hilbert space.

This changes the original protocol and is disclosed before the corrected full
run. A positive scan would consequently be exploratory and require a separate
frozen candidate and independent confirmation. The original protocol remains
unchanged. No competition file or official verifier was edited.

A second implementation check exposed the chained-register contract: loaders
are executed in order, and loader k receives the five words left by k-1. The
first loader alone starts with zero words. The published SCORING_README,
sections "What a submission must do" and "Register and simulation contract",
specifies the delta-loading traversal. Loader 1 from an artificial zero-word
state does not match the stored second batch. The corrected runner passes the
exact recovered word functions from one loader to the next, including padding
addresses, and checks each stage against its corresponding five columns. Each
stage starts with fresh zero scratch, as required at stage boundaries. This
correction was made before a full result was obtained.

Loader 1 then differed from the optional stored `angle_words` table on 19
word entries. That array is explicitly ignored by the official verifier
(SCORING_README, "Submission files"). The authoritative words are recovered
from the circuits, and their chemical accuracy is judged from that recovery.
The audit therefore records differences from this metadata instead of declaring
a valid parent circuit incorrect. It certifies deterministic forward behavior
and phase repair on the parent bytes. Cross-engine word comparison and reverse
traversal remain separate checks; the existing official parent result is
historical evidence, not a new verification by this reader.
