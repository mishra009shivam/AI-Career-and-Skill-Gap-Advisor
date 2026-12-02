"""Knowledge Base loader and validator for the AI Career and Skill-Gap Advisor."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Optional


DEFAULT_KB_PATH = Path(__file__).resolve().parent.parent / "data" / "knowledge_base.json"


class KnowledgeBaseError(Exception):
    """Raised when the knowledge base file is missing or malformed."""


class KnowledgeBase:
    """Manages structured domain knowledge: skills, careers, and production rules."""

    def __init__(self, kb_path: Optional[Path | str] = None) -> None:
        self.kb_path = Path(kb_path) if kb_path else DEFAULT_KB_PATH
        self._data: Dict[str, Any] = {}
        self.load()

    def load(self) -> None:
        """Load and validate the JSON knowledge base from disk."""
        if not self.kb_path.exists():
            raise KnowledgeBaseError(f"Knowledge base file not found: {self.kb_path}")

        try:
            with self.kb_path.open("r", encoding="utf-8") as f:
                self._data = json.load(f)
        except json.JSONDecodeError as exc:
            raise KnowledgeBaseError(f"Invalid JSON in knowledge base: {exc}") from exc

        for required_key in ("skills", "careers", "production_rules"):
            if required_key not in self._data:
                raise KnowledgeBaseError(f"Missing required key '{required_key}' in knowledge base.")

    @property
    def skills(self) -> Dict[str, Dict[str, Any]]:
        """Return all skill definitions keyed by skill ID."""
        return self._data["skills"]

    @property
    def careers(self) -> Dict[str, Dict[str, Any]]:
        """Return all career definitions keyed by career ID."""
        return self._data["careers"]

    @property
    def production_rules(self) -> List[Dict[str, Any]]:
        """Return all production rules sorted by descending priority."""
        return sorted(
            self._data["production_rules"],
            key=lambda r: r.get("priority", 0),
            reverse=True,
        )

    def get_skill(self, skill_id: str) -> Dict[str, Any]:
        """Return metadata for a single skill ID."""
        if skill_id not in self.skills:
            raise KeyError(f"Unknown skill ID: '{skill_id}'")
        return self.skills[skill_id]

    def get_skill_name(self, skill_id: str) -> str:
        """Return human-readable name for a skill ID."""
        return self.skills.get(skill_id, {}).get("name", skill_id)

    def get_career(self, career_id: str) -> Dict[str, Any]:
        """Return metadata for a single career ID."""
        if career_id not in self.careers:
            raise KeyError(f"Unknown career ID: '{career_id}'")
        return self.careers[career_id]

    def get_all_skill_ids(self) -> List[str]:
        """Return sorted list of all skill IDs."""
        return sorted(self.skills.keys())

    def get_all_career_ids(self) -> List[str]:
        """Return sorted list of all career IDs."""
        return sorted(self.careers.keys())

