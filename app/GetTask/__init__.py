import json

import azure.functions as func
from azure.cosmos.exceptions import CosmosResourceNotFoundError
from shared.cosmos_client import get_container


def main(req: func.HttpRequest) -> func.HttpResponse:
    task_id = req.route_params.get("id")

    if not task_id:
        return func.HttpResponse(
            json.dumps({"error": "id is required"}),
            status_code=400,
            mimetype="application/json"
        )

    try:
        container = get_container()
        task = container.read_item(item=task_id, partition_key=task_id)
    except CosmosResourceNotFoundError:
        return func.HttpResponse(
            json.dumps({"error": "Task not found"}),
            status_code=404,
            mimetype="application/json"
        )
    except Exception as e:
        return func.HttpResponse(
            json.dumps({"error": "Failed to fetch task", "details": str(e)}),
            status_code=500,
            mimetype="application/json"
        )

    return func.HttpResponse(
        json.dumps(task),
        status_code=200,
        mimetype="application/json"
    )
