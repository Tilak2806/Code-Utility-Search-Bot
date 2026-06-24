from flask import Blueprint
from flask import request
from flask import jsonify

from services.search_service import semantic_search

search_bp = Blueprint(
    "search",
    __name__
)

@search_bp.route(
    "/search",
    methods=["POST"]
)
def search():

    query = request.json["query"]

    results = semantic_search(query)

    output = []

    for match in results["matches"]:

        output.append(
            {
                "score": match["score"],
                "title":
                    match["metadata"]["title"],
                "description":
                    match["metadata"]["description"]
            }
        )

    return jsonify(output)