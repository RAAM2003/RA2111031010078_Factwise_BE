import json
from datetime import datetime
from .team_base import TeamBase

class Team(TeamBase):
    def __init__(self):
        self.file_path = './db/teams.json'
        try:
            with open(self.file_path, 'r') as file:
                self.teams = json.load(file)
        except FileNotFoundError:
            self.teams = []

    def save(self):
        with open(self.file_path, 'w') as file:
            json.dump(self.teams, file, indent=4)

    def create_team(self, request: str) -> str:
        data = json.loads(request)
        name = data['name']
        description = data['description']
        admin = data['admin']

        if len(name) > 64 or len(description) > 128:
            raise ValueError("Name must be 64 characters or less and description 128 characters or less")

        if any(team['name'] == name for team in self.teams):
            raise ValueError("Team name must be unique")

        team_id = str(len(self.teams) + 1)
        creation_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        new_team = {
            "id": team_id,
            "name": name,
            "description": description,
            "creation_time": creation_time,
            "admin": admin,
            "users": [admin]
        }

        self.teams.append(new_team)
        self.save()

        return json.dumps({"id": team_id})

    def list_teams(self) -> str:
        return json.dumps(self.teams, indent=4)

    def describe_team(self, request: str) -> str:
        data = json.loads(request)
        team_id = data['id']

        team = next((team for team in self.teams if team['id'] == team_id), None)
        if not team:
            raise ValueError("Team not found")

        return json.dumps(team, indent=4)

    def update_team(self, request: str) -> str:
        data = json.loads(request)
        team_id = data['id']
        updated_team = data['team']
        name = updated_team['name']
        description = updated_team['description']
        admin = updated_team['admin']

        if len(name) > 64 or len(description) > 128:
            raise ValueError("Name must be 64 characters or less and description 128 characters or less")

        if any(team['name'] == name and team['id'] != team_id for team in self.teams):
            raise ValueError("Team name must be unique")

        team = next((team for team in self.teams if team['id'] == team_id), None)
        if not team:
            raise ValueError("Team not found")

        team['name'] = name
        team['description'] = description
        team['admin'] = admin
        self.save()

        return json.dumps({"status": "success"})

    def add_users_to_team(self, request: str):
        data = json.loads(request)
        team_id = data['id']
        users = data['users']

        team = next((team for team in self.teams if team['id'] == team_id), None)
        if not team:
            raise ValueError("Team not found")

        if len(team['users']) + len(users) > 50:
            raise ValueError("Cannot add more than 50 users to a team")

        team['users'].extend(users)
        self.save()

        return json.dumps({"status": "success"})

    def remove_users_from_team(self, request: str):
        data = json.loads(request)
        team_id = data['id']
        users = data['users']

        team = next((team for team in self.teams if team['id'] == team_id), None)
        if not team:
            raise ValueError("Team not found")

        team['users'] = [user for user in team['users'] if user not in users]
        self.save()

        return json.dumps({"status": "success"})

    def list_team_users(self, request: str):
        data = json.loads(request)
        team_id = data['id']

        team = next((team for team in self.teams if team['id'] == team_id), None)
        if not team:
            raise ValueError("Team not found")

        user_ids = team['users']
        with open('./db/users.json', 'r') as file:
            users = json.load(file)

        team_users = [user for user in users if user['id'] in user_ids]

        return json.dumps(team_users, indent=4)
