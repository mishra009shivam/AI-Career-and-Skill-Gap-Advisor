"""Interactive 2D Semantic Network visualization builder using Plotly and NetworkX."""

from __future__ import annotations

from typing import Any, Dict, List, Set, Tuple

import networkx as nx
import plotly.graph_objects as go

from src.semantic_network import SemanticNetwork


NODE_COLORS = {
    "Career": "#7C3AED",        # Purple
    "Known Skill": "#10B981",   # Green
    "Missing Skill": "#F59E0B", # Orange
    "Concept": "#3B82F6",       # Blue
}

EDGE_COLORS = {
    "requires": "#6366F1",
    "recommends": "#8B5CF6",
    "prerequisite_of": "#64748B",
    "is_a": "#38BDF8",
}


def _classify_node(node: str, data: Dict[str, Any], known_skills: Set[str]) -> str:
    node_type = data.get("node_type", "skill")
    if node_type == "career":
        return "Career"
    if node_type == "concept":
        return "Concept"
    return "Known Skill" if node in known_skills else "Missing Skill"


def prepare_graph_data(
    sn: SemanticNetwork,
    career_id: str,
    known_skills: Set[str],
) -> Tuple[nx.DiGraph, Dict[str, Any], Dict[str, List[str]]]:
    """Extract career subgraph, compute well-spaced 2D layout positions, and group nodes."""
    sub = sn.get_career_subgraph(career_id)
    if sub.number_of_nodes() == 0:
        return sub, {}, {k: [] for k in NODE_COLORS}

    pos = nx.spring_layout(sub, dim=2, seed=42, k=2.4, iterations=120, scale=2.0)

    grouped_nodes: Dict[str, List[str]] = {k: [] for k in NODE_COLORS}
    for node, data in sub.nodes(data=True):
        group = _classify_node(node, data, known_skills)
        grouped_nodes[group].append(node)

    return sub, pos, grouped_nodes


def _node_hover_text(sub: nx.DiGraph, node: str, group: str) -> str:
    data = sub.nodes[node]
    label = data.get("label", node)
    in_rels = [
        f"{sub.nodes[u].get('label', u)} --({d.get('relation')})-->"
        for u, _, d in sub.in_edges(node, data=True)
    ]
    out_rels = [
        f"--({d.get('relation')})--> {sub.nodes[v].get('label', v)}"
        for _, v, d in sub.out_edges(node, data=True)
    ]
    lines = [f"<b>{label}</b> ({group})"]
    if "category" in data:
        lines.append(f"Category: {data['category']} | Difficulty: {data.get('difficulty', 'N/A')}")
    if in_rels:
        lines.append("Incoming: " + ", ".join(in_rels[:4]))
    if out_rels:
        lines.append("Outgoing: " + ", ".join(out_rels[:4]))
    return "<br>".join(lines)


def build_2d_figure(sn: SemanticNetwork, career_id: str, known_skills: Set[str]) -> go.Figure:
    """Build an interactive 2D Plotly figure for the career semantic network."""
    sub, pos, grouped_nodes = prepare_graph_data(sn, career_id, known_skills)
    fig = go.Figure()

    if sub.number_of_nodes() == 0:
        fig.update_layout(title="No graph data available for this career.")
        return fig

    for rel, color in EDGE_COLORS.items():
        edge_x, edge_y = [], []
        mid_x, mid_y, mid_text = [], [], []
        for u, v, d in sub.edges(data=True):
            if d.get("relation") != rel:
                continue
            x0, y0 = pos[u]
            x1, y1 = pos[v]
            edge_x.extend([x0, x1, None])
            edge_y.extend([y0, y1, None])
            mid_x.append((x0 + x1) / 2)
            mid_y.append((y0 + y1) / 2)
            mid_text.append(f"{sub.nodes[u].get('label', u)} --[{rel}]--> {sub.nodes[v].get('label', v)}")

        if edge_x:
            fig.add_trace(
                go.Scatter(
                    x=edge_x,
                    y=edge_y,
                    mode="lines",
                    line=dict(width=1.6, color=color),
                    name=f"Edge: {rel}",
                    hoverinfo="none",
                )
            )
            fig.add_trace(
                go.Scatter(
                    x=mid_x,
                    y=mid_y,
                    mode="markers",
                    marker=dict(size=7, color=color, opacity=0.45),
                    text=mid_text,
                    hoverinfo="text",
                    showlegend=False,
                )
            )

    for group, nodes in grouped_nodes.items():
        if not nodes:
            continue
        fig.add_trace(
            go.Scatter(
                x=[pos[n][0] for n in nodes],
                y=[pos[n][1] for n in nodes],
                mode="markers+text",
                name=group,
                text=[sub.nodes[n].get("label", n) for n in nodes],
                textposition="top center",
                textfont=dict(size=11),
                hovertext=[_node_hover_text(sub, n, group) for n in nodes],
                hoverinfo="text",
                marker=dict(
                    size=[26 if group == "Career" else 18 for _ in nodes],
                    color=NODE_COLORS[group],
                    line=dict(width=1.5, color="#FFFFFF"),
                ),
            )
        )

    fig.update_layout(
        title=f"Interactive 2D Semantic Network — {sn.kb.get_career(career_id)['title']}",
        dragmode="pan",
        hovermode="closest",
        height=640,
        margin=dict(l=20, r=20, t=50, b=20),
        legend=dict(orientation="h", yanchor="bottom", y=-0.12, xanchor="center", x=0.5),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
    )
    return fig
