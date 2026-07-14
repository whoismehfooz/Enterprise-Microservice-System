

class UserAlreadyExistException(Exception):
    def __init__(self):
        self.message = "User Already Exists...."
        super().__init__(self.message)

class UserNotFoundException(Exception):
    def __init__(self):
        self.message = "User Not Found...."
        super().__init__(self.message)

class InvalidCredentialsException(Exception):
    def __init__(self):
        self.message = "Invalid Credentials...."
        super().__init__(self.message)

class InvalidTokenException(Exception):
    def __init__(self):
        self.message = "Invalid Token...."
        super().__init__(self.message)

