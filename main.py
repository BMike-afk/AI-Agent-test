import os
from pprint import pprint
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    project=os.getenv("OPENAI_PROJECT_ID")
)

def convert_currency(amount: float, from_currency: str, to_currency: str) -> float:
    rates = {
        "CZK": 1,
        "EUR": 24,
        "USD": 21,
        "GBP": 27,
    }

    if from_currency not in rates or to_currency not in rates:
        raise ValueError("Invalid currency")

    amount_in_czk = amount * rates[from_currency]
    return amount_in_czk / rates[to_currency]

tools = [
    {
        "type": "function",
        "name": "convert_currency",
        "description": "Convert an amount between currencies.",
        "parameters": {
            "type": "object",
            "properties": {
                "amount": {"type": "number"},
                "from_currency": {"type": "string"},
                "to_currency": {"type": "string"}
            },
            "required": ["amount", "from_currency", "to_currency"]
        }
    }
]

response = client.responses.create(
    model="gpt-4o-mini",
    input= [
        {"role": "developer", "content": "You are an AI assistant for currency conversion."},
        {
            "role": "user",
            "content": "Convert 100 USD to CZK.",
        },
    ],
    tools=tools,
    tool_choice="auto"
)

print("--- Full response: ---")
pprint(response)

print("--- Output blocks: ---")
for block in response.output:
    if hasattr(block, 'content'):
        for content_item in block.content:
            print(content_item)
    else:
        print(block)
