#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   __main__.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/18 00:17:46 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/24 19:55:03 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

# from llm_sdk import Small_LLM_Model
# from .trie import build_function_trie
# from .prompt import build_selection_prompt
# from .generate_name import generate_function_name
# # # from encode_func import encode_function_name
# # # from en
# from .parsing import parse_function_definitions, encode_function_name
# # def main() -> None:
# #     llm = Small_LLM_Model()


# #     registry = parse_function_definitions(
# #         "data/input/functions_definition.json"
# #     )

# #     function_names = registry.get_function_name()
# #     sequences = encode_function_name(llm, function_names)

# #     trie = build_function_trie(sequences)
# #     queries = [
# #     "What is the sum of 2 and 3?",
# #     "Say hello to Alice.",
# #     "Reverse the string hello.",
# #     "Calculate the square root of 25.",
# #     "Replace all digits in this string with X.",
# # ]
# #     for pr in queries:
# #         print(f"Prompt: {pr}")
# #         prompt = build_selection_prompt(registry.get_functions_selection(), pr)
# #         prompt_encode = llm.encode(prompt)
# #         ids = prompt_encode[0].tolist()
# #         selected_function = generate_function_name(model=llm, trie=trie, ids=ids)
# #         print("Selected function:", selected_function)

# # if __name__ == "__main__":
# #     main()

# import numpy as np

# # from .model import parse_function_definitions
# from .prompt import build_parameters_prompt


# def generate_text(
#     model,
#     prompt: str,
#     max_tokens: int = 100,
#     terminator_id: int = 3,
# ) -> str:
#     input_ids = model.encode(prompt)[0].tolist()
#     generated_ids = []

#     for _ in range(max_tokens):
#         logits = model.get_logits_from_input_ids(input_ids)

#         next_token = int(np.argmax(logits))

#         generated_ids.append(next_token)
#         input_ids.append(next_token)

#         if next_token == terminator_id:
#             break

#     return model.decode(generated_ids)


# def main():
#     llm = Small_LLM_Model()
#     # 1. Charger les fonctions
#     registry = parse_function_definitions(
#         "data/input/functions_definition copy.json"
#     )

#     # 2. Choisir une fonction déjà sélectionnée
#     function_name = "fn_add_numbers"

#     # 3. Requête utilisateur
#     user_query = "Calculate the sum of 15 and 27."

#     # 4. Extraire les paramètres
#     parameters = registry.get_parameters_for_generation(
#         function_name
#     )

#     print("Parameters:")
#     print(parameters)

#     # 5. Construire le prompt
#     prompt = build_parameters_prompt(
#         parameters,
#         user_query,
#     )

#     print("\nGenerated prompt:")
#     print(prompt)

#     # 6. Génération avec le modèle
#     response = generate_text(
#         llm,
#         prompt,
#     )

#     print("\nModel response:")
#     print(response)


# if __name__ == "__main__":
#     main()

# import numpy as np

# from llm_sdk import Small_LLM_Model

# from .parsing import parse_function_definitions
# from .prompt import build_parameters_prompt


# def generate_text(
#     model,
#     prompt: str,
#     max_tokens: int = 100,
#     terminator_id: int = 3,
# ) -> str:
#     input_ids = model.encode(prompt)[0].tolist()
#     generated_ids = []

#     for _ in range(max_tokens):
#         logits = model.get_logits_from_input_ids(input_ids)

#         next_token = int(np.argmax(logits))

#         generated_ids.append(next_token)
#         input_ids.append(next_token)

#         if next_token == terminator_id:
#             break

#     return model.decode(generated_ids)


# def main() -> None:
#     # 1. Initialize the model
#     llm = Small_LLM_Model()

#     # 2. Load function definitions
#     registry = parse_function_definitions(
#         "data/input/functions_definition copy.json"
#     )

#     # 3. Display registered functions
#     function_names = registry.get_function_name()

#     print("Registered functions:")
#     for name in function_names:
#         print(f"- {name}")

#     # 4. Select an already identified function
#     function_name = "fn_add_number"

#     print(f"\nRequested function: {function_name}")

#     # 5. Verify that the function exists
#     if function_name not in function_names:
#         raise ValueError(
#             f"Function '{function_name}' is not registered. "
#             f"Available functions: {function_names}"
#         )

#     # 6. User request
#     user_query = "Calculate the sum of 15 and 27."

#     # 7. Extract function parameters
#     parameters = registry.get_parameters_for_generation(
#         function_name
#     )

#     print("\nParameters:")
#     print(parameters)

#     # 8. Build generation prompt
#     prompt = build_parameters_prompt(
#         parameters,
#         user_query,
#     )

#     print("\nGenerated prompt:")
#     print(prompt)

#     # 9. Generate response
#     response = generate_text(
#         llm,
#         prompt,
#     )

#     print("\nModel response:")
#     print(response)


# if __name__ == "__main__":
#     main()
# from llm_sdk import Small_LLM_Model

# llm = Small_LLM_Model()

# for attr in dir(llm):
#     if any(word in attr.lower() for word in ("eos", "token", "vocab", "stop")):
#         print(attr)

# print("\nVocabulary path:")
# print(llm.get_path_to_vocab_file())
# from pathlib import Path
# import json

# tokenizer_path = Path(llm.get_path_to_tokenizer_file())

# print("Tokenizer path:", tokenizer_path)

# config_path = tokenizer_path.parent / "tokenizer_config.json"

# with config_path.open(encoding="utf-8") as file:
#     config = json.load(file)

# print("\nEOS token:", config.get("eos_token"))
# print("Additional special tokens:", config.get("additional_special_tokens"))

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

