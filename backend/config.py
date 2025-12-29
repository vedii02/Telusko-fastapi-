from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "your_db_url"
engine = create_engine(db_url)
session = sessionmaker(autocommit = False, autoflush = False, bind = engine)