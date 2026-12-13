#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   generate_param.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/23 22:33:08 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/12 17:18:25 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Generate parameter values using constrained token generation."""

import json
from typing import Any
from functools import lru_cache

from ..utils.vocabulary import VocabularyCache
from ..utils.mask import get_max_logit_index
from ..utils.utils import RegexPatterns


def encode_text(model: Any, text: str) -> list[int]:
    """Encode text into a flat list of token IDs.

    Handles both flat token sequences and nested sequences returned by
    different model tokenizers.

    Args:
        model (Any): Language model providing an `encode()` method.
        text (str): Text to encode.

    Returns:
        list[int]: Flattened list of integer token IDs.
    """
    encoded = model.encode(text)

    if hasattr(encoded, "tolist"):
        encoded = encoded.tolist()

    if encoded and isinstance(encoded[0], list):
        encoded = encoded[0]

    return [int(token_id) for token_id in encoded]


class ValueMasks:
    """Store token IDs grouped by their allowed value-generation roles.

    The masks separate tokens used to generate numbers, strings, and
    tokens that indicate the end of a generated value.
    """

    def __init__(self, token_cache: list[str]) -> None:
        """Initialize token masks from the model vocabulary.

        Each token is classified according to its content. Number tokens,
        plain-text tokens, and value terminators are stored separately.

        Args:
            token_cache (list[str]): Vocabulary mapping token IDs to their
                corresponding text representations.
        """
        self.number: list[int] = []
        self.string: list[int] = []
        self.stop_number: list[int] = []
        self.stop_string: list[int] = []

        for token_id, text in enumerate(token_cache):
            if not text:
                continue

            if RegexPatterns.NUMBER_TOKEN.fullmatch(text):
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
        """Check whether a token contains valid plain-text characters.

        A valid token must not contain quotation marks, replacement
        characters, or control characters.

        Args:
            text (str): Token text to validate.

        Returns:
            bool: True if all characters are valid plain-text characters,
                otherwise False.
        """
        return all(
            char != '"' and char != "\ufffd" and ord(char) >= 32
            for char in text
        )


@lru_cache(maxsize=1)
def get_masks(vocabulary: VocabularyCache) -> ValueMasks:
    """Retrieve cached token masks for a vocabulary.

    The result is cached to avoid rebuilding token classifications
    repeatedly for the same vocabulary.

    Args:
        vocabulary (VocabularyCache): Vocabulary containing the token
            representations used to build the masks.

    Returns:
        ValueMasks: Cached collection of token IDs grouped by their
            generation roles.
    """
    return ValueMasks(vocabulary.token_cache)


def _is_number(text: str) -> bool:
    """Check whether a string can be converted into a floating-point number.

    Args:
        text (str): Text to validate.

    Returns:
        bool: True if the text represents a valid floating-point number,
            otherwise False.
    """
    try:
        float(text)
    except ValueError:
        return False

    return True


def _generate_text(
    model: Any,
    input_ids: list[int],
    vocabulary: VocabularyCache,
    is_string: bool,
    max_tokens: int,
) -> str:
    """Generate a string or numeric value using constrained decoding.

    For string values, generation is restricted to valid text tokens.
    For numeric values, only tokens that produce a valid number prefix
    are allowed. Generation stops when a valid terminator token is selected
    or the maximum token limit is reached.

    Args:
        model (Any): Language model used to predict the next token.
        input_ids (list[int]): Initial token IDs providing the generation
            context. Updated with generated tokens.
        vocabulary (VocabularyCache): Vocabulary used to retrieve token
            text representations.
        is_string (bool): Whether to generate a string instead of a number.
        max_tokens (int): Maximum number of tokens to generate.

    Returns:
        str: Generated text representing a string or numeric value.
    """
    masks = get_masks(vocabulary)
    stops = set(masks.stop_string if is_string else masks.stop_number)
    text = ""

    for _ in range(max_tokens):
        if is_string:
            allowed = masks.string_allowed
        else:
            allowed = [
                token_id
                for token_id in masks.number
                if RegexPatterns.NUMBER_PREFIX.fullmatch(
                    text + vocabulary.token_cache[token_id]
                )
            ]

            if _is_number(text):
                allowed = allowed + masks.stop_number

        token_id = get_max_logit_index(model, input_ids, allowed)

        if token_id in stops:
            break

        text += vocabulary.token_cache[token_id]
        input_ids.append(token_id)

    return text


def _generate_boolean(
    model: Any,
    input_ids: list[int]
) -> bool:
    """Generate a boolean value using constrained token selection.

    The model chooses between the token sequences representing `true`
    and `false`. The selected sequence is then appended to the input IDs.

    Args:
        model (Any): Language model used to select the boolean value.
        input_ids (list[int]): Token IDs providing the generation context.
            Updated with the selected boolean tokens.

    Raises:
        RuntimeError: If the selected token does not match either boolean
            value's first token.

    Returns:
        bool: True if the model selects `true`, otherwise False.
    """
    dict_bool = {
        word: encode_text(model, word)
        for word in ("true", "false")
    }
    first_tokens = [tokens[0] for tokens in dict_bool.values()]
    token_id = get_max_logit_index(model, input_ids, first_tokens)

    for key, tokens in dict_bool.items():
        if tokens[0] == token_id:
            input_ids.extend(tokens)

            return key == "true"

    raise RuntimeError("Could not generate a boolean")


def _cast(
    text: str,
    parameter_type: str
) -> Any:
    """Convert generated text into its expected parameter type.

    String values are returned unchanged. Numeric values are converted
    to either integers or floating-point numbers according to the
    requested parameter type.

    Args:
        text (str): Generated text to convert.
        parameter_type (str): Expected parameter type, such as `string`,
            `integer`, or `number`.

    Raises:
        RuntimeError: If the generated text cannot be converted into
            a valid floating-point number.

    Returns:
        Any: Converted value, either a string, integer, or float.
    """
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


def _build_prefix(
    index: int,
    name: str,
    parameter_type: str,
    previous_type: str
) -> str:
    """Build the JSON prefix required to generate a parameter value.

    Constructs the appropriate separator and parameter key based on
    the parameter position and the type of the previously generated value.
    String parameters also receive an opening quotation mark.

    Args:
        index (int): Zero-based position of the current parameter.
        name (str): Name of the parameter being generated.
        parameter_type (str): Expected type of the current parameter.
        previous_type (str): Type of the previously generated parameter.

    Returns:
        str: JSON prefix containing the necessary separator, parameter
            name, colon, and optional opening quotation mark.
    """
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
    max_tokens: int = 124,
) -> dict[str, Any]:
    """Generate parameter values according to their declared types.

    Iterates through the parameter definitions and generates each value
    using the appropriate decoding strategy:

    - Boolean parameters are generated by selecting between `true` and
      `false`.
    - Null parameters are assigned the literal value None.
    - String and numeric parameters are generated using constrained
      token decoding and converted to their expected Python types.

    Generated tokens are appended to the input context so that each
    parameter is generated using the previously generated values.

    Args:
        model (Any): Language model used for token generation.
        ids (list[int]): Initial input token IDs providing the generation
            context.
        parameters (list[dict[str, str]]): Parameter definitions. Each
            dictionary must contain a `name` and a `type` key.
        vocabulary (VocabularyCache): Vocabulary used for constrained
            token generation.
        max_tokens (int, optional): Maximum number of tokens generated
            for each string or numeric parameter. Defaults to 64.

    Returns:
        dict[str, Any]: Dictionary mapping parameter names to their
            generated Python values.
    """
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
