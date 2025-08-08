from passlib.context import CryptContext
from models.user import User

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class AuthService:
    @staticmethod
    def register(username, password):
        if User.select().where(User.username == username).exists():
            print("Usuario ya existe.")
            return
        hashed = pwd_context.hash(password)
        User.create(username=username, password=hashed)

    @staticmethod
    def login(username, password):
        user = User.get_or_none(User.username == username)
        if user and pwd_context.verify(password, user.password):
            return {"id": user.id, "username": user.username}
        return None
