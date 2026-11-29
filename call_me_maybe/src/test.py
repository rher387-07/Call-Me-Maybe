#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   test.py                                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/23 22:32:32 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/23 22:32:35 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


import json

from llm_sdk import Small_LLM_Model
from .prompt import build_parameters_prompt
from .generate_param import generate_parameters
from .vocabulary import VocabularyCache


def test_generate_number_parameters(
    model: Small_LLM_Model,
    vocabulary: VocabularyCache,
) -> None:
    parameters = [
        {"name": "a", "type": "number"},
        {"name": "b", "type": "number"},
    ]

    prompt = build_parameters_prompt(
        parameters,
        "Add 15 and 27",
        "fn_add_numbers",
    )

    ids = model.encode(prompt)[0].tolist()

    result = generate_parameters(
        model=model,
        ids=ids,
        parameters=parameters,
        vocabulary=vocabulary,
        user_query="Add 15 and 27",
        function_name="fn_add_numbers",
    )

    print("Generated JSON:", result)

    data = json.loads(result)

    assert isinstance(data, dict)
    assert data["name"] == "fn_add_numbers"
    assert set(data["parameters"]) == {"a", "b"}
    assert isinstance(data["parameters"]["a"], (int, float))
    assert isinstance(data["parameters"]["b"], (int, float))

    print("[PASS] test_generate_number_parameters")


def test_generate_string_parameter(
    model: Small_LLM_Model,
    vocabulary: VocabularyCache,
) -> None:
    parameters = [
        {"name": "message", "type": "string"},
    ]

    prompt = build_parameters_prompt(
        parameters,
        "Generate a short greeting",
        "fn_greet",
    )

    ids = model.encode(prompt)[0].tolist()

    result = generate_parameters(
        model=model,
        ids=ids,
        parameters=parameters,
        vocabulary=vocabulary,
        user_query="Generate a short greeting",
        function_name="fn_greet",
    )

    print("Generated JSON:", result)

    data = json.loads(result)

    assert isinstance(data, dict)
    assert isinstance(data["parameters"]["message"], str)

    print("[PASS] test_generate_string_parameter")


def test_generate_boolean_parameter(
    model: Small_LLM_Model,
    vocabulary: VocabularyCache,
) -> None:
    parameters = [
        {"name": "enabled", "type": "boolean"},
    ]

    prompt = build_parameters_prompt(
        parameters,
        "Enable the feature",
        "fn_set_enabled",
    )

    ids = model.encode(prompt)[0].tolist()

    result = generate_parameters(
        model=model,
        ids=ids,
        parameters=parameters,
        vocabulary=vocabulary,
        user_query="Enable the feature",
        function_name="fn_set_enabled",
    )

    print("Generated JSON:", result)

    data = json.loads(result)

    assert isinstance(data, dict)
    assert isinstance(data["parameters"]["enabled"], bool)

    print("[PASS] test_generate_boolean_parameter")


def run_tests() -> None:
    print("Loading model...")
    model = Small_LLM_Model()

    print("\nBuilding vocabulary cache...")
    vocabulary = VocabularyCache(model)

    print("Vocabulary size:", len(vocabulary.token_cache))
    print("Indexed characters:", len(vocabulary.token_index))
    print("\nInitialization complete!\n")

    tests = [
        test_generate_number_parameters,
        test_generate_string_parameter,
        test_generate_boolean_parameter,
    ]

    for test in tests:
        test(model, vocabulary)

    print("\nAll parameter generation tests passed!")


if __name__ == "__main__":
    run_tests()

