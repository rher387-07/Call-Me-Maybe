#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   test_llm.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/23 22:33:31 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/23 22:33:36 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


import json
from pathlib import Path
from typing import Any

from llm_sdk import Small_LLM_Model

from .parsing import (
    parse_function_definitions,
    encode_function_name,
)
from .trie import build_function_trie
from .prompt import (
    build_selection_prompt,
    build_parameters_prompt,
)
from .generate_name import generate_function_name
from .generate_param import generate_parameters
from .vocabulary import VocabularyCache


ROOT_DIR = Path(__file__).resolve().parent.parent

TESTS_PATH = ROOT_DIR / "data/input/function_calling_tests.json"
FUNCTIONS_PATH = ROOT_DIR / "data/input/functions_definition.json"


def load_test_cases() -> list[dict[str, str]]:
    """Load prompts from the test JSON file."""

    with TESTS_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def initialize_test_environment() -> tuple[
    Any,
    Any,
    Any,
    VocabularyCache,
]:
    """Initialize the model, registry, Trie and vocabulary cache."""

    print("Initializing LLM...")
    model = Small_LLM_Model()

    print("Loading function definitions...")
    registry = parse_function_definitions(FUNCTIONS_PATH)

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
) -> None:
    """Execute function selection and parameter generation."""

    print("\n" + "=" * 60)
    print(f"Prompt: {user_query}")

    # Phase 1: Function selection
    selection_prompt = build_selection_prompt(
        registry.get_functions_selection(),
        user_query,
    )

    selection_ids = model.encode(selection_prompt)[0].tolist()

    function_name = generate_function_name(
        model,
        trie,
        selection_ids,
    )

    print(f"\nSelected function: {function_name}")

    # Phase 2: Parameter generation
    parameters = registry.get_parameters_for_generation(
        function_name,
    )

    parameters_prompt = build_parameters_prompt(
        parameters,
        user_query,
        function_name,
    )

    parameter_ids = model.encode(parameters_prompt)[0].tolist()

    generated_json = generate_parameters(
        model,
        parameter_ids,
        parameters,
        vocabulary,
        user_query,
        function_name,
    )

    generated_result = json.loads(generated_json)

    print("\nGenerated function call:")
    print(json.dumps(
        generated_result,
        indent=4,
        ensure_ascii=False,
    ))

    print("=" * 60)


def main() -> None:
    """Run all LLM function-calling tests."""

    model, registry, trie, vocabulary = (
        initialize_test_environment()
    )

    test_cases = load_test_cases()

    print(f"\nRunning {len(test_cases)} LLM tests...")

    for index, test_case in enumerate(test_cases, start=1):
        prompt = test_case["prompt"]

        print(f"\nTest {index}/{len(test_cases)}")

        try:
            run_single_test(
                model,
                registry,
                trie,
                vocabulary,
                prompt,
            )
        except Exception as error:
            print(f"\n[FAIL] {type(error).__name__}: {error}")


if __name__ == "__main__":
    main()

