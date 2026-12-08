# What should our model clinet be able to handle:
# 1. Accepts messages from our application
# 2. Serialize and transmitt those messages
# 3. Receive and interpret the response
# 4. Return a predictable result to the agent runtime


import os

from dotenv import load_dotenv
from openai import (
    APIConnectionError,
    APIStatusError,
    OpenAI,
    RateLimitError,
)

load_dotenv()  # this is us loading our environment


class OpenAIClient:
    def __init__(self):
        self.model = os.getenv("MODEL", "gpt-6-luna")

        self.client = OpenAI()

    def generate(self, messages: list[dict]) -> str:
        try:
            response = self.client.responses.create(
                model=self.model,
                input=messages,
            )

            return response.output_text

        except APIConnectionError as exc:
            raise RuntimeError("could not connect to openai.") from exc

        except APIStatusError as exc:
            raise RuntimeError(f"OpenAI API returned HTTP {exc.status_code}.") from exc
