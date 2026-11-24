
import json

import numpy as np

from llm_sdk import Small_LLM_Model
from .prompt import build_parameters_prompt


def generate_unconstrained(
    model: Small_LLM_Model,
    prompt: str,
    max_tokens: int = 100,
) -> str:
    """Generate text without FSM constraints."""

    input_ids = model.encode(prompt)[0].tolist()
    generated_ids = []

    for _ in range(max_tokens):
        logits = model.get_logits_from_input_ids(input_ids)

        next_token = int(np.argmax(logits))

        generated_ids.append(next_token)
        input_ids.append(next_token)

        # Stop on the model's native EOS token.
        if next_token == model._tokenizer.eos_token_id:
            break

    return model.decode(generated_ids)


def test_array_generation() -> None:
    """Test generation of ordered JSON parameter values."""

    model = Small_LLM_Model()

    tests = [
        {
            "query": "What is the sum of 2 and 3?",
            "parameters": [
                {"name": "a", "type": "number"},
                {"name": "b", "type": "number"},
            ],
            "expected_count": 2,
        },
        {
            "query": "Greet john",
            "parameters": [
                {"name": "name", "type": "string"},
            ],
            "expected_count": 1,
        },
        {
            "query": "Reverse the string 'hello'",
            "parameters": [
                {"name": "s", "type": "string"},
            ],
            "expected_count": 1,
        },
        {
            "query": "Replace all vowels in 'Programming is fun' with *",
            "parameters": [
                {"name": "source_string", "type": "string"},
                {"name": "regex", "type": "string"},
                {"name": "replacement", "type": "string"},
            ],
            "expected_count": 3,
        },
    ]

    print("\nRunning array generation tests...\n")

    for index, test in enumerate(tests, start=1):
        print("=" * 60)
        print(f"Test {index}/{len(tests)}")
        print(f"Prompt: {test['query']}")

        prompt = build_parameters_prompt(
            test["parameters"],
            test["query"],
        )

        output = generate_unconstrained(model, prompt)

        print("\nGenerated output:")
        print(output)

        try:
            values = json.loads(output)

            assert isinstance(values, list), (
                "Output must be a JSON array"
            )

            assert len(values) == test["expected_count"], (
                "Incorrect number of generated values"
            )

            print("[PASS] Valid JSON array")

        except (json.JSONDecodeError, AssertionError) as error:
            print(f"[FAIL] {error}")

        print("=" * 60)


if __name__ == "__main__":
    test_array_generation()

