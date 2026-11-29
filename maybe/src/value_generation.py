"""Token-by-token generation of one typed parameter value."""

from typing import Any

import numpy as np

from .json_validators import (
    is_complete_json_boolean,
    is_complete_json_integer,
    is_complete_json_null,
    is_complete_json_number,
    is_valid_json_boolean_prefix,
    is_valid_json_integer_prefix,
    is_valid_json_null_prefix,
    is_valid_json_number_prefix,
)
from .mask import mask_logits
from .vocabulary import VocabularyCache

TERMINATOR_ID = 3


_PREFIX_VALIDATORS = {
    "number": is_valid_json_number_prefix,
    "integer": is_valid_json_integer_prefix,
    "boolean": is_valid_json_boolean_prefix,
    "null": is_valid_json_null_prefix,
}

_COMPLETE_VALIDATORS = {
    "number": is_complete_json_number,
    "integer": is_complete_json_integer,
    "boolean": is_complete_json_boolean,
    "null": is_complete_json_null,
}

_INITIAL_CHARS = {
    "number": set("-0123456789"),
    "integer": set("-0123456789"),
    "boolean": set("tf"),
    "null": {"n"},
}

_CONTINUATION_CHARS = {
    "number": set("-+0123456789.eE"),
    "integer": set("-0123456789"),
    "boolean": set("truefals"),
    "null": set("nul"),
}


def is_valid_value_prefix(value: str, value_type: str) -> bool:
    """Return whether text can still become a valid scalar of this type."""

    if value_type == "string":
        return True

    validator = _PREFIX_VALIDATORS.get(value_type)
    if validator is None:
        raise ValueError(f"Unsupported parameter type: {value_type}")

    return validator(value)


def is_complete_value(value: str, value_type: str) -> bool:
    """Return whether generated text is a complete scalar value."""

    if value_type == "string":
        return bool(value)

    validator = _COMPLETE_VALIDATORS.get(value_type)
    if validator is None:
        raise ValueError(f"Unsupported parameter type: {value_type}")

    return validator(value)


def _candidate_token_ids(
    value_type: str,
    current_value: str,
    vocabulary: VocabularyCache,
    terminator_id: int,
) -> list[int]:
    """Get vocabulary candidates whose text may extend the current value."""

    if value_type == "string":
        return [
            token_id
            for token_id, token_text in enumerate(vocabulary.token_cache)
            if token_text and token_id != terminator_id
        ]

    first_chars = (
        _INITIAL_CHARS[value_type]
        if not current_value
        else _CONTINUATION_CHARS[value_type]
    )

    candidates: list[int] = []
    for char in first_chars:
        candidates.extend(vocabulary.token_index.get(char, []))

    return candidates


def generate_parameter_value(
    model: Any,
    context_ids: list[int],
    value_type: str,
    vocabulary: VocabularyCache,
    terminator_id: int = TERMINATOR_ID,
    max_tokens: int = 128,
) -> str:
    """Generate one raw value and stop when the custom '$' token is selected.

    The input context is copied. Generated value tokens are not added to the
    caller's context; the caller serializes the validated value and appends it.
    """

    if value_type not in ("string", *_PREFIX_VALIDATORS):
        raise ValueError(f"Unsupported parameter type: {value_type}")
    if (
        terminator_id >= len(vocabulary.token_cache)
        or vocabulary.token_cache[terminator_id] != "$"
    ):
        raise ValueError(
            f"Token ID {terminator_id} must decode to the '$' terminator"
        )

    input_ids = context_ids.copy()
    generated_text = ""

    for _ in range(max_tokens):
        logits = model.get_logits_from_input_ids(input_ids)
        allowed_tokens: list[int] = []

        for token_id in _candidate_token_ids(
            value_type,
            generated_text,
            vocabulary,
            terminator_id,
        ):
            if token_id >= len(logits) or token_id == terminator_id:
                continue

            token_text = vocabulary.token_cache[token_id]
            candidate = generated_text + token_text

            if is_valid_value_prefix(candidate, value_type):
                allowed_tokens.append(token_id)

        if is_complete_value(generated_text, value_type):
            if terminator_id < len(logits):
                allowed_tokens.append(terminator_id)

        if not allowed_tokens:
            raise RuntimeError(
                f"No valid token can extend {value_type} value "
                f"{generated_text!r}"
            )

        masked_logits = mask_logits(logits, allowed_tokens)
        next_token = int(np.argmax(masked_logits))

        if next_token == terminator_id:
            return generated_text

        token_text = vocabulary.token_cache[next_token]
        if not token_text:
            raise RuntimeError("Selected token has an empty representation")

        generated_text += token_text
        input_ids.append(next_token)

    raise RuntimeError(
        f"Maximum generation length ({max_tokens}) reached "
        f"for {value_type} value"
    )
