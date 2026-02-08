from fastapi import  HTTPException,  status

class BookingException(HTTPException):
    status_code = 500
    detail = ""

    def __init__(self):
        super().__init__(status_code = self.status_code, detail = self.detail)


class UserAlreadyExistsException(BookingException):
    status_code= status.HTTP_409_CONFLICT
    detail= "Пользователь уже существует"



class IncorrectEmailOrPasswordException(BookingException):
    status_code= status.HTTP_401_UNAUTHORIZED
    detail= "Неверная почта или пароль"
 

class TokenNotFoundException(BookingException):
    status_code= status.HTTP_401_UNAUTHORIZED
    detail= "Токен не найден"
    

class TokenExpireException(BookingException):
    status_code= status.HTTP_401_UNAUTHORIZED
    detail= "Токен истёк"

class TokenFormatErrorException(BookingException):
    status_code= status.HTTP_401_UNAUTHORIZED
    detail= "Неверный формат токена"

class UserIsNotPresent(BookingException):
    status_code= status.HTTP_401_UNAUTHORIZED
    detail= ""


