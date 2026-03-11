

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-eda6f2386a5c4f16840ddd33f73b6636-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMyMDQzMTYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkYjM2LTg0MDEtN2RmMC1hMjVhLWQ2MGRkYmNkZGQzMiJdfSwicnciOnsibnMiOlsiMDE5Y2RiMzYtODQwMS03ZGYwLWEyNWEtZDYwZGRiY2RkZDMyIl19fSwicmlkIjoiNWVhODMxYjItMGIyMS00YmExLWEyMDYtZjlmNzQ3NDRjNTI3In0.Tv8RQhq1YGiIth75wI2MrGJj9NkzaJNAWm-rFlki0TmCwAZbIVLEKiIhOr8d73FoRDmXFfvTUbqiU1u74uojDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

