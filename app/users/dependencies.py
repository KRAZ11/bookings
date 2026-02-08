from jose import jwt,JWTError
from app.config import settings
from fastapi import Depends,  Request 
from datetime import datetime, timezone
import time
from app.exceptions import TokenExpireException, TokenFormatErrorException, TokenNotFoundException, UserIsNotPresent
from app.users.dao import UsersDAO


def get_token(request: Request):
    token = request.cookies.get("booking_access_token")
    if not token:
        raise TokenNotFoundException()
    return token

async def get_current_user(token: str = Depends(get_token)):
    try:
        payload = jwt.decode(
            token,settings.SECRET_KEY,settings.ALGORITHM_FOR_TOKEN
        )
         
    except JWTError:
        raise TokenFormatErrorException()

    expire: str = payload.get("exp")

    if (not expire) or (int(expire) < int(time.time())):
        raise TokenExpireException
    user_id : str = payload.get("sub")
    if not user_id:
        raise UserIsNotPresent()
    user = await UsersDAO.find_by_id(int(user_id))
    if not user:
        raise UserIsNotPresent()
    return user