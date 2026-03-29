from dataclasses import dataclass, field
from typing import Optional, Dict, Any
from openenv.core.env_server.types import Action, Observation, State

CATEGORIES = ["billing", "technical", "general", "spam"]
PRIORITIES = ["high", "medium", "low"]

class EmailTriageAction(Action):
    category: str = "general"
    priority: str = "low"
    response_subject: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

class EmailTriageObservation(Observation):
    email_subject: str = ""
    email_body: str = ""
    task_level: str = "easy"
    attempts_remaining: int = 3
    message: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

class EmailTriageState(State):
    task_level: str = "easy"
    current_email_id: int = 0
