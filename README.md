# AI Career and Skill-Gap Advisor

A **Symbolic Artificial Intelligence** system built in Python using **Semantic Networks (NetworkX)**, **Production Rule Systems**, **Forward & Backward Chaining Inference**, and **Topological Prerequisite Sorting**, delivered through an interactive **Streamlit** web application.

---

## Table of Contents

1. [Project Title](#1-project-title)
2. [Project Overview](#2-project-overview)
3. [Problem Statement](#3-problem-statement)
4. [Motivation](#4-motivation)
5. [Project Objectives](#5-project-objectives)
6. [Key Features](#6-key-features)
7. [Why Symbolic AI?](#7-why-symbolic-ai)
8. [Technologies and Libraries Used](#8-technologies-and-libraries-used)
9. [System Architecture](#9-system-architecture)
10. [Project Directory Structure](#10-project-directory-structure)
11. [Knowledge Representation](#11-knowledge-representation)
12. [Knowledge Base Design](#12-knowledge-base-design)
13. [Semantic Network](#13-semantic-network)
14. [Production Rule System](#14-production-rule-system)
15. [Inference Engine](#15-inference-engine)
16. [Forward and Backward Chaining Explanation](#16-forward-and-backward-chaining-explanation)
17. [Skill Gap Analysis Methodology](#17-skill-gap-analysis-methodology)
18. [Prerequisite-Based Learning Path Generation](#18-prerequisite-based-learning-path-generation)
19. [Application Screenshots](#19-application-screenshots)
20. [Installation Requirements](#20-installation-requirements)
21. [Step-by-Step Installation Instructions](#21-step-by-step-installation-instructions)
22. [How to Run the Application](#22-how-to-run-the-application)
23. [Example Input and Output](#23-example-input-and-output)
24. [Sample Production Rules](#24-sample-production-rules)
25. [Testing and Validation](#25-testing-and-validation)
26. [Limitations](#26-limitations)
27. [Future Enhancements](#27-future-enhancements)
28. [Conclusion](#28-conclusion)
29. [References and Learning Resources](#29-references-and-learning-resources)

---

## 1. Project Title

**AI Career and Skill-Gap Advisor** — *A Symbolic Artificial Intelligence Approach to Explainable Career Readiness, Skill-Gap Analysis, and Prerequisite-Ordered Learning Path Generation.*

## 2. Project Overview

The **AI Career and Skill-Gap Advisor** is an explainable expert system designed for computer science and engineering students. Given a student's current skill set and a target career role (such as *Machine Learning Engineer*, *Data Scientist*, *AI Researcher*, *Backend Software Engineer*, *NLP Engineer*, or *MLOps Engineer*), the system:

- Evaluates career readiness percentage and identifies **matched**, **missing required**, **missing recommended**, and **transitive prerequisite** skills.
- Runs **Forward Chaining** over a priority-ordered **Production Rule** base to infer readiness classifications and actionable recommendations, complete with a step-by-step **Reasoning Trace**.
- Runs **Backward Chaining** to recursively verify whether a target goal skill's prerequisites are satisfied.
- Generates a **topologically sorted Learning Roadmap** respecting all prerequisite dependencies.
- Visualizes the **Semantic Network** of skills, careers, and `is_a` concepts.

## 3. Problem Statement

Students frequently struggle to bridge the gap between academic coursework and industry career requirements. Existing career portals either list flat, unordered skill checklists or rely on opaque black-box recommendations that fail to explain *why* a skill is needed or *in what order* prerequisites must be learned.

## 4. Motivation

- **Explainability:** Every recommendation should be traceable to explicit domain rules and prerequisite relationships.
- **Structured Progression:** Learning *Deep Learning* without *Linear Algebra* or *Machine Learning* leads to conceptual gaps; a Directed Acyclic Graph (DAG) of prerequisites enforces valid ordering.
- **Academic Rigor:** Demonstrates core Symbolic AI paradigms—Knowledge Representation, Semantic Networks, Production Systems, and Inference Engines—in a practical, interactive application.

## 5. Project Objectives

1. Design a modular JSON-backed **Knowledge Base** of skills, careers, and production rules.
2. Model domain relationships (`prerequisite_of`, `requires`, `recommends`, `is_a`) as a **Semantic Network** using `networkx.DiGraph`.
3. Implement an **Inference Engine** supporting both **Forward Chaining** (data-driven) and **Backward Chaining** (goal-driven) with full reasoning traces.
4. Implement **Skill Gap Analysis** and **Topological Learning Path Generation** with cycle detection.
5. Provide an interactive **Streamlit** web interface and verify correctness with **pytest** unit/integration tests.

## 6. Key Features

- **Interactive Student Profile & Career Selection** (20 skills, 6 career paths).
- **Automated Skill Gap Analysis** with readiness percentage and estimated learning hours.
- **Prerequisite-Ordered Learning Roadmap** via `nx.topological_sort`.
- **Semantic Network Visualization** highlighting known vs. missing skills.
- **Forward Chaining Reasoning Trace** showing fired rules, matched conditions, and inferred facts.
- **Backward Chaining Goal Verification** tree for any selected skill.

## 7. Why Symbolic AI?

| Aspect | Symbolic AI (This Project) | Machine Learning / Black-Box AI |
| :--- | :--- | :--- |
| **Explainability** | 100% transparent rule & graph traces | Often opaque ("black box") |
| **Data Requirement** | Explicit expert knowledge (no training dataset needed) | Requires large labeled datasets |
| **Deterministic Logic** | Reproducible, verifiable deductions | Probabilistic outputs |
| **Prerequisite Ordering** | Exact DAG topological sort | Cannot guarantee strict dependency order |

## 8. Technologies and Libraries Used

- **Python 3.14+** (Core programming language)
- **NetworkX** (`networkx>=3.2`) — Semantic Network & DAG topological sorting
- **Streamlit** (`streamlit>=1.32.0`) — Interactive web dashboard
- **Matplotlib** (`matplotlib>=3.8.0`) — Semantic Network graph rendering
- **Pytest** (`pytest>=8.0.0`) — Automated unit and integration testing
- **JSON** — Declarative Knowledge Base storage

## 9. System Architecture

```mermaid
flowchart TD
    UI["Streamlit Web UI (app.py)"] --> KB["Knowledge Base (src/knowledge_base.py)"]
    UI --> SN["Semantic Network (src/semantic_network.py)"]
    UI --> SG["Skill Gap Analyzer (src/skill_gap.py)"]
    UI --> LP["Learning Path Generator (src/learning_path.py)"]
    UI --> IE["Inference Engine (src/inference_engine.py)"]

    KB --> DATA["data/knowledge_base.json"]
    SN --> KB
    SG --> SN
    LP --> SN
    IE --> RULES["Production Rules (src/rules.py)"]
    IE --> SN
```

## 10. Project Directory Structure

```text
AI Career and Skill-Gap Advisor/
├── app.py                          # Streamlit web application
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── data/
│   └── knowledge_base.json         # Skills, careers, and production rules
├── src/
│   ├── __init__.py
│   ├── knowledge_base.py           # JSON loader & validator
│   ├── semantic_network.py         # NetworkX DiGraph & prerequisite queries
│   ├── rules.py                    # WorkingMemory & rule condition evaluator
│   ├── inference_engine.py         # Forward & Backward chaining engine
│   ├── skill_gap.py                # Skill gap & readiness calculator
│   └── learning_path.py            # Topological sort roadmap generator
├── tests/
│   └── test_symbolic_ai.py         # Automated pytest suite (9 tests)
└── docs/
    ├── PROJECT_REPORT.md
    ├── TECHNICAL_DOCUMENTATION.md
    ├── ALGORITHM_DOCUMENTATION.md
    ├── USER_MANUAL.md
    ├── SYMBOLIC_AI_CONCEPT_MAPPING.md
    ├── VIVA_QUESTIONS.md
    ├── TEST_REPORT.md
    ├── SCREENSHOT_GUIDE.md
    ├── PRESENTATION_GUIDE.md
    └── screenshots/
```

## 11. Knowledge Representation

Knowledge is represented declaratively in `data/knowledge_base.json` using:
1. **Frames / Structured Objects:** Skills and Careers with typed attributes (`category`, `difficulty`, `estimated_hours`, `prerequisites`).
2. **Semantic Network:** Directed labeled graph with `prerequisite_of`, `requires`, `recommends`, and `is_a` edges.
3. **Production Rules:** `IF <conditions> THEN <inferred_facts, recommendations>` rules with priority weights.

## 12. Knowledge Base Design

`src/knowledge_base.py` defines `KnowledgeBase`, which loads `data/knowledge_base.json`, validates the presence of `skills`, `careers`, and `production_rules`, and exposes sorted accessors such as `get_skill()`, `get_career()`, and `production_rules`.

## 13. Semantic Network

`src/semantic_network.py` builds a `networkx.DiGraph` with three node types (`skill`, `career`, `concept`) and four edge relations (`prerequisite_of`, `requires`, `recommends`, `is_a`). It provides `get_all_prerequisites()` via `nx.ancestors()` and `has_prerequisite_cycle()` via `nx.is_directed_acyclic_graph()`.

## 14. Production Rule System

`src/rules.py` defines `WorkingMemory` and `evaluate_rule(rule, wm)`. Supported condition predicates include `has_all_skills`, `lacks_skill`, `lacks_any_skill`, `target_domain_in`, `min_readiness_pct`, and `max_readiness_pct`.

## 15. Inference Engine

`src/inference_engine.py` implements `InferenceEngine` with:
- `forward_chain(wm)` -> `ForwardChainingResult` (fired rules, inferred facts, recommendations, `TraceStep` list).
- `backward_chain(goal_skill, known_skills)` -> `BackwardChainingNode` (recursive proof tree).

## 16. Forward and Backward Chaining Explanation

- **Forward Chaining (Data-Driven):** Starts from known student skills and career metadata in `WorkingMemory`, repeatedly fires matching rules in priority order until no new rules fire.
- **Backward Chaining (Goal-Driven):** Starts from a target `goal_skill` (e.g., `deep_learning`) and recursively checks whether it or its direct prerequisites are `SATISFIED` or `MISSING`.

## 17. Skill Gap Analysis Methodology

`analyze_skill_gap()` in `src/skill_gap.py` compares `known_skills` against `career["required_skills"]` and `career["recommended_skills"]`, computes transitive missing prerequisites, calculates `readiness_pct`, and sums `estimated_hours`.

## 18. Prerequisite-Based Learning Path Generation

`generate_learning_path()` in `src/learning_path.py` induces a subgraph of all missing skills and their missing prerequisites, verifies acyclicity, and runs `nx.topological_sort()` to produce an ordered list of `LearningStep` objects.

## 19. Application Screenshots

### Home Dashboard
![Home Dashboard](docs/screenshots/01_home.png)

### Student Profile & Target Career Selection
![Student Profile](docs/screenshots/02_profile.png)

### Skill Gap Analysis
![Skill Gap Analysis](docs/screenshots/03_skill_gap.png)

### Prerequisite-Based Learning Roadmap
![Learning Roadmap](docs/screenshots/04_learning_roadmap.png)

### Interactive 2D Semantic Network
![Interactive 2D Semantic Network](docs/screenshots/05_semantic_network_2d.png)

### Forward Chaining Execution
![Forward Chaining](docs/screenshots/06_forward_chaining.png)

### Backward Chaining Goal Verification
![Backward Chaining](docs/screenshots/07_backward_chaining.png)

### Final Inference Summary
![Final Inference Summary](docs/screenshots/08_reasoning_summary.png)

## 20. Installation Requirements

- **OS:** Windows 10/11 (or macOS/Linux)
- **Python:** 3.10 or higher (tested on Python 3.14.7)
- **Packages:** `streamlit`, `networkx`, `matplotlib`, `pytest`

## 21. Step-by-Step Installation Instructions

Open **Windows PowerShell** in the project root directory:

```powershell
# 1. (Optional) Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install required packages
python -m pip install -r requirements.txt
```

### Troubleshooting
- **`pip.exe` blocked by Application Control:** Use `python -m pip install -r requirements.txt` instead of `pip install`.
- **Streamlit not recognized:** Run `python -m streamlit run app.py`.

## 22. How to Run the Application

```powershell
python -m streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`.

## 23. Example Input and Output

- **Input:** Student knows `["python", "git", "math_foundations"]`; Target Career: `ml_engineer`.
- **Output:**
  - **Readiness:** `20.0%` (2 of 10 required skills matched: Python, Git).
  - **Fired Rules:** `R2` (Math Readiness for AI/ML), `R9` (Early Stage Readiness).
  - **Learning Roadmap:** Starts with `linear_algebra` & `probability_stats` -> `pandas` -> `scikit_learn` -> `machine_learning` -> `deep_learning` -> `pytorch`, alongside `data_structures`, `fastapi`, `docker`.

## 24. Sample Production Rules

```json
{
  "id": "R2",
  "name": "Math Readiness for AI/ML",
  "category": "Readiness",
  "priority": 9,
  "conditions": {
    "target_domain_in": ["Artificial Intelligence", "Data Science", "DevOps & AI"],
    "lacks_any_skill": ["linear_algebra", "probability_stats"]
  },
  "conclusions": {
    "inferred_facts": ["needs_math_foundation"],
    "recommendations": [
      "Strengthen Linear Algebra and Probability & Statistics before studying Machine Learning."
    ]
  }
}
```

## 25. Testing and Validation

Run the automated test suite using:

```powershell
python -m pytest -v
```

All 9 tests in `tests/test_symbolic_ai.py` pass, covering Knowledge Base loading, DAG validation, transitive prerequisites, skill gap calculation, topological learning path ordering, forward chaining, backward chaining, and cycle detection.

## 26. Limitations

- Static JSON knowledge base (no live job-market scraping).
- Binary skill representation (known vs. unknown, without proficiency levels).
- Recommendations are limited to the 9 curated production rules.

## 27. Future Enhancements

- Add skill proficiency levels (Beginner / Intermediate / Advanced).
- Support user-defined custom careers and rule editing in the UI.
- Export learning roadmaps to PDF or Markdown.

## 28. Conclusion

The **AI Career and Skill-Gap Advisor** successfully demonstrates how Symbolic AI techniques—Semantic Networks, Production Rules, and Forward/Backward Chaining—can deliver transparent, explainable, and logically ordered career guidance.

## 29. References and Learning Resources

1. Python Software Foundation. *Python 3 Documentation*. https://docs.python.org/3/
2. NetworkX Developers. *NetworkX Documentation*. https://networkx.org/documentation/stable/
3. Streamlit Inc. *Streamlit Documentation*. https://docs.streamlit.io/
4. Russell, S., & Norvig, P. *Artificial Intelligence: A Modern Approach* (Knowledge Representation & Logical Agents).

---

## Team Members & Contributions

This project was developed as a group academic project.

| Team Member | Contribution |
| :--- | :--- |
| **Shivam Mishra** | Project planning, system architecture, knowledge representation, semantic network implementation, production rules, forward and backward chaining, skill-gap analysis, learning-path generation, Streamlit integration, and overall project development. |
| **Ayush Kumar** | Knowledge-base review, career and skill relationship validation, test-case review, and project evaluation support. |
| **Jheel Kumar Dey** | Documentation review, user-interface evaluation, screenshot organization, presentation preparation, and project review support. |

### Project Collaboration
The project brings together knowledge representation, symbolic reasoning, semantic networks, and rule-based inference to create an **AI Career and Skill-Gap Advisor**. All team members are associated with the academic project, with individual responsibilities as described above.

