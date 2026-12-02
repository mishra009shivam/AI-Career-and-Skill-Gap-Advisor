"""Automated test suite for AI Career and Skill-Gap Advisor."""

import pytest

from src.graph_visualizer import build_2d_figure, prepare_graph_data
from src.inference_engine import InferenceEngine
from src.knowledge_base import KnowledgeBase, KnowledgeBaseError
from src.learning_path import PrerequisiteCycleError, generate_learning_path
from src.rules import WorkingMemory
from src.semantic_network import SemanticNetwork
from src.skill_gap import analyze_skill_gap


@pytest.fixture
def system():
    kb = KnowledgeBase()
    sn = SemanticNetwork(kb)
    ie = InferenceEngine(kb, sn)
    return kb, sn, ie


def test_knowledge_base_loads_successfully(system):
    kb, _, _ = system
    assert len(kb.skills) == 20
    assert len(kb.careers) == 6
    assert len(kb.production_rules) == 12


def test_missing_knowledge_base_raises_error(tmp_path):
    with pytest.raises(KnowledgeBaseError):
        KnowledgeBase(kb_path=tmp_path / "nonexistent.json")


def test_semantic_network_is_dag(system):
    _, sn, _ = system
    stats = sn.get_network_stats()
    assert stats["is_dag"] is True
    assert stats["skill_nodes"] >= 20
    assert stats["career_nodes"] >= 6


def test_transitive_prerequisites_for_deep_learning(system):
    _, sn, _ = system
    prereqs = sn.get_all_prerequisites("deep_learning")
    assert "machine_learning" in prereqs
    assert "linear_algebra" in prereqs
    assert "probability_stats" in prereqs
    assert "math_foundations" in prereqs


def test_skill_gap_analysis_beginner_profile(system):
    kb, sn, _ = system
    report = analyze_skill_gap(kb, sn, {"python", "git"}, "ml_engineer")
    assert report.career_id == "ml_engineer"
    assert "python" in report.matched_required
    assert "machine_learning" in report.missing_required
    assert 0.0 < report.readiness_pct < 50.0
    assert report.total_estimated_hours > 0


def test_learning_path_respects_prerequisites(system):
    kb, sn, _ = system
    known = {"python", "git"}
    report = analyze_skill_gap(kb, sn, known, "ml_engineer")
    roadmap = generate_learning_path(kb, sn, report.missing_required, known)

    order_map = {step.skill_id: step.order for step in roadmap}
    assert order_map["math_foundations"] < order_map["linear_algebra"]
    assert order_map["linear_algebra"] < order_map["machine_learning"]
    assert order_map["machine_learning"] < order_map["deep_learning"]
    assert order_map["deep_learning"] < order_map["pytorch"]


def test_forward_chaining_fires_expected_rules(system):
    kb, sn, ie = system
    wm = WorkingMemory(
        known_skills={"python", "data_structures", "algorithms"},
        target_career_id="ml_engineer",
        target_domain="Artificial Intelligence",
        readiness_pct=30.0,
    )
    result = ie.forward_chain(wm)
    assert "R2" in result.fired_rules
    assert "R3" in result.fired_rules
    assert "R9" in result.fired_rules
    assert "strong_cs_foundation" in result.inferred_facts
    assert len(result.trace) >= 3


def test_backward_chaining_goal_verification(system):
    _, _, ie = system
    tree = ie.backward_chain("deep_learning", {"python", "math_foundations", "linear_algebra"})
    assert tree.goal_skill == "deep_learning"
    assert tree.status == "MISSING"
    assert len(tree.children) > 0


def test_cycle_detection_in_learning_path(system):
    kb, sn, _ = system
    # Inject an artificial cycle to verify PrerequisiteCycleError
    sn.graph.add_edge("deep_learning", "linear_algebra", relation="prerequisite_of")
    with pytest.raises(PrerequisiteCycleError):
        generate_learning_path(kb, sn, ["deep_learning"], set())


def test_all_six_careers_and_profiles(system):
    kb, sn, ie = system
    profiles = {
        "beginner": {"python"},
        "intermediate": {"python", "git", "math_foundations", "linear_algebra", "probability_stats", "pandas"},
        "advanced": {"python", "git", "math_foundations", "linear_algebra", "probability_stats", "machine_learning", "deep_learning", "pytorch", "docker", "fastapi"},
    }
    for career_id in kb.get_all_career_ids():
        for level, skills in profiles.items():
            report = analyze_skill_gap(kb, sn, skills, career_id)
            roadmap = generate_learning_path(kb, sn, report.missing_required, skills)
            wm = WorkingMemory(
                known_skills=skills,
                target_career_id=career_id,
                target_domain=report.career_domain,
                readiness_pct=report.readiness_pct,
            )
            fc = ie.forward_chain(wm)
            assert 0.0 <= report.readiness_pct <= 100.0
            assert isinstance(roadmap, list)
            assert len(fc.fired_rules) >= 1


