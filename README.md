# Enhanced Todo CLI

A modern, feature-rich command-line todo application built with Python and the Rich library for a beautiful and user-friendly terminal interface. This project showcases a clean, modular architecture and a spec-driven development process guided by AI agents.

## Features

- **Add Tasks**: Create new tasks with a title, description, priority, tags, and an optional due date.
- **List Tasks**: View all tasks in a well-formatted table, with overdue tasks highlighted.
- **Update Tasks**: Modify the details of any existing task.
- **Toggle Completion**: Mark tasks as complete or incomplete.
- **Delete Tasks**: Remove tasks from your list.
- **Rich CLI**: A visually appealing and easy-to-use interface powered by the Rich library.

## Technologies Used

- **Python 3.13+**
- **Rich**: For creating beautiful and intuitive command-line interfaces.
- **uv**: For managing project dependencies and virtual environments.

## How to Run

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Set up the environment:**
    This project uses `uv` for dependency management. If you don't have it installed, you can install it with:
    ```bash
    pip install uv
    ```
    Then, create the virtual environment and install the dependencies:
    ```bash
    uv sync
    ```

3.  **Run the application:**
    You can run the application using either `uv` or the standard Python module command:

    Using `uv`:
    ```bash
    uv run python -m src.main
    ```

    Using Python directly:
    ```bash
    python -m src.main
    ```

## How to Run Tests

1.  Navigate to the project's root directory.
2.  Run the tests using the following command:
    ```bash
    python -m unittest discover tests
    ```
