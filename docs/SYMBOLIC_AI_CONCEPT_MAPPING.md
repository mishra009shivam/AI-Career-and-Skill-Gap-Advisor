# Symbolic AI Concept Mapping

This document maps core B.Tech Symbolic Artificial Intelligence syllabus topics directly to their implementation in this project.

| # | Syllabus Concept | Definition | Where Implemented | Source File | Practical Example | Viva Demonstration |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Types of Knowledge** | Declarative (facts), Procedural (algorithms), Structural (relations). | JSON KB + Python inference & graph modules | `data/knowledge_base.json`, `src/` | `skills` dict (declarative), `forward_chain()` (procedural) | Open `data/knowledge_base.json` and `src/inference_engine.py`. |
| 2 | **Knowledge Acquisition** | Extracting and structuring domain expertise into a formal representation. | Curated 20 skills, 6 careers, 9 rules | `data/knowledge_base.json` | Prerequisite chain `math_foundations -> linear_algebra -> machine_learning` | Explain how CS/AI curricula were encoded into JSON. |
| 3 | **Knowledge Engineering Process** | Scoping, schema design, encoding, and validation. | Schema validation + DAG verification | `src/knowledge_base.py`, `tests/test_symbolic_ai.py` | `KnowledgeBase.load()` checks required keys | Run `pytest -v` to show automated validation. |
| 4 | **Semantic Networks** | Graph of nodes (entities/concepts) and labeled directed edges (relations). | `SemanticNetwork` class using `nx.DiGraph` | `src/semantic_network.py` | `(linear_algebra) -[prerequisite_of]-> (machine_learning)` | Open the **Semantic Network** tab in Streamlit. |
| 5 | **Production Rule Systems** | `IF <condition> THEN <action>` rules operating on Working Memory. | `WorkingMemory`, `evaluate_rule()` | `src/rules.py`, `data/knowledge_base.json` | Rule `R2`: IF AI domain AND lacks math THEN `needs_math_foundation` | Show `R1`–`R9` in `knowledge_base.json`. |
| 6 | **Inference Engine** | Reasoning component that applies rules to Working Memory. | `InferenceEngine` class | `src/inference_engine.py` | Executes `forward_chain()` and `backward_chain()` | Open **Inference & Rules** tab in Streamlit. |
| 7 | **Forward Chaining** | Data-driven reasoning from known facts to inferred conclusions. | `InferenceEngine.forward_chain()` | `src/inference_engine.py` | Known skills -> fires `R2`, `R3`, `R9` -> produces `TraceStep` list | Show Forward Chaining Reasoning Trace in UI. |
| 8 | **Backward Chaining** | Goal-driven reasoning from a target goal back to supporting facts. | `InferenceEngine.backward_chain()` | `src/inference_engine.py` | Goal `deep_learning` -> checks `machine_learning` & `linear_algebra` | Select `deep_learning` in Backward Chaining UI. |
| 9 | **Knowledge Representation** | Formal encoding of domain knowledge for automated reasoning. | Hybrid Frames (JSON) + Semantic Network + Rules | `data/knowledge_base.json`, `src/semantic_network.py` | Skill frame has `category`, `difficulty`, `estimated_hours`, `prerequisites` | Show how JSON frames feed both NetworkX and Rules. |

