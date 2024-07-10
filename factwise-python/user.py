import json
from datetime import datetime
from .user_base import UserBase

class User(UserBase):
    def __init__(self):
        self.file_path = './db/users.json'
        try:
            with open(self.file_path, 'r') as file:
                self.users = json.load(file)
        except FileNotFoundError:
            self.users = []

    def save(self):
        with open(self.file_path, 'w') as file:
            json.dump(self.users, file, indent=4)

    def create_user(self, request: str) -> str:
        data = json.loads(request)
        name = data['name']
        display_name = data['display_name']

        if len(name) > 64 or len(display_name) > 64:
            raise ValueError("Name and display name must be 64 characters or less")

        if any(user['name'] == name for user in self.users):
            raise ValueError("User name must be unique")

        user_id = str(len(self.users) + 1)
        creation_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        new_user = {
            "id": user_id,
            "name": name,
            "display_name": display_name,
            "creation_time": creation_time
        }

        self.users.append(new_user)
        self.save()

        return json.dumps({"id": user_id})

    def list_users(self) -> str:
        return json.dumps(self.users, indent=4)

    def describe_user(self, request: str) -> str:
        data = json.loads(request)
        user_id = data['id']

        user = next((user for user in self.users if user['id'] == user_id), None)
        if not user:
            raise ValueError("User not found")

        return json.dumps(user, indent=4)

    def update_user(self, request: str) -> str:
        data = json.loads(request)
        user_id = data['id']
        updated_user = data['user']
        display_name = updated_user['display_name']

        if len(display_name) > 128:
            raise ValueError("Display name must be 128 characters or less")

        user = next((user for user in self.users if user['id'] == user_id), None)
        if not user:
            raise ValueError("User not found")

        user['display_name'] = display_name
        self.save()

        return json.dumps({"status": "success"})

    def get_user_teams(self, request: str) -> str:
        data = json.loads(request)
        user_id = data['id']

        # This function assumes that you have a way to link users and teams
        # This example assumes there is a field in each team object containing user ids
        with open('./db/teams.json', 'r') as file:
            teams = json.load(file)

        user_teams = [team for team in teams if user_id in team['users']]
        
        return json.dumps(user_teams, indent=4)
