# Inference Engine Improvement Report

**Project:** AI Career and Skill-Gap Advisor  
**Date:** 2026-12-02  

---

## 1. Problems Identified
1. **Forward Chaining Trace:** Previously lacked explicit `IF` condition strings, evaluated `WorkingMemory` values, simple English explanations, and separation between initial known/missing facts and inferred facts vs. recommendations.
2. **Backward Chaining:** Previously repeated shared prerequisite subtrees, lacked `BLOCKED` (cycle) and `INVALID` (unknown skill) statuses, and did not produce a consolidated unique dependency list.
3. **Learning Path Generation:** Used `nx.topological_sort` without deterministic tie-breaking and lacked per-step explanations (`reason`).
4. **Reasoning Summary:** Lacked a consolidated summary with explicit readiness formula (`matched / total * 100`).

## 2. Changes Implemented
- **`src/rules.py`:** Added `missing_skills` to `WorkingMemory`, added `RuleEvaluation` dataclass and `evaluate_rule_detailed()` returning `if_condition`, `evaluated_values`, `matched_reason`, and `explanation`.
- **`src/inference_engine.py`:**
  - Enhanced `ForwardChainingResult` with `initial_known_facts`, `initial_missing_facts`, `evaluated_rules`, and `structured_recommendations` (`RecommendationDetail`).
  - Enhanced `BackwardChainingNode` with `SATISFIED`, `MISSING`, `BLOCKED`, `INVALID` statuses, `logic_operator="AND"`, `achievable`, `is_shared_reference`, and `get_consolidated_dependencies()`.
  - Added `ReasoningSummary` and `build_reasoning_summary()`.
- **`src/learning_path.py`:** Switched to `nx.lexicographical_topological_sort(induced)` for deterministic tie-breaking and added `reason` to `LearningStep`.
- **`app.py`:** Updated **Inference & Rules** and **Learning Roadmap** tabs to display the 8-section reasoning presentation, shared-node indicators, consolidated dependencies, and readiness formula.
- **`tests/test_symbolic_ai.py`:** Added 6 new test functions covering shared prerequisites, satisfied/invalid/circular backward-chaining goals, deterministic learning paths, and separation of inferred facts from recommendations.

## 3. Files Modified
- `src/rules.py`
- `src/inference_engine.py`
- `src/learning_path.py`
- `app.py`
- `tests/test_symbolic_ai.py`

## 4. Test Results
- **Command:** `python -m pytest -v`
- **Result:** **18 passed in 0.44s** (0 failed, 0 skipped).

## 5. Remaining Limitations
- All prerequisite relationships in `data/knowledge_base.json` use `AND` semantics; `OR` prerequisite alternatives are not yet modeled in the JSON schema.
- Interactive Streamlit browser rendering was not manually executed in this session.

