from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class MaysonPlatformAuth(BaseModel):
    email: str
    password: str
    is_verified: Optional[str]=None
    created_at: datetime.time


class ReadMaysonPlatformAuth(BaseModel):
    email: str
    password: str
    is_verified: Optional[str]=None
    created_at: datetime.time
    class Config:
        from_attributes = True


class MaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time


class ReadMaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time
    class Config:
        from_attributes = True


class Newtable(BaseModel):
    username: Optional[str]=None
    password: Optional[str]=None


class ReadNewtable(BaseModel):
    username: Optional[str]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[datetime.time]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: Optional[str]=None
    mobile: Optional[str]=None
    password: Optional[str]=None
    int_desc: Optional[Union[int, float]]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    mobile: Optional[str]=None
    password: Optional[str]=None
    int_desc: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




# Query Parameter Validation Schemas

class GetAgentQueryParams(BaseModel):
    """Query parameter validation for get_agent"""
    query: Optional[str] = Field(None)

    class Config:
        populate_by_name = True
