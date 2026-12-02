"""Streamlit Web Application for the AI Career and Skill-Gap Advisor (Symbolic AI)."""

from __future__ import annotations

from typing import Set

import streamlit as st

from src.graph_visualizer import build_2d_figure
from src.inference_engine import BackwardChainingNode, InferenceEngine
from src.knowledge_base import KnowledgeBase
from src.learning_path import generate_learning_path
from src.rules import WorkingMemory
from src.semantic_network import SemanticNetwork
from src.skill_gap import analyze_skill_gap


st.set_page_config(
    page_title="AI Career & Skill-Gap Advisor",
    page_icon="🧠",
    layout="wide",
)


@st.cache_resource
def load_system() -> tuple[KnowledgeBase, SemanticNetwork, InferenceEngine]:
    """Initialize Knowledge Base, Semantic Network, and Inference Engine."""
    kb = KnowledgeBase()
    sn = SemanticNetwork(kb)
    ie = InferenceEngine(kb, sn)
    return kb, sn, ie


def render_backward_tree(node: BackwardChainingNode, indent: int = 0) -> str:
    """Format a BackwardChainingNode tree as indented Markdown lines."""
    prefix = "  " * indent + ("- " if indent > 0 else "")
    badges = {
        "SATISFIED": "✅ SATISFIED",
        "MISSING": "❌ MISSING",
        "BLOCKED": "⛔ BLOCKED",
        "INVALID": "⚠️ INVALID",
    }
    badge = badges.get(node.status, node.status)
    shared = " *(shared reference)*" if node.is_shared_reference else ""
    lines = [f"{prefix}**{node.goal_name}** (`{node.goal_skill}`) — {badge}{shared} — *{node.status_reason}*"]
    for child in node.children:
        lines.append(render_backward_tree(child, indent + 1))
    return "\n".join(lines)


def draw_career_network(sn: SemanticNetwork, career_id: str, known_skills: Set[str]) -> plt.Figure:
    """Render the career-focused semantic network using Matplotlib."""
    sub = sn.get_career_subgraph(career_id)
    fig, ax = plt.subplots(figsize=(10, 6))
    pos = nx.spring_layout(sub, seed=42, k=1.2)

    node_colors = []
    for node, data in sub.nodes(data=True):
        if data.get("node_type") == "career":
            node_colors.append("#4F46E5")
        elif node in known_skills:
            node_colors.append("#10B981")
        else:
            node_colors.append("#F59E0B")

    nx.draw_networkx_nodes(sub, pos, node_color=node_colors, node_size=1400, alpha=0.9, ax=ax)
    nx.draw_networkx_labels(
        sub,
        pos,
        labels={n: d.get("label", n) for n, d in sub.nodes(data=True)},
        font_size=8,
        font_weight="bold",
        ax=ax,
    )
    nx.draw_networkx_edges(sub, pos, edge_color="#94A3B8", arrows=True, arrowsize=15, ax=ax)
    edge_labels = {(u, v): d.get("relation", "") for u, v, d in sub.edges(data=True)}
    nx.draw_networkx_edge_labels(sub, pos, edge_labels=edge_labels, font_size=7, ax=ax)

    ax.set_title(f"Semantic Network for {sn.kb.get_career(career_id)['title']}", fontsize=12)
    ax.axis("off")
    plt.tight_layout()
    return fig


