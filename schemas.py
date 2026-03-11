from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    x_handle: Optional[str]=None
    timezone: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    x_handle: Optional[str]=None
    timezone: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Posts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    scheduled_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadPosts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    scheduled_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ThreadElements(BaseModel):
    post_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    media_url: Optional[str]=None


class ReadThreadElements(BaseModel):
    post_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    media_url: Optional[str]=None
    class Config:
        from_attributes = True


class Hooks(BaseModel):
    category: Optional[str]=None
    template_text: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadHooks(BaseModel):
    category: Optional[str]=None
    template_text: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPosts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    scheduled_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPostsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    scheduled_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    x_handle: Optional[str]=None
    timezone: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    x_handle: Optional[str]=None
    timezone: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostHooks(BaseModel):
    category: Optional[str]=None
    template_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutHooksId(BaseModel):
    id: Union[int, float] = Field(...)
    category: Optional[str]=None
    template_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostThreadElements(BaseModel):
    post_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    media_url: Optional[str]=None

    class Config:
        from_attributes = True



class PutThreadElementsId(BaseModel):
    id: Union[int, float] = Field(...)
    post_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    order_index: Optional[Union[int, float]]=None
    media_url: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPostsIdQueryParams(BaseModel):
    """Query parameter validation for get_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetHooksIdQueryParams(BaseModel):
    """Query parameter validation for get_hooks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteHooksIdQueryParams(BaseModel):
    """Query parameter validation for delete_hooks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePostsIdQueryParams(BaseModel):
    """Query parameter validation for delete_posts_id"""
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


class GetThreadElementsIdQueryParams(BaseModel):
    """Query parameter validation for get_thread_elements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteThreadElementsIdQueryParams(BaseModel):
    """Query parameter validation for delete_thread_elements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
