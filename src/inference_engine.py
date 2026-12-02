"""Symbolic AI Inference Engine supporting Forward and Backward Chaining."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set

from src.knowledge_base import KnowledgeBase
from src.rules import RuleEvaluation, WorkingMemory, evaluate_rule_detailed
from src.semantic_network import SemanticNetwork


@dataclass
class TraceStep:
    """Represents one activated rule step in the forward-chaining reasoning trace."""

    step_number: int
    rule_id: str
    rule_name: str
    category: str
    if_condition: str
    evaluated_values: Dict[str, Any]
    matched_condition: str
    inferred_facts: List[str]
    recommendations: List[str]
    explanation: str


@dataclass
class RecommendationDetail:
    """Structured explanation for a single recommendation."""

    recommendation: str
    supporting_rule_id: str
    supporting_rule_name: str
    target_context: str
    why_required: str
    prerequisites_before: List[str] = field(default_factory=list)


@dataclass
class ForwardChainingResult:
    """Output of forward chaining over the production rule base."""

    initial_known_facts: List[str] = field(default_factory=list)
    initial_missing_facts: List[str] = field(default_factory=list)
    evaluated_rules: List[RuleEvaluation] = field(default_factory=list)
    fired_rules: List[str] = field(default_factory=list)
    inferred_facts: Set[str] = field(default_factory=set)
    recommendations: List[str] = field(default_factory=list)
    structured_recommendations: List[RecommendationDetail] = field(default_factory=list)
    trace: List[TraceStep] = field(default_factory=list)


@dataclass
class BackwardChainingNode:
    """Node in a backward-chaining goal-decomposition proof tree."""

    goal_skill: str
    goal_name: str
    status: str  # "SATISFIED", "MISSING", "BLOCKED", or "INVALID"
    status_reason: str = ""
    logic_operator: str = "AND"
    achievable: bool = True
    is_shared_reference: bool = False
    children: List["BackwardChainingNode"] = field(default_factory=list)


@dataclass
class ReasoningSummary:
    """Consolidated summary of an inference session."""

    target_career_or_skill: str
    known_skills_count: int
    missing_required_count: int
    additional_prerequisites_count: int
    rules_activated: List[str]
    goals_satisfied: List[str]
    goals_blocked: List[str]
    readiness_pct: float
    readiness_formula: str
    readiness_status: str


class InferenceEngine:
    """Executes Forward Chaining (data-driven) and Backward Chaining (goal-driven)."""

    def __init__(self, kb: KnowledgeBase, semantic_net: SemanticNetwork) -> None:
        self.kb = kb
        self.semantic_net = semantic_net

    def forward_chain(self, wm: WorkingMemory) -> ForwardChainingResult:
        """Run deterministic data-driven forward chaining until fixed point."""
        result = ForwardChainingResult(
            initial_known_facts=sorted(wm.known_skills),
            initial_missing_facts=sorted(wm.missing_skills),
        )
        fired_set: Set[str] = set()
        evaluated_ids: Set[str] = set()
        step_num = 1

        changed = True
        while changed:
            changed = False
            for rule in self.kb.production_rules:
                rule_id = rule["id"]
                if rule_id in fired_set:
                    continue

                eval_res = evaluate_rule_detailed(rule, wm)
                if rule_id not in evaluated_ids:
                    result.evaluated_rules.append(eval_res)
                    evaluated_ids.add(rule_id)

                if eval_res.matched:
                    fired_set.add(rule_id)
                    result.fired_rules.append(rule_id)

                    conclusions = rule.get("conclusions", {})
                    new_facts = [
                        f for f in conclusions.get("inferred_facts", [])
                        if f not in wm.inferred_facts
                    ]
                    new_recs = [
                        r for r in conclusions.get("recommendations", [])
                        if r not in wm.recommendations
                    ]

                    for fact in new_facts:
                        wm.inferred_facts.add(fact)
                        result.inferred_facts.add(fact)

                    for rec in new_recs:
                        wm.recommendations.append(rec)
                        result.recommendations.append(rec)
                        result.structured_recommendations.append(
                            RecommendationDetail(
                                recommendation=rec,
                                supporting_rule_id=rule_id,
                                supporting_rule_name=rule["name"],
                                target_context=wm.target_career_id or wm.target_domain or "General",
                                why_required=rule.get("description", eval_res.matched_reason),
                                prerequisites_before=sorted(
                                    eval_res.evaluated_values.get("has_all_skills_present", [])
                                ),
                            )
                        )

                    result.trace.append(
                        TraceStep(
                            step_number=step_num,
                            rule_id=rule_id,
                            rule_name=rule["name"],
                            category=rule.get("category", "General"),
                            if_condition=eval_res.if_condition,
                            evaluated_values=eval_res.evaluated_values,
                            matched_condition=eval_res.matched_reason,
                            inferred_facts=list(new_facts),
                            recommendations=list(new_recs),
                            explanation=eval_res.explanation,
                        )
                    )
                    step_num += 1
                    changed = True

        return result

    def backward_chain(
        self,
        goal_skill: str,
        known_skills: Set[str],
        visited_path: Optional[Set[str]] = None,
        expanded_cache: Optional[Dict[str, BackwardChainingNode]] = None,
    ) -> BackwardChainingNode:
        """Run goal-driven backward chaining with cycle detection and shared-node deduplication."""
        if visited_path is None:
            visited_path = set()
        if expanded_cache is None:
            expanded_cache = {}

        if goal_skill not in self.kb.skills:
            return BackwardChainingNode(
                goal_skill=goal_skill,
                goal_name=goal_skill,
                status="INVALID",
                status_reason=f"Skill '{goal_skill}' does not exist in the Knowledge Base.",
                achievable=False,
            )

        skill_name = self.kb.get_skill_name(goal_skill)

        if goal_skill in known_skills:
            return BackwardChainingNode(
                goal_skill=goal_skill,
                goal_name=skill_name,
                status="SATISFIED",
                status_reason="Skill is already possessed by the student.",
                achievable=True,
            )

        if goal_skill in visited_path:
            return BackwardChainingNode(
                goal_skill=goal_skill,
                goal_name=skill_name,
                status="BLOCKED",
                status_reason="Circular prerequisite dependency detected.",
                achievable=False,
            )

        if goal_skill in expanded_cache:
            cached = expanded_cache[goal_skill]
            return BackwardChainingNode(
                goal_skill=goal_skill,
                goal_name=skill_name,
                status=cached.status,
                status_reason=f"Shared prerequisite (already analyzed above): {cached.status_reason}",
                logic_operator=cached.logic_operator,
                achievable=cached.achievable,
                is_shared_reference=True,
                children=[],
            )

        next_path = visited_path | {goal_skill}
        prereqs = sorted(self.semantic_net.get_direct_prerequisites(goal_skill))
        children = [
            self.backward_chain(prereq, known_skills, next_path, expanded_cache)
            for prereq in prereqs
        ]

        achievable = all(c.achievable for c in children) if children else True
        status = "MISSING" if achievable else "BLOCKED"
        reason = (
            "All direct prerequisites are satisfied or achievable (AND)."
            if achievable
            else "Blocked by an unachievable or circular prerequisite."
        )

        node = BackwardChainingNode(
            goal_skill=goal_skill,
            goal_name=skill_name,
            status=status,
            status_reason=reason,
            logic_operator="AND",
            achievable=achievable,
            children=children,
        )
        expanded_cache[goal_skill] = node
        return node

    def get_consolidated_dependencies(self, tree: BackwardChainingNode) -> List[str]:
        """Return unique missing/blocked skill IDs from a backward-chaining tree."""
        seen: Set[str] = set()
        ordered: List[str] = []

        def _collect(node: BackwardChainingNode) -> None:
            for child in node.children:
                _collect(child)
            if node.status in ("MISSING", "BLOCKED") and node.goal_skill not in seen:
                seen.add(node.goal_skill)
                ordered.append(node.goal_skill)

        _collect(tree)
        return ordered

    def build_reasoning_summary(
        self,
        target_label: str,
        known_count: int,
        missing_required_count: int,
        additional_prereqs_count: int,
        total_required_count: int,
        matched_required_count: int,
        fc_result: ForwardChainingResult,
        goals_satisfied: List[str],
        goals_blocked: List[str],
    ) -> ReasoningSummary:
        """Build a consolidated reasoning summary with explicit readiness formula."""
        readiness_pct = (
            (matched_required_count / total_required_count) * 100.0
            if total_required_count > 0
            else 100.0
        )
        formula = (
            f"{matched_required_count} / {total_required_count} * 100 = {readiness_pct:.1f}%"
            if total_required_count > 0
            else "0 / 0 * 100 = 100.0%"
        )
        if readiness_pct >= 75.0:
            status = "High Readiness (skill coverage >= 75%; does not guarantee employment)"
        elif readiness_pct >= 40.0:
            status = "Moderate Readiness (skill coverage 40%–74.9%; does not guarantee employment)"
        else:
            status = "Early Stage Readiness (skill coverage < 40%; does not guarantee employment)"

        return ReasoningSummary(
            target_career_or_skill=target_label,
            known_skills_count=known_count,
            missing_required_count=missing_required_count,
            additional_prerequisites_count=additional_prereqs_count,
            rules_activated=list(fc_result.fired_rules),
            goals_satisfied=goals_satisfied,
            goals_blocked=goals_blocked,
            readiness_pct=round(readiness_pct, 2),
            readiness_formula=formula,
            readiness_status=status,
        )
