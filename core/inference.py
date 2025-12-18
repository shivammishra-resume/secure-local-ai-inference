import os
os.environ["TRANSFORMERS_OFFLINE"] = "1"

from transformers import pipeline

def run_inference(prompt: str) -> str:
    generator = pipeline(
    "text-generation",
    model="./models/gpt2",
    tokenizer="./models/gpt2"
)

    result = generator(
    prompt,
    max_new_tokens=120,
    truncation=True,
    num_return_sequences=1
)


    return result[0]["generated_text"]


if __name__ == "__main__":
    test_prompt = "Explain how a for loop works."
    output = run_inference(test_prompt)
    print(output)
