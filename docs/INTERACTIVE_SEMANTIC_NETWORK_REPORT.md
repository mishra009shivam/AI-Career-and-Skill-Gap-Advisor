# Interactive Semantic Network Report (2D)

## 1. Libraries Used
- **Plotly (`plotly>=5.20.0`)**: Interactive 2D (`go.Scatter`) graph rendering with pan, zoom, and hover tooltips.
- **NetworkX (`networkx>=3.2`)**: Extracts career subgraphs (`sn.get_career_subgraph(career_id)`) and computes 2D force-directed layouts (`nx.spring_layout(sub, dim=2, seed=42, k=2.4, iterations=120, scale=2.0)`).

## 2. How Nodes and Edges Are Generated
- Implemented in `src/graph_visualizer.py` (`prepare_graph_data`, `build_2d_figure`).
- Uses the live `SemanticNetwork` and `KnowledgeBase`—no hardcoded or fake graphs.
- **Node Colors:**
  - **Career:** Purple (`#7C3AED`)
  - **Known Skill:** Green (`#10B981`)
  - **Missing Skill:** Orange (`#F59E0B`)
  - **Concept:** Blue (`#3B82F6`)
- **Edge Relations:** `requires`, `recommends`, `prerequisite_of`, `is_a`.

## 3. How to Operate the Visualization
- Open the **🕸️ Semantic Network** tab to view the Interactive 2D graph directly.
- **Pan & Zoom:** Drag to pan, scroll to zoom, hover over nodes or edge midpoints for relationship details, and click **🔄 Reset / Fit View** or Plotly's modebar **Reset axes**.

## 4. Test Results & Limitations
- **Automated Tests:** `python -m pytest -v` — **20 passed in 0.93s**, including `test_graph_visualizer_2d_data_preparation` and `test_graph_visualizer_updates_on_career_change`.
- **Manual Browser Testing:** Not executed in this session.
