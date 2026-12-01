import os
from dotenv import load_dotenv, find_dotenv
from openai import OpenAI

loaded = load_dotenv(find_dotenv())

client = OpenAI()


def reasoning_variations(
    prompt: str, reasonings: list[str] = ["low", "medium", "high", "xhigh", "max"]
):
    """Call Responses with different temperatures, compare outputs."""

    print(f"Prompt: {prompt}\n")

    for reasoning in reasonings:
        response = client.responses.create(
            model="gpt-6.1-sol",
            input=prompt,
            reasoning={"effort": reasoning},
        )
        print(f"Reasoning {reasoning}:")
        print(f" {response.output_text}")


factual_prompt = "What is 7 * 8?"
reasoning_variations(factual_prompt)

creative_prompt = "Complete this: 'A working mother's superpower is...'"
reasoning_variations(creative_prompt)

briefing_prompt = """You are a scheduling assistant. Extract conflicts from this day:
- 9am: Team standup
- 9:30am: Deep work block
- 3pm: Product meeting

Child pickup: 3:45pm

What's the issue?"""
reasoning_variations(briefing_prompt, ["medium", "xhigh", "max"])
