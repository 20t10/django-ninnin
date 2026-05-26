import re
from datetime import datetime
from typing import Optional

from ninja import Schema
from pydantic import field_validator


def _validate_english_alpha(value: str, field_name: str) -> str:
    if not value:
        return value
    if not re.fullmatch(r'[a-zA-Z]+', value):
        raise ValueError(f'{field_name} ต้องเป็นตัวอักษรภาษาอังกฤษเท่านั้น')
    return value


class UserOut(Schema):
    id: int
    username: str
    email: str
    first_name: str
    last_name: str
    is_active: bool
    created_at: datetime
    updated_at: datetime


class UserCreate(Schema):
    username: str
    email: str
    password: str
    first_name: str = ''
    last_name: str = ''

    @field_validator('first_name')
    @classmethod
    def validate_first_name(cls, v: str) -> str:
        return _validate_english_alpha(v, 'first_name')

    @field_validator('last_name')
    @classmethod
    def validate_last_name(cls, v: str) -> str:
        return _validate_english_alpha(v, 'last_name')


class UserUpdate(Schema):
    username: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: Optional[bool] = None

    @field_validator('first_name')
    @classmethod
    def validate_first_name(cls, v: Optional[str]) -> Optional[str]:
        return _validate_english_alpha(v, 'first_name') if v is not None else v

    @field_validator('last_name')
    @classmethod
    def validate_last_name(cls, v: Optional[str]) -> Optional[str]:
        return _validate_english_alpha(v, 'last_name') if v is not None else v
