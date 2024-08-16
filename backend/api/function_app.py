import azure.functions as func
import logging
import json
from azure.cosmos import CosmosClient, exceptions

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

# Cosmos DB connection details
COSMOS_DB_ENDPOINT = 'https://counterdb-resume.documents.azure.com:443/'
COSMOS_DB_KEY = 'MDKF4HoAxRiW4BG2U5tNrDROxNoseKsFi9HqtBzfNzNboKVNdAzECWGb8Pmri0VQHpDUqdI4LXNDACDbcDuQQQ=='
DATABASE_NAME = 'VisitCounter'
CONTAINER_NAME = 'Counter'

client = CosmosClient(COSMOS_DB_ENDPOINT, COSMOS_DB_KEY)
database = client.get_database_client(DATABASE_NAME)
container = database.get_container_client(CONTAINER_NAME)

@app.route(route="GetResumeCounter")
def GetResumeCounter(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')

    # Get the counter item from Cosmos DB
    try:
        counter_item = container.read_item(item='counter', partition_key='counter')
        count = counter_item['count']
    except exceptions.CosmosResourceNotFoundError:
        count = 0
        container.create_item(body={'id': 'counter', 'count': count, 'partition_key': 'counter'})

    # Update the count
    count += 1
    container.upsert_item(body={'id': 'counter', 'count': count, 'partition_key': 'counter'})

    # Respond with the current count
    return func.HttpResponse(
        json.dumps({"count": count}),
        status_code=200,
        mimetype="application/json"
    )
