#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   generate_param.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/23 22:33:08 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/07 20:47:41 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import re
import json
from functools import lru_cache
from typing import Any

import numpy as np

from .mask import mask_logits
from .vocabulary import VocabularyCache


NUMBER_TOKEN = re.compile(r"[0-9+\-.eE]+")
NUMBER_PREFIX = re.compile(r"[+-]?\d*\.?\d*(?:[eE][+-]?\d*)?")


def encode_text(model: Any, text: str) -> list[int]:
    """Encode forced text (keys, quotes, commas...) into token ids."""

    encoded = model.encode(text)

    if hasattr(encoded, "tolist"):
        encoded = encoded.tolist()

    if encoded and isinstance(encoded[0], list):
        encoded = encoded[0]

    return [int(token_id) for token_id in encoded]


class ValueMasks:
    """Token id sets computed once, reused for every value."""

    def __init__(self, token_cache: list[str]) -> None:
        self.number: list[int] = []
        self.string: list[int] = []
        self.stop_number: list[int] = []
        self.stop_string: list[int] = []

        for token_id, text in enumerate(token_cache):
            if not text:
                continue

            if NUMBER_TOKEN.fullmatch(text):
                self.number.append(token_id)

            if text[0] in ",}":
                self.stop_number.append(token_id)

            if text[0] == '"':
                self.stop_string.append(token_id)
            elif self._is_plain_text(text):
                self.string.append(token_id)

        self.string_allowed = self.string + self.stop_string

    @staticmethod
    def _is_plain_text(text: str) -> bool:
        return all(
            char != '"' and char != "\ufffd" and ord(char) >= 32
            for char in text
        )

#startswith()
@lru_cache(maxsize=1)
def get_masks(vocabulary: VocabularyCache) -> ValueMasks:
    return ValueMasks(vocabulary.token_cache)


def _is_number(text: str) -> bool:
    try:
        float(text)
    except ValueError:
        return False

    return True


def _pick(model: Any, input_ids: list[int], allowed: list[int]) -> int:
    logits = model.get_logits_from_input_ids(input_ids)

    return int(np.argmax(mask_logits(logits, allowed)))


def _generate_text(
    model: Any,
    input_ids: list[int],
    vocabulary: VocabularyCache,
    is_string: bool,
    max_tokens: int,
) -> str:
    """Generate the raw content of a string or a number value."""

    masks = get_masks(vocabulary)
    stops = set(masks.stop_string if is_string else masks.stop_number)
    text = ""
    # print("lru_cache:", get_masks.cache_info())

    for _ in range(max_tokens):
        if is_string:
            allowed = masks.string_allowed
        else:
            allowed = [
                token_id
                for token_id in masks.number
                if NUMBER_PREFIX.fullmatch(
                    text + vocabulary.token_cache[token_id]
                )
            ]

            if _is_number(text):
                allowed = allowed + masks.stop_number

        token_id = _pick(model, input_ids, allowed)

        if token_id in stops:
            break

        text += vocabulary.token_cache[token_id]
        input_ids.append(token_id)

    return text


def _generate_boolean(model: Any, input_ids: list[int]) -> bool:
    words = {
        word: encode_text(model, word)
        for word in ("true", "false")
    }
    first_tokens = [tokens[0] for tokens in words.values()]
    token_id = _pick(model, input_ids, first_tokens)

    for word, tokens in words.items():
        if tokens[0] == token_id:
            input_ids.extend(tokens)

            return word == "true"

    raise RuntimeError("Could not generate a boolean")


def _cast(text: str, parameter_type: str) -> Any:
    if parameter_type == "string":
        return text

    try:
        number = float(text)
    except ValueError as error:
        raise RuntimeError(f"Invalid number generated: {text!r}") from error

    if parameter_type == "integer":
        try:
            return int(text)
        except ValueError:
            return int(number)

    return number


def _build_prefix(index: int, name: str, parameter_type: str,
                  previous_type: str) -> str:
    """Forced text written before the value: `{"name":` or `,"name":`."""

    if index == 0:
        prefix = "{"
    elif previous_type == "string":
        prefix = '",'
    else:
        prefix = ","

    prefix += json.dumps(name) + ":"

    if parameter_type == "string":
        prefix += '"'

    return prefix


def generate_parameters(
    model: Any,
    ids: list[int],
    parameters: list[dict[str, str]],
    vocabulary: VocabularyCache,
    max_tokens: int = 64,
) -> dict[str, Any]:
    """Generate only the values; keys and punctuation are forced."""

    input_ids = ids.copy()

    if input_ids and isinstance(input_ids[0], list):
        input_ids = input_ids[0]

    result: dict[str, Any] = {}
    previous_type = ""

    for index, parameter in enumerate(parameters):
        name = parameter["name"]
        parameter_type = parameter["type"]

        prefix = _build_prefix(index, name, parameter_type, previous_type)
        input_ids.extend(encode_text(model, prefix))

        if parameter_type == "boolean":
            result[name] = _generate_boolean(model, input_ids)
        elif parameter_type == "null":
            input_ids.extend(encode_text(model, "null"))
            result[name] = None
        else:
            text = _generate_text(
                model,
                input_ids,
                vocabulary,
                parameter_type == "string",
                max_tokens,
            )
            result[name] = _cast(text, parameter_type)

        previous_type = parameter_type

    return result
