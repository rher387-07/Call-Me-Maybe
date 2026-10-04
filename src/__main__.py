#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   __main__.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/04 10:02:14 by hery-rak            #+#    #+#            #
#   Updated: 2026/10/04 13:15:11 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import json

from parser import prompt_build, parse_functions
from llm_sdk import Small_LLM_Model


def generate(prompt: str):
    llm = Small_LLM_Model()
    ids = llm.encode(prompt)[0].tolist()
    for _ in range(500):
        logits = llm.get_logits_from_input_ids(ids)
        next_token = logits.index(max(logits))
        ids.append(next_token)

    print(llm.decode(ids))


def main() -> None:
    functions = parse_functions("data/input/functions_definition.json")
    user_prompt = """Replace all numbers in \"Hello 34 I'm 233 years old\" with NUMBERS"""
    prompt = prompt_build(user_prompt, functions)
    generate(prompt)



if __name__ == "__main__":
    main()
