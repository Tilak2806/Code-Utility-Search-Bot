from database.mongo import collection
from services.sync_service import sync_document

def watch_collection():

    with collection.watch() as stream:

        print(
            "Watching MongoDB..."
        )

        for change in stream:

            if change["operationType"] == "insert":

                document = change["fullDocument"]

                sync_document(document)