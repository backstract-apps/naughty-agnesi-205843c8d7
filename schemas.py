from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Notifications(BaseModel):
    user_id: int
    task_id: Optional[Union[int, float]]=None
    type: str
    message: Optional[str]=None
    is_read: int
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: int
    task_id: Optional[Union[int, float]]=None
    type: str
    message: Optional[str]=None
    is_read: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProjectMembers(BaseModel):
    project_id: int
    user_id: int
    joined_at_dt: Optional[Any]=None


class ReadProjectMembers(BaseModel):
    project_id: int
    user_id: int
    joined_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    owner_id: int
    name: str
    description: Optional[str]=None
    color: str
    created_at_dt: Optional[Any]=None


class ReadProjects(BaseModel):
    owner_id: int
    name: str
    description: Optional[str]=None
    color: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskActivityLog(BaseModel):
    task_id: int
    actor_id: int
    action: str
    old_value: Optional[str]=None
    new_value: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTaskActivityLog(BaseModel):
    task_id: int
    actor_id: int
    action: str
    old_value: Optional[str]=None
    new_value: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskTags(BaseModel):
    task_id: int
    tag: str


class ReadTaskTags(BaseModel):
    task_id: int
    tag: str
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    project_id: int
    assignee_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    status: str
    priority: str
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    project_id: int
    assignee_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    status: str
    priority: str
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserPreferences(BaseModel):
    user_id: int
    theme: str
    default_view: str
    notify_assignment: int
    notify_due_date: int
    notify_status_change: int
    notify_overdue: int
    updated_at_dt: Optional[Any]=None


class ReadUserPreferences(BaseModel):
    user_id: int
    theme: str
    default_view: str
    notify_assignment: int
    notify_due_date: int
    notify_status_change: int
    notify_overdue: int
    updated_at_dt: Optional[Any]=None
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




class PostTasks(BaseModel):
    project_id: Union[int, float] = Field(...)
    assignee_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    status: str = Field(..., max_length=20)
    priority: str = Field(..., max_length=20)
    due_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: str = Field(..., max_length=100)
    project_id: Union[int, float] = Field(...)
    assignee_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    status: str = Field(..., max_length=20)
    priority: str = Field(..., max_length=20)
    due_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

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



class PostUserPreferences(BaseModel):
    user_id: int = Field(...)
    theme: str = Field(..., max_length=20)
    default_view: str = Field(..., max_length=20)
    notify_assignment: int = Field(...)
    notify_due_date: int = Field(...)
    notify_status_change: int = Field(...)
    notify_overdue: int = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskActivityLog(BaseModel):
    task_id: int = Field(...)
    actor_id: int = Field(...)
    action: str = Field(..., max_length=50)
    old_value: Optional[str]=None
    new_value: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskActivityLogId(BaseModel):
    id: str = Field(..., max_length=100)
    task_id: int = Field(...)
    actor_id: int = Field(...)
    action: str = Field(..., max_length=50)
    old_value: Optional[str]=None
    new_value: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: int = Field(...)
    task_id: Optional[int]=None
    type: str = Field(..., max_length=50)
    message: Optional[str]=None
    is_read: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    task_id: Optional[int]=None
    type: str = Field(..., max_length=50)
    message: Optional[str]=None
    is_read: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskTags(BaseModel):
    task_id: Union[int, float] = Field(...)
    tag: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutTaskTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    task_id: Union[int, float] = Field(...)
    tag: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostProjectMembers(BaseModel):
    project_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectMembersId(BaseModel):
    id: str = Field(..., max_length=100)
    project_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserPreferencesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    theme: str = Field(..., max_length=20)
    default_view: str = Field(..., max_length=20)
    notify_assignment: Union[int, float] = Field(...)
    notify_due_date: Union[int, float] = Field(...)
    notify_status_change: Union[int, float] = Field(...)
    notify_overdue: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    owner_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=150)
    description: Optional[str]=None
    color: str = Field(..., max_length=10)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: str = Field(..., max_length=100)
    owner_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=150)
    description: Optional[str]=None
    color: str = Field(..., max_length=10)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskActivityLogIdQueryParams(BaseModel):
    """Query parameter validation for get_task_activity_log_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskActivityLogIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_activity_log_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_task_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectMembersIdQueryParams(BaseModel):
    """Query parameter validation for get_project_members_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectMembersIdQueryParams(BaseModel):
    """Query parameter validation for delete_project_members_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
