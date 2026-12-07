#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   prompt.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/17 21:37:04 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/07 16:13:14 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from .model import FunctionRegistry

def build_selection_prompt(
    func: list[dict[str, str]],
    user_query: str,
) -> str:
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
) -> str:
    prompt = (
        "You are a JSON parameter generation wizard.\n"
        "Extract the required values by the exact parameters without modification "
        "from user request,"
        "and match a regex expression pattern in a string if it does in our ask parameter (e.g: digit-> regex=[0-9]+; string 'hello': regex=hello).\n\n"
        "Parameters:\n"
    )

    for parameter in parameters:
        prompt += (
            f"- {parameter['name']}: "
            f"{parameter['type']}"
        )

    prompt += (
        f"\nUser request: {user_query}\n"
        "Generated parameters:"
    )

    return prompt
