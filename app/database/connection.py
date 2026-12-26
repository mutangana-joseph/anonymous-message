from app.config import (USER, DSN, PASSWORD)
import oracledb

def get_connection():
    connect_db = oracledb.connect(user=USER,dsn=DSN,password=PASSWORD)
    return connect_db