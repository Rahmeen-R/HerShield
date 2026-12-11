from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL
from sqlalchemy.exc import SQLAlchemyError
from getpass import getpass

password = getpass("MySQL password: ")

try:
    database_url = URL.create(
        drivername="mysql+pymysql",
        username="root",
        password=password,
        host="localhost",
        port=3307,
        database="hershield_db"
    )

    engine = create_engine(database_url)

    SessionLocal = sessionmaker(bind=engine)

    with engine.connect() as connection:
        print("Connected Successfully")

except SQLAlchemyError:
    print("Database initialization failed.")
    raise


def engine_connection():
    return engine, SessionLocal