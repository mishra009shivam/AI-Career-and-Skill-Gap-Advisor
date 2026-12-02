# User Manual

## 1. Introduction
Welcome to the **AI Career and Skill-Gap Advisor**. This web application helps you evaluate your readiness for technical careers, identify missing skills, and follow a prerequisite-ordered learning roadmap.

## 2. Installation
Open **Windows PowerShell** in the project folder and run:
```powershell
python -m pip install -r requirements.txt
```

## 3. Launching the Application
```powershell
python -m streamlit run app.py
```
Your browser will open at `http://localhost:8501`.

## 4. Creating Your Student Profile
1. In the left **Sidebar**, enter your **Student Name**.
2. Under **Select Your Current Skills**, choose all skills you already know.
3. Under **Choose Target Role**, select your desired career (e.g., *Machine Learning Engineer*).

## 5. Exploring the Tabs
- **🏠 Dashboard:** Displays your **Career Readiness %**, **Matched Required Skills**, **Missing Required Skills**, **Estimated Learning Hours**, and **Symbolic Advisor Recommendations**.
- **📊 Skill Gap Analysis:** Lists Matched Required Skills, Missing Required Skills, Missing Recommended Skills, and Missing Transitive Prerequisites.
- **🗺️ Learning Roadmap:** Shows an ordered, step-by-step curriculum generated via topological sorting so you never study an advanced topic before its prerequisites.
- **🕸️ Semantic Network:** Displays a graph of your target career and its required/recommended skills (Green = known, Amber = missing, Indigo = career).
- **⚙️ Inference & Rules:**
  - **Forward Chaining Reasoning Trace:** Shows every production rule that fired, why it matched, and what facts/recommendations it inferred.
  - **Backward Chaining Goal Verification:** Select any skill (e.g., *Deep Learning*) to inspect its recursive prerequisite proof tree (`✅ SATISFIED` vs. `❌ MISSING`).

## 6. Troubleshooting
- **`pip.exe` blocked:** Use `python -m pip install -r requirements.txt`.
- **`streamlit` not recognized:** Use `python -m streamlit run app.py`.

