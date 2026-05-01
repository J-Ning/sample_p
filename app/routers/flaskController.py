from flask import Blueprint, request
from app.services.swap import hiService

bp = Blueprint("hi", __name__)

@bp.get("/hi")
def hi():
    name = request.args.get("name", "Flask")
    return hiService(name)
