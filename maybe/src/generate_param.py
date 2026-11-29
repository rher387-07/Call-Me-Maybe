"""Progressively build JSON parameters using one value generation at a time."""

import json
from time import perf_counter
from typing import Any

from .value_generation import generate_parameter_value
from .value_validator import validate_generated_value
from .vocabulary import VocabularyCache


def _encode_text(model: Any, text: str) -> list[int]:
    """Encode a fixed JSON fragment and return a plain list of token IDs."""

    encoded = model.encode(text)
    return encoded[0].tolist()


def generate_parameters(
    model: Any,
    ids: list[int],
    parameters: list[dict[str, str]],
    vocabulary: VocabularyCache,
    user_query: str,
    function_name: str,
    max_tokens_per_value: int = 128,
) -> str:
    """Generate values sequentially and return the complete function-call JSON.

    `ids` contains the extraction instructions and the partial JSON context,
    ending immediately before the first parameter key.
    """

    context_ids = ids.copy()
    generated_parameters: dict[str, Any] = {}
    total_generation_time = 0.0

    for index, parameter in enumerate(parameters):
        parameter_name = parameter["name"]
        parameter_type = parameter["type"]

        key_fragment = (
            (", " if index else "")
            + json.dumps(parameter_name, ensure_ascii=False)
            + ": "
        )
        context_ids.extend(_encode_text(model, key_fragment))

        start = perf_counter()
        raw_value = generate_parameter_value(
            model=model,
            context_ids=context_ids,
            value_type=parameter_type,
            vocabulary=vocabulary,
            max_tokens=max_tokens_per_value,
        )
        total_generation_time += perf_counter() - start

        if parameter_type == "string":
            json_value = json.dumps(raw_value, ensure_ascii=False)
        else:
            json_value = raw_value

        is_valid, parsed_value = validate_generated_value(
            json_value,
            parameter_type,
        )

        if not is_valid:
            raise ValueError(
                f"Generated value for '{parameter_name}' is not a valid "
                f"{parameter_type}: {raw_value!r}"
            )

        generated_parameters[parameter_name] = parsed_value

        # Append the code-serialized value, not the '$' terminator, to the
        # growing model context. This keeps the context valid JSON.
        context_ids.extend(_encode_text(model, json_value))

    # Close the parameters object and the complete result object in context.
    context_ids.extend(_encode_text(model, "}}"))

    print("\n========== PARAMETER GENERATION ==========")
    print(f"Parameters generated : {len(generated_parameters)}")
    print(f"Generation time       : {total_generation_time:.4f}s")
    print("==========================================\n")

    result = {
        "prompt": user_query,
        "name": function_name,
        "parameters": generated_parameters,
    }

    return json.dumps(result, ensure_ascii=False)
