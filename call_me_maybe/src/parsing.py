#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   parsing.py                                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/06 21:49:52 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/17 23:54:20 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import json
from pathlib import Path
from typing import Any

from .model import FunctionRegistry


def parse_function_definitions(
    file_path: str | Path,
) -> FunctionRegistry:
    """Parse and validate function definitions from a JSON file."""

    path = Path(file_path)

    with path.open("r", encoding="utf-8") as file:
        raw_definitions = json.load(file)

    if not isinstance(raw_definitions, list):
        raise ValueError(
            "Function definitions must be a JSON array"
        )

    return FunctionRegistry.model_validate({
        "functions": raw_definitions
    })

def encode_function_name(
    model: Any,
    function_names: list[str],
) -> list[list[int]]:
    return [
        model.encode(func+'$')[0].tolist() for func in function_names
    ]
