import random
import uuid
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models import EmailTriageAction, EmailTriageObservation, EmailTriageState, CATEGORIES, PRIORITIES

# Email dataset with correct answers
EMAILS = [
    {
        "subject": "My invoice is incorrect",
        "body": "Hi, I was charged twice for my subscription this month. Please fix this immediately.",
        "correct_category": "billing",
        "correct_priority": "high",
        "good_response_keywords": ["invoice", "charge", "refund", "billing"]
    },
    {
        "subject": "App keeps crashing",
        "body": "Your mobile app crashes every time I try to open it. I've reinstalled it twice.",
        "correct_category": "technical",
        "correct_priority": "high",
        "good_response_keywords": ["crash", "technical", "fix", "support"]
    },
    {
        "subject": "What are your office hours?",
        "body": "Hello, I just wanted to know what time your support team is available.",
        "correct_category": "general",
        "correct_priority": "low",
        "good_response_keywords": ["hours", "available", "support", "team"]
    },
    {
        "subject": "You won a prize!!!",
        "body": "Congratulations! Click here to claim your $1000 prize now!!!",
        "correct_category": "spam",
        "correct_priority": "low",
        "good_response_keywords": ["spam", "ignore", "blocked"]
    },
    {
        "subject": "Cannot login to my account",
        "body": "I have been trying to login for 2 days but keep getting an error message.",
        "correct_category": "technical",
        "correct_priority": "high",
        "good_response_keywords": ["login", "account", "password", "access"]
    },
    {
        "subject": "Request for refund",
        "body": "I would like to request a refund for my last payment as the service was not working.",
        "correct_category": "billing",
        "correct_priority": "medium",
        "good_response_keywords": ["refund", "payment", "billing", "process"]
    },
]


def grade_easy(action: EmailTriageAction, email: dict) -> float:
    """Task 1: Only category matters."""
    return 1.0 if action.category == email["correct_category"] else 0.0


def grade_medium(action: EmailTriageAction, email: dict) -> float:
    """Task 2: Category + priority."""
    category_score = 1.0 if action.category == email["correct_category"] else 0.0
    priority_score = 1.0 if action.priority == email["correct_priority"] else 0.0
    return (category_score * 0.6) + (priority_score * 0.4)


def grade_hard(action: EmailTriageAction, email: dict) -> float:
    """Task 3: Category + priority + response subject."""
    category_score = 1.0 if action.category == email["correct_category"] else 0.0
    priority_score = 1.0 if action.priority == email["correct_priority"] else 0.0
    keywords = email["good_response_keywords"]
    response_lower = action.response_subject.lower()
    keyword_hits = sum(1 for kw in keywords if kw in response_lower)
    response_score = min(1.0, keyword_hits / 2)
    return (category_score * 0.5) + (priority_score * 0.3) + (response_score * 0.2)


class EmailTriageEnvironment:
    def __init__(self):
        self._state = EmailTriageState()
        self._current_email = None
        self._task_level = "easy"
        self._attempts = 3

    def reset(self) -> EmailTriageObservation:
        self._task_level = "easy"
        self._attempts = 3
        self._current_email = random.choice(EMAILS)
        self._state = EmailTriageState(
            episode_id=str(uuid.uuid4()),
            step_count=0,
            task_level=self._task_level,
            current_email_id=EMAILS.index(self._current_email),
        )
        return EmailTriageObservation(
            done=False,
            reward=None,
            email_subject=self._current_email["subject"],
            email_body=self._current_email["body"],
            task_level=self._task_level,
            attempts_remaining=self._attempts,
            message=f"Task: {self._task_level.upper()} — Categorize this email.",
        )

    def step(self, action: EmailTriageAction) -> EmailTriageObservation:
        self._state.step_count += 1
        self._attempts -= 1

        # Validate inputs
        if action.category not in CATEGORIES:
            return EmailTriageObservation(
                done=False,
                reward=0.0,
                email_subject=self._current_email["subject"],
                email_body=self._current_email["body"],
                task_level=self._task_level,
                attempts_remaining=self._attempts,
                message=f"Invalid category '{action.category}'. Choose from: {CATEGORIES}",
            )

        # Grade based on task level
        if self._task_level == "easy":
            reward = grade_easy(action, self._current_email)
        elif self._task_level == "medium":
            reward = grade_medium(action, self._current_email)
        else:
            reward = grade_hard(action, self._current_email)

        # Level up on correct answer
        if reward >= 0.8:
            if self._task_level == "easy":
                self._task_level = "medium"
                self._current_email = random.choice(EMAILS)
                self._attempts = 3
                return EmailTriageObservation(
                    done=False,
                    reward=reward,
                    email_subject=self._current_email["subject"],
                    email_body=self._current_email["body"],
                    task_level=self._task_level,
                    attempts_remaining=self._attempts,
                    message=f"Correct! Moving to MEDIUM. Now also set the priority.",
                )
            elif self._task_level == "medium":
                self._task_level = "hard"
                self._current_email = random.choice(EMAILS)
                self._attempts = 3
                return EmailTriageObservation(
                    done=False,
                    reward=reward,
                    email_subject=self._current_email["subject"],
                    email_body=self._current_email["body"],
                    task_level=self._task_level,
                    attempts_remaining=self._attempts,
                    message=f"Great! Moving to HARD. Now categorize, prioritize AND write a response subject.",
                )
            else:
                return EmailTriageObservation(
                    done=True,
                    reward=1.0,
                    email_subject=self._current_email["subject"],
                    email_body=self._current_email["body"],
                    task_level=self._task_level,
                    attempts_remaining=self._attempts,
                    message=f"Perfect! You completed all 3 tasks!",
                )

        done = self._attempts <= 0
        return EmailTriageObservation(
            done=done,
            reward=reward,
            email_subject=self._current_email["subject"],
            email_body=self._current_email["body"],
            task_level=self._task_level,
            attempts_remaining=self._attempts,
            message=f"Score: {reward:.2f} | Correct category: {self._current_email['correct_category']} | {'Game over!' if done else 'Try again!'}",
        )

    @property
    def state(self) -> EmailTriageState:
        return self._state