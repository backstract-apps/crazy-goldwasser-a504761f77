

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-fd18c00993804679957518d672bb4628-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODAxMTg1NjgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU3NzU1LWI1MDEtNzM0YS1iYmQ1LWE4MmNjNTJhYTFhOCJdfSwicnciOnsibnMiOlsiMDE5ZTc3NTUtYjUwMS03MzRhLWJiZDUtYTgyY2M1MmFhMWE4Il19fSwicmlkIjoiNzg4MjU2NmQtYTQ5NC00Nzg4LTgyYzEtOGI2NjJkZTY3MDc3In0.nlnpsu3efbWuGoIYf3UsbFdtcpFM-MIG0vn_FcG7fx3NbcAFBKlCqO2mIp713IU3PYIbctckRpw_4EV6FzOIDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

