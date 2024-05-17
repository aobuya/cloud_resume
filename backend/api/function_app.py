import azure.functions as func
import logging
from azure.cosmos import exceptions, CosmosClient, PartitionKey
import os
import json

# Initialize the Cosmos client
endpoint = 'https://obuya-cloud-resume.documents.azure.com:443/'
key = 'aFNIKUQhEPLhy6xaoL690TXUrRzRURMwXQkk6mWmSM3eXCqxV88rK61gTgP5p7sBgYlxj9ddU8NaACDbtbUfZQ=="',
database_name = 'obuya-cloud-resume-db',
container_name = 'counter'

client = CosmosClient(endpoint, key)
database = client.create_database_if_not_exists(id=database_name)
container = database.create_container_if_not_exists(
    id=container_name,
    partition_key=PartitionKey(path="/id"),
    offer_throughput=400
)

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

@app.route(route="http_trigger")
# @app.function_name(name="httpTrigger")
def http_trigger(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')

    name = req.params.get('name')
    if not name:
        try:
            req_body = req.get_json()
        except ValueError:
            pass
        else:
            name = req_body.get('name')

    if name:
        # Create a new item to be inserted into Cosmos DB
        item = {
            'id': str(name),  # Assuming 'name' is unique for simplicity
            'name': name
        }

        # Insert or update the item in the container
        try:
            container.upsert_item(item)
            logging.info(f'Item {name} upserted in Cosmos DB.')
        except exceptions.CosmosHttpResponseError as e:
            logging.error(f'Error upserting item in Cosmos DB: {e}')
            return func.HttpResponse(
                "There was an error updating the Cosmos DB.",
                status_code=500
            )

        return func.HttpResponse(f"Hello, {name}. This HTTP triggered function executed successfully and updated Cosmos DB.")
    else:
        return func.HttpResponse(
            "This HTTP triggered function executed successfully. Pass a name in the query string or in the request body for a personalized response.",
            status_code=200
        )
