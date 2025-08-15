import json
import os
from datetime import datetime

class DataBase:
    def __init__(self, filename):
        self.filename = filename
        if not os.path.exists(self.filename):
            with open(self.filename, 'w') as f:
                json.dump({}, f)

    def add_user(self, name, email, password):
        users = self._read_data()
        if email in users:
            return False  # usuário já existe
        users[email] = {
            "name": name,
            "password": password,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self._write_data(users)
        return True

    def validate(self, email, password):
        users = self._read_data()
        if email in users and users[email]["password"] == password:
            return True
        return False

    def get_user(self, email):
        users = self._read_data()
        return users.get(email, None)

    def _read_data(self):
        with open(self.filename, 'r') as f:
            return json.load(f)

    def _write_data(self, data):
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=4)