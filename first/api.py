from typing import List

from ninja import Router
from ninja.errors import HttpError
from asgiref.sync import sync_to_async

from first.models import User
from first.schemas import UserCreate, UserOut, UserUpdate

router = Router(tags=["users"])


async def _aget_user_or_404(**kwargs) -> User:
    try:
        return await User.objects.aget(**kwargs)
    except User.DoesNotExist:
        raise HttpError(404, "Not found")


@router.post("/users/", response=UserOut)
async def create_user(request, payload: UserCreate):
    if await User.objects.filter(username=payload.username).aexists():
        raise HttpError(409, "username นี้มีอยู่ในระบบแล้ว")
    if await User.objects.filter(email=payload.email).aexists():
        raise HttpError(409, "email นี้มีอยู่ในระบบแล้ว")
    user = await User.objects.acreate(**payload.dict())
    return user


@router.get("/users/", response=List[UserOut])
async def list_users(request):
    return [u async for u in User.objects.all()]


@router.get("/users/{user_id}/", response=UserOut)
async def get_user(request, user_id: int):
    return await _aget_user_or_404(id=user_id)


@router.put("/users/{user_id}/", response=UserOut)
async def update_user(request, user_id: int, payload: UserUpdate):
    user = await _aget_user_or_404(id=user_id)
    for attr, value in payload.dict(exclude_unset=True).items():
        setattr(user, attr, value)
    await user.asave()
    return user


@router.delete("/users/{user_id}/")
async def delete_user(request, user_id: int):
    user = await _aget_user_or_404(id=user_id)
    await user.adelete()
    return {"success": True}
