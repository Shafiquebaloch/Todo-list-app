"""
This module contains the data models for the application.
"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

@dataclass
class Task:
    """
    Represents a single todo item with enhanced features.

    Attributes:
        id (int): A unique identifier for the task.
        title (str): The title of the task.
        description (str): A detailed description of the task.
        priority (str): The priority level ('high', 'medium', 'low').
        tags (List[str]): A list of tags associated with the task.
        due_datetime (Optional[datetime]): The due date and time for the task.
        completed (bool): The completion status of the task.
    """
    id: int
    title: str
    description: str
    priority: str = "medium"
    tags: List[str] = field(default_factory=list)
    due_datetime: Optional[datetime] = None
    completed: bool = False