from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_posts(request: Request, db: Session):

    query = db.query(models.Posts)

    posts_all = query.all()
    posts_all = (
        [new_data.to_dict() for new_data in posts_all] if posts_all else posts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_all": posts_all},
    }
    return res


async def get_posts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))

    posts_one = query.first()

    posts_one = (
        (posts_one.to_dict() if hasattr(posts_one, "to_dict") else vars(posts_one))
        if posts_one
        else posts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_one": posts_one},
    }
    return res


async def post_posts(
    request: Request,
    db: Session,
    raw_data: schemas.PostPosts,
):
    user_id: Union[int, float] = raw_data.user_id
    status: str = raw_data.status
    scheduled_at_dt: str = convert_to_datetime(raw_data.scheduled_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "scheduled_at_dt": scheduled_at_dt,
    }
    new_posts = models.Posts(**record_to_be_added)
    db.add(new_posts)
    db.commit()
    # db.refresh(new_posts)
    posts_inserted_record = new_posts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_inserted_record": posts_inserted_record},
    }
    return res


async def put_posts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPostsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    status: str = raw_data.status
    scheduled_at_dt: str = convert_to_datetime(raw_data.scheduled_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))
    posts_edited_record = query.first()

    if posts_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "scheduled_at_dt": scheduled_at_dt,
        }.items():
            setattr(posts_edited_record, key, value)

        db.commit()

        # db.refresh(posts_edited_record)

        posts_edited_record = (
            posts_edited_record.to_dict()
            if hasattr(posts_edited_record, "to_dict")
            else vars(posts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_edited_record": posts_edited_record},
    }
    return res


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    x_handle: str = raw_data.x_handle
    timezone: str = raw_data.timezone
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "timezone": timezone,
        "x_handle": x_handle,
        "created_at_dt": created_at_dt,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    x_handle: str = raw_data.x_handle
    timezone: str = raw_data.timezone
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "timezone": timezone,
            "x_handle": x_handle,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_hooks(request: Request, db: Session):

    query = db.query(models.Hooks)

    hooks_all = query.all()
    hooks_all = (
        [new_data.to_dict() for new_data in hooks_all] if hooks_all else hooks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hooks_all": hooks_all},
    }
    return res


async def get_hooks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Hooks)
    query = query.filter(and_(models.Hooks.id == id))

    hooks_one = query.first()

    hooks_one = (
        (hooks_one.to_dict() if hasattr(hooks_one, "to_dict") else vars(hooks_one))
        if hooks_one
        else hooks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hooks_one": hooks_one},
    }
    return res


async def post_hooks(
    request: Request,
    db: Session,
    raw_data: schemas.PostHooks,
):
    category: str = raw_data.category
    template_text: str = raw_data.template_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "category": category,
        "created_at_dt": created_at_dt,
        "template_text": template_text,
    }
    new_hooks = models.Hooks(**record_to_be_added)
    db.add(new_hooks)
    db.commit()
    # db.refresh(new_hooks)
    hooks_inserted_record = new_hooks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hooks_inserted_record": hooks_inserted_record},
    }
    return res


async def put_hooks_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutHooksId,
):
    id: Union[int, float] = raw_data.id
    category: str = raw_data.category
    template_text: str = raw_data.template_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Hooks)
    query = query.filter(and_(models.Hooks.id == id))
    hooks_edited_record = query.first()

    if hooks_edited_record:
        for key, value in {
            "id": id,
            "category": category,
            "created_at_dt": created_at_dt,
            "template_text": template_text,
        }.items():
            setattr(hooks_edited_record, key, value)

        db.commit()

        # db.refresh(hooks_edited_record)

        hooks_edited_record = (
            hooks_edited_record.to_dict()
            if hasattr(hooks_edited_record, "to_dict")
            else vars(hooks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hooks_edited_record": hooks_edited_record},
    }
    return res


async def delete_hooks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Hooks)
    query = query.filter(and_(models.Hooks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        hooks_deleted = record_to_delete.to_dict()
    else:
        hooks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hooks_deleted": hooks_deleted},
    }
    return res


async def delete_posts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Posts)
    query = query.filter(and_(models.Posts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        posts_deleted = record_to_delete.to_dict()
    else:
        posts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"posts_deleted": posts_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_thread_elements(request: Request, db: Session):

    query = db.query(models.ThreadElements)

    thread_elements_all = query.all()
    thread_elements_all = (
        [new_data.to_dict() for new_data in thread_elements_all]
        if thread_elements_all
        else thread_elements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"thread_elements_all": thread_elements_all},
    }
    return res


async def get_thread_elements_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ThreadElements)
    query = query.filter(and_(models.ThreadElements.id == id))

    thread_elements_one = query.first()

    thread_elements_one = (
        (
            thread_elements_one.to_dict()
            if hasattr(thread_elements_one, "to_dict")
            else vars(thread_elements_one)
        )
        if thread_elements_one
        else thread_elements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"thread_elements_one": thread_elements_one},
    }
    return res


async def post_thread_elements(
    request: Request,
    db: Session,
    raw_data: schemas.PostThreadElements,
):
    post_id: Union[int, float] = raw_data.post_id
    content: str = raw_data.content
    order_index: Union[int, float] = raw_data.order_index
    media_url: str = raw_data.media_url

    record_to_be_added = {
        "content": content,
        "post_id": post_id,
        "media_url": media_url,
        "order_index": order_index,
    }
    new_thread_elements = models.ThreadElements(**record_to_be_added)
    db.add(new_thread_elements)
    db.commit()
    # db.refresh(new_thread_elements)
    thread_elements_inserted_record = new_thread_elements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"thread_elements_inserted_record": thread_elements_inserted_record},
    }
    return res


async def put_thread_elements_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutThreadElementsId,
):
    id: Union[int, float] = raw_data.id
    post_id: Union[int, float] = raw_data.post_id
    content: str = raw_data.content
    order_index: Union[int, float] = raw_data.order_index
    media_url: str = raw_data.media_url

    query = db.query(models.ThreadElements)
    query = query.filter(and_(models.ThreadElements.id == id))
    thread_elements_edited_record = query.first()

    if thread_elements_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "post_id": post_id,
            "media_url": media_url,
            "order_index": order_index,
        }.items():
            setattr(thread_elements_edited_record, key, value)

        db.commit()

        # db.refresh(thread_elements_edited_record)

        thread_elements_edited_record = (
            thread_elements_edited_record.to_dict()
            if hasattr(thread_elements_edited_record, "to_dict")
            else vars(thread_elements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"thread_elements_edited_record": thread_elements_edited_record},
    }
    return res


async def delete_thread_elements_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ThreadElements)
    query = query.filter(and_(models.ThreadElements.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        thread_elements_deleted = record_to_delete.to_dict()
    else:
        thread_elements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"thread_elements_deleted": thread_elements_deleted},
    }
    return res
