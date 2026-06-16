

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-77ff9e2489ba440aac258cdfeebaa6a5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODE1OTk5MDcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVjZmExLTI1MDEtNzExYS05MTI1LWM4OTJjYmY2ZjI4MyJdfSwicnciOnsibnMiOlsiMDE5ZWNmYTEtMjUwMS03MTFhLTkxMjUtYzg5MmNiZjZmMjgzIl19fSwicmlkIjoiZjEwMjY1N2QtMzY5NS00YzMxLWI1NDctM2U1Y2JjNGJiYTI5In0.aPjT74O3wjTpgAUqYS-3T9lGlNkDCiLFsK37KROxxmQn_i2tOD9DFhZeU_JNFeJj8SdIklQR_6jd1_Tdz7M7DQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

