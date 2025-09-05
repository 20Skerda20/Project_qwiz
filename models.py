from dataclasses import dataclass
from typing import List
from datetime import datetime

@dataclass
class QuizQuestion:
    question: str
    options: List[str]
    correct_option: int

@dataclass
class QuizResult:
    user_id: int
    username: str
    score: int
    total_questions: int
    completion_date: str