# Technical Plan for Phase I: Todo In-Memory Python Console App

## 1. Overview & Architecture
The application will be designed with a clear separation of concerns, organized into three primary layers, even for this simple implementation. This layered architecture directly supports the "Extensible by Design" principle from the constitution.

-   **Presentation Layer (`ui.py`)**: Responsible for all user interaction. It will display the menu, capture user input, and print application output and errors. It knows nothing about how tasks are stored or managed.
-   **Service/Logic Layer (`service.py`)**: Contains the core business logic. A `TodoService` class will manage the list of tasks, handling operations like adding, updating, deleting, and retrieving tasks. It acts as the intermediary between the UI and the data model and is unaware of the console.
-   **Data Model Layer (`models.py`)**: Defines the structure of a `Task`. This will be a simple data container (e.g., a `dataclass`) with no logic of its own.

A `main.py` file will act as the application's entry point, responsible for initializing the layers and running the main application loop.

## 2. Technology & Tooling Decisions
-   **Python Version**: Python 3.13+, as mandated by the constitution. This allows us to use modern language features, including robust type hinting.
-   **Dependency Management**: `uv` will be used to create and manage the virtual environment. No external packages will be installed, adhering to the "Technology Stack Purity" principle.
-   **No External Libraries**: The standard library is sufficient to meet all functional requirements. Using `input()` for user input, `print()` for output, and a `while` loop for the main application menu is simple, robust, and avoids unnecessary dependencies. This aligns with the "In-Memory Simplicity" principle.
-   **Console Handling**: A simple, infinite `while` loop in `main.py` will present a numbered menu of options to the user. User input will determine which function in the `ui.py` module to call.

## 3. Project Structure
The project will follow a standard Python application layout to promote modularity and clarity.

```
todo-list-app/
├── .venv/                   # Virtual environment managed by uv
├── src/
│   ├── __init__.py
│   ├── main.py              # Application entry point and main loop
│   ├── models.py            # Contains the Task data class
│   ├── service.py           # Contains the TodoService class (business logic)
│   └── ui.py                # Handles all console input and output
├── tests/
│   ├── __init__.py
│   └── test_service.py      # Unit tests for the TodoService
├── .gitignore
├── pyproject.toml           # Project metadata and uv configuration
└── README.md
```

## 4. Data Model
-   **Task Representation**: A `dataclass` from the `dataclasses` standard library module will be used for the `Task` model. This is modern, requires minimal boilerplate, and provides a clear structure.
-   **Fields**:
    -   `id`: `int` (A unique, auto-incrementing integer)
    -   `title`: `str` (A non-empty string for the task's title)
    -   `description`: `str` (A string for the task's details)
    -   `completed`: `bool` (Defaults to `False`)
-   **In-Memory Storage**: A private list (`_tasks: list[Task]`) within the `TodoService` class will hold all `Task` objects. A separate private counter (`_next_id: int`) will be used to generate unique IDs.

## 5. Core Components & Responsibilities
-   **`models.Task` (`dataclass`)**:
    -   Purely a data container with no methods.
    -   Represents a single todo item with `id`, `title`, `description`, and `completed` fields.
-   **`service.TodoService` (`class`)**:
    -   Manages the lifecycle of tasks.
    -   Provides methods: `add_task(title, description) -> Task`, `get_all_tasks() -> list[Task]`, `get_task_by_id(task_id) -> Task | None`, `update_task(task_id, title, description) -> Task | None`, `toggle_task_completion(task_id) -> Task | None`, `delete_task(task_id) -> bool`.
    -   Encapsulates all business logic and validation (e.g., finding a task, checking for duplicates is not a requirement).
-   **`ui.py` (module)**:
    -   Contains functions for interacting with the user, such as `display_menu()`, `get_user_choice()`, `get_new_task_details()`, `display_tasks(tasks)`, `display_message(message)`, and `display_error(message)`.
    -   These functions will delegate all actions to an instance of `TodoService`.
-   **`main.py` (module)**:
    -   Initializes `TodoService`.
    -   Runs the main application loop, calling functions from `ui.py` based on user input.

## 6. Key Implementation Guidelines
-   **PEP 8 Compliance**: All code must be formatted according to PEP 8 standards.
-   **Type Hints**: All function signatures and variables must include type hints, enforced by the plan.
-   **Docstrings**: Every module, class, and function must have a clear, concise docstring explaining its purpose.
-   **Input Validation**: The `service` layer will be responsible for validating business rules (e.g., task ID exists). The `ui` layer will handle initial input validation (e.g., ensuring an ID provided is an integer).
-   **Error Handling**: The `service` layer will return `None` or raise specific, custom exceptions (e.g., `TaskNotFoundError`) on failure. The `ui` layer will catch these and display friendly error messages.
-   **ID Generation**: The `TodoService` will manage a simple integer counter that increments for each new task, ensuring unique IDs within a session.

## 7. Testing Approach
-   **Framework**: The standard `unittest` library will be used.
-   **Scope**: Unit tests in `test_service.py` will target the public methods of the `TodoService` class exclusively.
-   **Assertions**: Tests will cover:
    -   Adding a task and verifying it's in the list.
    -   Deleting a task and verifying it's removed.
    -   Updating a task and verifying the changes.
    -   Toggling completion status.
    -   Attempting to operate on a non-existent task ID.
-   **UI Testing**: The UI will not be unit tested, as this is complex for a console app and provides low value for this phase. Correctness will be verified through the specification's acceptance criteria.

## 8. Future-Proofing Considerations
This design strongly supports future evolution:
-   **Persistence**: The `TodoService` acts as a repository. Its internal list-based storage can be swapped with a database-backed implementation (e.g., using SQLite or an ORM) with zero changes required in the `ui.py` or `main.py` files.
-   **API/UI**: Since the service layer is decoupled, it can be easily exposed via a REST API (e.g., with FastAPI) or used by a different UI (e.g., a GUI) in a future phase. The core logic remains independent and reusable.