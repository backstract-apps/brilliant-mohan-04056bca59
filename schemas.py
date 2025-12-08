from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Sections(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None


class ReadSections(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Clients(BaseModel):
    user_id: Optional[int]=None
    section_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    pipeline_position: Optional[int]=None
    last_moved_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadClients(BaseModel):
    user_id: Optional[int]=None
    section_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    pipeline_position: Optional[int]=None
    last_moved_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostClients(BaseModel):
    user_id: Optional[int]=None
    section_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    pipeline_position: Optional[int]=None
    last_moved_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSections(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSectionsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    section_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    pipeline_position: Optional[int]=None
    last_moved_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetClientsIdQueryParams(BaseModel):
    """Query parameter validation for get_clients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSectionsIdQueryParams(BaseModel):
    """Query parameter validation for get_sections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSectionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_sections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_clients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