def test_new_rules_r10_r11_r12(system):
    kb, sn, ie = system
    wm = WorkingMemory(
        known_skills={"python", "pandas", "probability_stats", "deep_learning", "pytorch", "machine_learning", "docker", "fastapi"},
        target_career_id="nlp_engineer",
        target_domain="Artificial Intelligence",
        readiness_pct=80.0,
    )
    fc = ie.forward_chain(wm)
    assert "R10" in fc.fired_rules
    assert "R11" in fc.fired_rules
    assert "R12" in fc.fired_rules
    assert "R7" in fc.fired_rules


def test_invalid_career_and_skill_raise_key_error(system):
    kb, sn, _ = system
    with pytest.raises(KeyError):
        kb.get_career("unknown_career")
    with pytest.raises(KeyError):
        kb.get_skill("unknown_skill")
    with pytest.raises(KeyError):
        sn.get_career_subgraph("unknown_career")


def test_backward_chaining_shared_prerequisites_and_dedup(system):
    _, _, ie = system
    tree = ie.backward_chain("pytorch", {"python"})
    consolidated = ie.get_consolidated_dependencies(tree)
    assert len(consolidated) == len(set(consolidated))
    assert "math_foundations" in consolidated


def test_backward_chaining_already_satisfied_goal(system):
    _, _, ie = system
    tree = ie.backward_chain("python", {"python"})
    assert tree.status == "SATISFIED"
    assert ie.get_consolidated_dependencies(tree) == []


def test_backward_chaining_invalid_target_skill(system):
    _, _, ie = system
    tree = ie.backward_chain("nonexistent_skill", {"python"})
    assert tree.status == "INVALID"
    assert tree.achievable is False


def test_backward_chaining_circular_dependency(system):
    _, sn, ie = system
    sn.graph.add_edge("deep_learning", "linear_algebra", relation="prerequisite_of")
    tree = ie.backward_chain("deep_learning", set())
    assert tree.status == "BLOCKED"
    assert tree.achievable is False


def test_deterministic_learning_path_and_no_known_skills(system):
    kb, sn, _ = system
    known = {"python", "git"}
    r1 = generate_learning_path(kb, sn, ["machine_learning", "deep_learning"], known)
    r2 = generate_learning_path(kb, sn, ["deep_learning", "machine_learning"], known)
    assert [s.skill_id for s in r1] == [s.skill_id for s in r2]
    assert all(s.skill_id not in known for s in r1)
    assert all(bool(s.reason) for s in r1)


def test_inferred_facts_separate_from_recommendations_and_no_duplicates(system):
    kb, sn, ie = system
    wm = WorkingMemory(
        known_skills={"python", "data_structures", "algorithms"},
        missing_skills={"machine_learning", "linear_algebra"},
        target_career_id="ml_engineer",
        target_domain="Artificial Intelligence",
        readiness_pct=30.0,
    )
    fc = ie.forward_chain(wm)
    assert len(fc.fired_rules) == len(set(fc.fired_rules))
    assert len(fc.recommendations) == len(set(fc.recommendations))
    assert fc.inferred_facts.isdisjoint(set(fc.recommendations))
    assert len(fc.structured_recommendations) == len(fc.recommendations)
    for step in fc.trace:
        assert step.if_condition
        assert step.explanation


def test_graph_visualizer_2d_data_preparation(system):
    _, sn, _ = system
    known = {"python", "git"}

    sub2, pos2, groups2 = prepare_graph_data(sn, "ml_engineer", known)
    assert "ml_engineer" in groups2["Career"]
    assert "python" in groups2["Known Skill"]
    assert "machine_learning" in groups2["Missing Skill"]
    assert len(pos2) == sub2.number_of_nodes()

    fig2d = build_2d_figure(sn, "ml_engineer", known)
    assert len(fig2d.data) > 0


def test_graph_visualizer_updates_on_career_change(system):
    _, sn, _ = system
    fig_ml = build_2d_figure(sn, "ml_engineer", {"python"})
    fig_be = build_2d_figure(sn, "backend_developer", {"python"})
    assert fig_ml.layout.title.text != fig_be.layout.title.text




