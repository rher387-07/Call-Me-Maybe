#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   encode_func.py                                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/17 22:04:54 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/18 00:46:29 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from llm_sdk import Small_LLM_Model
from model import FunctionRegistry


def encode_function_name(
    function_names: list[str],
) -> list[list[int]]:
    return [
        func["name"] for func in function_names
    ]