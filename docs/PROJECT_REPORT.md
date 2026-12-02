# ACADEMIC PROJECT REPORT: AI CAREER AND SKILL-GAP ADVISOR

**Course:** B.Tech — Symbolic Artificial Intelligence  
**Project Title:** AI Career and Skill-Gap Advisor  

### Team Members & Contributions

| Team Member | Contribution |
| :--- | :--- |
| **Shivam Mishra** | Project planning, system architecture, knowledge representation, semantic network implementation, production rules, forward and backward chaining, skill-gap analysis, learning-path generation, Streamlit integration, and overall project development. |
| **Ayush Kumar** | Knowledge-base review, career and skill relationship validation, test-case review, and project evaluation support. |
| **Jheel Kumar Dey** | Documentation review, user-interface evaluation, screenshot organization, presentation preparation, and project review support. |

---

## CHAPTER 1: INTRODUCTION

### 1.1 Introduction to Artificial Intelligence
Artificial Intelligence (AI) is the branch of computer science concerned with building systems capable of performing tasks that typically require human intelligence, such as reasoning, problem-solving, decision-making, and knowledge representation.

### 1.2 Introduction to Symbolic AI
Symbolic AI (also known as Classical AI or Good Old-Fashioned AI) represents knowledge explicitly using human-readable symbols, logical rules, and structured graphs. Unlike statistical machine learning, Symbolic AI performs deterministic, explainable reasoning over formal knowledge bases.

### 1.3 Project Background
University students often face uncertainty when planning their technical learning journey. While they may know a few programming languages, they lack clarity on how their current skills map to target industry roles and in what order missing prerequisites should be learned.

### 1.4 Problem Statement
To design and implement an explainable **AI Career and Skill-Gap Advisor** using Symbolic AI techniques—specifically Semantic Networks, Production Rule Systems, and Forward/Backward Chaining—that evaluates a student's readiness for a target career, identifies missing skills, and generates a prerequisite-ordered learning roadmap.

### 1.5 Project Objectives
1. Represent 20 technical skills, 6 career roles, and 9 production rules in a structured JSON Knowledge Base (`data/knowledge_base.json`).
2. Model skill prerequisites, career requirements, and `is_a` taxonomies in a NetworkX Semantic Network (`src/semantic_network.py`).
3. Implement an Inference Engine (`src/inference_engine.py`) supporting Forward Chaining and Backward Chaining with step-by-step reasoning traces.
4. Generate topologically sorted learning roadmaps (`src/learning_path.py`) with cycle detection.
5. Deliver an interactive web interface using Streamlit (`app.py`) and validate all modules with `pytest` (`tests/test_symbolic_ai.py`).

### 1.6 Project Scope
The system covers 6 computer science and AI career tracks (*Machine Learning Engineer*, *Data Scientist*, *AI Researcher*, *Backend Software Engineer*, *NLP Engineer*, and *MLOps Engineer*) and 20 foundational-to-advanced skills.

---

## CHAPTER 2: LITERATURE AND CONCEPTUAL BACKGROUND

### 2.1 Symbolic AI
Symbolic AI manipulates high-level symbols (e.g., `"python"`, `"machine_learning"`, `"needs_math_foundation"`) according to explicit syntactic and semantic rules.

### 2.2 Types of Knowledge
- **Declarative Knowledge:** Facts about skills, prerequisites, and career requirements stored in `data/knowledge_base.json`.
- **Procedural Knowledge:** Inference algorithms (`forward_chain`, `backward_chain`, `generate_learning_path`) in `src/`.
- **Structural / Relational Knowledge:** Directed edges (`prerequisite_of`, `requires`, `recommends`, `is_a`) in `SemanticNetwork`.

### 2.3 Knowledge Representation
Knowledge is represented using a hybrid of **Frames/Objects** (JSON dictionaries with attributes), **Semantic Networks** (`networkx.DiGraph`), and **Production Rules** (`IF-THEN` structures).

### 2.4 Knowledge Acquisition
Domain knowledge was curated from standard B.Tech Computer Science curricula and industry role specifications, encoding realistic prerequisite chains (e.g., `math_foundations` -> `linear_algebra` -> `machine_learning` -> `deep_learning` -> `pytorch`).

### 2.5 Knowledge Engineering Process
1. Domain scoping (6 careers, 20 skills).
2. Schema design (`skills`, `careers`, `production_rules`).
3. Graph modeling and acyclicity verification (DAG).
4. Rule authoring with priority ordering.
5. Validation via automated unit tests.

### 2.6 Semantic Networks
A Semantic Network is a graph where nodes represent concepts/entities and directed edges represent semantic relationships. In `src/semantic_network.py`, nodes have `node_type` (`skill`, `career`, `concept`) and edges have `relation` (`prerequisite_of`, `requires`, `recommends`, `is_a`).

