"""Lesson 1: generate text with the pretrained GPT-2 model."""

def load_model():
    from transformers import pipeline
    return pipeline("text-generation", model="gpt2", device=-1)

def generate(generator, prompt, max_new_tokens=30):
    if not prompt.strip():
        raise ValueError("Enter at least one word.")
    return generator(
        prompt, max_new_tokens=max_new_tokens,
        do_sample=True, pad_token_id=generator.tokenizer.eos_token_id,
    )[0]["generated_text"]

if __name__ == "__main__":
    generator = load_model()
    prompt = input("Enter a prompt: ")
    print(generate(generator, prompt))
