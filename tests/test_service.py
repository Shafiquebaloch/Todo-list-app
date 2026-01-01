"""
This module contains unit tests for the TodoService.
"""
import unittest
from src.service import TodoService
from src.models import Task

class TestTodoService(unittest.TestCase):
    """
    Test suite for the TodoService class.
    """

    def setUp(self):
        """
        Set up a new TodoService instance before each test.
        """
        self.service = TodoService()
        self.service.add_task("Test Task 1", "Description 1")
        self.service.add_task("Test Task 2", "Description 2")

    def test_add_task(self):
        """
        Test adding a new task.
        """
        initial_count = len(self.service.get_all_tasks())
        task = self.service.add_task("Test Task 3", "Description 3")
        self.assertEqual(len(self.service.get_all_tasks()), initial_count + 1)
        self.assertEqual(task.title, "Test Task 3")
        self.assertFalse(task.completed)

    def test_get_all_tasks(self):
        """
        Test retrieving all tasks.
        """
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 2)

    def test_get_task_by_id(self):
        """
        Test retrieving a task by its ID.
        """
        task = self.service.get_task_by_id(1)
        self.assertIsNotNone(task)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task 1")

        task_none = self.service.get_task_by_id(999)
        self.assertIsNone(task_none)

    def test_update_task(self):
        """
        Test updating an existing task.
        """
        updated_task = self.service.update_task(1, "Updated Title", "Updated Description")
        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "Updated Title")
        self.assertEqual(updated_task.description, "Updated Description")
        
        task_none = self.service.update_task(999, "t", "d")
        self.assertIsNone(task_none)

    def test_toggle_task_completion(self):
        """
        Test toggling the completion status of a task.
        """
        task = self.service.get_task_by_id(1)
        self.assertFalse(task.completed)

        self.service.toggle_task_completion(1)
        self.assertTrue(task.completed)

        self.service.toggle_task_completion(1)
        self.assertFalse(task.completed)
        
        task_none = self.service.toggle_task_completion(999)
        self.assertIsNone(task_none)

    def test_delete_task(self):
        """
        Test deleting a task.
        """
        initial_count = len(self.service.get_all_tasks())
        deleted = self.service.delete_task(1)
        self.assertTrue(deleted)
        self.assertEqual(len(self.service.get_all_tasks()), initial_count - 1)
        
        deleted_none = self.service.delete_task(999)
        self.assertFalse(deleted_none)

if __name__ == '__main__':
    unittest.main()