### 2.7 Production Systems
A Production System consists of a **Rule Base** (`production_rules`), **Working Memory** (`WorkingMemory` dataclass), and a **Rule Interpreter** (`evaluate_rule` + `forward_chain`).

### 2.8 Inference Engines
An Inference Engine applies logical rules to Working Memory to deduce new facts:
- **Forward Chaining:** Data-driven reasoning from known facts to conclusions.
- **Backward Chaining:** Goal-driven reasoning from a target skill back to its prerequisites.

---

## CHAPTER 3: SYSTEM ANALYSIS

### 3.1 Existing System
Conventional career guidance relies on static checklists, blog posts, or black-box ML recommenders that do not model prerequisite dependencies or provide rule-level explanations.

### 3.2 Limitations of Existing Approaches
- No enforcement of prerequisite learning order.
- Lack of transparency ("why was this recommended?").
- Inability to verify goal readiness recursively.

### 3.3 Proposed System
A modular Symbolic AI web application that combines a JSON Knowledge Base, NetworkX Semantic Network, Production Rule Inference Engine, and Topological Sort Roadmap Generator.

### 3.4 Advantages of Proposed System
- 100% explainable reasoning traces.
- Guaranteed prerequisite ordering via DAG topological sort.
- Zero training data required; deterministic and reproducible.

### 3.5 Functional Requirements
- Select current student skills and target career.
- Compute readiness percentage, matched skills, missing skills, and transitive prerequisites.
- Generate an ordered learning roadmap.
- Visualize the career-specific Semantic Network.
- Display Forward Chaining trace and Backward Chaining proof tree.

### 3.6 Non-Functional Requirements
- **Modularity:** Clear separation between data, graph, rules, inference, and UI.
- **Reliability:** Cycle detection (`PrerequisiteCycleError`) and schema validation (`KnowledgeBaseError`).
- **Usability:** Responsive Streamlit interface.

### 3.7 Hardware and Software Requirements
- **Hardware:** Standard PC/Laptop with 4 GB+ RAM.
- **Software:** Windows 10/11, Python 3.10+ (tested on 3.14.7), `streamlit`, `networkx`, `matplotlib`, `pytest`.

---

## CHAPTER 4: SYSTEM DESIGN

### 4.1 Overall System Architecture
The system follows a layered architecture:
1. **Data Layer:** `data/knowledge_base.json`
2. **Knowledge & Graph Layer:** `src/knowledge_base.py`, `src/semantic_network.py`
3. **Reasoning Layer:** `src/rules.py`, `src/inference_engine.py`, `src/skill_gap.py`, `src/learning_path.py`
4. **Presentation Layer:** `app.py` (Streamlit)

### 4.2 Module Description
- `src/knowledge_base.py`: Loads and validates JSON knowledge.
- `src/semantic_network.py`: Builds `nx.DiGraph` and queries ancestors/descendants.
- `src/rules.py`: Defines `WorkingMemory` and `evaluate_rule()`.
- `src/inference_engine.py`: Implements `forward_chain()` and `backward_chain()`.
- `src/skill_gap.py`: Computes `SkillGapReport`.
- `src/learning_path.py`: Generates `LearningStep` list via `nx.topological_sort()`.

### 4.3 Data Flow Diagram
```mermaid
flowchart LR
    User["Student Input (Skills + Career)"] --> SG["analyze_skill_gap()"]
    SG --> WM["WorkingMemory"]
    WM --> FC["forward_chain()"]
    SG --> LP["generate_learning_path()"]
    User --> BC["backward_chain()"]
    FC --> UI["Streamlit Dashboard"]
    LP --> UI
    BC --> UI
```

### 4.4 System Workflow
1. Load `KnowledgeBase` and construct `SemanticNetwork`.
2. Accept student's `known_skills` and `target_career`.
3. Run `analyze_skill_gap()` to compute readiness and missing skills.
4. Run `generate_learning_path()` to sort missing skills topologically.
5. Populate `WorkingMemory` and run `forward_chain()` for recommendations and trace.
6. Render results in Streamlit tabs.

### 4.5 Knowledge Base Structure
Top-level keys: `skills` (20 entries), `careers` (6 entries), `production_rules` (9 entries).

### 4.6 Semantic Network Design
Directed graph `nx.DiGraph` with `prerequisite_of`, `requires`, `recommends`, and `is_a` edges.

### 4.7 Production Rule Design
Each rule has `id`, `name`, `category`, `priority`, `description`, `conditions`, and `conclusions`.

### 4.8 Inference Engine Design
`InferenceEngine` iterates over priority-sorted rules in `forward_chain()` until fixed point, and recursively decomposes prerequisites in `backward_chain()`.

### 4.9 Prerequisite Dependency Graph
A subgraph of `SemanticNetwork` containing only `skill` nodes and `prerequisite_of` edges, verified to be a Directed Acyclic Graph (DAG).

