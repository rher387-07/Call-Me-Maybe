#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   parser.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/04 10:08:08 by hery-rak            #+#    #+#            #
#   Updated: 2026/10/04 13:15:53 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import json
from pathlib import Path
from typing import Any

from model import Function


def parse_functions(path: str) -> list[Function]:
    file_path = Path(path)

    if not file_path.is_file():
        raise FileNotFoundError(f"Function file not found: {path}")

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data: Any = json.load(file)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {e}") from e

    if not isinstance(data, list):
        raise ValueError("Function definitions must be a JSON array.")

    try:
        return [Function.model_validate(item) for item in data]
    except Exception as e:
        raise ValueError(
            f"Invalid function definition: {e}"
        ) from e


def prompt_build(
    user_prompt: str,
    functions: list[Function],
) -> str:

    function_descriptions = []
    # print(functions)

    for function in functions:
        parameters = []

        for name, parameter in function.parameters.items():
            parameters.append(
                f"{name}: {parameter.type}"
            )

        params = ", ".join(parameters)

        function_descriptions.append(
            f"{function.name}({params}) - "
            f"{function.description}"
        )
        # print(function_descriptions)
    all_functions = "\n".join(function_descriptions)
    return f"""You are a function-calling assistant. You are provided with a list of functions: {all_functions}, and your role is to identify the most likely function to use, outputting the result in exact JSON format—for example: 'name': 'name fonc', 'parameters': {{value:type, ...}}.
Request: {user_prompt}."""
