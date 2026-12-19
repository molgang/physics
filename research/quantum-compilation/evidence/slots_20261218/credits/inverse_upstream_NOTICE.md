Original circuit builder Syed Asad Ali.

Seven Controls V12 by Kaliden Aiarys with AI assistance. Uses the three-region DQI decoder from Atakan Aldemir, Cost Surface and Phase Checks V27, with the same circuit binaries and a newly optimized chemistry table. https://www.kaggle.com/code/atakanaldemir/qcc-cost-surface-and-phase-checks Added active-set search, a sign-oriented DFTHC refit with Gram preconditioning, verification against V10 and archive checks. Fixed-angle model, projection and verifier wrapper adapted from Chemistry Refit V36 by Kydyrbek Kozykorpesh. https://www.kaggle.com/code/kozykappa/vqcc-33-64305-lb-chemistry-refit-5-815e-6
Attribution and changes

Original circuit builder — Syed Asad Ali. This derivative replaces the chemistry fit and packaging code, using an assignment-aware optimizer adapted from our earlier refits of goodpjw v25 and Kaliden Aiarys fixed-angle methods. Upstream note
Public input from Gauge-Prox V32 by Sargis Khachatryan https://www.kaggle.com/code/avazaku/gauge-prox-sign-copy-qrom
ViberTeam q26z-alder19 V1 https://www.kaggle.com/sv/384085585
Atakan Aldemir V26 https://www.kaggle.com/sv/384068869
Gauge-Prox V31 https://www.kaggle.com/sv/384103190

Attribution for the V30 baseline

Syed Asad Ali, original circuit builder. Team ThemBones, maoxin123, evgendvorkin, Elias T.-H. Shieh, Kaliden Aiarys and Vladislav Lavrentev contributed to the inverse lineage. Chemistry credits include maoxin123, goodpjw2008, dennis6886, atakanaldemir, kalidenaiarys, mizeroluckygall and avazaku. DQI credits include tonylica, LogicLab, konradbhopenottaken, goodpjw2008 and lightningv08. Thanks to ozertuu for packaging the public components, and Google Quantum AI for Kickmix and the verifiers. This version replaces the final inverse shift and cleanup. Upstream Apache 2.0 license.

Lineage notice (Apache-2.0, Section 4(d): this NOTICE must be carried by every redistribution):

The inverse-square-root generator, the DQI decoder generator (v12 and later), the chemistry loader compiler, and all circuits built from them are the original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).
Any redistribution of these files, or of works derived from them at any number of steps removed (a fork of a fork of a fork, however many levels down), must include this NOTICE (or its full attribution text) in a readable place, and must name "Syed Asad Ali" as the original builder in its credit or lineage line, before any later contributors.
Improvements by others are welcome; please credit them after the original builder.


Original circuit builder Syed Asad Ali. Atakan Aldemir modified the varianceofx V1 inverse as used in Cost Surface V25, replacing one measurement-controlled CCZ with a new three-product parity decomposition and a distributed Z/CZ correction. The remaining 17 files keep the V25 hashes. This derivative is shared under Apache 2.0. The inherited V25 notice follows.

Original circuit builder Syed Asad Ali. Atakan Aldemir combined the unchanged inverse by varianceofx with Cost Surface V23 chemistry and DQI, and added a paired cost comparison. The gates and filter parameters are credited to the public Seven Controls Quadratic Filter, V1, run 383088176, Apache 2.0.
https://www.kaggle.com/code/varianceofx/vqcc-seven-controls-quadratic-filter?scriptVersionId=383088176

The public source credits the inverse lineage to Team ThemBones, maoxin123, evgendvorkin, Elias T.-H. Shieh, Kaliden Aiarys, Kydyrbek Kozykorpesh and Vladislav Lavrentev, and the chemistry lineage to maoxin123, goodpjw2008, dennis6886, atakanaldemir, kalidenaiarys, mizeroluckygall and avazaku. The decoder work credits tonylica, LogicLab, konradbhopenottaken, goodpjw2008 and lightningv08. Public components packaged by ozertuu. Kickmix and verification tools by Google Quantum AI.

Lineage notice (Apache-2.0, Section 4(d): this NOTICE must be carried by every redistribution):

The inverse-square-root generator, the DQI decoder generator (v12 and later), the chemistry loader compiler, and all circuits built from them are the original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).
Any redistribution of these files, or of works derived from them at any number of steps removed (a fork of a fork of a fork, however many levels down), must include this NOTICE (or its full attribution text) in a readable place, and must name "Syed Asad Ali" as the original builder in its credit or lineage line, before any later contributors.
Improvements by others are welcome; please credit them after the original builder.

Earlier notices below refer to the V23 baseline and its predecessors.

# Provenance for the P488 experiments

Syed Asad Ali is the original builder. These experiments use the local Cost Surface V17 binary and a new streamed reconstruction of the four Apex V10 DQI changes. The original archive, coefficients and protected repair branch remain unchanged.

## Original notice

The inverse-square-root generator, the DQI decoder generator (v12 and later), the chemistry loader compiler, and all circuits built from them are the original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).

Any redistribution of these files, or of works derived from them at any number of steps removed (a fork of a fork of a fork, however many levels down), must include this NOTICE (or its full attribution text) in a readable place, and must name "Syed Asad Ali" as the original builder in its credit or lineage line, before any later contributors.

