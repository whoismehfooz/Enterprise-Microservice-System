



class UserNotFoundException(Exception):
    def __init__(self):
        self.message = "User Not Found...."
        super().__init__(self.message)


class ServiceUnavailableException(Exception):
    def __init__(self):
        self.message = "User Service Unreachable...."
        super().__init__(self.message)

class ServiceAuthenticationFailedException(Exception):
    def __init__(self):
        self.message = "User Service Authentication Failed...."
        super().__init__(self.message)

class InternalServiceException(Exception):
    def __init__(self):
        self.message = "Internal Service Error..."
        super().__init__(self.message)

class ServiceForbiddenException(Exception):
    def __init__(self):
        self.message = "Access To User Service Denied...."
        super().__init__(self.message)