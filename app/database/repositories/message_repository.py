from app.database.connection import get_connection
import oracledb

def create_message(message):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()
        feedbback = cursor.var(oracledb.DB_TYPE_VARCHAR)
        cursor.callproc("INSERT_ANONYMOUS_MESSAGE", [message, feedbback])
        #connection.commit()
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

def get_message():
    connection=None
    try:
        connection=get_connection()
        cusor=connection.cursor()
        out_messages=cusor.var(oracledb.cursor)
        cusor.callproc("GET_ANONYMOUS_MESSAGE",[out_messages])
        messages_cursor=messages.getvalue()
        rows = messages_cursor.fetchall()
        messages=[]
        for row in rows:
            messages.append({
                "message_id":row[0],
                "message_text":row[1],
                "sent_at":row[2].isoformat()
            })
        return messages
    except oracledb.Error as e:
        return {"success":False,
                "feedback":"Internal server error"}
    finally:
        if cusor:
            cusor.close()
        if connection:
            connection.close()
