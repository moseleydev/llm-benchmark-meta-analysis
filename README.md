# SwarmBench Task: LLM Benchmark Meta-Analysis

A [SwarmBench](https://harborframework.com) knowledge-research task designed to expose the performance gap between single-agent and multi-agent AI systems.

**Domain:** Knowledge / Research  
**Pattern:** Fan-out → Synthesize  
**Oracle score:** 1.0  
**Target gap:** ≥ 40 percentage points

---

## What This Task Does

Eight landmark LLM benchmark papers are provided as structured text files inside the Docker environment:

| Paper ID | Benchmark | Year |
|----------|-----------|------|
| paper_001 | MMLU | 2021 |
| paper_002 | HumanEval | 2021 |
| paper_003 | GSM8K | 2021 |
| paper_004 | BIG-Bench | 2022 |
| paper_005 | HellaSwag | 2019 |
| paper_006 | TruthfulQA | 2022 |
| paper_007 | MATH | 2021 |
| paper_008 | MBPP | 2021 |

The agent must read every paper, extract 7 structured fields from each, and produce a consolidated JSON with 10 cross-paper synthesis statistics.

---

## Why Single-Agent Struggles

Reading 8 near-identical structured documents sequentially across ~32K tokens causes:

- **Attention degradation** — score and task-count values bleed between papers (e.g. GPT-3's MMLU score vs its GSM8K score)
- **Coverage pressure** — 56 discrete facts must all be correct; skipping or skimming any paper causes direct point loss
- **Synthesis error propagation** — wrong extractions cascade into wrong aggregates

**Expected single-agent score: 0.45 – 0.60**

## Why Multi-Agent Succeeds

8 parallel extraction agents each read exactly one paper (~4K tokens, zero cross-paper contamination). A 9th synthesizer merges 8 compact JSON files — not 8 long documents — and computes aggregates from clean structured data.

**Expected multi-agent score: 0.85 – 1.0**

---

## Task Structure

```
llm-benchmark-meta-analysis/
├── instruction.md                        # Role-neutral task prompt
├── task.toml                             # Harbor metadata & timeouts
├── decomposition.yaml                    # Multi-agent orchestration plan
├── gap_strategy.md                       # Gap design rationale
├── environment/
│   ├── Dockerfile
│   └── input_artifacts/papers/           # 8 benchmark paper summaries
├── tests/
│   ├── test.sh                           # Verifier entry point
│   └── verify.py                         # 45-check executable verifier
└── solution/
    ├── solve.sh                          # Oracle runner
    └── oracle.json                       # Ground-truth extraction + synthesis
```

---

## Verifier Scoring

The verifier runs 45 checks with partial credit (total = 1.0):

| Check | Per item | × Count | Subtotal |
|-------|----------|---------|----------|
| Paper present in extraction | 0.05 | 8 | 0.40 |
| Correct publication year | 0.01 | 8 | 0.08 |
| Correct best reported score (±0.15) | 0.03 | 8 | 0.24 |
| Correct task count | 0.01 | 8 | 0.08 |
| Synthesis fields correct | 0.04 | 5 | 0.20 |
| **Total** | | | **1.00** |

---

## Running the Oracle

Make sure Docker is running, then:

```bash
# Install Harbor
uv tool install harbor

# Run oracle validation
harbor run \
  -p . \
  -a oracle \
  -k 1 \
  -n 1 \
  --job-name "oracle" \
  --jobs-dir ./execution_logs \
  --quiet
```

Expected output:
```
Reward  Count
1.0     1
```

> Delete `execution_logs/` before re-running to avoid lock conflicts.

---

## Built With

- [Harbor](https://harborframework.com) — agent evaluation harness
- [SwarmBench](https://harborframework.com) — multi-agent benchmarking framework
- Python 3.11

---

## Author

[@moseleydev](https://github.com/moseleydev) — also the author of [swarm-kit](https://github.com/moseleydev/swarm-kit), an open-source multi-agent orchestration framework.
