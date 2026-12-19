# QCC 33.632 | 3,220-CCX Chemistry Loader (`244,114,636`) & `1e-6` BLAS Safety Margin

> **A Note to Fellow Competitors / 致各位参赛选手**
>
> This notebook is shared openly for technical transparency, reproducibility, and community discussion — **we do not recommend copy-pasting and re-submitting it verbatim**. Simply duplicating public submissions does not move the science forward and risks converging onto identical vulnerabilities on private test salts. **Independent thinking matters most**: we encourage every competitor to study the underlying structural mechanisms, challenge existing assumptions, and build original improvements of your own.
>
> 本笔记本公开分享仅供技术交流与可复现验证，**不建议原样复制粘贴提交**——保持独立思考、探索真正属于自己的结构性突破才是最重要的。

---

### What Changed in Version 5 (`3,223 -> 3,220 CCX/pass`, `-106,366` Chemistry Cost vs Version 4 `33.62697`)

Building on Version 4 (`3,223 CCX/pass`, official public LB **`33.62697`**), Version 5 completes the **4-batch `N_{v2}` `P = 95` nullspace cascade** across all remaining `lb = 3` chemistry angle-loader batches (`k = 0, 1, 5, 7`), cutting total angle-loader cost from **`3,224 -> 3,220 CCX/pass`** (`T_total: 12,870 -> 12,862`, `Q_total = 405`) while maintaining an explicit **`1e-6` BLAS safety margin**:

- **4-batch `N_{v2}` `P = 95` cascade (`k in {0, 1, 5, 7}`, ours)**: Extending the `u1`-only rank-constrained GF(2) nullspace synthesis (`0` `v2` changes, `0` `lb = 4` cascade) cuts `k = 7: 240 -> 239`, `k = 5: 240 -> 239`, `k = 1: 240 -> 239`, and `k = 0: 245 -> 244` (with free-slot `q_118` protection for `b6` `delta_quad`), alongside our `k = 11: 238 CCX` loader and zero-CCX-tax control-bracketed `k = 2: 205 CCX` loader.
- **Per-batch CCX (`3,220.0` total, `0` local/peephole redundancies across all `15/15` circuits)**: **`k=0: 244`**, **`k=1: 239`**, `k=2: 205`, `k=3: 200`, `k=4: 205`, **`k=5: 239`**, `k=6: 205`, **`k=7: 239`**, `k=8: 205`, `k=9: 199`, `k=10: 199`, **`k=11: 238`**, `k=12: 205`, `k=13: 199`, `k=14: 199` (`9/15` `lb = 4` loaders verbatim from the base bundle).
- **Smooth active-manifold `(W, W_rc)` polish with `1e-6` BLAS safety margin (`submission.npz`, ours)**: `lambda_eff = 46.863021893 Ha`, `error_1 = 0.019998590 <= 0.019999`, `error_2 = 0.019998817 <= 0.019999`, `E_gap = 3.914899233 >= 3.914899`, `1T` vs `4T` OpenBLAS max drift = `2.15e-16`.
- **Verified `dfthcsos` cost (`3` salts x `64` shots = `234,048` shots)**: **`244,114,635.98`** (**`-106,365.82 pts`** below Version 4's `244,221,001.80`, and **`-144,355.95 pts`** below Version 3's `244,258,991.93`).
- **Projected Public LB**: **`~33.63185`** (**`+0.00488 GM`** over Version 4's official `33.62697`, pairing our `3,220-CCX` chemistry with `invsqrt 19ac00a3` and `kalidenaiarys`'s guarded `dqi d856de9b`).

All 18 files of `submission.zip` are reconstructed deterministically with exact SHA-256 verification and checked live below with the three unmodified official competition verifiers.

## Live Official Verification (All Three Tasks, Unmodified Verifiers)

## Package `submission.zip` & Attribution

## License & Credits (Apache-2.0)

Licensed under the **Apache License, Version 2.0**.

- **Syed Asad Ali** is the original builder of the inverse-square-root generator, the DQI decoder generator, and the chemistry loader compiler lineage ([VQCC own circuit portfolio](https://www.kaggle.com/datasets/syed3000/vqcc-own-circuit-portfolio), Apache-2.0). Per his upstream NOTICE, his original builder credit is carried first.
- **`invsqrt` (`19ac00a3`, 36 qubits)**: **Aaron Flouro**'s team (`aaronflouro/vqcc-33-62172-bundle`, Apache-2.0), built on **Elias T.-H. Shieh**'s deferred phase repair and **maoxin123**'s 36-qubit `c52e0b94`; upstream **Syed Asad Ali**, **Team ThemBones**, and contributors.
- **`dqi` (`d856de9b`, 900 qubits)**: **kalidenaiarys**'s guarded measurement-based uncomputation ([VQCC | Verified Circuit Refinement](https://www.kaggle.com/code/kalidenaiarys/vqcc-verified-circuit-refinement-33-62524-lb), Apache-2.0, `349` byte splices embedded as published via **goodpjw2008**'s `qcc-past-the-one-norm-kink-lb-33-62524`, Apache-2.0) on **goodpjw2008**'s `0af13d33` and **Konrad**'s `3fb3bafb` (`konradbhopenottaken/qcc-light-mu-selector-dqi`, Apache-2.0); upstream **Tony Li (tonylica)**, **Syed Asad Ali**, **SomeJoint (Agniv Banerjee)**, **David Pilny**, **Areeb Ali**, **dennis6886**, and contributors.
- **`dfthcsos` (`3,220 CCX/pass`, `1e-6` BLAS-safe `46.8630219 Ha`, `244,114,635.98`)**: **maoxin123** (4-batch `N_{v2}` `P = 95` nullspace cascade reducing `k = 0: 245->244`, `k = 1: 240->239`, `k = 5: 240->239`, `k = 7: 240->239`, plus `k = 11: 239->238`, zero-CCX-tax control-bracketing on `k = 2`, and `1e-6` BLAS-safe active-manifold `(W, W_rc)` polish), built on **Aaron Flouro**'s 9 unchanged `lb = 4` loaders and base table (`aaronflouro/vqcc-33-62172-bundle`, Apache-2.0), **goodpjw2008**, **Team ThemBones**, **Syed Asad Ali**, **prvsiyan**, **ozertuu**, **jinusun**, and **kozykappa**.
