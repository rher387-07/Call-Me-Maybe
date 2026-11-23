#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   __main__.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/18 00:17:46 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/23 20:08:50 by hery-rak           ###   ########.fr      #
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
from pathlib import Path
import json

tokenizer_path = Path(llm.get_path_to_tokenizer_file())

print("Tokenizer path:", tokenizer_path)

config_path = tokenizer_path.parent / "tokenizer_config.json"

with config_path.open(encoding="utf-8") as file:
    config = json.load(file)

print("\nEOS token:", config.get("eos_token"))
print("Additional special tokens:", config.get("additional_special_tokens"))