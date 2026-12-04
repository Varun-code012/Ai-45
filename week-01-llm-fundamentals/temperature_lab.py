import os
import sys
from dotenv import load_dotenv
from groq import Groq
import tiktoken

key = os.environ.get("GROQ_API_KEY")

if key is None:
    sys.exit("GROQ_API_KEY environment variable is not set. please set it in your .env file or export it in your shell.")
    

client = Groq(api_key=key)

PROMPT = "Suggest a name for a coffee shop. Reply with just the name."

def ask(temperature):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": PROMPT}],
        temperature=temperature,
        max_completion_tokens=300,
        reasoning_effort="low",
    )
    return response.choices[0].message.content

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": PROMPT}],
    max_completion_tokens=20,
    reasoning_effort="low",
)
print(response.choices[0].finish_reason)
print(repr(response.choices[0].message.content))
print(response.usage.completion_tokens)
print(response.usage.completion_tokens_details)

enc = tiktoken.get_encoding("o200k_base")
print(len(enc.encode("Bean & Brew")))
load_dotenv()


for t in [0, 0.7, 1.5]:
    for run in range(3):
        print(t, run + 1, ask(t))