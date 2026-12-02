"""Production Rule evaluation for the Symbolic AI Inference Engine."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Set


@dataclass
class WorkingMemory:
    """Holds current facts about the student, target career, and inferred state."""

    known_skills: Set[str] = field(default_factory=set)
    missing_skills: Set[str] = field(default_factory=set)
    target_career_id: str = ""
    target_domain: str = ""
    readiness_pct: float = 0.0
    inferred_facts: Set[str] = field(default_factory=set)
    recommendations: List[str] = field(default_factory=list)


@dataclass
class RuleEvaluation:
    """Detailed evaluation record for a single production rule."""

    rule_id: str
    rule_name: str
    category: str
    priority: int
    if_condition: str
    evaluated_values: Dict[str, Any]
    matched: bool
    matched_reason: str
    explanation: str


def evaluate_rule_detailed(rule: Dict[str, Any], wm: WorkingMemory) -> RuleEvaluation:
    """Evaluate a single IF-THEN production rule and return full diagnostic details."""
    conditions = rule.get("conditions", {})
    if_parts: List[str] = []
    reasons: List[str] = []
    eval_values: Dict[str, Any] = {}
    matched = True

    if "has_all_skills" in conditions:
        req = sorted(conditions["has_all_skills"])
        if_parts.append(f"has_all_skills({', '.join(req)})")
        present = sorted(set(req) & wm.known_skills)
        eval_values["has_all_skills_present"] = present
        if not set(req).issubset(wm.known_skills):
            matched = False
        else:
            reasons.append(f"Student has all required skills: {', '.join(req)}")

    if "lacks_skill" in conditions:
        lacks = sorted(conditions["lacks_skill"])
        if_parts.append(f"lacks_skill({', '.join(lacks)})")
        missing = sorted(set(lacks) - wm.known_skills)
        eval_values["lacks_skill_missing"] = missing
        if not set(lacks).isdisjoint(wm.known_skills):
            matched = False
        else:
            reasons.append(f"Student lacks: {', '.join(lacks)}")

    if "lacks_any_skill" in conditions:
        lacks_any = sorted(conditions["lacks_any_skill"])
        if_parts.append(f"lacks_any_skill({', '.join(lacks_any)})")
        missing = sorted(set(lacks_any) - wm.known_skills)
        eval_values["lacks_any_skill_missing"] = missing
        if not missing:
            matched = False
        else:
            reasons.append(f"Student lacks at least one of: {', '.join(missing)}")

    if "target_domain_in" in conditions:
        allowed = conditions["target_domain_in"]
        if_parts.append(f"target_domain IN {allowed}")
        eval_values["target_domain"] = wm.target_domain
        if wm.target_domain not in allowed:
            matched = False
        else:
            reasons.append(f"Target domain '{wm.target_domain}' is in {allowed}")

    if "min_readiness_pct" in conditions:
        min_pct = float(conditions["min_readiness_pct"])
        if_parts.append(f"readiness >= {min_pct}%")
        eval_values["readiness_pct"] = wm.readiness_pct
        if wm.readiness_pct < min_pct:
            matched = False
        else:
            reasons.append(f"Readiness {wm.readiness_pct:.1f}% >= {min_pct}%")

    if "max_readiness_pct" in conditions:
        max_pct = float(conditions["max_readiness_pct"])
        if_parts.append(f"readiness <= {max_pct}%")
        eval_values["readiness_pct"] = wm.readiness_pct
        if wm.readiness_pct > max_pct:
            matched = False
        else:
            reasons.append(f"Readiness {wm.readiness_pct:.1f}% <= {max_pct}%")

    if_condition = " AND ".join(if_parts) if if_parts else "ALWAYS"
    matched_reason = "; ".join(reasons) if matched else "Conditions not satisfied"
    explanation = rule.get("description", "")

    return RuleEvaluation(
        rule_id=rule["id"],
        rule_name=rule["name"],
        category=rule.get("category", "General"),
        priority=rule.get("priority", 0),
        if_condition=if_condition,
        evaluated_values=eval_values,
        matched=matched,
        matched_reason=matched_reason,
        explanation=explanation,
    )


def evaluate_rule(rule: Dict[str, Any], wm: WorkingMemory) -> tuple[bool, str]:
    """Evaluate a single IF-THEN production rule against WorkingMemory."""
    res = evaluate_rule_detailed(rule, wm)
    return res.matched, res.matched_reason

