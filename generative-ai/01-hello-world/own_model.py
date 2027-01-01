"""Lesson 1: learn next-word probabilities from a tiny training corpus."""
import random

TRAINING = [
    "i love python programming",
    "i love java programming",
    "i enjoy learning python",
    "python makes programming fun",
    "java makes programming interesting",
    "programming helps us solve problems",
]

def train(sentences):
    model = {}
    for sentence in sentences:
        words = sentence.lower().split() + ["<END>"]
        for current, following in zip(words, words[1:]):
            model.setdefault(current, []).append(following)
    return model

def generate(model, prompt, max_new_words=12, rng=None):
    rng = rng or random
    words = prompt.lower().split()
    if not words:
        raise ValueError("Enter at least one word.")
    for _ in range(max_new_words):
        choices = model.get(words[-1])
        if not choices:
            break
        next_word = rng.choice(choices)
        if next_word == "<END>":
            break
        words.append(next_word)
    return " ".join(words)

if __name__ == "__main__":
    model = train(TRAINING)
    prompt = input("Enter a prompt (try i love): ")
    print(generate(model, prompt))
