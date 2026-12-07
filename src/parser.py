#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   parser.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/04 10:08:08 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/07 18:20:55 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


import json
from pathlib import Path
from typing import Any

from pydantic import ValidationError as PydanticError

from .error import FileError, JSONError, ValidationError, DuplicatKey, validation_error
from .model import FunctionRegistry, PromptRegistry


def parse_function(
    file_path: Path,
) -> FunctionRegistry:
    """Parse and validate function definitions from a JSON file."""

    path = Path(file_path)

    try:
        with path.open("r", encoding="utf-8") as file:
            raw_definitions = json.load(file)
    except FileNotFoundError:
        raise FileError(f"Function definitions file not found: {path}")
    except PermissionError:
        raise FileError(f"Permission denied while reading: {path}")
    except OSError as e:
        raise FileError(f"Cannot read {path}: {e}")
    except json.JSONDecodeError as e:
        raise JSONError(
            f"Invalid JSON in {path} at line {e.lineno}, column {e.colno}: {e.msg}"
        )

    if not isinstance(raw_definitions, list):
        raise JSONError("Function definitions must be a JSON array")

    try:
        return FunctionRegistry.model_validate({"functions": raw_definitions})
    except PydanticError as e:
        raise ValidationError(
            f"Invalid function definitions in {path}:\n\t{validation_error(e)}"
        )

def verif_duplicate(params):
    result = {}
    for key, value in params:
        if key in result:
            raise DuplicatKey(f"Duplicate key: {key!r}")
        result[key]=value
    return result


def parse_prompts(file_path: Path) -> PromptRegistry:
    """Parse and validate prompts from a function calling test JSON file."""

    path = Path(file_path)
    try:
        with path.open("r", encoding="utf-8") as file:
            raw_prompt = json.load(file, object_pairs_hook=verif_duplicate)
    except FileNotFoundError:
        raise FileError(f"Function calling tests file not found: {path}")
    except PermissionError:
        raise FileError(f"Permission denied while reading: {path}")
    except OSError as e:
        raise FileError(f"Cannot read {path}: {e}")
    except json.JSONDecodeError as e:
        raise JSONError(
            f"Invalid JSON in {path} at line {e.lineno}, column {e.colno}: {e.msg}"
        )

    if not isinstance(raw_prompt, list):
        raise JSONError("Function-calling tests must be a JSON array")

    try:
        return PromptRegistry.model_validate({"prompt": raw_prompt})
    except PydanticError as e:
        raise ValidationError(
            f"Invalid function-calling tests in {path}: {validation_error(e)}"
        )
