# Algorithm Documentation

## 1. Skill Gap Identification Algorithm (`src/skill_gap.py`)

### Pseudocode
```text
FUNCTION analyze_skill_gap(kb, semantic_net, known_skills, career_id):
    career = kb.get_career(career_id)
    required = career.required_skills
    recommended = career.recommended_skills

    matched_required = [s for s in required if s in known_skills]
    missing_required = [s for s in required if s not in known_skills]
    missing_recommended = [s for s in recommended if s not in known_skills]

    all_needed = set(missing_required)
    FOR skill IN missing_required:
        prereqs = semantic_net.get_all_prerequisites(skill)
        all_needed = all_needed UNION (prereqs - known_skills)

    transitive_prereqs = all_needed - set(missing_required)
    readiness_pct = (len(matched_required) / len(required)) * 100.0
    total_hours = SUM(kb.get_skill(s).estimated_hours for s in all_needed)
    RETURN SkillGapReport(...)
```

### Complexity
- **Time Complexity:** $O(|R| \cdot (|V| + |E|))$ where $|R|$ is the number of missing required skills and $|V|, |E|$ are vertices/edges in the prerequisite subgraph.
- **Space Complexity:** $O(|V|)$.

---

## 2. Forward Chaining Inference Algorithm (`src/inference_engine.py`)

### Pseudocode
```text
FUNCTION forward_chain(wm):
    fired_set = empty set
    changed = True
    WHILE changed:
        changed = False
        FOR rule IN kb.production_rules (sorted by descending priority):
            IF rule.id IN fired_set: CONTINUE
            matched, reason = evaluate_rule(rule, wm)
            IF matched:
                ADD rule.id TO fired_set
                ADD rule.inferred_facts TO wm.inferred_facts
                ADD rule.recommendations TO wm.recommendations
                RECORD TraceStep
                changed = True
    RETURN ForwardChainingResult
```

### Dry Run
Given `known_skills = {"python", "data_structures", "algorithms"}`, `target_domain = "Artificial Intelligence"`, `readiness_pct = 30.0`:
1. `R2` (priority 9): `target_domain_in` matches `"Artificial Intelligence"` and `lacks_any_skill(["linear_algebra", "probability_stats"])` is True -> fires `R2`, infers `needs_math_foundation`.
2. `R3` (priority 8): `has_all_skills(["python", "data_structures", "algorithms"])` is True -> fires `R3`, infers `strong_cs_foundation`.
3. `R9` (priority 5): `max_readiness_pct(39.99)` is True (`30.0 <= 39.99`) -> fires `R9`, infers `early_stage_readiness`.
4. Next pass: no new rules fire -> `changed = False` -> terminate.

### Complexity
- **Time Complexity:** $O(K^2)$ in the worst case where $K$ is the number of production rules (here $K = 9$).
- **Space Complexity:** $O(K + |F|)$ where $|F|$ is the number of inferred facts.

---

## 3. Backward Chaining Goal Verification (`src/inference_engine.py`)

### Pseudocode
```text
FUNCTION backward_chain(goal_skill, known_skills, visited):
    IF goal_skill IN known_skills:
        RETURN Node(goal_skill, status="SATISFIED")
    IF goal_skill IN visited:
        RETURN Node(goal_skill, status="MISSING")
    ADD goal_skill TO visited
    prereqs = semantic_net.get_direct_prerequisites(goal_skill)
    children = [backward_chain(p, known_skills, copy(visited)) for p in prereqs]
    RETURN Node(goal_skill, status="MISSING", children=children)
```

### Complexity
- **Time Complexity:** $O(|V| + |E|)$ on a DAG.
- **Space Complexity:** $O(|V|)$ recursion depth.

---

## 4. Prerequisite-Based Learning Path Generation (`src/learning_path.py`)

### Pseudocode
```text
FUNCTION generate_learning_path(kb, semantic_net, missing_required, known_skills):
    all_to_learn = set(missing_required)
    FOR skill IN missing_required:
        all_to_learn = all_to_learn UNION (semantic_net.get_all_prerequisites(skill) - known_skills)

    induced = prereq_subgraph.subgraph(all_to_learn)
    IF NOT is_directed_acyclic_graph(induced):
        RAISE PrerequisiteCycleError

    ordered_ids = topological_sort(induced)
    RETURN [LearningStep(order=i, skill_id=s, ...) for i, s in enumerate(ordered_ids, 1)]
```

### Complexity
- **Time Complexity:** $O(|V| + |E|)$ using Kahn's topological sort in NetworkX.
- **Space Complexity:** $O(|V| + |E|)$.

