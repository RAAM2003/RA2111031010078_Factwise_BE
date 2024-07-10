from src.user import User
from src.team import Team
from src.project_board import ProjectBoard

def main():
    user_api = User()
    team_api = Team()
    board_api = ProjectBoard()

    # Example usage
    user_request = json.dumps({
        "name": "john_doe",
        "display_name": "John Doe"
    })
    print(user_api.create_user(user_request))

    team_request = json.dumps({
        "name": "Development",
        "description": "Development Team",
        "admin": "1"
    })
    print(team_api.create_team(team_request))

    board_request = json.dumps({
        "name": "Sprint 1",
        "description": "First sprint tasks",
        "team_id": "1",
        "creation_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    print(board_api.create_board(board_request))

if __name__ == "__main__":
    main()
