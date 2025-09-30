from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "mysql+mysqlconnector://root:root@localhost:4000/demo_fast_api_sql_alchemy"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)