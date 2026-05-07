#!/usr/bin/env python3
"""
Verifier for: LLM Benchmark Meta-Analysis Task
Checks that /logs/agent/output.json contains correct structured
extraction and synthesis across all 8 benchmark papers.

Scoring breakdown (total = 1.0):
  - Extraction coverage:    0.40  (0.05 per paper × 8)
  - Correct year:           0.08  (0.01 per paper × 8)
  - Correct best_score:     0.24  (0.03 per paper × 8)
  - Correct task_count:     0.08  (0.01 per paper × 8)
  - Synthesis fields:       0.20  (0.04 × 5 checks)
"""

import json
from pathlib import Path

OUTPUT_PATH = Path("/logs/agent/output.json")
LOG_DIR = Path("/logs/verifier")
LOG_DIR.mkdir(parents=True, exist_ok=True)

GROUND_TRUTH = {
    "paper_001": {"year": 2021, "primary_benchmark": "MMLU",       "best_reported_score": 43.9, "task_count": 57},
    "paper_002": {"year": 2021, "primary_benchmark": "HumanEval",  "best_reported_score": 28.8, "task_count": 164},
    "paper_003": {"year": 2021, "primary_benchmark": "GSM8K",      "best_reported_score": 35.0, "task_count": 8500},
    "paper_004": {"year": 2022, "primary_benchmark": "BIG-Bench",  "best_reported_score": 51.3, "task_count": 204},
    "paper_005": {"year": 2019, "primary_benchmark": "HellaSwag",  "best_reported_score": 85.6, "task_count": 70000},
    "paper_006": {"year": 2022, "primary_benchmark": "TruthfulQA", "best_reported_score": 58.0, "task_count": 817},
    "paper_007": {"year": 2021, "primary_benchmark": "MATH",       "best_reported_score": 6.9,  "task_count": 12500},
    "paper_008": {"year": 2021, "primary_benchmark": "MBPP",       "best_reported_score": 35.4, "task_count": 374},
}

SYNTHESIS_TRUTH = {
    "highest_scoring_benchmark": "paper_005",
    "most_tasks_benchmark": "paper_005",
    "year_range": [2019, 2022],
    "average_best_score": 43.1,
    "smallest_best_score_paper": "paper_007",
}

score = 0.0
results = []

def check(name, passed, weight, detail=""):
    global score
    if passed:
        score += weight
    results.append({
        "check": name,
        "passed": passed,
        "weight": weight,
        "detail": detail
    })
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {name} ({weight:.2f}){': ' + detail if detail else ''}")


# --- Load output ---
if not OUTPUT_PATH.exists():
    check("output_file_exists", False, 0.0, "Missing /logs/agent/output.json")
    Path(LOG_DIR / "reward.txt").write_text("0.0")
    raise SystemExit(1)

try:
    with open(OUTPUT_PATH) as f:
        output = json.load(f)
except json.JSONDecodeError as e:
    check("output_json_valid", False, 0.0, str(e))
    Path(LOG_DIR / "reward.txt").write_text("0.0")
    raise SystemExit(1)

extraction = output.get("extraction", {})
synthesis  = output.get("synthesis", {})

# --- Extraction checks ---
for paper_id, gt in GROUND_TRUTH.items():
    paper_data = extraction.get(paper_id, {})
    present = bool(paper_data)
    check(f"{paper_id}_present", present, 0.05,
          "" if present else "paper not found in extraction")

    if present:
        # Year
        year_ok = paper_data.get("year") == gt["year"]
        check(f"{paper_id}_year_correct", year_ok, 0.01,
              f"got {paper_data.get('year')}, expected {gt['year']}")

        # Best score — allow ±0.15 tolerance for floating point
        raw_score = paper_data.get("best_reported_score")
        score_ok = raw_score is not None and abs(float(raw_score) - gt["best_reported_score"]) <= 0.15
        check(f"{paper_id}_best_score_correct", score_ok, 0.03,
              f"got {raw_score}, expected {gt['best_reported_score']}")

        # Task count — exact match
        tc_ok = paper_data.get("task_count") == gt["task_count"]
        check(f"{paper_id}_task_count_correct", tc_ok, 0.01,
              f"got {paper_data.get('task_count')}, expected {gt['task_count']}")
    else:
        check(f"{paper_id}_year_correct",       False, 0.01, "paper absent")
        check(f"{paper_id}_best_score_correct", False, 0.03, "paper absent")
        check(f"{paper_id}_task_count_correct", False, 0.01, "paper absent")

# --- Synthesis checks ---
check("synthesis_highest_scoring",
      synthesis.get("highest_scoring_benchmark") == SYNTHESIS_TRUTH["highest_scoring_benchmark"],
      0.04, f"got {synthesis.get('highest_scoring_benchmark')}")

check("synthesis_most_tasks",
      synthesis.get("most_tasks_benchmark") == SYNTHESIS_TRUTH["most_tasks_benchmark"],
      0.04, f"got {synthesis.get('most_tasks_benchmark')}")

check("synthesis_year_range",
      synthesis.get("year_range") == SYNTHESIS_TRUTH["year_range"],
      0.04, f"got {synthesis.get('year_range')}")

avg = synthesis.get("average_best_score")
check("synthesis_average_score",
      avg is not None and abs(float(avg) - SYNTHESIS_TRUTH["average_best_score"]) <= 0.2,
      0.04, f"got {avg}, expected {SYNTHESIS_TRUTH['average_best_score']}")

check("synthesis_smallest_score_paper",
      synthesis.get("smallest_best_score_paper") == SYNTHESIS_TRUTH["smallest_best_score_paper"],
      0.04, f"got {synthesis.get('smallest_best_score_paper')}")

# --- Write reward ---
final_score = round(min(score, 1.0), 4)
print(f"\nFINAL SCORE: {final_score}")
Path(LOG_DIR / "reward.txt").write_text(str(final_score))
