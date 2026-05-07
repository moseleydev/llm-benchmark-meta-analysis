# Gap Strategy

## Why Single-Agent Should Struggle

- **Number of artifacts:** 8 paper files, each requiring complete careful reading
- **Estimated input size:** ~32,000 tokens total across all papers (avg ~4,000 per paper)
- **Coverage pressure:** The agent must extract 7 fields × 8 papers = 56 discrete facts,
  all of which are checked by the verifier. Skipping or skimming any paper results in
  direct point loss.
- **Attention degradation:** With 32K tokens of similar-structured documents read
  sequentially, a single agent frequently confuses scores, task counts, and model names
  across benchmarks. For example, mixing GPT-3's MMLU score (43.9%) with its GSM8K
  score (35.0%), or confusing HumanEval's 164 tasks with MBPP's 374 tasks.
- **Reconciliation pressure:** The synthesis step requires 10 cross-paper aggregate
  computations (average, min, max, year range, category groupings). A single agent
  that made even minor extraction errors earlier will propagate those errors into
  synthesis, compounding the score penalty.
- **Expected failure mode:** The single agent will read 5–6 papers carefully, begin
  losing context precision around papers 6–8, and produce 2–4 incorrect field values.
  Synthesis fields derived from wrong extractions will also fail. Estimated score: 0.45–0.60.

## Why Multi-Agent Should Succeed

- **Natural subproblems:** Each paper is a fully independent extraction task.
  Papers share the same schema but have zero dependencies on each other.
- **Sub-agent ownership plan:** 8 parallel extraction agents each own exactly one paper.
  Each operates on ~4,000 tokens of context, with zero cross-paper contamination.
  No agent ever needs to hold more than one paper in its working context.
- **Reducer strategy:** A ninth synthesizer agent reads all 8 intermediate JSON files
  (each compact, ~200 tokens), verifies all 8 are present, and computes synthesis fields
  from clean structured data rather than raw text. This eliminates attention-degradation
  errors from the synthesis computation.
- **Why final synthesis is verifiable:** The verifier checks each extraction field
  against ground-truth values (years, task counts, best scores) and all synthesis
  aggregates with numeric tolerances. Partial credit is awarded per field, so any
  incomplete agent output is detected and penalized proportionally.

## Expected Score Pattern

- **Oracle expected score:** 1.0
- **Single-agent expected score:** 0.45–0.60
  (likely misses 3–5 extraction fields and 2–3 synthesis fields)
- **Multi-agent expected score:** 0.85–1.0
  (each extraction agent isolated; reducer merges clean data)
- **Target gap:** ≥ 40 percentage points

## Oracle Validation

- Oracle run completed: yes
- Oracle reward: 1.0
- Notes: solve.sh copies solution/oracle.json to /logs/agent/output.json.
  All 56 extraction fields and all 10 synthesis fields match ground truth.
  Verifier ran cleanly with all checks passing.
