"""PE lesson-plan batch generator."""

from .curriculum import CURRICULUM, list_sports
from .generator import UnitPlan, generate_unit, to_markdown
from .docx_export import export_docx

__all__ = ["CURRICULUM", "UnitPlan", "export_docx", "generate_unit", "list_sports", "to_markdown"]
__version__ = "0.1.0"
