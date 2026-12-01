import os
from dotenv import load_dotenv, find_dotenv
from openai import OpenAI

loaded = load_dotenv(find_dotenv())

client = OpenAI()


def temperature_variations(prompt: str, temperatures: list[float] = [0, 0.5, 1.0]):
    """Call Responses with different temperatures, compare outputs."""

    print(f"Prompt: {prompt}\n")

    for temp in temperatures:
        response = client.responses.create(
            model="gpt-6.1-sol",
            input=prompt,
            temperature=temp,
        )
        print(f"Temperature {temp}:")
        print(f" {response.output_text}")


factual_prompt = "What is 7 * 8?"
temperature_variations(factual_prompt)

creative_prompt = "Complete this: 'A working mother's superpower is...'"
temperature_variations(creative_prompt)

briefing_prompt = """You are a scheduling assistant. Extract conflicts from this day:
- 9am: Team standup
- 9:30am: Deep work block
- 3pm: Product meeting

Child pickup: 3:45pm

What's the issue?"""
temperature_variations(briefing_prompt, [0.0, 0.7])
