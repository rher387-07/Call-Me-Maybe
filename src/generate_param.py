#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   generate_param.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/23 22:33:08 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/24 22:09:59 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #



from typing import Any, Iterator

import numpy as np

from .fsm import JSONParameterFSM, JSONState
from .mask import mask_logits
from .vocabulary import VocabularyCache


def get_candidate_tokens(
    token_index: dict[str, list[int]],
    allowed_chars: set[str],
) -> Iterator[int]:
    """Iterate over tokens matching allowed initial characters."""

    for char in allowed_chars:
        yield from token_index.get(char, [])



def is_valid_candidate(
    fsm: JSONParameterFSM,
    token_text: str,
) -> bool:
    """Check a token without modifying the original FSM."""

    if not token_text:
        return False

    return fsm.can_feed(token_text)



def get_allowed_token_ids(
    fsm: JSONParameterFSM,
    vocabulary: VocabularyCache,
) -> list[int]:
    """Return only tokens accepted by the current FSM."""

    allowed_chars = fsm.get_allowed_initial_chars(
        vocabulary.initial_chars
    )

    allowed_tokens = []

    for token_id in get_candidate_tokens(
        vocabulary.token_index,
        allowed_chars,
    ):
        token_text = vocabulary.token_cache[token_id]

        if is_valid_candidate(fsm, token_text):
            allowed_tokens.append(token_id)

    return allowed_tokens


# def generate_parameters(
#     model: Any,
#     ids: list[int],
#     parameters: list[dict[str, str]],
#     vocabulary: VocabularyCache,
#     terminator_id: int = 3,
#     max_tokens: int = 512,
# ) -> str:
#     """Generate JSON parameters using constrained decoding."""

#     fsm = JSONParameterFSM(parameters)

#     input_ids = ids.copy()

#     if input_ids and isinstance(input_ids[0], list):
#         input_ids = input_ids[0]

#     generated_ids: list[int] = []

#     for _ in range(max_tokens):
#         logits = model.get_logits_from_input_ids(input_ids)

#         allowed_tokens = get_allowed_token_ids(
#             fsm,
#             vocabulary,
#         )

#         if not allowed_tokens:
#             raise RuntimeError(
#                 f"No valid token in state: {fsm.state}"
#             )

#         masked_logits = mask_logits(
#             logits,
#             allowed_tokens,
#         )

#         next_token = int(np.argmax(masked_logits))

#         token_text = vocabulary.token_cache[next_token]

#         if not fsm.feed(token_text):
#             raise RuntimeError("Invalid FSM transition")

#         generated_ids.append(next_token)
#         input_ids.append(next_token)

#         if next_token == terminator_id:
#             break

#     else:
#         raise RuntimeError(
#             f"Maximum generation length ({max_tokens}) reached"
#         )

#     if fsm.state != JSONState.DONE:
#         raise RuntimeError(
#             "Generation ended without terminator"
#         )

#     return model.decode(generated_ids[:-1])
from time import perf_counter

def generate_parameters(
    model: Any,
    ids: list[int],
    parameters: list[dict[str, str]],
    vocabulary: VocabularyCache,
    terminator_id: int = 3,
    max_tokens: int = 512,
) -> str:
    """Generate JSON parameters and measure execution time."""

    fsm = JSONParameterFSM(parameters)
    input_ids = ids.copy()

    if input_ids and isinstance(input_ids[0], list):
        input_ids = input_ids[0]

    generated_ids: list[int] = []

    model_time = 0.0
    validation_time = 0.0
    selection_time = 0.0

    for _ in range(max_tokens):

        start = perf_counter()
        logits = model.get_logits_from_input_ids(input_ids)
        model_time += perf_counter() - start

        start = perf_counter()
        allowed_tokens = get_allowed_token_ids(
            fsm,
            vocabulary,
        )
        validation_time += perf_counter() - start

        if not allowed_tokens:
            raise RuntimeError(
                f"No valid token in state: {fsm.state}"
            )

        start = perf_counter()

        masked_logits = mask_logits(
            logits,
            allowed_tokens,
        )

        next_token = int(np.argmax(masked_logits))

        selection_time += perf_counter() - start

        token_text = vocabulary.token_cache[next_token]

        if not fsm.feed(token_text):
            raise RuntimeError("Invalid FSM transition")

        generated_ids.append(next_token)
        input_ids.append(next_token)

        if next_token == terminator_id:
            break

    else:
        raise RuntimeError(
            f"Maximum generation length ({max_tokens}) reached"
        )

    if fsm.state != JSONState.DONE:
        raise RuntimeError(
            "Generation ended without terminator"
        )

    total_time = model_time + validation_time + selection_time

    print("\n========== PERFORMANCE ==========")
    print(f"Generated tokens : {len(generated_ids)}")
    print(f"Model time       : {model_time:.4f}s")
    print(f"Validation time  : {validation_time:.4f}s")
    print(f"Selection time   : {selection_time:.4f}s")
    print(f"Measured total   : {total_time:.4f}s")
    print("================================\n")

    return model.decode(generated_ids[:-1])
