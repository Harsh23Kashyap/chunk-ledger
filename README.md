# Chunk Ledger

Inspect candidate partition boundaries and saved synthetic scoring decisions in a bounded CPU study of Chimera, the multi-vector retrieval work of Yanqi Chen, Juelin Liu, Alexandra Meliou and Xiao Yan.

The released integer formula produced unsupported spans in 3,256 of 8,192 declared configurations. Balanced boundaries and a minimal safe ceiling control passed the same grid. Balanced scheduling used less coordinate work in 20 of 1,764 authored replays, the same in 1,616 and more in 128. These are finite source-expression and score-table results. No CUDA failure, throughput, model inference or natural-corpus recall was measured.

The app opens an actual saved configuration, compares all spans, replays cumulative full-bit selections and exports complete case JSON or a document CSV. Source order is already partial-score descending; this study does not introduce that ordering. The serial reference has no overlap and is not a latency control.

Website destination: https://harsh23kashyap.github.io/chunk-ledger/ . Publication verification is recorded separately after the exact release passes deployment and hosted checks. Source paper: https://arxiv.org/abs/2608.23553v2 . Pinned implementation: https://github.com/iidyc/Chimera/tree/f6c3a7925924283fc0bc4da64ce78f9cf129bca6 . No endorsement or affiliation is implied.

Use Python 3.12 or newer and Node.js for the syntax check. No Python packages or GPU are required:

```sh
python3 study/run.py --out analysis/reproduced
python3 study/check.py analysis/reproduced
python3 study/controls.py
python3 tools/build.py
python3 tools/verify.py
python3 -m http.server 8000 --directory site
```

Open http://localhost:8000 . The build copies the retained original results into the app. A new calculation goes to the explicitly chosen output directory and does not silently replace the original.

The prospective protocol and input seal were committed before implementation and scoring. Root seal: 2f4890efced422342745dc4353e9de55cbb79749 . A clerical line-count correction was committed before implementation as 9c20cad; both histories are retained. Inputs and PROTOCOL.md did not change. All 1,766 scientific files matched a clean local rerun. Independent validation checked all boundary and replay records, seven analytic fixtures, 12 invalid inputs and eight planted corruptions. The checker shares the Python runtime, but uses separate per-position membership and rank-counting logic.

See FINDINGS.md, PROTOCOL.md, SOURCE_LEDGER.md and QA.md for denominators, limitations and test scope. Upstream code and paper figures were inspected privately and are not redistributed. Only this independent implementation, authored inputs, outputs and site are included. Professional contact details and outreach records remain private. No issue, patch, email or other contact has been sent.
