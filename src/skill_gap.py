"""Skill Gap Analysis module comparing student skills against target career requirements."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Set

from src.knowledge_base import KnowledgeBase
from src.semantic_network import SemanticNetwork


@dataclass
class SkillGapReport:
    """Structured result of a student-to-career skill gap analysis."""

    career_id: str
    career_title: str
    career_domain: str
    known_skills: Set[str]
    matched_required: List[str] = field(default_factory=list)
    missing_required: List[str] = field(default_factory=list)
    missing_recommended: List[str] = field(default_factory=list)
    transitive_prerequisites: Set[str] = field(default_factory=set)
    readiness_pct: float = 0.0
    total_estimated_hours: int = 0


def analyze_skill_gap(
    kb: KnowledgeBase,
    semantic_net: SemanticNetwork,
    known_skills: Set[str],
    career_id: str,
) -> SkillGapReport:
    """Compute matched skills, missing skills, transitive prerequisites, and readiness."""
    career = kb.get_career(career_id)
    required = career.get("required_skills", [])
    recommended = career.get("recommended_skills", [])

    matched_required = [s for s in required if s in known_skills]
    missing_required = [s for s in required if s not in known_skills]
    missing_recommended = [s for s in recommended if s not in known_skills]

    all_needed: Set[str] = set(missing_required)
    for skill in missing_required:
        prereqs = semantic_net.get_all_prerequisites(skill)
        all_needed.update(prereqs - known_skills)

    transitive_prereqs = all_needed - set(missing_required)

    readiness_pct = (
        (len(matched_required) / len(required)) * 100.0 if required else 100.0
    )

    total_hours = sum(
        kb.get_skill(s).get("estimated_hours", 0) for s in all_needed
    )

    return SkillGapReport(
        career_id=career_id,
        career_title=career["title"],
        career_domain=career["domain"],
        known_skills=set(known_skills),
        matched_required=matched_required,
        missing_required=missing_required,
        missing_recommended=missing_recommended,
        transitive_prerequisites=transitive_prereqs,
        readiness_pct=round(readiness_pct, 2),
        total_estimated_hours=total_hours,
    )

