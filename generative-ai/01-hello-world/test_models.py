import random
import unittest
from own_model import TRAINING, train, generate
from gpt_model import generate as gpt_generate

class TestOwnModel(unittest.TestCase):
    def setUp(self):
        self.model = train(TRAINING)

    def test_learning_frequency(self):
        self.assertEqual(self.model["i"], ["love", "love", "enjoy"])

    def test_generation(self):
        output = generate(self.model, "i love", rng=random.Random(2))
        self.assertTrue(output.startswith("i love "))
        self.assertGreater(len(output.split()), 2)

    def test_all_transitions(self):
        words = generate(self.model, "i", rng=random.Random(3)).split()
        for a, b in zip(words, words[1:]):
            self.assertIn(b, self.model[a])

    def test_new_combination(self):
        class PickLast:
            def choice(self, options):
                return options[-1]
        output = generate(self.model, "i love", rng=PickLast())
        self.assertNotIn(output, TRAINING)

    def test_unknown_and_limit(self):
        self.assertEqual(generate(self.model, "unknown"), "unknown")
        self.assertEqual(generate(self.model, "i", 0), "i")

    def test_empty(self):
        with self.assertRaises(ValueError):
            generate(self.model, "")

class TestGPTInterface(unittest.TestCase):
    def test_wrapper(self):
        class FakePipeline:
            class tokenizer:
                eos_token_id = 0
            def __call__(self, prompt, **options):
                assert options["max_new_tokens"] == 30
                return [{"generated_text": prompt + " world"}]
        self.assertEqual(gpt_generate(FakePipeline(), "hello"), "hello world")

if __name__ == "__main__":
    unittest.main()
