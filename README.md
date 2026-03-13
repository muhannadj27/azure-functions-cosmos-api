# Azure Task Management API

A serverless REST API built with Azure Functions, Cosmos DB, and secured via Azure API Management.

## Architecture
```
Client → Azure API Management → Azure Functions → Cosmos DB
```

## Endpoints
| Method | Path | Description |
|--------|------|-------------|
| GET | `/tasks` | List all tasks |
| GET | `/tasks/{id}` | Get a task by ID |
| POST | `/tasks` | Create a new task |

## Tech Stack
- **Runtime:** Python / Azure Functions
- **Database:** Azure Cosmos DB (NoSQL)
- **API Gateway:** Azure API Management (subscription key auth)
- **Infrastructure:** Terraform

## Local Setup
1. Clone the repo
2. Create `local.settings.json` from the example below
3. Fill in your Cosmos DB credentials
4. Run with [Azure Functions Core Tools](https://learn.microsoft.com/en-us/azure/azure-functions/functions-run-local)

### local.settings.json (not committed — create this manually)
```json
{
  "IsEncrypted": false,
  "Values": {
    "AzureWebJobsStorage": "UseDevelopmentStorage=true",
    "FUNCTIONS_WORKER_RUNTIME": "python",
    "COSMOS_ENDPOINT": "https://<your-cosmos>.documents.azure.com:443/",
    "COSMOS_KEY": "<your-key>",
    "COSMOS_DATABASE_NAME": "appdb",
    "COSMOS_CONTAINER_NAME": "tasks"
  }
}
```

## Example Response
```json
[
  {
    "id": "45585b5f-27a4-4440-acb7-cc6aea8676c3",
    "title": "Finish Azure project",
    "status": "todo"
  }
]
```