def main() -> None:
    kb, sn, ie = load_system()

    st.title("🧠 AI Career & Skill-Gap Advisor")
    st.caption("Symbolic Artificial Intelligence System — Semantic Networks, Production Rules & Inference Engine")

    # Sidebar: Student Profile & Career Selection
    with st.sidebar:
        st.header("👤 Student Profile")
        student_name = st.text_input("Student Name", value="Alex Sharma")
        all_skills = kb.get_all_skill_ids()
        selected_skills = st.multiselect(
            "Select Your Current Skills",
            options=all_skills,
            default=["python", "git", "math_foundations"],
            format_func=kb.get_skill_name,
        )

        st.header("🎯 Target Career")
        all_careers = kb.get_all_career_ids()
        target_career = st.selectbox(
            "Choose Target Role",
            options=all_careers,
            format_func=lambda c: kb.get_career(c)["title"],
        )

    known_set = set(selected_skills)
    gap_report = analyze_skill_gap(kb, sn, known_set, target_career)
    roadmap = generate_learning_path(kb, sn, gap_report.missing_required, known_set)

    wm = WorkingMemory(
        known_skills=known_set,
        missing_skills=set(gap_report.missing_required),
        target_career_id=target_career,
        target_domain=gap_report.career_domain,
        readiness_pct=gap_report.readiness_pct,
    )
    fc_result = ie.forward_chain(wm)
    summary = ie.build_reasoning_summary(
        target_label=gap_report.career_title,
        known_count=len(known_set),
        missing_required_count=len(gap_report.missing_required),
        additional_prereqs_count=len(gap_report.transitive_prerequisites),
        total_required_count=len(kb.get_career(target_career)["required_skills"]),
        matched_required_count=len(gap_report.matched_required),
        fc_result=fc_result,
        goals_satisfied=gap_report.matched_required,
        goals_blocked=[],
    )

    tabs = st.tabs([
        "🏠 Dashboard",
        "📊 Skill Gap Analysis",
        "🗺️ Learning Roadmap",
        "🕸️ Semantic Network",
        "⚙️ Inference & Rules",
    ])

    with tabs[0]:
        st.subheader(f"Career Readiness Summary for {student_name}")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Career Readiness", f"{gap_report.readiness_pct:.1f}%")
        c2.metric("Matched Required Skills", len(gap_report.matched_required))
        c3.metric("Missing Required Skills", len(gap_report.missing_required))
        c4.metric("Est. Learning Hours", f"{gap_report.total_estimated_hours} hrs")

        st.info(f"**Target Role:** {gap_report.career_title} ({gap_report.career_domain}) — {kb.get_career(target_career)['description']}")
        if fc_result.recommendations:
            st.subheader("💡 Symbolic Advisor Recommendations")
            for rec in fc_result.recommendations:
                st.success(rec)

    with tabs[1]:
        st.subheader("Skill Gap Breakdown")
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("#### ✅ Matched Required Skills")
            if gap_report.matched_required:
                for s in gap_report.matched_required:
                    st.write(f"- {kb.get_skill_name(s)}")
            else:
                st.write("None yet.")

            st.markdown("#### 🌟 Missing Recommended Skills")
            if gap_report.missing_recommended:
                for s in gap_report.missing_recommended:
                    st.write(f"- {kb.get_skill_name(s)}")
            else:
                st.write("All recommended skills satisfied!")

        with col_b:
            st.markdown("#### ❌ Missing Required Skills")
            if gap_report.missing_required:
                for s in gap_report.missing_required:
                    st.write(f"- {kb.get_skill_name(s)}")
            else:
                st.write("All required skills satisfied!")

            st.markdown("#### 🔗 Missing Transitive Prerequisites")
            if gap_report.transitive_prerequisites:
                for s in sorted(gap_report.transitive_prerequisites):
                    st.write(f"- {kb.get_skill_name(s)}")
            else:
                st.write("No additional transitive prerequisites needed.")

    with tabs[2]:
        st.subheader("Prerequisite-Based Learning Roadmap (Topological Order)")
        if not roadmap:
            st.success("🎉 You already have all required skills for this career!")
        else:
            for step in roadmap:
                prereq_text = ", ".join(step.prerequisites) if step.prerequisites else "None"
                req_badge = "Required" if step.is_direct_requirement else "Prerequisite"
                with st.expander(f"Step {step.order}: {step.skill_name} ({step.estimated_hours} hrs | {step.difficulty} | {req_badge})", expanded=True):
                    st.write(f"**Category:** {step.category}")
                    st.write(f"**Direct Prerequisites:** {prereq_text}")
                    st.write(f"**Why Included:** {step.reason}")

    with tabs[3]:
        st.subheader("Semantic Network Visualization")
        stats = sn.get_network_stats()
        st.caption(
            f"Nodes: {stats['total_nodes']} (Skills: {stats['skill_nodes']}, Careers: {stats['career_nodes']}, Concepts: {stats['concept_nodes']}) | "
            f"Edges: {stats['total_edges']} | Acyclic Prerequisite DAG: {stats['is_dag']}"
        )

        if st.button("🔄 Reset / Fit View"):
            st.session_state["graph_reset_counter"] = st.session_state.get("graph_reset_counter", 0) + 1

        plotly_config = {
            "scrollZoom": True,
            "displayModeBar": True,
            "displaylogo": False,
        }

        fig_2d = build_2d_figure(sn, target_career, known_set)
        st.plotly_chart(fig_2d, use_container_width=True, config=plotly_config)

        sub = sn.get_career_subgraph(target_career)
        if sub.number_of_nodes() > 0:
            inspect_node = st.selectbox(
                "Inspect Node Connections",
                options=sorted(sub.nodes()),
                format_func=lambda n: sub.nodes[n].get("label", n),
            )
            in_edges = [f"{sub.nodes[u].get('label', u)} ({d.get('relation')})" for u, _, d in sub.in_edges(inspect_node, data=True)]
            out_edges = [f"({d.get('relation')}) {sub.nodes[v].get('label', v)}" for _, v, d in sub.out_edges(inspect_node, data=True)]
            st.caption(f"**Incoming:** {', '.join(in_edges) or 'None'} | **Outgoing:** {', '.join(out_edges) or 'None'}")

    with tabs[4]:
        st.subheader("1. Student Knowledge Base & 2. Career Requirements")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**A. KNOWN FACTS (Student Skills)**")
            st.write(", ".join(kb.get_skill_name(s) for s in fc_result.initial_known_facts) or "None")
        with col2:
            st.markdown("**B. MISSING FACTS (Required Skills Missing)**")
            st.write(", ".join(kb.get_skill_name(s) for s in fc_result.initial_missing_facts) or "None")

        st.divider()
        st.subheader("3. Forward Chaining Execution")
        if fc_result.trace:
            for step in fc_result.trace:
                with st.expander(f"Step {step.step_number}: [{step.rule_id}] {step.rule_name} ({step.category})", expanded=True):
                    st.write(f"**IF Condition:** `{step.if_condition}`")
                    st.write(f"**Evaluated Values:** `{step.evaluated_values}`")
                    st.write(f"**Why Matched:** {step.matched_condition}")
                    st.write(f"**C. Inferred Facts:** {', '.join(step.inferred_facts) or 'None'}")
                    st.write(f"**D. Recommendations:** {'; '.join(step.recommendations) or 'None'}")
                    st.caption(f"Explanation: {step.explanation}")
        else:
            st.write("No production rules activated for the current profile.")

        st.divider()
        st.subheader("4. Backward Chaining Goal Verification")
        goal_skill = st.selectbox(
            "Select Goal Skill to Verify",
            options=all_skills,
            index=all_skills.index("deep_learning") if "deep_learning" in all_skills else 0,
            format_func=kb.get_skill_name,
        )
        bc_tree = ie.backward_chain(goal_skill, known_set)
        st.markdown(render_backward_tree(bc_tree))
        consolidated_deps = ie.get_consolidated_dependencies(bc_tree)
        st.info(
            "**5. Consolidated Missing Dependencies (Unique):** "
            + (", ".join(kb.get_skill_name(d) for d in consolidated_deps) if consolidated_deps else "None — Goal is satisfied!")
        )

        st.divider()
        st.subheader("8. Final Inference Summary")
        st.write(f"**Target Career:** {summary.target_career_or_skill}")
        st.write(f"**Readiness Formula:** `{summary.readiness_formula}` — {summary.readiness_status}")
        st.write(f"**Rules Activated:** {', '.join(summary.rules_activated) or 'None'}")
        st.write(f"**Known Skills:** {summary.known_skills_count} | **Missing Required:** {summary.missing_required_count} | **Additional Prerequisites:** {summary.additional_prerequisites_count}")


if __name__ == "__main__":
    main()

