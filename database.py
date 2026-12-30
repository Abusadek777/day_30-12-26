

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://teagarden_user:pko7XgXZD2LqREWVnzn1Y9pPWGTwwm1M@dpg-dcqh58lg1s2s738br32g-a.oregon-postgres.render.com/teagarden"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
