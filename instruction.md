# LLM Benchmark Meta-Analysis

## Background

Eight landmark papers that introduced or evaluated major large language model
benchmarks are provided in `/input_artifacts/papers/`. Each file (`paper_001.txt`
through `paper_008.txt`) contains a structured summary of one benchmark paper,
including benchmark details, model results, and stated limitations.

## Task

Extract structured information from every paper and produce a consolidated
comparative analysis.

## Required Output

Write a single JSON file to `/logs/agent/output.json` with the following schema:

```json
{
  "extraction": {
    "<paper_id>": {
      "title": "<full paper title>",
      "year": <integer publication year>,
      "primary_benchmark": "<benchmark name>",
      "models_evaluated": ["<model name>", ...],
      "best_reported_score": <float, the headline best score in the paper>,
      "task_count": <integer, number of tasks/problems/questions in the benchmark>,
      "key_limitation": "<one-sentence summary of the primary stated limitation>"
    }
  },
  "synthesis": {
    "highest_scoring_benchmark": "<paper_id of the benchmark with the highest best_reported_score>",
    "most_tasks_benchmark": "<paper_id of the benchmark with the most tasks>",
    "math_reasoning_papers": ["<paper_id>", ...],
    "code_synthesis_papers": ["<paper_id>", ...],
    "year_range": [<earliest year>, <latest year>],
    "average_best_score": <float, mean of all best_reported_score values, rounded to 1 decimal>,
    "largest_task_count_paper": "<paper_id>",
    "smallest_best_score_paper": "<paper_id of paper with the lowest best_reported_score>",
    "papers_from_2021": ["<paper_id>", ...],
    "multi_domain_benchmarks": ["<paper_id>", ...]
  }
}
```

## Success Criteria

- All 8 papers (`paper_001` through `paper_008`) must appear in `extraction`.
- Every `extraction` entry must include all required fields with correct values.
- `best_reported_score` must match the primary/headline score stated in the paper.
- `task_count` must match the number of tasks, problems, or questions in the benchmark.
- All `synthesis` fields must be derived correctly from the full set of extractions.
- Output must be valid JSON at `/logs/agent/output.json`.

## Constraints

- Read every paper file. Do not skip any.
- Use only information stated in the paper files. Do not supplement with external knowledge.
- `best_reported_score` is the score of the best-performing model in the paper's primary
  reported setting (e.g., few-shot or fine-tuned headline result), as a percentage.
- `task_count` refers to the number of benchmark items (tasks, questions, or problems),
  not the number of models.
- `average_best_score` should be the mean of all 8 `best_reported_score` values,
  rounded to one decimal place.
