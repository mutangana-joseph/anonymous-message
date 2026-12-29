from flask import Blueprint, request
from app.database.repositories.message_repository import (create_message, fetch_message)

message_bp=Blueprint("message", __name__)


@message_bp.route("/api/message/", methods=["POST"])
def post_message():
    data = request.get_json()
    message = data["message"]

    if not message or not message.strip():
        return {"error":"Message can not be empty"}, 400
    if len(message) > 4000:
        return {"error":"Messafge can not exceed 4000 characters"}, 400
    feedback = create_message(message)
    if feedback["success"]:
        return {"success":feedback["feedback"]}, 201
    return {"error":feedback["feedback"]}, 500

@message_bp.route("/api/message", methods=["GET"])
def get_message():
    messages=fetch_message()
    if messages["success"]:
        return {"success": messages["feedback"]}, 200
    return {"error":messages["feedback"]}, 500