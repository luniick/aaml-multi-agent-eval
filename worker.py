"""Translation worker for the AutoGen experiment.

multiprocessing needs the function in an importable module, so it lives here and not in the notebook.
The OpenAI key is read from the OPENAI_API_KEY environment variable.
"""

import os

from openai import OpenAI


class GPTModel:
    def __init__(self, model, gpt_api_key=None):
        self.model = model
        self.client = OpenAI(api_key=gpt_api_key or os.environ.get("OPENAI_API_KEY"))

    def translate_text(self, input_text, source_language, target_language):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {
                    "role": "user",
                    "content": f"Directly translate the following {source_language} text to a pure {target_language} "
                               f"audio transcript without additional explanation.: '{input_text}'",
                },
            ],
        )
        return response.choices[0].message.content if response.choices else None


_model = None


def _get_model():
    # created lazily in each worker process
    global _model
    if _model is None:
        _model = GPTModel("gpt-3.5-turbo")
    return _model


def worker_translate(args):
    """Translate one transcript line of the form '<start>s to <end>s: <text>'; other lines pass through."""
    line, source_language, target_language = args
    timestamp, sep, text = line.strip().partition(": ")
    if not sep or not text:
        return line.strip()
    return f"{timestamp}: {_get_model().translate_text(text, source_language, target_language)}"
