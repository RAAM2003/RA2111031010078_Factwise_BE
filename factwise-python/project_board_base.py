class ProjectBoardBase:

    def create_board(self, request: str):
        pass

    def close_board(self, request: str) -> str:
        pass

    def add_task(self, request: str) -> str:
        pass

    def update_task_status(self, request: str):
        pass

    def list_boards(self, request: str) -> str:
        pass

    def export_board(self, request: str) -> str:
        pass
