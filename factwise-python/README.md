Accoring to the given Problem Statement The project folder that I came up with is going to have the below structure

db
    users.json
    teams.json
    boards.json
    tasks.json

__init__.py
user.py
team.py
project_board.py
user_base.py
team_base.py
project_board_base.py
README.md
requirements.txt
main.py

In my Pov "The Team Project Planner Tool" is used to manage teams, boards, and tasks.

Dependencies Used: Python 3.x 

Assumptions:

Unique constraints for usernames and board names are enforced at the application level.
Users and teams are linked via the "users" field in the team object.
Boards can only be closed if all tasks are marked as complete.

Thought Process:

Used JSON files for simplicity and ease of use.
Defined abstract base classes for users, teams, and project boards to ensure a clear API contract.
Implemented the base classes with file-based persistence.
Added constraints and validation to ensure data integrity and consistency.
Provided an example script to demonstrate the usage of the APIs.
