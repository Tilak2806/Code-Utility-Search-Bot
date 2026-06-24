def format_search_results(results):
    formatted = []

    for match in results["matches"]:
        formatted.append({
            "score": match["score"],
            "title": match["metadata"]["title"],
            "description": match["metadata"]["description"]
        })

    return formatted