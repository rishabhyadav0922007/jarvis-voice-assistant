from ddgs import DDGS
def web_search(query):
    if not query.strip():
        return "Empty search query"

    try:
        result = DDGS().text(query, max_results=3)

        if not result:
            return "No result found"

        lines = []

        for r in result:
            lines.append(f"Title: {r['title']}\nBody: {r['body']}")

        return "\n\n".join(lines)

    except Exception as e:
        return f"Search error: {e}"