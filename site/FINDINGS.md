# Chunk Ledger

A CPU audit of candidate partition boundaries in Chimera's released collaborative scoring implementation, accompanied by authored score-table replays.

The pinned source formula produced unsupported spans in 3,256 of 8,192 declared requests: 264 had an empty span, and 2,992 had a reversed or out-of-range boundary. The cohort crosses candidate counts 1–256 with requested chunk counts 1–32. These counts describe this exhaustive finite grid, not the frequency of failures in real searches. No CUDA failure was executed or observed. An out-of-range boundary here means outside the logical N-candidate range; it does not establish that every such read exceeds the allocated workspace.

For example, N=5 with four chunks yields [0,2), [2,4), [4,5), [6,5). The released source accesses offsets at these boundaries and launches each chunk; the last span is reversed. N=6 with four chunks instead ends with the empty [6,6). The validator accepts positive chunk counts and does not impose divisibility. This is a source-expression counterexample, not a complete device-level diagnosis.

Both balanced integer boundaries and the minimal safe ceiling control produced valid partitions in all 8,192 requests. Balanced boundaries are floor(i*N/c), where c=min(requested,N). Adjacent endpoints coincide, the first is zero, the last is N, and N/c≥1 ensures every width is positive. The minimal control retains ceiling-sized spans, omits nonpositive spans and uses the resulting chunk count for quota progression. Neither result establishes complete program safety.

Balanced partitioning did not consistently reduce scoring work. Across 1,764 authored replays it used fewer token-dot coordinates than the minimal safe control in 20 cases, the same in 1,616 and more in 128. The exact mean balanced-minus-control difference was 692224/441 coordinates, about +1,569.67; differences ranged from −28,672 to +86,016. Work is sum(selected token lengths) × 32 query tokens × 128 coordinates, a declared operation model rather than a timing. Returned sets changed in 96 cases. Those changes are not measured recall gains or losses: no natural-corpus ground truth is used.

Among the 1,476 replays whose original spans were valid, balanced used less work in 19, the same in 1,375 and more in 82, with mean difference 412672/369 coordinates. Original unsafe rows are retained as unsupported, without invented scores. The paper already acknowledges redundant full-bit scoring due to chunking; this study does not claim to discover that phenomenon.

The source already sorts candidates by partial score before chunking. The replay preserves that order and uses four frozen coarse-score profiles, independently fixed full-score ranks, three token-length profiles and distinct integer scores. It tests partition effects on the selected union. It does not run RaBitQ, ColBERT, index generation, GPU concurrency, memory transfer, an external corpus or the authors' benchmark.

The paper reports up to 59.48× throughput versus PLAID under its 8-bit, 0.99-recall setting (Table 2). Its 4-bit 0.95 setting has a different maximum. Neither is a result of this local study.

Validation covered all 8,192 boundary records and 1,764 replay records using separately written membership/rank checks, seven analytic fixtures, 12 invalid inputs and eight rejected corruptions. A clean second local run reproduced all 1,766 scientific files byte for byte. Python runtime is shared by producer and checker; the checker is not an independent compiler, GPU implementation or physical experiment. Fresh Linux reproduction and browser/deployment verification are separate pending checks until recorded.

Sources: https://arxiv.org/abs/2608.23553v2 ; https://github.com/iidyc/Chimera/tree/f6c3a7925924283fc0bc4da64ce78f9cf129bca6 . Full scope and frozen protocol are in SOURCE_LEDGER.md and PROTOCOL.md.
