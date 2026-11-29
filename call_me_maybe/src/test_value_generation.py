"""Offline tests for progressive scalar parameter generation."""

import json
import string
from types import SimpleNamespace
from typing import Any

from .generate_param import generate_parameters


class FakeTensor(list):
    """Minimal tensor-like object used by the offline model stub."""

    def tolist(self) -> list[int]:
        return list(self)


class FakeModel:
    """Deterministic model stub that emits a predefined token sequence."""

    def __init__(self, script: str, char_to_id: dict[str, int], size: int):
        self.script = [char_to_id[char] for char in script]
        self.char_to_id = char_to_id
        self.size = size
        self.position = 0

    def encode(self, text: str) -> list[FakeTensor]:
        return [FakeTensor([self.char_to_id[char] for char in text])]

    def get_logits_from_input_ids(self, input_ids: list[int]) -> list[float]:
        logits = [-1000.0] * self.size
        next_token = self.script[self.position]
        self.position += 1
        logits[next_token] = 1000.0
        return logits


def build_test_vocabulary() -> tuple[Any, dict[str, int]]:
    """Create a character vocabulary with '$' fixed at token ID 3."""

    characters = list(dict.fromkeys(string.printable + "é"))
    token_cache = [""] * (len(characters) + 4)
    token_cache[3] = "$"
    char_to_id = {"$": 3}
    next_id = 0

    for char in characters:
        while next_id == 3:
            next_id += 1
        if char not in char_to_id:
            char_to_id[char] = next_id
            token_cache[next_id] = char
            next_id += 1

    token_index: dict[str, list[int]] = {}
    for token_id, token_text in enumerate(token_cache):
        if token_text:
            token_index.setdefault(token_text[0], []).append(token_id)

    vocabulary = SimpleNamespace(
        token_cache=token_cache,
        token_index=token_index,
    )
    return vocabulary, char_to_id


def run_case(
    script: str,
    parameters: list[dict[str, str]],
    expected_parameters: dict[str, Any],
) -> None:
    """Run one deterministic generation case and verify the final JSON."""

    vocabulary, char_to_id = build_test_vocabulary()
    model = FakeModel(script, char_to_id, len(vocabulary.token_cache))
    prompt = "partial JSON context"
    ids = model.encode(prompt)[0].tolist()

    result = generate_parameters(
        model=model,
        ids=ids,
        parameters=parameters,
        vocabulary=vocabulary,
        user_query="example request",
        function_name="fn_test",
    )
    parsed = json.loads(result)

    assert parsed == {
        "prompt": "example request",
        "name": "fn_test",
        "parameters": expected_parameters,
    }


def test_number_parameters() -> None:
    run_case(
        "12$-3.5$",
        [
            {"name": "a", "type": "number"},
            {"name": "b", "type": "number"},
        ],
        {"a": 12, "b": -3.5},
    )


def test_string_is_quoted_and_escaped_by_code() -> None:
    run_case(
        'A"B$'.replace('\\"', '"'),
        [{"name": "text", "type": "string"}],
        {"text": 'A"B'},
    )


def test_boolean_parameter() -> None:
    run_case(
        "true$",
        [{"name": "enabled", "type": "boolean"}],
        {"enabled": True},
    )


def test_integer_parameter() -> None:
    run_case(
        "-42$",
        [{"name": "count", "type": "integer"}],
        {"count": -42},
    )


def test_null_parameter() -> None:
    run_case(
        "null$",
        [{"name": "value", "type": "null"}],
        {"value": None},
    )