---

## CHAPTER 5: IMPLEMENTATION

### 5.1 Development Environment
Developed on Windows using Python 3.14.7, PowerShell, and `pytest` 9.2.0.

### 5.2 Technologies Used
Python, NetworkX 3.7, Streamlit 1.64.0, Matplotlib 3.11.2, Pytest 9.2.0.

### 5.3 Knowledge Base Implementation
`KnowledgeBase.load()` verifies file existence, parses JSON, and checks for `skills`, `careers`, and `production_rules`.

### 5.4 Semantic Network Implementation
`SemanticNetwork._build_graph()` adds skill, concept, and career nodes and typed edges. `get_all_prerequisites()` uses `nx.ancestors()`.

### 5.5 Production Rule Implementation
`evaluate_rule()` checks `has_all_skills`, `lacks_skill`, `lacks_any_skill`, `target_domain_in`, `min_readiness_pct`, and `max_readiness_pct`.

### 5.6 Inference Engine Implementation
`forward_chain()` records `TraceStep` objects for every fired rule. `backward_chain()` returns a `BackwardChainingNode` tree with `SATISFIED` or `MISSING` status.

### 5.7 Skill Gap Analysis
`analyze_skill_gap()` computes `readiness_pct = (len(matched_required) / len(required)) * 100.0` and sums `estimated_hours` across all missing skills and transitive prerequisites.

### 5.8 Learning Path Generation
`generate_learning_path()` builds an induced subgraph of missing skills and runs `nx.topological_sort(induced)`.

### 5.9 Streamlit Interface
`app.py` provides a sidebar for profile/career selection and 5 tabs: Dashboard, Skill Gap Analysis, Learning Roadmap, Semantic Network, and Inference & Rules.

### 5.10 Important Source Code Explanations
All core modules use Python `dataclasses` for clean, typed data transfer (`WorkingMemory`, `TraceStep`, `ForwardChainingResult`, `BackwardChainingNode`, `SkillGapReport`, `LearningStep`).

---

## CHAPTER 6: TESTING AND RESULTS

### 6.1 Testing Methodology
Unit and integration testing using `pytest` covering valid inputs, error handling, graph properties, rule firing, and cycle detection.

### 6.2 Test Environment
Windows, Python 3.14.7, `pytest 9.2.0`.

### 6.3 Test Cases and Expected Results
9 automated test cases in `tests/test_symbolic_ai.py` (detailed in [docs/TEST_REPORT.md](TEST_REPORT.md)).

### 6.4 Actual Test Results
All 9 tests passed (`9 passed in 0.71s`).

### 6.5 Application Screenshots
Refer to [docs/SCREENSHOT_GUIDE.md](SCREENSHOT_GUIDE.md) and `docs/screenshots/`.

### 6.6 Sample Student Profiles
- **Beginner:** `{"python", "git", "math_foundations"}` targeting `ml_engineer` -> 20.0% readiness.
- **Intermediate:** `{"python", "data_structures", "algorithms"}` targeting `ml_engineer` -> 30.0% readiness, fires `R2`, `R3`, `R9`.

### 6.7 Skill Gap Analysis Results
Accurately identifies both direct missing skills and transitive prerequisites (e.g., `math_foundations` -> `linear_algebra` -> `machine_learning` -> `deep_learning`).

### 6.8 Reasoning Trace Examples
Each fired rule logs `step_number`, `rule_id`, `rule_name`, `matched_condition`, `inferred_facts`, and `recommendations`.

### 6.9 Discussion of Results
The system produces deterministic, explainable outputs and enforces valid prerequisite ordering.

---

## CHAPTER 7: CONCLUSION AND FUTURE SCOPE

### 7.1 Project Conclusion
The AI Career and Skill-Gap Advisor successfully applies Symbolic AI principles to solve a real-world academic and career planning problem with full transparency.

### 7.2 Learning Outcomes
Hands-on mastery of Knowledge Representation, Semantic Networks, Production Systems, Forward/Backward Chaining, and DAG Topological Sorting.

### 7.3 Current Limitations
Static JSON knowledge base, binary skill levels, and fixed rule set.

### 7.4 Future Enhancements
Proficiency-weighted readiness, dynamic rule editor in UI, and PDF roadmap export.

---

## REFERENCES
1. Python 3 Documentation: https://docs.python.org/3/
2. NetworkX Documentation: https://networkx.org/documentation/stable/
3. Streamlit Documentation: https://docs.streamlit.io/
4. Russell, S., & Norvig, P. *Artificial Intelligence: A Modern Approach*.

---

## APPENDIX
- Installation & Execution: See `README.md` Sections 21–22.
- Sample Knowledge Base: `data/knowledge_base.json`.
- Sample Production Rules: `data/knowledge_base.json` (`production_rules` array).

