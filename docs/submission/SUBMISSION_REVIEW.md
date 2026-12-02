# Submission Review: PPT Presentation & Academic Project Report

**Project:** AI Career and Skill-Gap Advisor  
**Review Date:** 2026-12-02  
**Reviewed Artifacts:**
- Uploaded 8-slide PowerPoint Presentation
- Uploaded 42-page PDF Project Report

---

## 1. PPT Presentation Review (8 Slides)

- **Overall Quality:** Clean, concise, and technically accurate.
- **Team Members:** Shivam Mishra, Ayush Kumar, and Jheel Kumar Dey are listed on Slide 1 and Slide 8.
- **Semantic Network:** Slide 3 and Slide 7 accurately describe **Interactive 2D** (no outdated 3D references).
- **Symbolic Reasoning:** Slide 5 accurately covers Forward Chaining (known/missing facts, IF-THEN rules, inferred facts vs. recommendations) and Backward Chaining (`SATISFIED`, `MISSING`, `BLOCKED`, `INVALID`, consolidated shared dependencies).
- **Learning Path:** Slide 6 accurately describes NetworkX topological sorting with deterministic ordering.
- **Verification:** Slide 7 accurately reports `20 tests passed` (`python -m pytest -v`) and `10 audit items: PASS`.
- **Minor Note:** Slide 4 uses an illustrative edge label (`supports`, `required for`), which is clearly labeled as illustrative.

---

## 2. Project Report Review (42 Pages)

- **Structure & Academic Formatting:** Well-structured 13 chapters + References + Appendix, with actual application screenshots in Chapter 8 (Pages 27–33).
- **Team Members:** Shivam Mishra, Ayush Kumar, and Jheel Kumar Dey are listed on Page 1 and Appendix A.3 (Pages 41–42) with accurate, distinct roles.
- **Semantic Network:** Accurately described as **Interactive 2D Plotly** throughout (Pages 6, 11, 13, 22, 30–31, 36, 39) with no 3D references.
- **Algorithms & UI:** Chapters 6–8 accurately reflect `evaluate_rule()`, `forward_chain()`, `backward_chain()`, `analyze_skill_gap()`, `generate_learning_path()`, and the 5 Streamlit tabs.

---

## 3. Technical Accuracy Review & Required Corrections

The following **outdated numbers and omissions** were found in the **42-page PDF Project Report** when compared against the actual codebase:

1. **Outdated Production Rule Count (9 vs. 12):**
   - **Found on:** Pages 6, 13, 15, 17, 19, 37, 39, and 41.
   - **Issue:** The report states **9 production rules**, but `data/knowledge_base.json` actually contains **12 production rules** (`R1`–`R12`).
   - **Correction:** Update "9 production rules" to **12 production rules** (`R1`–`R12`).

2. **Outdated Test Count & Execution Time (9 vs. 20):**
   - **Found on:** Pages 35, 39, and 41.
   - **Issue:** The report states **9 automated test cases (`9 passed in 0.71s`)**, but `tests/test_symbolic_ai.py` actually contains **20 automated test cases (`20 passed in 0.87s`)**.
   - **Correction:** Update test count to **20 passed** (`python -m pytest -v`).

3. **Missing `src/graph_visualizer.py` Module:**
   - **Found on:** Table 4.1 (Pages 13–14) and Appendix A.2 (Page 41).
   - **Issue:** `src/graph_visualizer.py` (which implements `prepare_graph_data()` and `build_2d_figure()` for the 2D Plotly Semantic Network) is omitted from the module table and directory tree.
   - **Correction:** Add `src/graph_visualizer.py` to Table 4.1 and Appendix A.2.

4. **Blank Page:**
   - **Found on:** Page 12 (completely blank).
   - **Correction:** Remove the extra page break before Chapter 4.

---

## 4. Final Submission Checklist

- [x] All 3 team members listed in both PPT and Report.
- [x] Semantic Network described as 2D-only in both PPT and Report.
- [x] Forward Chaining, Backward Chaining, Skill-Gap Analysis, and Topological Learning Path accurately explained.
- [x] Actual application screenshots included in Report Chapter 8.
- [ ] Update PDF Report rule count from `9` to `12`.
- [ ] Update PDF Report test count from `9 passed in 0.71s` to `20 passed in 0.87s`.
- [ ] Add `src/graph_visualizer.py` to PDF Report Table 4.1 and Appendix A.2.
- [ ] Remove blank Page 12 in PDF Report.

