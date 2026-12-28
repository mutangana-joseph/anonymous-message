from app.database.connection import get_connection
import oracledb

def create_message(message):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()
        feedbback = cursor.var(oracledb.DB_TYPE_VARCHAR)
        cursor.callproc("INSERT_ANONYMOUS_MESSAGE", [message, feedbback])
        connection.commit()
        return {"success":True, 
                "feedback":feedbback.getvalue()}
    except oracledb.Error as e:
        connection.rollback()
        return {"success":False,
                "feedback":"Internal serve error"}
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

