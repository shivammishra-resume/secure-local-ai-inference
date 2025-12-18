from transformers import AutoModelForCausalLM, AutoTokenizer
import os

model_name = "gpt2"
save_dir = "./models/gpt2"

os.makedirs(save_dir, exist_ok=True)

print("Downloading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(model_name)

print("Downloading model...")
model = AutoModelForCausalLM.from_pretrained(model_name)

print("Saving locally...")
tokenizer.save_pretrained(save_dir)
model.save_pretrained(save_dir)

print("Model downloaded and saved locally.")
