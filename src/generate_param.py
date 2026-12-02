#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   generate_param.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/23 22:33:08 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/02 21:02:42 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


from typing import Any

import numpy as np

from .fsm import JSONParameterFSM, JSONState
from .mask import mask_logits
from .vocabulary import VocabularyCache


def get_candidate_tokens(
    token_index: dict[str, list[int]],
    allowed_chars: set[str],
) -> list[int]:
    """Retrieve tokens matching allowed initial characters."""

    candidates = []

    for char in allowed_chars:
        candidates.extend(token_index.get(char, []))

    return candidates


def is_valid_candidate(
    fsm: JSONParameterFSM,
    token_text: str,
) -> bool:
    """Check a token using a copy of the current FSM."""

    if not token_text:
        return False

    candidate_fsm = fsm.clone()

    return candidate_fsm.feed(token_text)


def get_allowed_token_ids(
    fsm: JSONParameterFSM,
    vocabulary: VocabularyCache,
) -> list[int]:
    """Return only tokens accepted by the current FSM."""

    allowed_chars = fsm.get_allowed_initial_chars(
        set(vocabulary.token_index)
    )

    candidates = get_candidate_tokens(
        vocabulary.token_index,
        allowed_chars,
    )

    allowed_tokens = []

    for token_id in candidates:
        token_text = vocabulary.token_cache[token_id]

        if is_valid_candidate(fsm, token_text):
            allowed_tokens.append(token_id)

    return allowed_tokens


def generate_parameters(
    model: Any,
    ids: list[int],
    parameters: list[dict[str, str]],
    vocabulary: VocabularyCache,
    terminator_id: int = 3,
    max_tokens: int = 124,
) -> str:
    """Generate JSON parameters using constrained decoding."""

    fsm = JSONParameterFSM(parameters)

    input_ids = ids.copy()

    if input_ids and isinstance(input_ids[0], list):
        input_ids = input_ids[0]

    generated_ids: list[int] = []

    for _ in range(max_tokens):
        logits = model.get_logits_from_input_ids(input_ids)

        allowed_tokens = get_allowed_token_ids(
            fsm,
            vocabulary,
        )

        if not allowed_tokens:
            raise RuntimeError(
                f"No valid token in state: {fsm.state}"
            )

        masked_logits = mask_logits(
            logits,
            allowed_tokens,
        )

        next_token = int(np.argmax(masked_logits))

        token_text = vocabulary.token_cache[next_token]

        if not fsm.feed(token_text):
            raise RuntimeError("Invalid FSM transition")

        generated_ids.append(next_token)
        input_ids.append(next_token)

        if next_token == terminator_id:
            break

    else:
        generated_ids.append(model.encode("}")[0].tolist()[0])
        generated_ids.append(model.encode("$")[0].tolist()[0])
        fsm.state=JSONState.DONE
    # print("gen:", generated_ids)
    # print(model.decode(generated_ids))
    if fsm.state != JSONState.DONE:
        raise RuntimeError(
            "Generation ended without terminator"
        )
    # print("gen_id: ", model.decode(generated_ids[:-1]))

    return model.decode(generated_ids[:-1])
