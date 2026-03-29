from dataclasses import dataclass, field
from typing import Optional, Dict, Any

CATEGORIES = ["billing", "technical", "general", "spam"]
PRIORITIES = ["high", "medium", "low"]

@dataclass
class EmailTriageAction:
    category: str = "general"
    priority: str = "low"
    response_subject: str = ""

@dataclass  
class EmailTriageObservation:
    done: bool = False
    reward: Optional[float] = None
    email_subject: str = ""
    email_body: str = ""
    task_level: str = "easy"
    attempts_remaining: int = 3
    message: str = ""

@dataclass
class EmailTriageState:
    episode_id: Optional[str] = None
    step_count: int = 0
    task_level: str = "easy"
    current_email_id: int = 0
