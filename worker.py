# worker.py

from openai import OpenAI
import openai


openai.api_key = ("")

class GPTModel:
    def __init__(self, model, gpt_api_key):
        self.gpt_api_key = gpt_api_key
        self.model = model
        self.client = OpenAI(api_key=self.gpt_api_key)

    # Define the function to translate the text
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

        # Correctly accessing the response content
        translated_text = response.choices[0].message.content if response.choices else None
        return translated_text

gpt_model = GPTModel("gpt-3.5-turbo", openai.api_key)

def worker_translate(args):
    line, source_language, target_language = args
    parts = line.strip().split(": ")
    if len(parts) == 2:
        timestamp, text = parts[0], parts[1]
        translated_text = gpt_model.translate_text(text, source_language, target_language)
        translated_line = f"{timestamp}: {translated_text}"
        return translated_line
    else:
        return line.strip()

