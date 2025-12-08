from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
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
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_sections(db: Session):

    query = db.query(models.Sections)

    sections_all = query.all()
    sections_all = (
        [new_data.to_dict() for new_data in sections_all]
        if sections_all
        else sections_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sections_all": sections_all},
    }
    return res


async def get_users(db: Session):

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


async def get_clients(db: Session):

    query = db.query(models.Clients)

    clients_all = query.all()
    clients_all = (
        [new_data.to_dict() for new_data in clients_all] if clients_all else clients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_all": clients_all},
    }
    return res


async def get_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    clients_one = query.first()

    clients_one = (
        (
            clients_one.to_dict()
            if hasattr(clients_one, "to_dict")
            else vars(clients_one)
        )
        if clients_one
        else clients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_one": clients_one},
    }
    return res


async def post_clients(db: Session, raw_data: schemas.PostClients):
    user_id: int = raw_data.user_id
    section_id: int = raw_data.section_id
    name: str = raw_data.name
    description: str = raw_data.description
    pipeline_position: int = raw_data.pipeline_position
    last_moved_at: str = convert_to_datetime(raw_data.last_moved_at)
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "created_at": created_at,
        "section_id": section_id,
        "updated_at": updated_at,
        "description": description,
        "last_moved_at": last_moved_at,
        "pipeline_position": pipeline_position,
    }
    new_clients = models.Clients(**record_to_be_added)
    db.add(new_clients)
    db.commit()
    db.refresh(new_clients)
    clients_inserted_record = new_clients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_inserted_record": clients_inserted_record},
    }
    return res


async def get_sections_id(db: Session, id: int):

    query = db.query(models.Sections)
    query = query.filter(and_(models.Sections.id == id))

    sections_one = query.first()

    sections_one = (
        (
            sections_one.to_dict()
            if hasattr(sections_one, "to_dict")
            else vars(sections_one)
        )
        if sections_one
        else sections_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sections_one": sections_one},
    }
    return res


async def post_sections(db: Session, raw_data: schemas.PostSections):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    order_index: int = raw_data.order_index
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "created_at": created_at,
        "is_default": is_default,
        "order_index": order_index,
    }
    new_sections = models.Sections(**record_to_be_added)
    db.add(new_sections)
    db.commit()
    db.refresh(new_sections)
    sections_inserted_record = new_sections.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sections_inserted_record": sections_inserted_record},
    }
    return res


async def put_sections_id(db: Session, raw_data: schemas.PutSectionsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    order_index: int = raw_data.order_index
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Sections)
    query = query.filter(and_(models.Sections.id == id))
    sections_edited_record = query.first()

    if sections_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "created_at": created_at,
            "is_default": is_default,
            "order_index": order_index,
        }.items():
            setattr(sections_edited_record, key, value)

        db.commit()
        db.refresh(sections_edited_record)

        sections_edited_record = (
            sections_edited_record.to_dict()
            if hasattr(sections_edited_record, "to_dict")
            else vars(sections_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sections_edited_record": sections_edited_record},
    }
    return res


async def delete_sections_id(db: Session, id: int):

    query = db.query(models.Sections)
    query = query.filter(and_(models.Sections.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sections_deleted = record_to_delete.to_dict()
    else:
        sections_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sections_deleted": sections_deleted},
    }
    return res


async def put_clients_id(db: Session, raw_data: schemas.PutClientsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    section_id: int = raw_data.section_id
    name: str = raw_data.name
    description: str = raw_data.description
    pipeline_position: int = raw_data.pipeline_position
    last_moved_at: str = convert_to_datetime(raw_data.last_moved_at)
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))
    clients_edited_record = query.first()

    if clients_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "created_at": created_at,
            "section_id": section_id,
            "updated_at": updated_at,
            "description": description,
            "last_moved_at": last_moved_at,
            "pipeline_position": pipeline_position,
        }.items():
            setattr(clients_edited_record, key, value)

        db.commit()
        db.refresh(clients_edited_record)

        clients_edited_record = (
            clients_edited_record.to_dict()
            if hasattr(clients_edited_record, "to_dict")
            else vars(clients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_edited_record": clients_edited_record},
    }
    return res


async def delete_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        clients_deleted = record_to_delete.to_dict()
    else:
        clients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_deleted": clients_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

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


async def delete_users_id(db: Session, id: int):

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
