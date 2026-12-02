# Presentation Guide (8–10 Slides)

## Slide Structure & Speaking Notes

1. **Slide 1: Title Slide** — *AI Career and Skill-Gap Advisor (Symbolic AI)* | B.Tech Project Submission.
2. **Slide 2: Problem Statement & Motivation** — Why students struggle with unordered skill lists and why explainable Symbolic AI is needed.
3. **Slide 3: System Architecture** — Show the 4-layer architecture (JSON KB -> NetworkX Semantic Network -> Inference Engine -> Streamlit UI).
4. **Slide 4: Knowledge Representation** — Explain `data/knowledge_base.json` (20 skills, 6 careers, 9 production rules).
5. **Slide 5: Semantic Network** — Show `06_semantic_network.png`; explain `prerequisite_of`, `requires`, `recommends`, `is_a` edges.
6. **Slide 6: Production Rules & Inference Engine** — Explain Forward Chaining (`TraceStep`) and Backward Chaining (`BackwardChainingNode`).
7. **Slide 7: Skill Gap & Topological Learning Path** — Explain `nx.topological_sort()` and cycle detection (`PrerequisiteCycleError`).
8. **Slide 8: Live Demo / Screenshots** — Walk through `01_home_dashboard.png`, `04_skill_gap_analysis.png`, `05_learning_roadmap.png`.
9. **Slide 9: Testing & Results** — Show `09_test_execution_output.png` (`9 passed in 0.71s`).
10. **Slide 10: Conclusion & Future Scope** — Summarize Symbolic AI benefits and future enhancements (proficiency levels, PDF export).

