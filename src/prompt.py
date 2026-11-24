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


# def build_parameters_prompt(
#     parameters: list[dict[str, str]],
#     user_query: str,
# ) -> str:
#     prompt = (
#         "You are a JSON parameter generation assistant.\n"
#         "Extract the values required by the parameters "
#         "from the user's request.\n\n"
#         "Parameters:\n"
#     )

#     for parameter in parameters:
#         prompt += (
#             f"- {parameter['name']}: "
#             f"{parameter['type']}\n"
#         )

#     prompt += (
#         f"\nUser request: {user_query}\n"
#         "\nGenerated parameters:"
#     )

#     return prompt

# prompt = (
#     "You are a function argument extraction assistant.\n"
#     "Your task is to extract arguments from the user's request.\n\n"

#     "IMPORTANT RULES:\n"
#     "- Do NOT execute the requested function.\n"
#     "- Do NOT perform any requested operation.\n"
#     "- Extract only the input values required by the parameters.\n"
#     "- Preserve original strings exactly as provided.\n"
#     "- Never reverse, modify, or transform source strings.\n"
#     "- For replacement values, extract the literal replacement "
#     "text exactly once.\n"
#     "- For regex parameters, provide a pattern matching "
#     "the requested target.\n"
#     "- Return only valid JSON.\n\n"

#     "Parameters:\n"
# )

def build_parameters_prompt(
    parameters: list[dict[str, str]],
    user_query: str,
) -> str:
    """Build a prompt for extracting ordered parameter values."""

    prompt = (
        "You are a function argument extraction assistant.\n"
        "Your task is to extract argument values from the user's request.\n\n"
        "IMPORTANT RULES:\n"
        "- Do NOT execute the requested function.\n"
        "- Do NOT perform any requested operation.\n"
        "- Extract only the input values required by the parameters.\n"
        "- Preserve original strings exactly as provided.\n"
        "- Never reverse, modify, or transform source strings.\n"
        "- For replacement values, extract the literal replacement "
        "text exactly once.\n"
        "- For regex parameters, provide a pattern matching "
        "the requested target.\n"
        "- Values MUST follow the exact parameter order below.\n"
        "- Do NOT include parameter names or object keys.\n"
        "- Return ONLY a valid JSON array.\n"
        "- The JSON array must contain exactly one value "
        "for each parameter.\n\n"
        "Parameters in required order:\n"
    )

    for index, parameter in enumerate(parameters):
        prompt += (
            f"{index + 1}. "
            f"Name: {parameter['name']}, "
            f"Type: {parameter['type']}\n"
        )

    prompt += (
        f"\nUser request: {user_query}\n"
        "\nExtracted values (JSON array):"
    )

    return prompt
