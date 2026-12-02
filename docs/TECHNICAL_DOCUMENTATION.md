# Technical Documentation

## 1. System Architecture
The application is structured into four decoupled layers:
1. **Knowledge Layer (`data/knowledge_base.json`)**: Declarative JSON store of skills, careers, and production rules.
2. **Graph & Loader Layer (`src/knowledge_base.py`, `src/semantic_network.py`)**: Validates JSON schema and constructs a `networkx.DiGraph`.
3. **Reasoning Layer (`src/rules.py`, `src/inference_engine.py`, `src/skill_gap.py`, `src/learning_path.py`)**: Executes forward/backward chaining, skill gap calculation, and topological sorting.
4. **Presentation Layer (`app.py`)**: Streamlit web interface.

## 2. Module-by-Module Explanation

### `src/knowledge_base.py`
- **`KnowledgeBaseError(Exception)`**: Raised if `knowledge_base.json` is missing, invalid JSON, or missing required top-level keys (`skills`, `careers`, `production_rules`).
- **`KnowledgeBase`**:
  - `load()`: Reads and validates JSON.
  - `skills`, `careers`, `production_rules` (properties): Return dictionary/list views; `production_rules` is sorted by descending `priority`.
  - `get_skill(skill_id)`, `get_skill_name(skill_id)`, `get_career(career_id)`, `get_all_skill_ids()`, `get_all_career_ids()`.

### `src/semantic_network.py`
- **`SemanticNetwork(kb: KnowledgeBase)`**:
  - `_build_graph()`: Populates `self.graph` (`nx.DiGraph`) with `skill`, `career`, and `concept` nodes and `prerequisite_of`, `requires`, `recommends`, `is_a` edges.
  - `get_prerequisite_subgraph()`: Returns a `nx.DiGraph` containing only `skill` nodes and `prerequisite_of` edges.
  - `has_prerequisite_cycle()`: Returns `not nx.is_directed_acyclic_graph(prereq_graph)`.
  - `get_direct_prerequisites(skill_id)`: Returns immediate incoming `prerequisite_of` neighbors.
  - `get_all_prerequisites(skill_id)`: Returns `nx.ancestors(prereq_graph, skill_id)`.
  - `get_dependents(skill_id)`: Returns `nx.descendants(prereq_graph, skill_id)`.
  - `get_career_subgraph(career_id)`: Returns a subgraph of the career, its required/recommended skills, and their transitive prerequisites.
  - `get_network_stats()`: Returns node/edge counts and `is_dag` boolean.

### `src/rules.py`
- **`WorkingMemory`**: Dataclass holding `known_skills`, `target_career_id`, `target_domain`, `readiness_pct`, `inferred_facts`, and `recommendations`.
- **`evaluate_rule(rule, wm) -> tuple[bool, str]`**: Evaluates `has_all_skills`, `lacks_skill`, `lacks_any_skill`, `target_domain_in`, `min_readiness_pct`, and `max_readiness_pct`.

### `src/inference_engine.py`
- **`TraceStep`**, **`ForwardChainingResult`**, **`BackwardChainingNode`**: Dataclasses for structured inference outputs.
- **`InferenceEngine(kb, semantic_net)`**:
  - `forward_chain(wm)`: Iteratively fires matching rules in priority order until no new rules fire.
  - `backward_chain(goal_skill, known_skills, visited=None)`: Recursively decomposes `goal_skill` into direct prerequisites, marking each node `SATISFIED` or `MISSING`.

### `src/skill_gap.py`
- **`SkillGapReport`**: Dataclass holding matched/missing skills, transitive prerequisites, `readiness_pct`, and `total_estimated_hours`.
- **`analyze_skill_gap(kb, semantic_net, known_skills, career_id)`**: Computes the gap report.

### `src/learning_path.py`
- **`PrerequisiteCycleError(Exception)`**: Raised if a cycle is detected in the induced prerequisite subgraph.
- **`LearningStep`**: Dataclass for each ordered step.
- **`generate_learning_path(kb, semantic_net, missing_required, known_skills)`**: Runs `nx.topological_sort()` on the induced subgraph of missing skills and their missing prerequisites.

## 3. Error Handling
- Missing/corrupt KB raises `KnowledgeBaseError`.
- Unknown skill or career IDs raise `KeyError`.
- Prerequisite cycles raise `PrerequisiteCycleError`.

## 4. Dependencies
Listed in `requirements.txt`: `streamlit>=1.32.0`, `networkx>=3.2`, `matplotlib>=3.8.0`, `pytest>=8.0.0`.

## 5. Testing Strategy
Automated unit and integration tests in `tests/test_symbolic_ai.py` executed via `python -m pytest -v`.

