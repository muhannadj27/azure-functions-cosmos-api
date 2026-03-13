import json

import azure.functions as func
from shared.cosmos_client import get_container


def main(req: func.HttpRequest) -> func.HttpResponse:
    try:
        container = get_container()
        query = "SELECT * FROM c"
        items = list(container.query_items(
            query=query,
            enable_cross_partition_query=True
        ))
    except Exception as e:
        return func.HttpResponse(
            json.dumps({"error": "Failed to list tasks", "details": str(e)}),
            status_code=500,
            mimetype="application/json"
        )

    return func.HttpResponse(
        json.dumps(items),
        status_code=200,
        mimetype="application/json"
    )
