import os
from dotenv import load_dotenv, find_dotenv
from openai import OpenAI

loaded = load_dotenv(find_dotenv())

client = OpenAI()


def count_tokens(text: str) -> int:
    result = client.responses.input_tokens.count(
        model="gpt-6.1-sol",
        input=text,
    )
    return result


test_samples = [
    "Hello, world!",
    "The quick brown fox jumps over the lazy dog.",
    "Calendar event: Meeting with product at 3pm. Child pickup at 4:15pm.",
]

for sample in test_samples:
    tokens = count_tokens(sample)
    print(tokens.input_tokens)
