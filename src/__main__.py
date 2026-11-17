#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   __main__.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/18 00:17:46 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/18 00:26:39 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from llm_sdk import Small_LLM_Model
from .trie import build_function_trie
from .prompt import build_selection_prompt
from .generate_name import generate_function_name
# from encode_func import encode_function_name
# from en
from .parsing import parse_function_definitions, encode_function_name
def main() -> None:
    llm = Small_LLM_Model()


    registry = parse_function_definitions(
        "data/input/functions_definition.json"
    )

    function_names = registry.get_function_name()
    sequences = encode_function_name(llm, function_names)

    trie = build_function_trie(sequences)
    queries = [
    "What is the sum of 2 and 3?",
    "Say hello to Alice.",
    "Reverse the string hello.",
    "Calculate the square root of 25.",
    "Replace all digits in this string with X.",
]
    for pr in queries:
        print(f"Prompt: {pr}")
        prompt = build_selection_prompt(registry.get_functions_selection(), pr)
        prompt_encode = llm.encode(prompt)
        ids = prompt_encode[0].tolist()
        selected_function = generate_function_name(model=llm, trie=trie, ids=ids)
        print("Selected function:", selected_function)

if __name__ == "__main__":
    main()
