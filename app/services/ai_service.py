from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

async def summarize_ticket(description: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Summarize support tickets briefly."},
            {"role": "user", "content": description}
        ]
    )
    return response.choices[0].message.content