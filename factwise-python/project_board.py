import json
from datetime import datetime
from .project_board_base import ProjectBoardBase

class ProjectBoard(ProjectBoardBase):
    def __init__(self):
        self.boards_file_path = './db/boards.json'
        self.tasks_file_path = './db/tasks.json'
        try:
            with open(self.boards_file_path, 'r') as file:
                self.boards = json.load(file)
        except FileNotFoundError:
            self.boards = []

        try:
            with open(self.tasks_file_path, 'r') as file:
                self.tasks = json.load(file)
        except FileNotFoundError:
            self.tasks = []

    def save_boards(self):
        with open(self.boards_file_path, 'w') as file:
            json.dump(self.boards, file, indent=4)

    def save_tasks(self):
        with open(self.tasks_file_path, 'w') as file:
            json.dump(self.tasks, file, indent=4)

    def create_board(self, request: str):
        data = json.loads(request)
        name = data['name']
        description = data['description']
        team_id = data['team_id']
        creation_time = data['creation_time']

        if len(name) > 64 or len(description) > 128:
            raise ValueError("Name must be 64 characters or less and description 128 characters or less")

        if any(board['name'] == name and board['team_id'] == team_id for board in self.boards):
            raise ValueError("Board name must be unique for a team")

        board_id = str(len(self.boards) + 1)

        new_board = {
            "id": board_id,
            "name": name,
            "description": description,
            "team_id": team_id,
            "creation_time": creation_time,
            "status": "OPEN"
        }

        self.boards.append(new_board)
        self.save_boards()

        return json.dumps({"id": board_id})

    def close_board(self, request: str) -> str:
        data = json.loads(request)
        board_id = data['id']

        board = next((board for board in self.boards if board['id'] == board_id), None)
        if not board:
            raise ValueError("Board not found")

        if any(task['board_id'] == board_id and task['status'] != "COMPLETE" for task in self.tasks):
            raise ValueError("Cannot close a board with incomplete tasks")

        board['status'] = "CLOSED"
        board['end_time'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.save_boards()

        return json.dumps({"status": "success"})

    def add_task(self, request: str) -> str:
        data = json.loads(request)
        title = data['title']
        description = data['description']
        user_id = data['user_id']
        board_id = data['board_id']
        creation_time = data['creation_time']

        if len(title) > 64 or len(description) > 128:
            raise ValueError("Title must be 64 characters or less and description 128 characters or less")

        board = next((board for board in self.boards if board['id'] == board_id), None)
        if not board:
            raise ValueError("Board not found")

        if board['status'] != "OPEN":
            raise ValueError("Can only add tasks to an OPEN board")

        if any(task['title'] == title and task['board_id'] == board_id for task in self.tasks):
            raise ValueError("Task title must be unique for a board")

        task_id = str(len(self.tasks) + 1)

        new_task = {
            "id": task_id,
            "title": title,
            "description": description,
            "user_id": user_id,
            "board_id": board_id,
            "creation_time": creation_time,
            "status": "OPEN"
        }

        self.tasks.append(new_task)
        self.save_tasks()

        return json.dumps({"id": task_id})

    def update_task_status(self, request: str):
        data = json.loads(request)
        task_id = data['id']
        status = data['status']

        task = next((task for task in self.tasks if task['id'] == task_id), None)
        if not task:
            raise ValueError("Task not found")

        task['status'] = status
        self.save_tasks()

        return json.dumps({"status": "success"})

    def list_boards(self, request: str) -> str:
        data = json.loads(request)
        team_id = data['id']

        open_boards = [board for board in self.boards if board['team_id'] == team_id and board['status'] == "OPEN"]

        return json.dumps(open_boards, indent=4)

    def export_board(self, request: str) -> str:
        data = json.loads(request)
        board_id = data['id']

        board = next((board for board in self.boards if board['id'] == board_id), None)
        if not board:
            raise ValueError("Board not found")

        board_tasks = [task for task in self.tasks if task['board_id'] == board_id]

        output = f"Board: {board['name']}\nDescription: {board['description']}\n\nTasks:\n"
        for task in board_tasks:
            output += f"- {task['title']}: {task['description']} (Status: {task['status']})\n"

        output_file = f"./out/board_{board_id}.txt"
        with open(output_file, 'w') as file:
            file.write(output)

        return json.dumps({"out_file": output_file})
