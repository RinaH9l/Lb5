import json
import secrets
import string
from faker import Faker


class UserDataGenerator:
    def __init__(self):
        self.fake = Faker()

    def _generate_password(self, length=12):
        chars = string.ascii_letters + string.digits + string.punctuation
        return ''.join(secrets.choice(chars) for _ in range(length))

    def generate_user(self):
        return {
            "name": self.fake.name(),
            "age": self.fake.random_int(min=18, max=65),
            "email": self.fake.email(),
            "password-one": self._generate_password(),
            "password-two": self.fake.password(length=12)
        }


class DataFileHandler:
    @staticmethod
    def save(data, filename="user_data.json"):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    @staticmethod
    def load(filename="user_data.json"):
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)


generator = UserDataGenerator()
file_handler = DataFileHandler()

user_data = generator.generate_user()
file_handler.save(user_data)
print("\nДанные сохранены в файл 'user_data.json'")

loaded_data = file_handler.load()
print("\nСгенерированные данные пользователя:")
print(json.dumps(loaded_data, indent=4, ensure_ascii=False))