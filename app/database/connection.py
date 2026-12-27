from app.config import (ORACLE_USER, ORACLE_DSN, ORACLE_PASSWORD)
import oracledb

def get_connection():
    connect_db = oracledb.connect(user=ORACLE_USER,dsn=ORACLE_DSN,password=ORACLE_PASSWORD)
    return connect_db