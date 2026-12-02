"""Prerequisite-based Learning Path Generator using Deterministic Topological Sorting."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Set

import networkx as nx

from src.knowledge_base import KnowledgeBase
from src.semantic_network import SemanticNetwork


class PrerequisiteCycleError(Exception):
    """Raised when a cycle is detected in the skill prerequisite graph."""


@dataclass
class LearningStep:
    """A single ordered step in the generated learning roadmap."""

    order: int
    skill_id: str
    skill_name: str
    category: str
    difficulty: str
    estimated_hours: int
    prerequisites: List[str]
    is_direct_requirement: bool
    reason: str = ""


def generate_learning_path(
    kb: KnowledgeBase,
    semantic_net: SemanticNetwork,
    missing_required: List[str],
    known_skills: Set[str],
) -> List[LearningStep]:
    """Generate a deterministic, topologically ordered learning roadmap."""
    target_set: Set[str] = set(missing_required) - known_skills
    all_to_learn: Set[str] = set(target_set)

    for skill in target_set:
        prereqs = semantic_net.get_all_prerequisites(skill)
        all_to_learn.update(prereqs - known_skills)

    if not all_to_learn:
        return []

    prereq_graph = semantic_net.get_prerequisite_subgraph()
    induced = prereq_graph.subgraph(all_to_learn).copy()

    if not nx.is_directed_acyclic_graph(induced):
        raise PrerequisiteCycleError(
            "Cannot generate learning path: cycle detected in prerequisite graph."
        )

    # Deterministic tie-breaking: lexicographical topological sort by skill_id
    ordered_ids = list(nx.lexicographical_topological_sort(induced))
    roadmap: List[LearningStep] = []

    for idx, skill_id in enumerate(ordered_ids, start=1):
        meta = kb.get_skill(skill_id)
        direct_prereqs = [
            kb.get_skill_name(p)
            for p in semantic_net.get_direct_prerequisites(skill_id)
        ]
        is_direct = skill_id in target_set
        dependents_in_plan = [
            kb.get_skill_name(d)
            for d in induced.successors(skill_id)
        ]
        if is_direct and dependents_in_plan:
            reason = f"Required by target career and prerequisite for: {', '.join(dependents_in_plan)}."
        elif is_direct:
            reason = "Direct requirement for target career."
        else:
            reason = f"Foundational prerequisite needed for: {', '.join(dependents_in_plan)}."

        roadmap.append(
            LearningStep(
                order=idx,
                skill_id=skill_id,
                skill_name=meta["name"],
                category=meta["category"],
                difficulty=meta["difficulty"],
                estimated_hours=meta["estimated_hours"],
                prerequisites=direct_prereqs,
                is_direct_requirement=is_direct,
                reason=reason,
            )
        )

    return roadmap
