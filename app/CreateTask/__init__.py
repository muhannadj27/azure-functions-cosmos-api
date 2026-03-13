import json
import uuid
from datetime import datetime, timezone

import azure.functions as func
from shared.cosmos_client import get_container


def main(req: func.HttpRequest) -> func.HttpResponse:
    try:
        body = req.get_json()
    except ValueError:
        return func.HttpResponse(
            json.dumps({"error": "Invalid JSON body"}),
            status_code=400,
            mimetype="application/json"
        )

    title = body.get("title")
    status = body.get("status", "todo")

    if not title:
        return func.HttpResponse(
            json.dumps({"error": "title is required"}),
            status_code=400,
            mimetype="application/json"
        )

    now = datetime.now(timezone.utc).isoformat()

    task = {
        "id": str(uuid.uuid4()),
        "title": title,
        "status": status,
        "createdAt": now,
        "updatedAt": now
    }

    try:
        container = get_container()
        container.create_item(body=task)
    except Exception as e:
        return func.HttpResponse(
            json.dumps({"error": "Failed to save task", "details": str(e)}),
            status_code=500,
            mimetype="application/json"
        )

    return func.HttpResponse(
        json.dumps(task),
        status_code=201,
        mimetype="application/json"
    )
