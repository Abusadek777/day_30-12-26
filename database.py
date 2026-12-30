

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://student_k73e_user:Qkw06JNGOii6sdOoGpmObQzvg6EE1s0a@dpg-dcqebp3l550s73bhghcg-a.ohio-postgres.render.com/student_k73e"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
