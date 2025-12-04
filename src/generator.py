from transformers import pipeline, set_seed

class GameTextGenerator:
    def __init__(self, max_length=150, seed=None):
        self.generator = pipeline(
            "text-generation",
            model="distilgpt2",
            max_length=max_length,
            pad_token_id=50256
        )

        if seed is not None:
            set_seed(seed)

    def generate(self, prompt):
        output = self.generator(prompt, num_return_sequences=1)
        return output[0]["generated_text"]
