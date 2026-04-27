from router import route_query
from llm import openai_complete, claude_complete
from db import init_db, log_decision

DISPATCH = {
    "coding": lambda q: openai_complete("gpt-4o-mini", q),
    "writing": lambda q: claude_complete("claude-sonnet-4-5", q),
    "math": lambda q: openai_complete("gpt-4o-mini", q),
    "clarify": lambda q: "Can you clarify your question?"
}

def dispatch(query):
    conn = init_db()

    route, score = route_query(query)
    print(f"Route: {route} (score={score:.2f})")

    log_decision(conn, query, route, score)

    response = DISPATCH[route](query)
    return response


if __name__ == "__main__":
    q = "Write python function for fibonacci"
    print(dispatch(q))