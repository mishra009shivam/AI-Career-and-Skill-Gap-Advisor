"""Semantic Network representation using NetworkX directed graphs."""

from __future__ import annotations

from typing import Any, Dict, List, Set

import networkx as nx

from src.knowledge_base import KnowledgeBase


class SemanticNetwork:
    """Models skills, careers, concepts, and their semantic relationships."""

    def __init__(self, kb: KnowledgeBase) -> None:
        self.kb = kb
        self.graph = nx.DiGraph()
        self._build_graph()

    def _build_graph(self) -> None:
        """Populate nodes and typed semantic edges from the knowledge base."""
        for skill_id, meta in self.kb.skills.items():
            self.graph.add_node(
                skill_id,
                label=meta["name"],
                node_type="skill",
                category=meta["category"],
                difficulty=meta["difficulty"],
                estimated_hours=meta["estimated_hours"],
            )
            for concept in meta.get("is_a", []):
                concept_node = f"concept:{concept}"
                if not self.graph.has_node(concept_node):
                    self.graph.add_node(concept_node, label=concept, node_type="concept")
                self.graph.add_edge(skill_id, concept_node, relation="is_a")

        for skill_id, meta in self.kb.skills.items():
            for prereq_id in meta.get("prerequisites", []):
                if prereq_id in self.kb.skills:
                    self.graph.add_edge(prereq_id, skill_id, relation="prerequisite_of")

        for career_id, meta in self.kb.careers.items():
            self.graph.add_node(
                career_id,
                label=meta["title"],
                node_type="career",
                domain=meta["domain"],
            )
            for req_skill in meta.get("required_skills", []):
                if req_skill in self.kb.skills:
                    self.graph.add_edge(career_id, req_skill, relation="requires")
            for rec_skill in meta.get("recommended_skills", []):
                if rec_skill in self.kb.skills:
                    self.graph.add_edge(career_id, rec_skill, relation="recommends")

    def get_prerequisite_subgraph(self) -> nx.DiGraph:
        """Return a subgraph containing only skill nodes and prerequisite_of edges."""
        prereq_edges = [
            (u, v)
            for u, v, data in self.graph.edges(data=True)
            if data.get("relation") == "prerequisite_of"
        ]
        sub = nx.DiGraph()
        for node, data in self.graph.nodes(data=True):
            if data.get("node_type") == "skill":
                sub.add_node(node, **data)
        sub.add_edges_from(prereq_edges, relation="prerequisite_of")
        return sub

    def has_prerequisite_cycle(self) -> bool:
        """Check whether the skill prerequisite graph contains any cycle."""
        prereq_graph = self.get_prerequisite_subgraph()
        return not nx.is_directed_acyclic_graph(prereq_graph)

    def get_direct_prerequisites(self, skill_id: str) -> List[str]:
        """Return immediate prerequisites for a skill."""
        return [
            u
            for u, v, data in self.graph.in_edges(skill_id, data=True)
            if data.get("relation") == "prerequisite_of"
        ]

    def get_all_prerequisites(self, skill_id: str) -> Set[str]:
        """Return all transitive prerequisites for a skill using graph ancestors."""
        prereq_graph = self.get_prerequisite_subgraph()
        if skill_id not in prereq_graph:
            return set()
        return nx.ancestors(prereq_graph, skill_id)

    def get_dependents(self, skill_id: str) -> Set[str]:
        """Return all skills that depend on the given skill."""
        prereq_graph = self.get_prerequisite_subgraph()
        if skill_id not in prereq_graph:
            return set()
        return nx.descendants(prereq_graph, skill_id)

    def get_career_subgraph(self, career_id: str) -> nx.DiGraph:
        """Return a subgraph focused on a specific career and its required/recommended skills."""
        if career_id not in self.graph:
            raise KeyError(f"Unknown career ID: '{career_id}'")

        nodes: Set[str] = {career_id}
        for _, target, data in self.graph.out_edges(career_id, data=True):
            if data.get("relation") in ("requires", "recommends"):
                nodes.add(target)
                nodes.update(self.get_all_prerequisites(target))

        return self.graph.subgraph(nodes).copy()

    def get_network_stats(self) -> Dict[str, Any]:
        """Return summary statistics of the semantic network."""
        skill_nodes = sum(1 for _, d in self.graph.nodes(data=True) if d.get("node_type") == "skill")
        career_nodes = sum(1 for _, d in self.graph.nodes(data=True) if d.get("node_type") == "career")
        concept_nodes = sum(1 for _, d in self.graph.nodes(data=True) if d.get("node_type") == "concept")
        return {
            "total_nodes": self.graph.number_of_nodes(),
            "total_edges": self.graph.number_of_edges(),
            "skill_nodes": skill_nodes,
            "career_nodes": career_nodes,
            "concept_nodes": concept_nodes,
            "is_dag": not self.has_prerequisite_cycle(),
        }

