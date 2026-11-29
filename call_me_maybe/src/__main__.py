#!/usr/bin/env python3
"""Command-line entry point for Call Me Maybe."""

import argparse
import json
from pathlib import Path
from typing import Any

from llm_sdk import Small_LLM_Model

from .generate_name import generate_function_name
from .generate_param import generate_parameters
from .parsing import encode_function_name, parse_function_definitions
from .prompt import build_parameters_prompt, build_selection_prompt
from .trie import build_function_trie
from .vocabulary import VocabularyCache

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = ROOT_DIR / "data/input/function_calling_tests.json"
DEFAULT_FUNCTIONS = ROOT_DIR / "data/input/functions_definition.json"
DEFAULT_OUTPUT = ROOT_DIR / "data/output/function_calling_results.json"


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description=(
            "Translate natural-language prompts into constrained "
            "function calls."
        )
    )
    parser.add_argument(
        "--functions_definition",
        "--functions-definition",
        dest="functions_definition",
        type=Path,
        default=DEFAULT_FUNCTIONS,
        help="JSON file containing the available function definitions.",
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=DEFAULT_INPUT,
        help="JSON file containing prompts to process.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Destination JSON file for generated function calls.",
    )
    return parser.parse_args()


def load_test_cases(input_path: Path) -> list[dict[str, str]]:
    """Load and validate prompt test cases."""
    with input_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Input file must contain a JSON array.")

    for index, item in enumerate(data):
        if not isinstance(item, dict) or not isinstance(
            item.get("prompt"), str
        ):
            raise ValueError(
                f"Invalid test case at index {index}: expected a prompt string."
            )
    return data


def initialize_test_environment(
    functions_path: Path,
) -> tuple[Any, Any, Any, VocabularyCache]:
    """Initialize the model, function registry, Trie and vocabulary cache."""
    print("Initializing LLM...")
    model = Small_LLM_Model()

    print("Loading function definitions...")
    registry = parse_function_definitions(functions_path)

    function_names = registry.get_function_name()
    print("Building function Trie...")
    encoded_names = encode_function_name(model, function_names)
    trie = build_function_trie(encoded_names)

    print("Building vocabulary cache...")
    vocabulary = VocabularyCache(model)
    return model, registry, trie, vocabulary


def run_single_test(
    model: Any,
    registry: Any,
    trie: Any,
    vocabulary: VocabularyCache,
    user_query: str,
) -> dict[str, Any]:
    """Select a function and progressively generate its parameters."""
    print("\n" + "=" * 60)
    print(f"Prompt: {user_query}")

    selection_prompt = build_selection_prompt(
        registry.get_functions_selection(), user_query
    )
    selection_ids = model.encode(selection_prompt)[0].tolist()
    function_name = generate_function_name(model, trie, selection_ids)
    print(f"\nSelected function: {function_name}")

    parameters = registry.get_parameters_for_generation(function_name)
    parameters_prompt = build_parameters_prompt(
        parameters, user_query, function_name
    )
    parameter_ids = model.encode(parameters_prompt)[0].tolist()

    generated_json = generate_parameters(
        model=model,
        ids=parameter_ids,
        parameters=parameters,
        vocabulary=vocabulary,
        user_query=user_query,
        function_name=function_name,
    )
    result = json.loads(generated_json)

    print("\nGenerated function call:")
    print(json.dumps(result, indent=4, ensure_ascii=False))
    print("=" * 60)
    return result


def main() -> None:
    """Run all prompts and write the generated function calls to JSON."""
    args = parse_args()

    try:
        test_cases = load_test_cases(args.input)
        model, registry, trie, vocabulary = initialize_test_environment(
            args.functions_definition
        )
    except (OSError, json.JSONDecodeError, ValueError) as error:
        raise SystemExit(f"Input/configuration error: {error}") from error

    results: list[dict[str, Any]] = []
    print(f"\nRunning {len(test_cases)} prompts...")

    for index, test_case in enumerate(test_cases, start=1):
        print(f"\nTest {index}/{len(test_cases)}")
        try:
            result = run_single_test(
                model,
                registry,
                trie,
                vocabulary,
                test_case["prompt"],
            )
            results.append(result)
        except Exception as error:
            print(f"\n[FAIL] {type(error).__name__}: {error}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)
        file.write("\n")

    print(f"\nSaved {len(results)} results to: {args.output}")


if __name__ == "__main__":
    main()
