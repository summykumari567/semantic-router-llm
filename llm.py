import openai

openai.api_key = "YOUR_API_KEY"

def openai_complete(model, query):
    res = openai.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": query}]
    )
    return res.choices[0].message.content


def claude_complete(model, query):
    # Mock (replace with Anthropic API)
    return f"[Claude Response] {query}"