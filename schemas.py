from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Comments(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    content: str
    created_at_dt: Optional[Any]=None


class ReadComments(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    content: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Founders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    created_at_dt: Optional[Any]=None


class ReadFounders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class IdeaVotes(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadIdeaVotes(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Ideas(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadIdeas(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostIdeaVotes(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIdeaVotesId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    content: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    content: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFounders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoundersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostIdeas(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIdeasId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetIdeaVotesIdQueryParams(BaseModel):
    """Query parameter validation for get_idea_votes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdeaVotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_idea_votes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoundersIdQueryParams(BaseModel):
    """Query parameter validation for get_founders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoundersIdQueryParams(BaseModel):
    """Query parameter validation for delete_founders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIdeasIdQueryParams(BaseModel):
    """Query parameter validation for get_ideas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdeasIdQueryParams(BaseModel):
    """Query parameter validation for delete_ideas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
