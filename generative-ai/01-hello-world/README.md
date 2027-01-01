# Generative AI Hello World — Learn With Champak

[Open both models in Google Colab](https://colab.research.google.com/github/Programmer-s-Picnic/aiml/blob/main/generative-ai/01-hello-world/hello_world.ipynb)

## 1. Our own word-level bigram model

Run `python own_model.py`. No dependencies, API key or model download.

Training data teaches the model which word follows another. For example, after "i", love has probability 2/3 and enjoy has probability 1/3. The model samples a next word, appends it and repeats. It can produce combinations absent from the tiny training corpus, but it does not understand meaning or use the complete prompt context.

## 2. Pretrained GPT-2

In Colab, run the GPT-2 cells. Locally, install PyTorch (CPU) and Transformers:

```sh
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install transformers
python gpt_model.py
```

GPT-2 uses a trained neural network and token context. It downloads weights on first use.

## Tests

```sh
python -m unittest discover -v
```

GitHub Actions tests the toy model and the GPT wrapper without downloading weights on each push. To verify actual GPT-2 inference, open the **Generative AI Hello World** workflow in Actions, choose **Run workflow**, and enable **run_gpt**. A wrapper test alone does not prove inference works.

