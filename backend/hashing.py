from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes = ["bcrypt"],
    deprecated = "auto"
)

class Hash:
    @staticmethod
    def bcrypt(plain_password:str) ->str:
        try:
            hashed_password:str = pwd_context.hash(plain_password)
        except Exception as e:
            exception_password:str = "Hashing error!"
            return exception_password

        return hashed_password

    @staticmethod
    def encrypt(plain_password:str, hashed_password:str) -> bool:
        if hashed_password == pwd_context.hash(plain_password):
            return True
        else:
            return False 