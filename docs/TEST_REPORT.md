# Test Report

## 1. Testing Objectives
Verify the correctness, graph integrity, inference accuracy, and error handling of all Symbolic AI modules in `src/` using automated `pytest` tests.

## 2. Testing Environment
- **OS:** Windows (win32)
- **Python:** 3.14.7
- **Test Runner:** `pytest 9.2.0`
- **Command Executed:** `python -m pytest -v`

## 3. Test Cases & Actual Results

| # | Test Case (`tests/test_symbolic_ai.py`) | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `test_knowledge_base_loads_successfully` | `>=20` skills, `>=6` careers, `>=9` rules loaded | Loaded 20 skills, 6 careers, 9 rules | **PASS** |
| 2 | `test_missing_knowledge_base_raises_error` | Raises `KnowledgeBaseError` | Raised `KnowledgeBaseError` | **PASS** |
| 3 | `test_semantic_network_is_dag` | `is_dag == True`, `skill_nodes >= 20`, `career_nodes >= 6` | Verified acyclic DAG | **PASS** |
| 4 | `test_transitive_prerequisites_for_deep_learning` | Includes `machine_learning`, `linear_algebra`, `probability_stats`, `math_foundations` | All 4 transitive prerequisites returned | **PASS** |
| 5 | `test_skill_gap_analysis_beginner_profile` | `python` matched, `machine_learning` missing, `0 < readiness < 50` | `readiness_pct = 20.0%`, hours > 0 | **PASS** |
| 6 | `test_learning_path_respects_prerequisites` | `math_foundations < linear_algebra < machine_learning < deep_learning < pytorch` | Strict topological order preserved | **PASS** |
| 7 | `test_forward_chaining_fires_expected_rules` | Fires `R2`, `R3`, `R9`; infers `strong_cs_foundation` | Fired `R2`, `R3`, `R9`; 3+ trace steps | **PASS** |
| 8 | `test_backward_chaining_goal_verification` | `deep_learning` marked `MISSING` with child sub-goals | Returned `MISSING` tree with children | **PASS** |
| 9 | `test_cycle_detection_in_learning_path` | Raises `PrerequisiteCycleError` on artificial cycle | Raised `PrerequisiteCycleError` | **PASS** |

## 4. Final Verification Summary
- **Total Tests:** 20 (9 core + 11 advanced inference & 2D graph visualizer tests in `tests/test_symbolic_ai.py`)
- **Passed:** 20
- **Failed:** 0
- **Execution Time:** 0.79s (`python -m pytest -v`)

