# Task Breakdown for Phase I: Todo In-Memory Python Console App

This document breaks down the implementation of the Todo Console App into small, actionable, and independently executable tasks, based on the approved Technical Plan.

## Phase 1: Project Setup
These tasks establish the project's directory structure.

- [x] T001 Create the source directory `src/`
- [x] T002 Create the tests directory `tests/`
- [x] T003 [P] Create an empty `src/__init__.py` file
- [x] T004 [P] Create an empty `src/main.py` file
- [x] T005 [P] Create an empty `src/models.py` file
- [x] T006 [P] Create an empty `src/service.py` file
- [x] T007 [P] Create an empty `src/ui.py` file
- [x] T008 [P] Create an empty `tests/__init__.py` file
- [x] T009 [P] Create an empty `tests/test_service.py` file

## Phase 2: Foundational Data Model
This phase creates the core data object used throughout the application.

- [x] T010 Implement the `Task` dataclass in `src/models.py` with fields: `id` (int), `title` (str), `description` (str), and `completed` (bool).

## Phase 3: Core Service Logic
These tasks build the business logic layer, which manages the tasks.

- [x] T011 Create the `TodoService` class in `src/service.py` with an in-memory list for storage (`_tasks`) and an ID counter (`_next_id`).
- [x] T012 [US1] Implement the `get_all_tasks()` method in `src/service.py` to return the list of all tasks.
- [x] T013 [US1] Implement the `get_task_by_id()` helper method in `src/service.py`.
- [x] T014 [US2] Implement the `add_task(title: str, description: str)` method in `src/service.py`. It should create a `Task` instance and add it to the `_tasks` list.
- [x] T015 [US3] Implement the `toggle_task_completion(task_id: int)` method in `src/service.py`.
- [x] T016 [US4] Implement the `update_task(task_id: int, title: str, description: str)` method in `src/service.py`.
- [x] T017 [US5] Implement the `delete_task(task_id: int)` method in `src/service.py`.

## Phase 4: Console UI Implementation
These tasks create the user-facing presentation layer.

- [x] T018 [US1] Implement `display_tasks(tasks: list[Task])` function in `src/ui.py`. It should print a formatted list of tasks, indicating completion status. Handle the case where the list is empty.
- [x] T019 Implement `display_menu()` in `src/ui.py` to show the main menu of options.
- [x] T020 Implement `get_user_choice()` in `src/ui.py` to prompt the user for their menu selection.
- [x] T021 Implement generic helper functions `display_message(message: str)` and `display_error(message: str)` in `src/ui.py`.
- [x] T022 [US2] Implement `get_new_task_details()` in `src/ui.py` to prompt for a new task's title and description.
- [x] T023 [US4] Implement `get_update_task_details()` in `src/ui.py` to get a task ID and the new details.
- [x] T024 [US3][US5] Implement `get_task_id_from_user()` in `src/ui.py` to get a task ID for completion or deletion.

## Phase 5: Main Application Loop & Integration
This phase integrates all components.

- [x] T025 In `src/main.py`, create the main application loop that initializes `TodoService`, displays the menu, gets user input, and calls the appropriate UI functions.

## Phase 6: Testing
This phase focuses on verifying the core logic.

- [x] T026 In `tests/test_service.py`, set up the `unittest.TestCase` for `TodoService`.
- [x] T027 [P] [US2] Write a test for `test_add_task` in `tests/test_service.py`.
- [x] T028 [P] [US1] Write a test for `test_get_all_tasks` in `tests/test_service.py`.
- [x] T029 [P] [US4] Write a test for `test_update_task` in `tests/test_service.py`.
- [x] T030 [P] [US3] Write a test for `test_toggle_task_completion` in `tests/test_service.py`.
- [x] T031 [P] [US5] Write a test for `test_delete_task` in `tests/test_service.py`.
- [x] T032 [P] Write tests for edge cases, like operating on a non-existent ID, in `tests/test_service.py`.
- [x] T033 Run all tests using `python -m unittest discover tests`.

## Phase 7: Documentation and Finalization
- [x] T034 Create a `pyproject.toml` file with basic project metadata.
- [x] T035 Create a `README.md` file with a brief description of the project and instructions on how to run it.
- [x] T036 Create a `.gitignore` file to exclude common Python artifacts like `__pycache__` and `.venv`.
