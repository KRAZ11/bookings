from fastapi import APIRouter, Depends, Request

from app.bookings.dao import BookingDAO
from app.bookings.schemas import SBooking
from app.users.dependencies import get_current_user
from app.users.models import Users





router = APIRouter(
    prefix= "/bookings",
    tags= ["Бронирование"],
)

 
@router.get("") 
async def get_booking(user : Users = Depends(get_current_user)) :
    return await BookingDAO.find_all(user_id = user.id)
    