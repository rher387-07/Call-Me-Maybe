#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   prompt.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/17 21:37:04 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/24 22:24:43 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import json


def build_selection_prompt(
    func: list[dict[str, str]],
    user_query: str,
) -> str:
    """Build the prompt used to select a function by name."""

    prompt = "You are a function selection assistant.\n"
    prompt += "Choose the most appropriate function "
    prompt += "for the user's request.\n\n"
    prompt += "Available functions:\n"

    for f in func:
        prompt += f"- {f['name']}: {f['description']}\n"

    prompt += f"\nUser request: {user_query}\n"
    prompt += "\nSelected function:"

    return prompt


def build_parameters_prompt(
    parameters: list[dict[str, str]],
    user_query: str,
    function_name: str,
) -> str:
    """Build the initial context for progressive JSON construction."""

    prompt = (
        "You are a function argument extraction assistant.\n"
        "Extract values from the user's request. "
        "Do not execute the function.\n"
        "Generate exactly ONE parameter value at a time, "
        "in the listed order.\n"
        "For string parameters, output raw text WITHOUT quotation marks.\n"
        "For number, integer, boolean and null parameters, "
        "output the JSON literal.\n"
        "Do not output parameter names, explanations, or formatting.\n"
        "After a complete value, output the special terminator token $.\n"
        "Preserve source strings; do not reverse or transform them.\n"
        "For replacement values, extract the replacement text exactly once.\n"
        "For regex parameters, provide a pattern matching "
        "the requested target.\n\n"
        "Parameters in generation order:\n"
    )

    for parameter in parameters:
        prompt += (
            f"- {parameter['name']}: {parameter['type']}\n"
        )

    prompt += f"\nUser request: {user_query}\n\n"
    prompt += "Build the following JSON object by filling its values:\n"
    prompt += "{\n"
    prompt += f'  "prompt": {json.dumps(user_query, ensure_ascii=False)},\n'
    prompt += f'  "name": {json.dumps(function_name)},\n'
    prompt += '  "parameters": {'

    return prompt
