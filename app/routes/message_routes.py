from flask import Blueprint, request
message_bp=Blueprint("message", __name__)

@message_bp.route("/api/message", methods=["POST"])
def post_message():
    data = request.get_json()
    message = data["message"]

    if not message or not message.strip():
        return {"error":"Message can not be empty"}, 400
    if len(message) > 4000:
        return {"error":"Messafge can not exceed 4000 characters"}, 400


@message_bp.route("/api/message", methods=["GET"])
def get_message():
    return