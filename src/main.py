"""
This module is the main entry point for the Enhanced Todo application.
"""
from src.service import TodoService
import src.ui as ui
from datetime import datetime, timedelta

def main():
    """
    The main application loop for the rich-based console UI.
    """
    todo_service = TodoService()

    # Add some sample data for demonstration
    todo_service.add_task("Buy groceries", "Milk, Bread, Cheese", "high", ["shopping"], datetime.now() + timedelta(days=1))
    todo_service.add_task("Finish report", "Complete the Q4 sales report", "medium", ["work", "reports"], datetime.now() + timedelta(days=2))
    todo_service.add_task("Call mom", "Wish her a happy birthday", "low", ["personal"], None)
    todo_service.add_task("Overdue Task", "This task is overdue and incomplete", "high", ["urgent"], datetime.now() - timedelta(days=1))


    try:
        while True:
            ui.display_menu()
            choice = ui.get_user_choice()

            try:
                if choice == '1':
                    title, desc, priority, tags, due = ui.get_new_task_details()
                    if title:
                        task = todo_service.add_task(title, desc, priority, tags, due)
                        ui.display_message(f"Task '{task.title}' added successfully with ID {task.id}.")
                    else:
                        ui.display_error("Title cannot be empty.")
                
                elif choice == '2':
                    all_tasks = todo_service.get_all_tasks()
                    ui.display_tasks(all_tasks)

                elif choice == '3':
                    task_id, title, desc, prio, tags, due = ui.get_update_task_details()
                    if title:
                        updated_task = todo_service.update_task(task_id, title, desc, prio, tags, due)
                        if updated_task:
                            ui.display_message(f"Task {task_id} updated successfully.")
                        else:
                            ui.display_error(f"Task with ID {task_id} not found.")
                    else:
                        ui.display_error("Title cannot be empty.")

                elif choice == '4':
                    task_id = ui.get_task_id_from_user()
                    task = todo_service.toggle_task_completion(task_id)
                    if task:
                        status = "complete" if task.completed else "incomplete"
                        ui.display_message(f"Task {task.id} marked as {status}.")
                    else:
                        ui.display_error(f"Task with ID {task_id} not found.")

                elif choice == '5':
                    task_id = ui.get_task_id_from_user()
                    if todo_service.delete_task(task_id):
                        ui.display_message(f"Task {task_id} deleted successfully.")
                    else:
                        ui.display_error(f"Task with ID {task_id} not found.")
                
                elif choice == '0':
                    ui.display_message("Exiting the application. Goodbye!")
                    break

            except Exception as e:
                ui.display_error(f"An unexpected error occurred: {e}")
    except KeyboardInterrupt:
        ui.display_message("Exiting the application. Goodbye!")


if __name__ == "__main__":
    main()