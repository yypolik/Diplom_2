from faker import Faker

fake = Faker()

class UserGenerator:
    @staticmethod
    def get_random_user():
        return {
            "email": fake.email(),
            "password": fake.password(),
            "name": fake.first_name()
            }