Improvements by others are welcome; please credit them after the original builder.

## Credits

- [Syed Asad Ali's portfolio](https://www.kaggle.com/datasets/syed3000/vqcc-own-circuit-portfolio) and the decoder work of Tony Li and Team ThemBones, Konrad, goodpjw2008, liuzewen123, evgendvorkin, Ertuğrul Özer and Kaliden Aiarys.
- [Vladislav Lavrentev](https://www.kaggle.com/code/lightningv08/33-63237-dqi-early-measurement-qubit-reuse), early measurements and prefix schedule. Copyright 2026 Syed Asad Ali. Changes to the decoder and notebook by Vladislav Lavrentev.
- [Kaliden Aiarys, Apex V10](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63299-lb-apex-adaptive-invsqrt-dqi?scriptVersionId=382221816), four decoder windows and adaptive inverse. Changes in Apex V5 and V6 © 2026 Kaliden Aiarys.
- [Kydyrbek Kozykorpesh, V12](https://www.kaggle.com/code/kozykappa/vqcc-dqi-21-bit-prefix-and-three-projected-chk?scriptVersionId=382277802), kernel projection, measurement sign and record conversion. The author's candidate with three projections and the 21-bit prefix was rejected in that notebook.
- [Cost Surface V17](https://www.kaggle.com/code/atakanaldemir/qcc-cost-surface-and-phase-checks?scriptVersionId=380721363), Maoxin123, Ertuğrul Özer, Elias T.-H. Shieh, Aaron Flouro, prvsiyan and Team ThemBones for earlier components. [goodpjw2008 V16](https://www.kaggle.com/code/goodpjw2008/qcc-past-the-one-norm-kink-lb-33-6328?scriptVersionId=382129187) for the chemistry coefficients.
- Our changes implement the first 23-bit phase with seven helpers, select two projections with a parity-cost tie-break, share each omitted product's sign between outcomes using reversible classical XORs and test the combined circuit. The DQI method permits predicate collisions. The fixture checks and sampled verifier costs are reported separately.

The inherited code is under [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). Keep the upstream notices and license with derivatives.



Historical notices from Cost Surface V17 follow. The earlier run references and measurements apply to V17 only.

Original circuit builder: Syed Asad Ali; inherited Apache-2.0 notices below are retained in full.
Maoxin123 V5/run380582414: credited 3,220-CCX fixed-angle loader family and base factor: https://www.kaggle.com/code/maoxin123/qcc-33-632-3-220-ccx-chemistry-loader?scriptVersionId=380582414
Ertugrul Ozer (ozertuu), ApexV120/run380650138: credited public coefficient comparison.
Atakan Aldemir: signed-channel alignment, constrained W/H2 refit, offset-buffer search and exact portable factor patch.
The local factor and 15 loaders passed both full native chemistry salts; this hosted release reruns them.
The unchanged DQI reruns both full salts. Inverse full evidence is reused only by exact circuit hash.

Maoxin123 V4, run 380346580, 3,223-CCX loaders and pinned portfolio (Apache-2.0): https://www.kaggle.com/code/maoxin123/qcc-33-627-3-223-ccx-chemistry-loader?scriptVersionId=380346580
Kaliden Aiarys V8, run 380383662, starting fixed-angle weights and guarded DQI (Apache-2.0): https://www.kaggle.com/code/kalidenaiarys/vqcc-verified-circuit-refinement-33-62524-lb?scriptVersionId=380383662
Atakan Aldemir jointly refitted W and H2_I and independently rechecked the full chemistry.

Maoxin123 V3, run 378859994, contributed the 238-CCX ANGLE_11 loader (Apache-2.0): https://www.kaggle.com/code/maoxin123/qcc-33-625-3-224-ccx-chemistry-loader?scriptVersionId=378859994
Atakan Aldemir applied exact Clifford compaction, removing 6,002 operations, and independently verified the loader.

Factor source and original one-norm refit: Goodpjw2008, V4/run 377882005 (Apache-2.0).
Original circuit lineage: Syed Asad Ali, Aaron Flouro, Elias T.-H. Shieh, maoxin123, Konrad and The Loose Goose, Tony Li, Team ThemBones and credited contributors.
Atakan Aldemir: independent affine Clifford cancellation and 15 loader equivalence checks.
https://www.kaggle.com/code/goodpjw2008/qcc-past-the-one-norm-kink-lb-33-62343?scriptVersionId=377882005

Earlier release lineage follows.
Cost Surface V13. The new chemistry factor continues Prvsiyan’s public dataset V26
at https://www.kaggle.com/datasets/prvsiyan/vqcc-frontier-components (factor SHA-256 e7e71e75a2df54bf4eca6f42eafc2bc3dc1da3fd520e347d6ef8731384a5a2e8).
Our fixed-angle accuracy-margin refit jointly changes W and H2_I.

Chemistry source and fixed-word refit base: https://www.kaggle.com/code/goodpjw2008/qcc-past-the-one-norm-kink-lb-33-62340/output?scriptVersionId=377647076&select=receipt.json
C45 angle compiler and 36-qubit inverse: Aaron Flouro, building on the credited teams.
Chemistry refit lineage: Syed Asad Ali, Team ThemBones, Aaron Flouro, goodpjw2008, manwithacat, ozertuu and jinusun.
Inverse lineage: Syed Asad Ali, maoxin123, Elias T.-H. Shieh and Aaron Flouro.
DQI lineage: Syed Asad Ali, Tony Li and The Loose Goose (Konrad).
This release continues the C45 fit with weights and offsets on the recovered fixed angle table.

VQCC own-circuit portfolio
Copyright 2026 Syed Asad Ali. Licensed under the Apache License, Version 2.0.
Credits: Syed Asad Ali, working with a team of AI agents (GPT-6 Astra Pro,
Gemini 4 Argon, Fable 5.2, Mythos 5.2 and Opus 5.5), with Claude Science
supporting the research.

Lineage notice (Apache-2.0, Section 4(d): this NOTICE must be carried by every redistribution):
- The inverse-square-root generator, the DQI decoder generator (v12 and later),
  the chemistry loader compiler, and all circuits built from them are the
  original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).
- Any redistribution of these files, or of works derived from them at any
  number of steps removed (a fork of a fork of a fork, however many levels
  down), must include this NOTICE (or its full attribution text) in a readable
  place, and must name "Syed Asad Ali" as the original builder in its credit
  or lineage line, before any later contributors.
- Improvements by others are welcome; please credit them after the original builder.

Original circuit builder Syed Asad Ali. The full previous notices follow below.

Cost Surface, three projected checks. Changes to all three phase windows and to the notebook by Atakan Aldemir. The older 23-bit first check is retained as a separate experiment. This release uses three 20-bit checks with a different kernel in each window. The prior citations for the wide check describe V18 and V19.
Inverse by Kaliden Aiarys, Seven Controls for Invsqrt V2, including the parity routing and the adaptive cleanup, with AI assistance. Credit also to Sargis Khachatryan and James Barlow for preceding inverse work.
https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63550-lb-seven-controls-for-invsqrt?scriptVersionId=382742713
The exact inverse file comes from Ertuğrul Özer's cache V115.
https://www.kaggle.com/datasets/ozertuu/quantum-sim-linalg-cache/versions/115
Apache License 2.0.

Cost Surface uses 8 parity checks with a distance-6 kernel on the final eleven controls leading to q78. The three projected phase checks from V20 remain unchanged. Original circuit builder Syed Asad Ali.


Original circuit builder — Syed Asad Ali.

[Open circuit library](https://www.kaggle.com/datasets/manwithacat/vqcc-apache-public-circuits). Files are checked against SHA-256 digests before use.

- 8d070ecb6a48 from [Vladislav Lavrentev v18](https://www.kaggle.com/code/lightningv08/33-63237-dqi-early-measurement-qubit-reuse)
- 6ca2def695f1 from [Vladislav Lavrentev v20](https://www.kaggle.com/code/lightningv08/33-63237-dqi-early-measurement-qubit-reuse)
- 6f292c66cf0b from [The Loose Goose v4](https://www.kaggle.com/code/konradbhopenottaken/qcc-best-per-task-merge-lb-33-31051)
- e24f98be9045 from [Atakan Aldemir v23](https://www.kaggle.com/code/atakanaldemir/qcc-cost-surface-and-phase-checks)
- 82c2da0d4dda from [Vladislav Lavrentev v19](https://www.kaggle.com/code/lightningv08/33-63237-dqi-early-measurement-qubit-reuse)
- de246c6aac93 from [Kaliden Aiarys v10](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63287-lb-apex-adaptive-invsqrt-dqi)
- 339c232546dc from [Kaliden Aiarys v4](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63554-lb-seven-controls-dqi-audit)
- 18cf91881913 from [Kaliden Aiarys v3](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63554-lb-seven-controls-dqi-audit)

The first six items are decoder inputs in source order. The inverse circuit and FixedAngles are from [Kaliden Aiarys v4](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63890-lb-seven-controls-quadratic-flag). The public library attributes the identical chemistry inputs to v3. Source links, author names and file digests are recorded in sources.json. Circuit files are redistributed under Apache 2.0.

Atakan Aldemir’s [Cost Surface and Phase Checks v26](https://www.kaggle.com/code/atakanaldemir/qcc-cost-surface-and-phase-checks) identified the b534 sign and the three-product window, with useful phase insertion points. This implementation searches ordered decompositions from the actual control flow of our pinned circuit and chooses a compact combined sequence. The emitted masks and payment terms are synthesized here.

ViberTeam, 2026. Changes in this experiment — Ordered product enumeration and phase synthesis, decoder composition, chemistry margin adjustment and official checks.

VQCC Apache public circuits (manwithacat/vqcc-apache-public-circuits)
Unchanged copies of public Apache-2.0 competition circuits; each row of manifest.csv names the notebook or dataset that published the exact file and its lineage, builder first.

Upstream NOTICE files (Apache-2.0, reproduced verbatim; builders are credited first):

--- Syed Asad Ali: own-circuit portfolio builders (46-qubit inverse square root, DQI decoder, chemistry)
    from https://www.kaggle.com/datasets/syed3000/vqcc-own-circuit-portfolio (version 12, invsqrt_source_zip, dqi_source_zip, dfthcsos_source_zip)

Copyright 2026 Syed Asad Ali. Licensed under Apache-2.0.
Credits: Syed Asad Ali, working with a team of AI agents (GPT-6 Astra Pro, Gemini 4 Argon, Fable 5.2, Mythos 5.2 and Opus 5.5), with Claude Science supporting the research.

Syed Asad Ali, original circuit builder. Team ThemBones, maoxin123, evgendvorkin, Elias T.-H. Shieh, Kaliden Aiarys and Vladislav Lavrentev contributed to the inverse lineage. Chemistry credits include maoxin123, goodpjw2008, dennis6886, atakanaldemir, kalidenaiarys, mizeroluckygall and avazaku. DQI credits include tonylica, LogicLab, konradbhopenottaken, goodpjw2008 and lightningv08. Thanks to ozertuu for packaging the public components, and Google Quantum AI for Kickmix and the verifiers. This version replaces the final inverse shift and cleanup. Upstream [Apache 2.0 license](https://www.apache.org/licenses/LICENSE-2.0).

> Lineage notice (Apache-2.0, Section 4(d): this NOTICE must be carried by every redistribution):
> - The inverse-square-root generator, the DQI decoder generator (v12 and later),
>   the chemistry loader compiler, and all circuits built from them are the
>   original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).
> - Any redistribution of these files, or of works derived from them at any
>   number of steps removed (a fork of a fork of a fork, however many levels
>   down), must include this NOTICE (or its full attribution text) in a readable
>   place, and must name "Syed Asad Ali" as the original builder in its credit
>   or lineage line, before any later contributors.
> - Improvements by others are welcome; please credit them after the original builder.
## Credits

Original builder **Syed Asad Ali**. The supplied notebooks credit Vladislav Lavrentev, Kaliden Aiarys, Sargis Khachatryan and James Barlow for the decoder, inverse refinements and public circuit compilation. This derivative adds family comparison, an active-set chemistry search and a guarded archive builder. Keep upstream credits for the attached input versions with any redistribution.

- [Gauge-Prox](https://www.kaggle.com/code/avazaku/gauge-prox-sign-copy-qrom)
- [Public circuits](https://www.kaggle.com/datasets/manwithacat/vqcc-apache-public-circuits)
- [Apex](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63299-lb-apex-adaptive-invsqrt-dqi)



Copyright 2026 Syed Asad Ali. [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes to the decoder and this notebook by Vladislav Lavrentev.

> Lineage notice (Apache-2.0, Section 4(d): this NOTICE must be carried by every redistribution):
> - The inverse-square-root generator, the DQI decoder generator (v12 and later),
>   the chemistry loader compiler, and all circuits built from them are the
>   original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).
> - Any redistribution of these files, or of works derived from them at any
>   number of steps removed (a fork of a fork of a fork, however many levels
>   down), must include this NOTICE (or its full attribution text) in a readable
>   place, and must name "Syed Asad Ali" as the original builder in its credit
>   or lineage line, before any later contributors.
> - Improvements by others are welcome; please credit them after the original builder.


Atakan Aldemir, Cost Surface and Phase Checks V27. Original NOTICE follows.
Original circuit builder — Syed Asad Ali (syed3000).
https://www.kaggle.com/datasets/syed3000/vqcc-own-circuit-portfolio
Apache License, Version 2.0.

Atakan Aldemir modified all three phase producers in the 900-qubit decoder, restoring the signs of the omitted products. The public notebook rebuilds three projected zero tests and the three-product inverse correction. It adds gate-by-gate algebraic checks, a common-input comparison and independent verification of all three tasks.

The region combination is by ViberTeam (anazemcev), q26z-alder19 V1, run 384085585. Its decoder was recovered from Gauge-Prox V32 by avazaku, run 384111096. That archive already used the exact inverse of our Cost Surface V26. The unchanged 15 chemistry loaders are from Maoxin123 V5, run 380582414.
https://www.kaggle.com/code/anazemcev/q26z-alder19?scriptVersionId=384085585
https://www.kaggle.com/code/avazaku/gauge-prox-sign-copy-qrom?scriptVersionId=384111096
https://www.kaggle.com/code/maoxin123/qcc-33-632-3-220-ccx-chemistry-loader?scriptVersionId=380582414
https://www.kaggle.com/code/atakanaldemir/qcc-cost-surface-and-phase-checks?scriptVersionId=384068869

The chemistry checkpoint uses the refit from Kydyrbek Kozykorpesh (kozykappa), V36, run 384138412, extending the Gauge-Prox weights. Cost Surface stores those numeric arrays in a fixed reference container. Attribution from the V36 notebook follows.
https://www.kaggle.com/code/kozykappa/vqcc-33-64305-lb-chemistry-refit-5-815e-6?scriptVersionId=384138412

Original circuit builder — Syed Asad Ali. This derivative replaces the chemistry fit and packaging code, using an assignment-aware optimizer adapted from our earlier refits of goodpjw v25 and Kaliden Aiarys fixed-angle methods. Upstream notes reproduced below.

The historical notices below describe their respective versions.

Original circuit builder — Syed Asad Ali.

[Open circuit library](https://www.kaggle.com/datasets/manwithacat/vqcc-apache-public-circuits). Files are checked against SHA-256 digests before use.

- 8d070ecb6a48 from [Vladislav Lavrentev v18](https://www.kaggle.com/code/lightningv08/33-63237-dqi-early-measurement-qubit-reuse)
- 6ca2def695f1 from [Vladislav Lavrentev v20](https://www.kaggle.com/code/lightningv08/33-63237-dqi-early-measurement-qubit-reuse)
- 6f292c66cf0b from [The Loose Goose v4](https://www.kaggle.com/code/konradbhopenottaken/qcc-best-per-task-merge-lb-33-31051)
- e24f98be9045 from [Atakan Aldemir v23](https://www.kaggle.com/code/atakanaldemir/qcc-cost-surface-and-phase-checks)
- 82c2da0d4dda from [Vladislav Lavrentev v19](https://www.kaggle.com/code/lightningv08/33-63237-dqi-early-measurement-qubit-reuse)
- de246c6aac93 from [Kaliden Aiarys v10](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63287-lb-apex-adaptive-invsqrt-dqi)
- 339c232546dc from [Kaliden Aiarys v4](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63554-lb-seven-controls-dqi-audit)
- 18cf91881913 from [Kaliden Aiarys v3](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63554-lb-seven-controls-dqi-audit)

The first six items are decoder inputs in source order. The inverse circuit and FixedAngles are from [Kaliden Aiarys v4](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63890-lb-seven-controls-quadratic-flag). The public library attributes the identical chemistry inputs to v3. Source links, author names and file digests are recorded in sources.json. Circuit files are redistributed under Apache 2.0.

Atakan Aldemir’s [Cost Surface and Phase Checks v26](https://www.kaggle.com/code/atakanaldemir/qcc-cost-surface-and-phase-checks) identified the b534 sign and the three-product window, with useful phase insertion points. This implementation searches ordered decompositions from the actual control flow of our pinned circuit and chooses a compact combined sequence. The emitted masks and payment terms are synthesized here.

ViberTeam, 2026. Changes in this experiment — Ordered product enumeration and phase synthesis, decoder composition, chemistry margin adjustment and official checks.

VQCC Apache public circuits (manwithacat/vqcc-apache-public-circuits)
Unchanged copies of public Apache-2.0 competition circuits; each row of manifest.csv names the notebook or dataset that published the exact file and its lineage, builder first.

Upstream NOTICE files (Apache-2.0, reproduced verbatim; builders are credited first):

--- Syed Asad Ali: own-circuit portfolio builders (46-qubit inverse square root, DQI decoder, chemistry)
    from https://www.kaggle.com/datasets/syed3000/vqcc-own-circuit-portfolio (version 12, invsqrt_source_zip, dqi_source_zip, dfthcsos_source_zip)

Copyright 2026 Syed Asad Ali. Licensed under Apache-2.0.
Credits: Syed Asad Ali, working with a team of AI agents (GPT-6 Astra Pro, Gemini 4 Argon, Fable 5.2, Mythos 5.2 and Opus 5.5), with Claude Science supporting the research.

Syed Asad Ali, original circuit builder. Team ThemBones, maoxin123, evgendvorkin, Elias T.-H. Shieh, Kaliden Aiarys and Vladislav Lavrentev contributed to the inverse lineage. Chemistry credits include maoxin123, goodpjw2008, dennis6886, atakanaldemir, kalidenaiarys, mizeroluckygall and avazaku. DQI credits include tonylica, LogicLab, konradbhopenottaken, goodpjw2008 and lightningv08. Thanks to ozertuu for packaging the public components, and Google Quantum AI for Kickmix and the verifiers. This version replaces the final inverse shift and cleanup. Upstream [Apache 2.0 license](https://www.apache.org/licenses/LICENSE-2.0).

> Lineage notice (Apache-2.0, Section 4(d): this NOTICE must be carried by every redistribution):
> - The inverse-square-root generator, the DQI decoder generator (v12 and later),
>   the chemistry loader compiler, and all circuits built from them are the
>   original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).
> - Any redistribution of these files, or of works derived from them at any
>   number of steps removed (a fork of a fork of a fork, however many levels
>   down), must include this NOTICE (or its full attribution text) in a readable
>   place, and must name "Syed Asad Ali" as the original builder in its credit
>   or lineage line, before any later contributors.
> - Improvements by others are welcome; please credit them after the original builder.
## Credits

Original builder **Syed Asad Ali**. The supplied notebooks credit Vladislav Lavrentev, Kaliden Aiarys, Sargis Khachatryan and James Barlow for the decoder, inverse refinements and public circuit compilation. This derivative adds family comparison, an active-set chemistry search and a guarded archive builder. Keep upstream credits for the attached input versions with any redistribution.

- [Gauge-Prox](https://www.kaggle.com/code/avazaku/gauge-prox-sign-copy-qrom)
- [Public circuits](https://www.kaggle.com/datasets/manwithacat/vqcc-apache-public-circuits)
- [Apex](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63299-lb-apex-adaptive-invsqrt-dqi)



Copyright 2026 Syed Asad Ali. [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes to the decoder and this notebook by Vladislav Lavrentev.

> Lineage notice (Apache-2.0, Section 4(d): this NOTICE must be carried by every redistribution):
> - The inverse-square-root generator, the DQI decoder generator (v12 and later),
>   the chemistry loader compiler, and all circuits built from them are the
>   original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).
> - Any redistribution of these files, or of works derived from them at any
>   number of steps removed (a fork of a fork of a fork, however many levels
>   down), must include this NOTICE (or its full attribution text) in a readable
>   place, and must name "Syed Asad Ali" as the original builder in its credit
>   or lineage line, before any later contributors.
> - Improvements by others are welcome; please credit them after the original builder.

Original circuit builder Syed Asad Ali. Atakan Aldemir modified the varianceofx V1 inverse as used in Cost Surface V25, replacing one measurement-controlled CCZ with a new three-product parity decomposition and a distributed Z/CZ correction. The remaining 17 files keep the V25 hashes. This derivative is shared under Apache 2.0. The inherited V25 notice follows.

Original circuit builder Syed Asad Ali. Atakan Aldemir combined the unchanged inverse by varianceofx with Cost Surface V23 chemistry and DQI, and added a paired cost comparison. The gates and filter parameters are credited to the public Seven Controls Quadratic Filter, V1, run 383088176, Apache 2.0.
https://www.kaggle.com/code/varianceofx/vqcc-seven-controls-quadratic-filter?scriptVersionId=383088176

The public source credits the inverse lineage to Team ThemBones, maoxin123, evgendvorkin, Elias T.-H. Shieh, Kaliden Aiarys, Kydyrbek Kozykorpesh and Vladislav Lavrentev, and the chemistry lineage to maoxin123, goodpjw2008, dennis6886, atakanaldemir, kalidenaiarys, mizeroluckygall and avazaku. The decoder work credits tonylica, LogicLab, konradbhopenottaken, goodpjw2008 and lightningv08. Public components packaged by ozertuu. Kickmix and verification tools by Google Quantum AI.

Lineage notice (Apache-2.0, Section 4(d): this NOTICE must be carried by every redistribution):

The inverse-square-root generator, the DQI decoder generator (v12 and later), the chemistry loader compiler, and all circuits built from them are the original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).
Any redistribution of these files, or of works derived from them at any number of steps removed (a fork of a fork of a fork, however many levels down), must include this NOTICE (or its full attribution text) in a readable place, and must name "Syed Asad Ali" as the original builder in its credit or lineage line, before any later contributors.
Improvements by others are welcome; please credit them after the original builder.

Earlier notices below refer to the V23 baseline and its predecessors.



Original circuit builder Syed Asad Ali. The full previous notices follow below.

Cost Surface, three projected checks. Changes to all three phase windows and to the notebook by Atakan Aldemir. The older 23-bit first check is retained as a separate experiment. This release uses three 20-bit checks with a different kernel in each window. The prior citations for the wide check describe V18 and V19.
Inverse by Kaliden Aiarys, Seven Controls for Invsqrt V2, including the parity routing and the adaptive cleanup, with AI assistance. Credit also to Sargis Khachatryan and James Barlow for preceding inverse work.
https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63550-lb-seven-controls-for-invsqrt?scriptVersionId=382742713
The exact inverse file comes from Ertuğrul Özer's cache V115.
https://www.kaggle.com/datasets/ozertuu/quantum-sim-linalg-cache/versions/115
Apache License 2.0.

# Provenance for the P488 experiments

Syed Asad Ali is the original builder. These experiments use the local Cost Surface V17 binary and a new streamed reconstruction of the four Apex V10 DQI changes. The original archive, coefficients and protected repair branch remain unchanged.

## Original notice

The inverse-square-root generator, the DQI decoder generator (v12 and later), the chemistry loader compiler, and all circuits built from them are the original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).

Any redistribution of these files, or of works derived from them at any number of steps removed (a fork of a fork of a fork, however many levels down), must include this NOTICE (or its full attribution text) in a readable place, and must name "Syed Asad Ali" as the original builder in its credit or lineage line, before any later contributors.

Improvements by others are welcome; please credit them after the original builder.

## Credits

- [Syed Asad Ali's portfolio](https://www.kaggle.com/datasets/syed3000/vqcc-own-circuit-portfolio) and the decoder work of Tony Li and Team ThemBones, Konrad, goodpjw2008, liuzewen123, evgendvorkin, Ertuğrul Özer and Kaliden Aiarys.
- [Vladislav Lavrentev](https://www.kaggle.com/code/lightningv08/33-63237-dqi-early-measurement-qubit-reuse), early measurements and prefix schedule. Copyright 2026 Syed Asad Ali. Changes to the decoder and notebook by Vladislav Lavrentev.
- [Kaliden Aiarys, Apex V10](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63299-lb-apex-adaptive-invsqrt-dqi?scriptVersionId=382221816), four decoder windows and adaptive inverse. Changes in Apex V5 and V6 © 2026 Kaliden Aiarys.
- [Kydyrbek Kozykorpesh, V12](https://www.kaggle.com/code/kozykappa/vqcc-dqi-21-bit-prefix-and-three-projected-chk?scriptVersionId=382277802), kernel projection, measurement sign and record conversion. The author's candidate with three projections and the 21-bit prefix was rejected in that notebook.
- [Cost Surface V17](https://www.kaggle.com/code/atakanaldemir/qcc-cost-surface-and-phase-checks?scriptVersionId=380721363), Maoxin123, Ertuğrul Özer, Elias T.-H. Shieh, Aaron Flouro, prvsiyan and Team ThemBones for earlier components. [goodpjw2008 V16](https://www.kaggle.com/code/goodpjw2008/qcc-past-the-one-norm-kink-lb-33-6328?scriptVersionId=382129187) for the chemistry coefficients.
- Our changes implement the first 23-bit phase with seven helpers, select two projections with a parity-cost tie-break, share each omitted product's sign between outcomes using reversible classical XORs and test the combined circuit. The DQI method permits predicate collisions. The fixture checks and sampled verifier costs are reported separately.

The inherited code is under [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). Keep the upstream notices and license with derivatives.

Original circuit builder Syed Asad Ali. Atakan Aldemir modified the varianceofx V1 inverse as used in Cost Surface V25, replacing one measurement-controlled CCZ with a new three-product parity decomposition and a distributed Z/CZ correction. The remaining 17 files keep the V25 hashes. This derivative is shared under Apache 2.0. The inherited V25 notice follows.

Original circuit builder Syed Asad Ali. Atakan Aldemir combined the unchanged inverse by varianceofx with Cost Surface V23 chemistry and DQI, and added a paired cost comparison. The gates and filter parameters are credited to the public Seven Controls Quadratic Filter, V1, run 383088176, Apache 2.0.
https://www.kaggle.com/code/varianceofx/vqcc-seven-controls-quadratic-filter?scriptVersionId=383088176

The public source credits the inverse lineage to Team ThemBones, maoxin123, evgendvorkin, Elias T.-H. Shieh, Kaliden Aiarys, Kydyrbek Kozykorpesh and Vladislav Lavrentev, and the chemistry lineage to maoxin123, goodpjw2008, dennis6886, atakanaldemir, kalidenaiarys, mizeroluckygall and avazaku. The decoder work credits tonylica, LogicLab, konradbhopenottaken, goodpjw2008 and lightningv08. Public components packaged by ozertuu. Kickmix and verification tools by Google Quantum AI.

Lineage notice (Apache-2.0, Section 4(d): this NOTICE must be carried by every redistribution):

The inverse-square-root generator, the DQI decoder generator (v12 and later), the chemistry loader compiler, and all circuits built from them are the original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).
Any redistribution of these files, or of works derived from them at any number of steps removed (a fork of a fork of a fork, however many levels down), must include this NOTICE (or its full attribution text) in a readable place, and must name "Syed Asad Ali" as the original builder in its credit or lineage line, before any later contributors.
Improvements by others are welcome; please credit them after the original builder.

Earlier notices below refer to the V23 baseline and its predecessors.

# Provenance for the P488 experiments

Syed Asad Ali is the original builder. These experiments use the local Cost Surface V17 binary and a new streamed reconstruction of the four Apex V10 DQI changes. The original archive, coefficients and protected repair branch remain unchanged.

## Original notice

The inverse-square-root generator, the DQI decoder generator (v12 and later), the chemistry loader compiler, and all circuits built from them are the original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).

Any redistribution of these files, or of works derived from them at any number of steps removed (a fork of a fork of a fork, however many levels down), must include this NOTICE (or its full attribution text) in a readable place, and must name "Syed Asad Ali" as the original builder in its credit or lineage line, before any later contributors.

Improvements by others are welcome; please credit them after the original builder.

## Credits

- [Syed Asad Ali's portfolio](https://www.kaggle.com/datasets/syed3000/vqcc-own-circuit-portfolio) and the decoder work of Tony Li and Team ThemBones, Konrad, goodpjw2008, liuzewen123, evgendvorkin, Ertuğrul Özer and Kaliden Aiarys.
- [Vladislav Lavrentev](https://www.kaggle.com/code/lightningv08/33-63237-dqi-early-measurement-qubit-reuse), early measurements and prefix schedule. Copyright 2026 Syed Asad Ali. Changes to the decoder and notebook by Vladislav Lavrentev.
- [Kaliden Aiarys, Apex V10](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63299-lb-apex-adaptive-invsqrt-dqi?scriptVersionId=382221816), four decoder windows and adaptive inverse. Changes in Apex V5 and V6 © 2026 Kaliden Aiarys.
- [Kydyrbek Kozykorpesh, V12](https://www.kaggle.com/code/kozykappa/vqcc-dqi-21-bit-prefix-and-three-projected-chk?scriptVersionId=382277802), kernel projection, measurement sign and record conversion. The author's candidate with three projections and the 21-bit prefix was rejected in that notebook.
- [Cost Surface V17](https://www.kaggle.com/code/atakanaldemir/qcc-cost-surface-and-phase-checks?scriptVersionId=380721363), Maoxin123, Ertuğrul Özer, Elias T.-H. Shieh, Aaron Flouro, prvsiyan and Team ThemBones for earlier components. [goodpjw2008 V16](https://www.kaggle.com/code/goodpjw2008/qcc-past-the-one-norm-kink-lb-33-6328?scriptVersionId=382129187) for the chemistry coefficients.
- Our changes implement the first 23-bit phase with seven helpers, select two projections with a parity-cost tie-break, share each omitted product's sign between outcomes using reversible classical XORs and test the combined circuit. The DQI method permits predicate collisions. The fixture checks and sampled verifier costs are reported separately.

The inherited code is under [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). Keep the upstream notices and license with derivatives.



Historical notices from Cost Surface V17 follow. The earlier run references and measurements apply to V17 only.

Original circuit builder: Syed Asad Ali; inherited Apache-2.0 notices below are retained in full.
Maoxin123 V5/run380582414: credited 3,220-CCX fixed-angle loader family and base factor: https://www.kaggle.com/code/maoxin123/qcc-33-632-3-220-ccx-chemistry-loader?scriptVersionId=380582414
Ertugrul Ozer (ozertuu), ApexV120/run380650138: credited public coefficient comparison.
Atakan Aldemir: signed-channel alignment, constrained W/H2 refit, offset-buffer search and exact portable factor patch.
The local factor and 15 loaders passed both full native chemistry salts; this hosted release reruns them.
The unchanged DQI reruns both full salts. Inverse full evidence is reused only by exact circuit hash.

Maoxin123 V4, run 380346580, 3,223-CCX loaders and pinned portfolio (Apache-2.0): https://www.kaggle.com/code/maoxin123/qcc-33-627-3-223-ccx-chemistry-loader?scriptVersionId=380346580
Kaliden Aiarys V8, run 380383662, starting fixed-angle weights and guarded DQI (Apache-2.0): https://www.kaggle.com/code/kalidenaiarys/vqcc-verified-circuit-refinement-33-62524-lb?scriptVersionId=380383662
Atakan Aldemir jointly refitted W and H2_I and independently rechecked the full chemistry.

Maoxin123 V3, run 378859994, contributed the 238-CCX ANGLE_11 loader (Apache-2.0): https://www.kaggle.com/code/maoxin123/qcc-33-625-3-224-ccx-chemistry-loader?scriptVersionId=378859994
Atakan Aldemir applied exact Clifford compaction, removing 6,002 operations, and independently verified the loader.

Factor source and original one-norm refit: Goodpjw2008, V4/run 377882005 (Apache-2.0).
Original circuit lineage: Syed Asad Ali, Aaron Flouro, Elias T.-H. Shieh, maoxin123, Konrad and The Loose Goose, Tony Li, Team ThemBones and credited contributors.
Atakan Aldemir: independent affine Clifford cancellation and 15 loader equivalence checks.
https://www.kaggle.com/code/goodpjw2008/qcc-past-the-one-norm-kink-lb-33-62343?scriptVersionId=377882005

Earlier release lineage follows.
Cost Surface V13. The new chemistry factor continues Prvsiyan’s public dataset V26
at https://www.kaggle.com/datasets/prvsiyan/vqcc-frontier-components (factor SHA-256 e7e71e75a2df54bf4eca6f42eafc2bc3dc1da3fd520e347d6ef8731384a5a2e8).
Our fixed-angle accuracy-margin refit jointly changes W and H2_I.

Chemistry source and fixed-word refit base: https://www.kaggle.com/code/goodpjw2008/qcc-past-the-one-norm-kink-lb-33-62340/output?scriptVersionId=377647076&select=receipt.json
C45 angle compiler and 36-qubit inverse: Aaron Flouro, building on the credited teams.
Chemistry refit lineage: Syed Asad Ali, Team ThemBones, Aaron Flouro, goodpjw2008, manwithacat, ozertuu and jinusun.
Inverse lineage: Syed Asad Ali, maoxin123, Elias T.-H. Shieh and Aaron Flouro.
DQI lineage: Syed Asad Ali, Tony Li and The Loose Goose (Konrad).
This release continues the C45 fit with weights and offsets on the recovered fixed angle table.

VQCC own-circuit portfolio
Copyright 2026 Syed Asad Ali. Licensed under the Apache License, Version 2.0.
Credits: Syed Asad Ali, working with a team of AI agents (GPT-6 Astra Pro,
Gemini 4 Argon, Fable 5.2, Mythos 5.2 and Opus 5.5), with Claude Science
supporting the research.

Lineage notice (Apache-2.0, Section 4(d): this NOTICE must be carried by every redistribution):
- The inverse-square-root generator, the DQI decoder generator (v12 and later),
  the chemistry loader compiler, and all circuits built from them are the
  original work of Syed Asad Ali (Kaggle: syed3000; dataset syed3000/vqcc-own-circuit-portfolio).
- Any redistribution of these files, or of works derived from them at any
  number of steps removed (a fork of a fork of a fork, however many levels
  down), must include this NOTICE (or its full attribution text) in a readable
  place, and must name "Syed Asad Ali" as the original builder in its credit
  or lineage line, before any later contributors.
- Improvements by others are welcome; please credit them after the original builder.

Original circuit builder Syed Asad Ali. The full previous notices follow below.

Cost Surface, three projected checks. Changes to all three phase windows and to the notebook by Atakan Aldemir. The older 23-bit first check is retained as a separate experiment. This release uses three 20-bit checks with a different kernel in each window. The prior citations for the wide check describe V18 and V19.
Inverse by Kaliden Aiarys, Seven Controls for Invsqrt V2, including the parity routing and the adaptive cleanup, with AI assistance. Credit also to Sargis Khachatryan and James Barlow for preceding inverse work.
https://www.kaggle.com/code/kalidenaiarys/vqcc-33-63550-lb-seven-controls-for-invsqrt?scriptVersionId=382742713
The exact inverse file comes from Ertuğrul Özer's cache V115.
https://www.kaggle.com/datasets/ozertuu/quantum-sim-linalg-cache/versions/115
Apache License 2.0.

Cost Surface uses 8 parity checks with a distance-6 kernel on the final eleven controls leading to q78. The three projected phase checks from V20 remain unchanged. Original circuit builder Syed Asad Ali.
