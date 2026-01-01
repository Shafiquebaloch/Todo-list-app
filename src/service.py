"""
This module contains the core business logic for managing tasks.
"""
from typing import List, Optional
from datetime import datetime
from src.models import Task

class TodoService:
    """
    Manages the lifecycle of tasks using in-memory storage.
    """

    def __init__(self):
        """
        Initializes the TodoService with an in-memory storage for tasks.
        """
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieves all tasks, sorted by due date (tasks with no due date last).
        """
        return sorted(
            self._tasks,
            key=lambda t: (t.due_datetime is None, t.due_datetime),
        )

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Finds a task by its ID.

        Args:
            task_id (int): The ID of the task to find.

        Returns:
            Optional[Task]: The found task, or None if not found.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def add_task(
        self,
        title: str,
        description: str,
        priority: str,
        tags: List[str],
        due_datetime: Optional[datetime],
    ) -> Task:
        """
        Adds a new enhanced task.

        Args:
            title (str): The title of the task.
            description (str): The description of the task.
            priority (str): The priority of the task.
            tags (List[str]): A list of tags for the task.
            due_datetime (Optional[datetime]): The due date and time for the task.

        Returns:
            Task: The newly created task.
        """
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            due_datetime=due_datetime,
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def update_task(
        self,
        task_id: int,
        title: str,
        description: str,
        priority: str,
        tags: List[str],
        due_datetime: Optional[datetime],
    ) -> Optional[Task]:
        """
        Updates an existing task's details.

        Args:
            task_id (int): The ID of the task to update.
            title (str): The new title for the task.
            description (str): The new description for the task.
            priority (str): The new priority for the task.
            tags (List[str]): The new tags for the task.
            due_datetime (Optional[datetime]): The new due date and time for the task.

        Returns:
            Optional[Task]: The updated task, or None if the task was not found.
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.title = title
            task.description = description
            task.priority = priority
            task.tags = tags
            task.due_datetime = due_datetime
            return task
        return None

    def toggle_task_completion(self, task_id: int) -> Optional[Task]:
        """
        Toggles the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle.

        Returns:
            Optional[Task]: The updated task, or None if the task was not found.
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = not task.completed
            return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task by its ID.

        Args:
            task_id (int): The ID of the task to delete.

        Returns:
            bool: True if the task was deleted, False otherwise.
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False