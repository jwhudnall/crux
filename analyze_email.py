import os
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
api_key = os.getenv("AZURE_OPENAI_API_KEY")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
api_version = os.getenv("AZURE_OPENAI_API_VERSION")

client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=api_key,
)

def analyze_email_content(subject: str, email_content: str):
    prompt = f"""
You are an intelligent assistant helping summarize a user's recent email activity.

The user received the following emails over the past 3 days:
----
{email_content}
----

Your job is to read these emails and summarize **only** what's truly relevant to the user’s work life.

Respond with two clearly labeled sections:
1. Immediate Asks: Only include actionable requests directed at the user.
2. Changes: Identify changes to their job, company, or tools (if any).

Ignore marketing, spam, newsletters, or unrelated information.

Be concise and skip empty sections.
"""

    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You summarize email content for clarity and relevance."},
            {"role": "user", "content": prompt},
        ],
        max_tokens=1024,
        temperature=0.3,
        top_p=1.0,
        model=deployment
    )

    return response.choices[0].message.content.strip()
