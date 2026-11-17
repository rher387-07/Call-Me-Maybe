#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   prompt.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/17 21:37:04 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/18 00:45:45 by hery-rak           ###   ########.fr      #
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
