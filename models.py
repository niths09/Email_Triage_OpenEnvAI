from dataclasses import dataclass, field
from typing import Optional, Dict, Any

# Valid categories and priorities
CATEGORIES = ["billing", "technical", "general", "spam"]
PRIORITIES = ["high", "medium", "low"]

@dataclass
class EmailTriageAction:
    """What the AI agent does — categorize, prioritize, respond."""
    category: str        # billing / technical / general / spam
    priority: str        # high / medium / low
    response_subject: str = ""  # Only needed for Task 3 (hard)
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class EmailTriageObservation:
    """What the AI agent sees — the email content."""
    done: bool
    reward: Optional[float]
    email_subject: str
    email_body: str
    task_level: str      # easy / medium / hard
    attempts_remaining: int
    message: str
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class EmailTriageState:
    """Episode metadata."""
    episode_id: Optional[str] = None
    step_count: int = 0
    task_level: str = "easy"
    current_email_id: int = 0